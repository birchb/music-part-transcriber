from pathlib import Path
import importlib.metadata, json, platform, subprocess, sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "vendor"))
from ly_to_musicxml.lilypond import resolve_lilypond_binary, _resolve_xml_export_path

def main():
    info = {"platform": platform.platform(), "python": sys.version.split()[0]}
    try:
        binary = resolve_lilypond_binary()
        result = subprocess.run([str(binary), "--version"], capture_output=True, text=True, check=True)
        info.update(lilypond=str(binary), version=result.stdout.splitlines()[0], xml_helper=str(_resolve_xml_export_path(Path.cwd())))
        info["python_ly"] = importlib.metadata.version("python-ly")
        info["baseline_2_26_0"] = "2.26.0" in info["version"]
    except Exception as exc:
        info["error"] = str(exc)
    print(json.dumps(info, indent=2))
    return 1 if "error" in info else 0
if __name__ == "__main__":
    raise SystemExit(main())
