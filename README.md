# Music Part Transcriber

**Draft for review.** A portable agent skill and companion tools for conductors who have instrumental parts as PDFs and need editable LilyPond, MusicXML, or MuseScore files. Existing PDFs may contain photographed/scanned pages or vector notation. The agent reads the music and writes compact LilyPond; a compiler-assisted adapter creates MusicXML when needed, and optional MuseScore Studio imports it to produce native `.mscz` files.

This is not a PDF-to-MusicXML recognition engine. Musical proofreading remains essential. Compact LilyPond reduces generated markup, but no total-token saving is established once reading and correction are included.

For agent installation and runnable tools, start with [INSTALL.md](INSTALL.md), then [SKILL.md](SKILL.md). See [setup](references/setup.md) for platform dependencies. The entire repository folder is the skill: install/copy it as `music-part-transcriber` in your agent's skills directory, or ask an agent to read SKILL.md at this location. It is intentionally not installed globally by this draft.

## Choose a deliverable

Ask for **LilyPond (.ly)**, **MusicXML (.musicxml)**, **MuseScore (.mscz)**, or **all three**. If you have not specified a format, the agent asks. Editable LilyPond remains the working source; LilyPond-only work skips the interchange conversion. MuseScore Studio is an optional dependency for native output. See [output routes and acceptance](references/outputs.md).

## Quick smoke test

After installing Python dependencies and LilyPond 2.26.0:

```sh
python scripts/doctor.py
python scripts/smoke_test.py
```

Use `python scripts/convert.py input.ly -o output.musicxml`. Commands use the selected Python environment on both platforms; see setup for macOS and PowerShell examples.

## Sharing and development

The bundled example is newly authored synthetic test notation, not publisher music. Run the smoke test to generate its PDF and MusicXML. Publisher PDFs, Nagao transcriptions, personal paths, virtual environments, and generated working artifacts are excluded.

GitHub Actions is configured for macOS and Windows unit tests and a LilyPond 2.26.0 integration smoke test. **No hosted run has occurred while this repository remains local.** Windows installation usability and notation-application acceptance still require a volunteer's test. See [support status](references/support.md).

The adapter derives from MIT-licensed ly-to-musicxml 0.1.1, with attribution retained in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). python-ly is installed separately under its own GPL license. The draft's new material has no public distribution license selected yet; choose one before public release. Creating this local draft does not publish it.
