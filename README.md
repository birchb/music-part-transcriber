# Music Part Transcriber

**Draft for review.** A portable agent skill and companion tools for conductors who have instrumental parts as PDFs and need editable LilyPond, MusicXML, or MuseScore files. Existing PDFs may contain photographed/scanned pages or vector notation. The agent reads the music and writes compact LilyPond; a compiler-assisted adapter creates MusicXML when needed, and optional MuseScore Studio imports it to produce native `.mscz` files.

This is not a PDF-to-MusicXML recognition engine. Musical proofreading remains essential. Compact LilyPond reduces generated markup, but no total-token saving is established once reading and correction are included.

Private pilot repository: [birchb/music-part-transcriber](https://github.com/birchb/music-part-transcriber). Start the remote Windows test with [WINDOWS-PILOT.md](WINDOWS-PILOT.md).

For agent installation and runnable tools, start with [INSTALL.md](INSTALL.md), then [SKILL.md](skills/music-part-transcriber/SKILL.md). See [setup](skills/music-part-transcriber/references/setup.md) for platform dependencies. The installable skill is `skills/music-part-transcriber/`; it contains its instructions, scripts, dependencies and vendored converter. Repository development files stay outside that payload. Choose an agent and installation scope explicitly; installation is not performed by reading this page.

## Ask your agent

For first-time setup, copy this complete prompt into an agent with local file and command access:

> Install Music Part Transcriber from https://github.com/birchb/music-part-transcriber so I can give you a PDF part and receive editable notation. Follow the repository’s INSTALL.md, install the skill for this agent, and set up the required software for this computer if it is missing. Reuse working installations and check that the tools run. If private GitHub access is unavailable, help me sign in through the normal GitHub process or use an extracted ZIP I provide. Ask only necessary questions, recommend an answer with a brief reason, and tell me when you are ready for my PDF or what still needs my action.

After setup, attach the PDF or provide its local path and ask:

> Use Music Part Transcriber to turn this PDF into editable notation. Apply my saved MuseScore default, asking for that default if it is unset. Use MusicXML as the base output unless I request another format. Check a representative passage first, then complete and proof the requested part. Ask about unclear music when needed, recommend a reading only when the evidence supports it, and report any unresolved passages.

You can also state your preference directly, such as “Make a MuseScore file from this PDF” or “Return MusicXML.” The agent should use the installed skill without requiring special command syntax. If the platform cannot discover skills, it should read the installed SKILL.md by path.

The agent inspects the PDF, reads the notation, writes LilyPond, compiles and proofs it, then creates and checks your chosen outputs. It asks about ambiguous music and an unset or ask-each-time MuseScore preference. PDF-to-music transcription is not performed by the helper scripts alone.

## Software and permissions

You need a local agent capable of viewing PDF pages and running commands, standard Python 3.12+, and LilyPond 2.26.0. MuseScore Studio is needed only for `.mscz` output. The setup prompt asks the agent to prepare the required software, including isolated Python libraries and missing applications. You can choose manual installation instead. Host permissions and operating-system prompts still apply. Existing working installations are reused. A chat with no local tools cannot run this workflow by itself.

**No LaTeX installation is required.** No MacTeX, BasicTeX, MiKTeX or TeX Live is needed for this workflow. Official LilyPond binaries compile `.ly` files directly into PDFs; see the [LilyPond command-line setup](https://lilypond.org/doc/v2.26/Documentation/learning/command-line-setup). This workflow uses neither `lilypond-book` nor a LaTeX document build. No Ollama setup or API key is required by these scripts.

Your agent may need your host's approval to download software/packages, write to an installation folder, access the supplied PDFs and project folder, or launch LilyPond/MuseScore. OS security prompts may require your action. The setup reports these needs rather than requesting blanket permissions or bypassing security settings. Installing the skill folder alone does not install its dependencies.

## Your MuseScore default

During installation or first use, the agent asks whether to **always include MuseScore**, **ask each time**, or create it **only when requested (recommended)**. It saves your answer outside the skill folder, so updates preserve it. Your explicit request or project preference can override the default. You can say “Change my MuseScore default to always ask” later. MuseScore is installed only when needed and authorized; every native output still gets save/reopen checks. See [preference rules](skills/music-part-transcriber/references/preferences.md).

## Choose a deliverable

Ask for **LilyPond (.ly)**, **MusicXML (.musicxml)**, **MuseScore (.mscz)**, or **all three**. If you have not specified a base format, the agent states that it will use MusicXML and applies your MuseScore preference. Editable LilyPond remains the working source; LilyPond-only work skips the interchange conversion. MuseScore Studio is an optional dependency for native output. See [output routes and acceptance](skills/music-part-transcriber/references/outputs.md).

## Quick smoke test

After installing Python dependencies and LilyPond 2.26.0:

```sh
python skills/music-part-transcriber/scripts/doctor.py
python skills/music-part-transcriber/scripts/smoke_test.py
```

Use `python skills/music-part-transcriber/scripts/convert.py input.ly -o output.musicxml`. Commands use the selected Python environment on both platforms; see setup for macOS and PowerShell examples.

## Sharing and development

The bundled example is newly authored synthetic test notation, not publisher music. Run the smoke test to generate its PDF and MusicXML. Publisher PDFs, Nagao transcriptions, personal paths, virtual environments, and generated working artifacts are excluded.

GitHub Actions is configured for macOS and Windows unit tests and a LilyPond 2.26.0 integration smoke test. Hosted test results must be checked in the repository’s Actions tab; configuration alone is not a pass. Windows installation usability and notation-application acceptance still require a volunteer's test. See [support status](skills/music-part-transcriber/references/support.md).

The adapter derives from MIT-licensed ly-to-musicxml 0.1.1, with attribution retained in [THIRD_PARTY_NOTICES.md](skills/music-part-transcriber/THIRD_PARTY_NOTICES.md). python-ly is installed separately under its own GPL license. The draft's new material has no public distribution license selected yet; choose one before public release. Creating this local draft does not publish it.
