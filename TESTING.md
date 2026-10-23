# Local validation — 2026-10-23

Tested on macOS arm64, Python 3.15.0, LilyPond 2.26.0, python-ly 0.9.10.

- Eight unit tests passed: portable resource discovery, invalid durations/polyphony, orphan ties, bounded slur levels, overlap/reuse, invalid endpoints and excessive overlap.
- Synthetic 24-measure integration passed: LilyPond compilation, MusicXML export, compiler-derived pitch/duration/rest/grace comparison, metadata checks, more than 16 sequential slurs with reusable levels, and MusicXML-to-LilyPond round-trip compilation. Paths included spaces.
- PDF helper passed synthetic vector/raster classification, rendering and refusal to overwrite existing outputs.
- Skill structure validator passed.

These checks do not establish musical accuracy for a publisher part, visual round-trip equivalence, or target-application acceptance. No Windows or hosted GitHub Actions execution has occurred. No fresh-agent usability test or independent musical proof was performed. This remains a draft.

## Output-choice revision — 2026-10-23

Renamed to Music Part Transcriber and documented LilyPond-only, MusicXML, MuseScore and all-three branches. MuseScore commands are based on the official handbook; no new native conversion or desktop acceptance test was run for this documentation update. Existing CI remains scoped to LilyPond/MusicXML.
