---
name: music-part-transcriber
description: Transcribe instrumental-part PDFs into LilyPond, MusicXML, or MuseScore files, with source proofreading and format-specific validation. Use for complete parts or specified measures; PDF page extraction alone is outside this workflow.
---

# Music Part Transcriber

Produce source-faithful, editable musical data. Start with supplied PDFs, whether image-based, vector-based, or mixed. Print layout is secondary unless requested. This skill guides an agent with visual PDF-reading capability; it is not automatic optical music recognition.

## Choose outputs

Honor explicit requested formats and exclusions. At installation or first use, load or obtain the saved MuseScore preference: always include, ask each time, or only when requested (recommended). Read [preferences.md](references/preferences.md) to resolve job/project/user overrides and save an answered default outside the installed skill. Default an unspecified base output to MusicXML and state that assumption; the preference determines whether to add `.mscz`. Retain editable LilyPond and verification records. Read [outputs.md](references/outputs.md) for completion criteria; use its MuseScore branch whenever native output is selected.

## Necessary questions

Handle routine paths, package commands and tool discovery yourself. Ask only for a choice or musical reading that cannot be established from the request and available evidence. Present concise options with a recommended answer and a brief reason. Preserve earlier answers and installation authorization. For an ambiguous musical symbol, recommend a reading only when the source supports it; otherwise recommend leaving that passage marked for review or obtaining a clearer source.

## Start with a representative passage

If the runtime is missing or scripts cannot run, follow [INSTALL.md](INSTALL.md) to prepare it. Resolve script paths from this skill folder and invoke them with its environment Python, using absolute project paths; keep project data outside the installation. Read [setup.md](references/setup.md) for the current platform and run `scripts/doctor.py`. Read [workflow.md](references/workflow.md) for PDF inspection, transcription and continuation records. Preserve the original PDF and record page/printed-measure correspondence, instrument, written key, meter, and transposition.

Choose a short passage containing the source's hardest notation. Transcribe directly into LilyPond, compile, visually compare against the PDF, then test the requested output route. For MusicXML, export with the bundled adapter and validate it; for MuseScore, also save and reopen native format. Resolve limitations in that route before scaling to a complete part. If the source remains ambiguous after enlargement, log the exact location and seek the user's reading; use explicit placeholders in a labelled draft rather than silently inventing notes or rests.

## Transcribe and proof

Use explicit octaves (`\fixed c'` is convenient), explicit bar checks at system boundaries, and source-page chunks for longer parts. For printable individual parts, follow the multi-measure-rest and layout checks in [workflow.md](references/workflow.md). Encode written saxophone/clarinet/etc. notes with their sounding transposition; distinguish transposition from an ottava sign. Read [verification.md](references/verification.md) when proofreading or diagnosing disagreements.

For every requested measure, compare pitches and octaves, key and accidental scope, durations/rests, tuplets, grace notes, ties versus slurs, articulations, dynamics and navigation against the original. A bar that compiles can contain the wrong rhythm. Separate initial transcription from the source-proof pass. Use local staff lines when scans curve; machine notehead labels and text-oriented dewarping are fallible aids.

Fix musical readings in the LilyPond source and regenerate affected outputs. Preserve logs when unsupported converter constructs appear; correct or replace the conversion path rather than discarding musical content. Run the synthetic smoke test after changing the adapter. Read [musicxml-acceptance.md](references/musicxml-acceptance.md) before application acceptance or span-number repair.

## Deliver

Deliver the selected files and a concise verification record using the completion criteria in outputs.md. Keep the editable LilyPond source available; include it in delivery when requested or when all three formats are selected. Include working engraving PDFs when useful, without implying print readiness. Report separately: scope transcribed, source visual proof, mechanical export checks, target-application import, and unresolved readings. Mechanical checks are not independent musical acceptance. Keep any partial result clearly labelled. Record a resumable checkpoint for unfinished work; scheduling requires an available scheduler and a user request.

Use [support.md](references/support.md) for tested-platform claims and [converter.md](references/converter.md) for attribution, supported evidence and limitations. A conductor can use the same procedure manually; other agents need visual source-reading and local file/tool access. Publish/share repository contents only within the user's authorized scope.
