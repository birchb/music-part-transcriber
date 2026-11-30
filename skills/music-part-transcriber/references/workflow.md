# Source workflow

Before transcription, resolve the selected files and saved MuseScore policy using [preferences.md](preferences.md). Record the choice in the checkpoint.

1. Preserve the supplied PDF. Inventory pages and printed measure starts. A source might be a scan inside a PDF even though no scanning occurs during this task. `prepare_pdf.py` records raster-image, text and drawing evidence per page; it flags a dominant raster page as likely image-based, not as proof that all other PDFs are vector music.
2. Render only the needed pages at readable scale, enlarge difficult systems, and retain original coordinates/page numbers. Vector rendering stays sharp at higher scale; raster resampling adds no original detail. Use direct embedded images if that better preserves the source. Keep any cleanup on copies and compare before/after tiny dots, accidentals and beams. Deskew fixes rotation; dewarping changes curvature. Neither reconstructs musical semantics.
3. Record instrument, written key, sounding transposition, meter changes, first/last printed measure, multi-measure rest expansion, repeats and endings. Use original printed numbering in the ledger even when the software numbers measures differently.
4. Author a representative dense excerpt in LilyPond. Compile and visually proof it; exercise only the selected output route from [outputs.md](outputs.md) before scaling. Use the synthetic example for adapter setup, not as evidence that the user's music is correct.
5. For a full part, maintain separate page/system chunks and bar checks. Follow source order and keep explicit octave anchors. Give ambiguous readings a page, measure, beat and image reference. Rest/duration totals can locate mistakes, but adding a rest solely to fill a bar is not a source correction.
6. Compare every requested system visually after initial entry. Check key signatures and bar-scoped accidentals separately from pitch steps; check low ledger notes and upper register separately from rhythmic grouping. Preserve distinctions between grace, tuplets, slurs, ties and ordinary notes.
7. Apply corrections in source, compile and regenerate the selected outputs, then read verification.md. Store the exact command, versions, warnings and final source/output hashes with the deliverable.

## Printable individual parts

Use multi-measure rests for consecutive full-bar rests when the source or user calls for them, respecting meter changes, rehearsal marks, cues, and other directions. When matching a supplied part is requested, align its system and page breaks where practical; inspect page turns. Compare each rendered rest count and its next entry with the source.

In LilyPond, encode each same-meter run as a single full-span rest (for example, `R1*3` for three 4/4 bars or `R8*15` for three 5/8 bars) and set `\compressEmptyMeasures`; consecutive separate `R1` events alone remain separate. For modern horizontal bars, apply `\override MultiMeasureRest.expand-limit = #1` in the owning voice. Inspect the rendered output rather than inferring compression from compilation. The current MusicXML adapter may not export `MultiMeasureRestMusic`; preserve an expanded conversion source or fix and verify the conversion path instead of losing rests.

A minimal checkpoint contains: source paths and page/measure mapping; source chunks and output paths; completed transcription versus completed proof; unresolved readings; converter/tool versions and warnings; exact next action. Keep paths in project-generated records, not in the reusable skill.
