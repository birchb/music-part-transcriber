# Agent installation and runnable tools

Copy this complete prompt into a local agent that can read files and run commands:

> Install Music Part Transcriber from https://github.com/birchb/music-part-transcriber so I can give you a PDF part and receive editable notation. Follow the repository’s INSTALL.md, install the skill for this agent, and set up the required software for this computer if it is missing. Reuse working installations and check that the tools run. If private GitHub access is unavailable, help me sign in through the normal GitHub process or use an extracted ZIP I provide. Ask only necessary questions, recommend an answer with a brief reason, and tell me when you are ready for my PDF or what still needs my action.

Installing skill instructions and preparing executable tools are separate steps. Reading SKILL.md alone does not install Python dependencies or LilyPond. These scripts run locally through Python; no executable permission bit, shell activation, service, API key, Ollama or embedding index is required. The transcription agent also needs visual PDF-reading capability and permission to read project files and launch local processes.

## 1. Put the complete skill in a stable folder

### GitHub CLI installation

Use a GitHub CLI version that provides `gh skill install` (check `gh skill install --help`). Authenticate through the normal GitHub flow for this private repository. For an explicit Codex user-scope installation:

```sh
gh skill install birchb/music-part-transcriber music-part-transcriber --agent codex --scope user
```

Choose `--agent claude-code`, `cursor`, or another supported host for that agent. Choose `--scope project` when the skill belongs only in the current project. Use `--pin` with a reviewed commit SHA or release tag for a reproducible source version. Avoid `--force` when an existing installation may contain local changes.

For an existing clone or extracted repository, use its actual path:

```sh
gh skill install "/absolute/path/to/music-part-transcriber" music-part-transcriber --from-local --agent codex --scope user
```

Use the installed folder reported by the CLI for the remaining steps. The command copies the skill payload; it does not install Python libraries, LilyPond or MuseScore. Continue with runtime setup below. See the [official command reference](https://cli.github.com/manual/gh_skill_install). Agents without this command can use the copy procedure below.


### Manual copy or other host installer

The private pilot repository is https://github.com/birchb/music-part-transcriber. Access requires an authorized GitHub account; use existing authenticated Git/CLI access or ask the user to sign in, without requesting credentials in chat. For GitHub sources, use the host's skill installer when available, or clone/download the selected revision into a temporary staging folder. Retain the source revision in the installation report.

For a clone or extracted ZIP, select `skills/music-part-transcriber/` as the source folder; when this guide is already inside an installed skill, use its own folder. Copy the complete skill payload: SKILL.md, agents/, scripts/, vendor/, references/, examples/, requirements.txt, license notices and licenses/. Keep this INSTALL.md too. The repository root README, tests and CI files are development material, not required runtime files. Exclude .git/, .venv/, __pycache__/, work/, build/ and generated artifacts. **Create the environment after copying**, because virtual environments are not portable between locations or operating systems.

For Codex, use the current [official OpenAI skill-location guidance](https://learn.chatgpt.com/docs/build-skills): a user-level skill can live at `~/.agents/skills/music-part-transcriber`, or a project-scoped skill at `<project>/.agents/skills/music-part-transcriber`. If the host's installer selects another supported location, use its returned absolute path. Other agents should use their own documented skill location. Explicitly reading SKILL.md by path also works for agents without skill discovery.

Avoid duplicate copies with the same skill name in multiple discovery locations. If the intended destination already exists, inspect its version and changes before updating it; keep a recoverable copy of local changes. Do not recursively copy a parent directory into itself.

The following Python recipe works on macOS or Windows with standard Python 3.12+. Replace both paths and run it through that interpreter, or perform the equivalent file operation with the agent's file tools:

```python
from pathlib import Path
import shutil

source = Path("/absolute/path/to/repository/skills/music-part-transcriber").resolve()
destination = Path.home() / ".agents" / "skills" / "music-part-transcriber"
assert (source / "SKILL.md").is_file()
assert not destination.exists(), "Inspect existing installation before updating"
assert source != destination.resolve() and source not in destination.resolve().parents
shutil.copytree(source, destination, ignore=shutil.ignore_patterns(
    ".git", ".venv", "__pycache__", "*.pyc", ".DS_Store", "work", "build", "*.log"))
print(destination.resolve())
```

## Set the output preference

Read [preferences.md](references/preferences.md) and run `scripts/preferences.py` with the selected Python interpreter. If no user choice is saved, offer **Always include MuseScore**, **Ask each time**, or **Only when requested (recommended)** and save the answered choice outside the skill folder. If setup skips the question, leave it unset and ask at first use. Preserve existing preferences during updates. MuseScore setup is optional and separate from this choice; install only when selected and authorized.

## Dependency choices before installation

The copyable setup prompt authorizes preparation of required software. Carry out that setup within the agent host’s permissions; ask about manual installation only when the user has not already chosen automatic setup or a consequential unresolved choice remains. Keep questions concise, include a recommended answer and reason, and avoid asking conductors to choose package managers or technical paths that the agent can resolve.

Inspect PATH, explicit application paths and standard installation locations for Python, LilyPond and (only for native output) MuseScore. Check usable versions before proposing changes. Reuse working dependencies. If the baseline version differs, explain the mismatch and offer a separate 2.26.0 installation instead of replacing the user's existing LilyPond.

If LilyPond is absent and the user has not already chosen automatic installation, ask:

> LilyPond is needed to compile the notation. I recommend that I install the official 2.26.0 release for this computer. Would you like me to do that, or would you prefer manual installation instructions?

Offer the same choice for a missing standard Python or requested MuseScore. Bundle missing-dependency choices into one concise question when practical. If the user already authorized dependency installation, proceed within that scope without asking again. A manual-install choice leaves the dependent readiness check pending until the application is available; continue useful independent setup.

For agent-managed LilyPond setup, select the official archive for the OS and CPU, preserve the complete extracted package, choose a user-writable stable application folder where possible, and record the real executable path. Prefer setting the per-process binary variable over changing global PATH. In particular, the Windows LilyPond bin folder includes its own Python; putting it first on PATH can hide the interpreter with the installed dependencies. Always invoke this skill’s environment Python by its absolute path. Use normal installers for applications that need them. Follow host approval rules for downloads, writes and execution, and hand OS security or administrator prompts to the user when required. Never disable OS protections to finish setup. The CI download helper is not a desktop installer.

No TeX/LaTeX distribution is required: this skill runs prebuilt LilyPond directly, not a LaTeX document toolchain. Do not install a TeX distribution as a prerequisite. See [official LilyPond setup](https://lilypond.org/doc/v2.26/Documentation/learning/command-line-setup).

## 2. Create the runtime at its final location

Set `SkillRoot`/`SKILL_ROOT` to the actual installed folder; examples below use the Codex user location. Use an existing compatible standard Python, or install Python 3.12+ through the operating system's normal installer. Use the agent host's approval mechanism if installation or network access requires it. Run these commands rather than merely showing them to the user when execution is authorized.

macOS:

```sh
SKILL_ROOT="$HOME/.agents/skills/music-part-transcriber"
python3 -m venv "$SKILL_ROOT/.venv"
"$SKILL_ROOT/.venv/bin/python" -m pip install -r "$SKILL_ROOT/requirements.txt"
```

Windows PowerShell:

```powershell
$SkillRoot = Join-Path $HOME ".agents\skills\music-part-transcriber"
py -3 -m venv "$SkillRoot\.venv"
& "$SkillRoot\.venv\Scripts\python.exe" -m pip install -r "$SkillRoot\requirements.txt"
```

Check each command's exit status before continuing. For an existing valid environment, reuse its interpreter and install missing requirements rather than blindly recreating it. Installing this requirements file installs Python libraries, not the LilyPond or MuseScore applications.

## 3. Locate applications and verify execution

Follow [setup.md](references/setup.md) to locate or install LilyPond 2.26.0 for the OS/CPU. Prefer a working existing installation. If absent from PATH, set `LY_TO_MUSICXML_LILYPOND_BIN` to its real absolute executable path in each agent process that needs it. Shell environment changes need not persist across tool calls. MuseScore Studio is required only for native `.mscz` output; follow [outputs.md](references/outputs.md) and record its version and executable separately.

From any working directory, run:

macOS:

```sh
"$SKILL_ROOT/.venv/bin/python" "$SKILL_ROOT/scripts/doctor.py"
"$SKILL_ROOT/.venv/bin/python" "$SKILL_ROOT/scripts/smoke_test.py"
```

Windows PowerShell:

```powershell
& "$SkillRoot\.venv\Scripts\python.exe" "$SkillRoot\scripts\doctor.py"
& "$SkillRoot\.venv\Scripts\python.exe" "$SkillRoot\scripts\smoke_test.py"
```

Both must exit successfully. Inspect doctor's `baseline_2_26_0` field as well as its exit status: a false value identifies a compiler mismatch even if discovery succeeded. Report that mismatch instead of claiming baseline readiness. The smoke test compiles and converts newly authored synthetic music in a temporary folder; it does not touch user music or test MuseScore. Preserve failures and diagnose them before declaring that route ready.

## 4. Run the scripts against project files

Resolve the Python interpreter and script paths from the installed SKILL.md location. Run them with absolute paths and quoted arguments; use the project folder for inputs and outputs. The scripts locate vendor resources relative to themselves, so the agent need not change directory into the skill. Use fresh output paths to preserve existing work.

macOS example:

```sh
"$SKILL_ROOT/.venv/bin/python" "$SKILL_ROOT/scripts/prepare_pdf.py" "/absolute/project/part.pdf" "/absolute/project/source-render" --pages 1 --dpi 300
"$SKILL_ROOT/.venv/bin/python" "$SKILL_ROOT/scripts/convert.py" "/absolute/project/part.ly" -o "/absolute/project/part.musicxml"
"$SKILL_ROOT/.venv/bin/python" "$SKILL_ROOT/scripts/verify_xml.py" "/absolute/project/part.musicxml" --measures 12
```

Windows PowerShell example:

```powershell
& "$SkillRoot\.venv\Scripts\python.exe" "$SkillRoot\scripts\prepare_pdf.py" "C:\project\part.pdf" "C:\project\source-render" --pages 1 --dpi 300
& "$SkillRoot\.venv\Scripts\python.exe" "$SkillRoot\scripts\convert.py" "C:\project\part.ly" -o "C:\project\part.musicxml"
& "$SkillRoot\.venv\Scripts\python.exe" "$SkillRoot\scripts\verify_xml.py" "C:\project\part.musicxml" --measures 12
```

Replace sample paths and measure count with the actual project values. The agent still reads the PDF, writes LilyPond and proofs the music; these helpers do not perform recognition. A native-output request adds the separate MuseScore commands and acceptance checks in outputs.md.

## Installation report and updates

Report the installed skill path, source revision, interpreter path, application paths/versions, dependency installation result, doctor result, smoke result and any untested route. Distinguish “skill discoverable,” “LilyPond/MusicXML tools runnable” and “MuseScore native route accepted.” Codex detects local skill changes automatically; if discovery does not refresh, restart it. Other hosts may require reloading their skill registry.

Keep project data outside the installation. When updating the payload, preserve local changes, install requirements into the final runtime and rerun doctor/smoke. Never copy a development machine's virtual environment to another conductor's computer. Hosted Windows CI now passes; conductor-led Windows onboarding and desktop MuseScore acceptance remain untested. See [support.md](references/support.md).
