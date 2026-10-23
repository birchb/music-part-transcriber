"""Inspect and render a PDF without modifying its source."""
from pathlib import Path
import argparse, hashlib, json

def main():
    import pymupdf
    p = argparse.ArgumentParser()
    p.add_argument("pdf", type=Path); p.add_argument("output", type=Path)
    p.add_argument("--pages", help="Comma-separated one-based page numbers; default all")
    p.add_argument("--dpi", type=int, default=300)
    a = p.parse_args()
    if not 72 <= a.dpi <= 600: p.error("dpi must be between 72 and 600")
    source = a.pdf.resolve(); out = a.output.resolve()
    if out == source or out in source.parents: p.error("Use a separate output subdirectory")
    with pymupdf.open(source) as doc:
        pages = list(range(1, len(doc)+1)) if not a.pages else sorted(set(map(int, a.pages.split(','))))
        if any(n < 1 or n > len(doc) for n in pages): p.error("Page outside PDF")
        targets = [out / f"page-{n}.png" for n in pages] + [out / "manifest.json"]
        if any(p.exists() for p in targets): p.error("Output exists; choose a new directory")
        out.mkdir(parents=True, exist_ok=True); records=[]
        for n in pages:
            page=doc[n-1]; area=page.rect.get_area()
            coverage=max((pymupdf.Rect(i['bbox']).intersect(page.rect).get_area()/area for i in page.get_image_info()), default=0)
            text=bool(page.get_text().strip()); drawings=len(page.get_drawings())
            records.append({"page":n,"dominant_raster_fraction":round(coverage,3),"has_text":text,"drawing_objects":drawings,"classification":"likely image-based" if coverage >= .85 else "vector/mixed/other; inspect visually"})
            page.get_pixmap(dpi=a.dpi, alpha=False).save(out/f"page-{n}.png")
    (out/'manifest.json').write_text(json.dumps({"source":str(source),"sha256":hashlib.sha256(source.read_bytes()).hexdigest(),"dpi":a.dpi,"pages":records},indent=2))
if __name__ == "__main__": main()
