# Local validation — 2026-10-23

Tested on macOS arm64, Python 3.15.0, LilyPond 2.26.0, python-ly 0.9.10.

- Eight unit tests passed: portable resource discovery, invalid durations/polyphony, orphan ties, bounded slur levels, overlap/reuse, invalid endpoints and excessive overlap.
- Synthetic 24-measure integration passed: LilyPond compilation, MusicXML export, compiler-derived pitch/duration/rest/grace comparison, metadata checks, more than 16 sequential slurs with reusable levels, and MusicXML-to-LilyPond round-trip compilation. Paths included spaces.
- PDF helper passed synthetic vector/raster classification, rendering and refusal to overwrite existing outputs.
- Skill structure validator passed.

These checks do not establish musical accuracy for a publisher part, visual round-trip equivalence, or target-application acceptance. No Windows or hosted GitHub Actions execution has occurred. No fresh-agent usability test or independent musical proof was performed. This remains a draft.

## Output-choice revision — 2026-10-23

Renamed to Music Part Transcriber and documented LilyPond-only, MusicXML, MuseScore and all-three branches. MuseScore commands are based on the official handbook; no new native conversion or desktop acceptance test was run for this documentation update. Existing CI remains scoped to LilyPond/MusicXML.

## Agent installation guide — 2026-10-23

Added INSTALL.md with local/GitHub source handling, payload copying, final-location virtual environment setup, macOS/PowerShell execution commands and readiness criteria. Tested a payload copied into a temporary path containing spaces, excluding the development environment and Git metadata. From outside that payload directory, doctor and the 24-measure smoke test passed using the existing macOS environment interpreter/dependencies. This verifies relocated script/resource discovery; it is not a clean-machine dependency installation, automatic skill-discovery test, Windows test or MuseScore acceptance. Skill structure and local Markdown links also passed.

## User onboarding revision — 2026-10-23

README now includes setup/use prompts, the agent's responsibilities, dependency and permission expectations, and the absence of a LaTeX requirement. INSTALL.md detects dependencies first and offers agent-managed versus manual installation when no preference is already authorized. These are instructions, not a tested desktop installer; no application was installed for this revision.

## Hosted Windows fixes and successful verification — 2026-10-23

The initial Windows run failed because adding LilyPond's bin directory to GITHUB_PATH shadowed setup-python with bundled Python 3.14, which lacked this skill's dependencies. Removed that PATH mutation and retained the explicit LilyPond executable variable. The next run passed compilation/export but found that Windows ships musicxml2ly.py rather than a command or executable; the smoke test now invokes it with the paired bundled python.exe. Added a path-with-spaces regression test verifying that selection leaves PATH unchanged. Nine unit tests and the synthetic smoke test also passed locally.

[Hosted run 40015734983](https://github.com/birchb/music-part-transcriber/actions/runs/40015734983), commit 6cbbafa, passed both Windows and Intel macOS jobs with Python 3.12 and LilyPond 2.26.0: dependency installation, nine unit tests, doctor, compilation, XML/event checks and round-trip compilation. This establishes hosted tool compatibility, not Windows PowerShell 5.1 usability, desktop MuseScore acceptance or musical proof of any user's part. The runner uses PowerShell 7. Node.js deprecation warnings remain non-fatal.

## Discoverable skill packaging and nontechnical prompts — 2026-10-24

Moved the canonical runtime payload to `skills/music-part-transcriber/`, leaving development tests/CI and entry documentation at the root. Setup prompts now include the private repository URL and authorize required setup; the use prompt accepts a PDF without host-specific invocation syntax. Agent guidance recommends answers to necessary choices, including MusicXML when no notation program or format is specified. Musical ambiguity remains subject to source evidence.

Local macOS arm64 checks passed: nine unit tests, skill metadata validation, all relative Markdown file links, readiness, and the 24-measure synthetic conversion/round-trip check. GitHub CLI 2.103.2 discovered the skill and copied its complete payload to a temporary path containing spaces. A fresh Python 3.12.15 environment at that installed location installed python-ly 0.9.10, PyMuPDF 1.28.2 and PyYAML 6.0.3 and passed readiness plus conversion from outside the installation directory, reusing this Mac's LilyPond 2.26.0.

Added `scripts/check_installed_skill.py` to check a relocated payload in hosted CI on both existing platforms. These local results do not yet establish hosted CI for this change, automatic installation of missing desktop applications, behavior in every agent platform, a nontechnical Windows user pilot, or a newly transcribed PDF's musical fidelity. Existing installed copies are not updated by moving repository files.

## Optional MuseScore preferences — 2026-11-05

Added installation/first-use choices (always, ask, on-demand), external JSON persistence, explicit job/project/user precedence, and native-output completion gates. The preference helper does not convert music or install applications; the agent resolves the documented policy. Tests cover unset reads, all three persisted choices, preservation of unrelated keys and refusal to overwrite invalid settings. Installed-payload checks exercise the helper against an isolated file. No actual user preference was set and no MuseScore desktop acceptance was performed.
