# Music Part Transcriber

**Draft for review.** A portable agent skill and companion tools for conductors who have instrumental parts as PDFs and need editable LilyPond, MusicXML, or MuseScore files. Existing PDFs may contain photographed/scanned pages or vector notation. The agent reads the music and writes compact LilyPond; a compiler-assisted adapter creates MusicXML when needed, and optional MuseScore Studio imports it to produce native `.mscz` files.

This is not a PDF-to-MusicXML recognition engine. Musical proofreading remains essential. Compact LilyPond reduces generated markup, but no total-token saving is established once reading and correction are included.

Private pilot repository: [birchb/music-part-transcriber](https://github.com/birchb/music-part-transcriber). Start the remote Windows test with [WINDOWS-PILOT.md](WINDOWS-PILOT.md).

For agent installation and runnable tools, start with [INSTALL.md](INSTALL.md), then [SKILL.md](SKILL.md). See [setup](references/setup.md) for platform dependencies. The entire repository folder is the skill: install/copy it as `music-part-transcriber` in your agent's skills directory, or ask an agent to read SKILL.md at this location. It is intentionally not installed globally by this draft.

## Ask your agent

For first-time setup, give an agent with local file and command access this prompt, replacing SOURCE with this folder or a real published repository URL:

> Install Music Part Transcriber from SOURCE. Follow INSTALL.md, check for existing dependencies, and get its scripts running. If an application is missing, offer to install it for me or give me manual instructions. Run the readiness checks and report any remaining setup steps.

After setup, attach the PDF or provide its local path and ask:

> Use $music-part-transcriber to transcribe this part into MuseScore format. Start with a representative passage, then complete and proof the requested part. Keep the LilyPond source and report any uncertain readings.

Substitute MusicXML, LilyPond, all three, or specific pages/measures as needed. In hosts without `$skill-name` invocation, ask the agent to read the installed SKILL.md by path.

The agent inspects the PDF, reads the notation, writes LilyPond, compiles and proofs it, then creates and checks your chosen outputs. It asks about ambiguous music and an unspecified output format. PDF-to-music transcription is not performed by the helper scripts alone.

## Software and permissions

You need a local agent capable of viewing PDF pages and running commands, standard Python 3.12+, and LilyPond 2.26.0. MuseScore Studio is needed only for `.mscz` output. The agent can install the Python libraries in an isolated environment and offer to install missing applications; you can choose manual installation instead. Existing working installations are reused. A chat with no local tools cannot run this workflow by itself.

**No LaTeX installation is required.** No MacTeX, BasicTeX, MiKTeX or TeX Live is needed for this workflow. Official LilyPond binaries compile `.ly` files directly into PDFs; see the [LilyPond command-line setup](https://lilypond.org/doc/v2.26/Documentation/learning/command-line-setup). This workflow uses neither `lilypond-book` nor a LaTeX document build. No Ollama setup or API key is required by these scripts.

Your agent may need your host's approval to download software/packages, write to an installation folder, access the supplied PDFs and project folder, or launch LilyPond/MuseScore. OS security prompts may require your action. The setup reports these needs rather than requesting blanket permissions or bypassing security settings. Installing the skill folder alone does not install its dependencies.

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

GitHub Actions is configured for macOS and Windows unit tests and a LilyPond 2.26.0 integration smoke test. Hosted test results must be checked in the repository’s Actions tab; configuration alone is not a pass. Windows installation usability and notation-application acceptance still require a volunteer's test. See [support status](references/support.md).

The adapter derives from MIT-licensed ly-to-musicxml 0.1.1, with attribution retained in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). python-ly is installed separately under its own GPL license. The draft's new material has no public distribution license selected yet; choose one before public release. Creating this local draft does not publish it.
