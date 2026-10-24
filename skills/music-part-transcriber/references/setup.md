# Setup

For installation and commands an agent can run from any project directory, start with [INSTALL.md](../INSTALL.md).

First detect existing dependencies and follow the install-or-manual choice in [INSTALL.md](../INSTALL.md#dependency-choices-before-installation). No separate LaTeX/TeX installation is needed for this workflow; use prebuilt LilyPond rather than building it from source.

Use standard Python 3.12 or later and LilyPond **2.26.0** for the baseline. LilyPond's bundled Python is not the project interpreter. Downloads: [Python](https://www.python.org/downloads/) and [LilyPond](https://lilypond.org/download.html). Installers/archive layouts vary; set the actual executable path if it is not on PATH. Installing Python packages does not install LilyPond.

## macOS

Open Terminal in the repository folder. Install the matching official LilyPond archive (Apple silicon or Intel), or use your package manager and verify its version.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
lilypond --version
.venv/bin/python scripts/doctor.py
.venv/bin/python scripts/smoke_test.py
```

If LilyPond is not on PATH, set its real location:

```sh
export LY_TO_MUSICXML_LILYPOND_BIN="/actual/path/to/bin/lilypond"
```

## Windows (PowerShell; instructions awaiting Windows user testing)

Install standard Python and extract the official Windows LilyPond 2.26.0 ZIP. Open PowerShell in the repository folder. Activation and execution-policy changes are unnecessary: invoke the environment's Python directly.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:LY_TO_MUSICXML_LILYPOND_BIN = "C:\actual\path\to\bin\lilypond.exe"
& $env:LY_TO_MUSICXML_LILYPOND_BIN --version
.\.venv\Scripts\python.exe scripts/doctor.py
.\.venv\Scripts\python.exe scripts/smoke_test.py
```

Replace the example path; no particular username or installation directory is assumed. For installed PATH-based LilyPond, the environment variable is optional. Paths containing spaces are supported.

## Optional MuseScore output

For `.mscz` output, install [MuseScore Studio](https://musescore.org/), then follow the native-save and reopen procedure in [outputs.md](outputs.md). MuseScore is unnecessary for LilyPond/MusicXML delivery alone. The Python converter command below produces MusicXML; native conversion is a separate application step.

## Process a PDF and convert a transcription

Use your platform's environment Python in place of `python` below:

```sh
python scripts/prepare_pdf.py "part.pdf" "work/source" --pages 1 --dpi 300
python scripts/convert.py "part.ly" -o "work/part.musicxml"
python scripts/verify_xml.py "work/part.musicxml" --measures 12
```

The PDF helper renders selected pages and writes an inspection manifest; it does not transcribe, dewarp or upscale source detail. Omit `--pages` to render all pages; comma-separated one-based page numbers are accepted. The converter uses python-ly's installed XML helper, or an explicit `LY_TO_MUSICXML_XML_EXPORT` path. `musicxml2ly` (included in LilyPond) can reimport the result; the smoke test exercises that route too.

Never execute untrusted LilyPond/Scheme code without an appropriate sandbox. Normal conversion runs the compiler on the source, including any embedded code.
