# Saved MuseScore preference

At installation, or the first transcription if setup skipped this question, read the saved preference and ask only if it is unset:

> Should I include a MuseScore (.mscz) file by default? **Only when requested (recommended)** keeps setup minimal and gives you MusicXML unless you request native output. You can also choose **Always include MuseScore** or **Ask each time**. You can change this later.

Explain that this choice controls extra output, not application-installation permission. Save the user's answer; never silently save the recommendation or infer a permanent preference from a single job. If setup is deferred, leave it unset and ask at first use. If saving is blocked by permissions, report that and retain the answer in the current session without claiming persistence.

| Saved value | Display choice | Effect when this job has no explicit MuseScore instruction |
|---|---|---|
| `always` | Always include MuseScore | Add `.mscz` to the chosen base outputs |
| `ask` | Ask each time | Ask “Include a MuseScore file for this job?” with Yes/No; recommend the option fitting the stated notation app, otherwise No to avoid extra setup |
| `on-demand` | Only when requested | Do not add `.mscz` automatically; explicit MuseScore or all-three requests still create it |

## Resolution and overrides

Resolve current explicit instructions first (including “MusicXML only,” “skip MuseScore,” native format or all three), then an explicit project preference, then the user preference. A positive or negative current instruction suppresses an unnecessary policy question for that job. If the user preference remains unset, ask once at first use; keep any current explicit job choice while separately saving only an explicitly selected future default. Changes to future defaults must be explicit; do not persist a one-job Yes/No.

Keep the requested base output format distinct from this extra-output preference. An unspecified base format can default to MusicXML with that assumption stated. Under `always`, add MuseScore unless the request excludes it; under `ask`, ask about the additional file; under `on-demand`, stop at the requested base outputs. LilyPond remains the editable working source for every route. A selected `.mscz` also requires the MusicXML intermediate even for a LilyPond base output.

## Storage and commands

Run `scripts/preferences.py` with the installed skill's environment Python and absolute script path. It uses only the standard library. Without arguments it reports the user preference and its resolved path; reading an unset preference creates no file. `--set` saves an answered choice atomically while preserving unrelated JSON keys:

```sh
python /absolute/installed/skill/scripts/preferences.py
python /absolute/installed/skill/scripts/preferences.py --set on-demand
```

macOS user file: `~/Library/Application Support/MusicPartTranscriber/preferences.json`.
Windows user file: `%LOCALAPPDATA%\MusicPartTranscriber\preferences.json` (falls back to the user's AppData/Local).
Linux user file: `$XDG_CONFIG_HOME/MusicPartTranscriber/preferences.json` (falls back to `~/.config`). No file belongs in the installed skill or shared repository.

For an optional project override, use `<project>/.music-part-transcriber.json` with the same `musescore_policy` key. Read it only at the explicitly selected project root; an absent key inherits the user setting. Set it with `--file /absolute/project/.music-part-transcriber.json --set ask` only when the user requested a project default. Keep personal/project preferences out of shared version control unless the user deliberately wants to share the project setting. Malformed or unknown settings require diagnosis; do not overwrite them with a guessed default.

## Optional application setup and completion

An `always` choice offers MuseScore setup at installation, or defers it until the first selected native output. `ask` and `on-demand` do not require MuseScore installation until native output is selected. Reuse an existing working application. If it is missing, offer agent-managed or manual installation unless that installation is already authorized. A saved output preference alone does not authorize application installation.

Whenever native output is selected, follow [outputs.md](outputs.md): validate the XML, save `.mscz`, reopen it, render representative passages and report results. If native delivery fails, report the completed MusicXML separately and the selected native output as pending/unaccepted; do not call the whole requested job complete. If native output was not selected, its installation and acceptance are not completion gates. Record the effective policy, its source and the selected files in the job checkpoint so a resumed agent does not ask again unnecessarily.
