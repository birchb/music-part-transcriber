# Output routes

Use the saved optional MuseScore preference and explicit overrides in [preferences.md](preferences.md) before selecting this route. Ask for an unset default during installation or first use. Base format and extra native output are separate: MusicXML is the stated fallback base, and `always`, `ask`, or `on-demand` controls adding `.mscz`. Explicit job instructions take precedence. Keep original PDFs and editable LilyPond, logs and checkpoints in the work folder. Preserve native edits by generating separate candidates.

| Choice | Route | Deliverables | Completion evidence |
|---|---|---|---|
| LilyPond | PDF → LilyPond | `.ly`, verification record; proof PDF when useful | Compiles, requested systems visually proofed, unresolved readings disclosed |
| MusicXML | PDF → LilyPond → MusicXML | `.musicxml`, verification record | Source proof plus XML/export checks; target-app test reported separately |
| MuseScore | PDF → LilyPond → MusicXML → MuseScore | `.mscz`, verification record | Source and XML checks plus native save, reopen and representative rendering |
| All three | Full route | `.ly`, `.musicxml`, `.mscz`, verification record | Each route's checks recorded separately |

LilyPond-only work does not need XML export or MuseScore. MusicXML-only work does not need MuseScore unless it is the intended application for acceptance. Retained working intermediates need not all be packaged as deliverables. Source corrections belong in `.ly`; identify any deliberate native-only edits so future regeneration preserves their intent.

## Optional MuseScore Studio route

Install MuseScore Studio only for native output; it is not a Python dependency or bundled with this repository. Use the installed desktop application's import/save workflow or its command-line export. Record the actual application version. Read [musicxml-acceptance.md](musicxml-acceptance.md) for span checks and crash handling before import.

1. Validate the final MusicXML and proof it against the authored source. Keep that exact interchange file and its hash with the checkpoint.
2. Import it in MuseScore Studio and save a new `.mscz` file. A CLI export command is shown below; GUI import and Save As is an equivalent route.
3. Reopen the saved `.mscz` in MuseScore. Render/export representative dense passages from this reopened native file, compare them against the source, and verify part count, measure count, written pitches/octaves, transposition, rhythm and important markings. Import preferences or concert-pitch display can change the apparent result; distinguish display from encoded transposition.
4. Record import/save and reopen results separately, including exit statuses where available. A valid ZIP or parseable reexport alone does not establish clean application acceptance. A CLI reopen/reexport is useful evidence; label desktop visual acceptance untested when no desktop check occurred.

### CLI examples (paths are placeholders)

The official [MuseScore command-line handbook](https://handbook.musescore.org/appendix/command-line-usage) documents `-o` with extension-selected output, including `.mscz`. Its page warns that some options were inherited from MuseScore 3; verify commands against the installed version. Use the actual application executable, which need not be on PATH.

macOS, from the project work folder:

```sh
MUSESCORE_BIN="/actual/path/to/MuseScore executable"
"$MUSESCORE_BIN" -o "part.mscz" "part.musicxml"
# A fresh invocation loads the saved native file for reexport:
"$MUSESCORE_BIN" -o "native-reopened.musicxml" "part.mscz"
"$MUSESCORE_BIN" -o "native-proof.pdf" "part.mscz"
```

Windows PowerShell (awaiting Windows user testing):

```powershell
$MuseScoreBin = "C:\actual\path\to\MuseScore4.exe"
& $MuseScoreBin -o "part.mscz" "part.musicxml"
# Record $LASTEXITCODE after each invocation.
& $MuseScoreBin -o "native-reopened.musicxml" "part.mscz"
& $MuseScoreBin -o "native-proof.pdf" "part.mscz"
```

Use separate candidate names if any outputs already exist. Capture each command's result before proceeding; after a crash, stop automatic retries and retain artifacts/logs for diagnosis. Never suppress corruption warnings or reset user preferences to claim success. The draft supplies this documented procedure, not a tested MuseScore automation wrapper.

If MuseScore is unavailable or native import/reopen fails, preserve the completed `.ly`/`.musicxml` work and report native delivery as blocked or unaccepted. Ask for the required installation or an agreed fallback; another format is not silent fulfillment of a requested `.mscz`. Do not call “all three” complete until native acceptance is resolved or the user changes the requested scope. Cross-platform tool CI presently covers the LilyPond/MusicXML route only.
