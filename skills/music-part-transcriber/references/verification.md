# Verification and reporting

Track four separate kinds of evidence:

| Evidence | Establishes | Does not establish |
|---|---|---|
| LilyPond compilation and bar checks | Syntax and duration consistency | Correct notes or correct rhythm within a full bar |
| XML validation and compiler-event comparison | Conversion fidelity to the authored source | Fidelity to the supplied PDF |
| Source visual comparison | A documented musical proof pass | Independent human acceptance |
| Target-application import | Compatibility with that tested app/version | Universal MusicXML compatibility |

`verify_xml.py` checks a single-part, sequential, single-voice MusicXML document. It rejects backup/forward/chord/multiple-voice structures rather than silently applying monophonic assumptions. It checks measure totals (including implicit pickups), tie/slur bookkeeping and an optional measure count. Duration arithmetic alone does not check tuplet notation or source correctness.

`smoke_test.py` independently compares compiler-extracted pitch/duration/rest/grace events with the exported synthetic example. It also checks grace accidentals, forced accidentals, transposition, rehearsal marks, tuplets, final barline, and round-trip compilation. Extend it with a synthetic failing case when correcting the adapter. It is a bounded fixture, not coverage of all LilyPond constructs.

For each real part, check every requested source system. For MusicXML/MuseScore routes, also run mechanical XML validation and compare compiler events where the supported model applies; reimport MusicXML, render and inspect representative dense/edge passages. LilyPond-only output requires compilation and source proof, without claiming XML or application checks. Target-application acceptance requires importing the final XML, saving native format, reopening it, and recording exit status and representative rendering; see [musicxml-acceptance.md](musicxml-acceptance.md). Test the intended notation application when available and authorized. Explicitly record when that test is unavailable. Multi-voice music, repeats/voltas and navigation need a more capable musical validation model; do not certify them with this helper.

Investigate a discrepancy at the right layer: source reading -> LilyPond encoding -> compiler extraction -> MusicXML serialization -> importer/rendering. Notes can be right while beams, tuplet labels or page breaks differ. Report any lost musical marking rather than treating all layout differences as harmless.

Delivery record: requested formats, produced files and retained source path; requested and delivered measures/pages; manual proof coverage and unresolved locations; machine checks and warnings; application/version tested or untested; print-layout scope. Label drafts and partial coverage clearly. Preserve editable source so corrections can be regenerated reliably.
