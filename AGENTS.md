# Repository development

This repository publishes one self-contained skill in `skills/music-part-transcriber/`. Keep runtime scripts, vendor resources, examples, requirements and installed-skill references within that folder so a copied installation works without the repository root. Root README/INSTALL are entry points; the payload's INSTALL is the canonical setup guide.

For transcription behavior and output acceptance, read the payload's `SKILL.md` and its linked references. For installation changes, read its `INSTALL.md`; keep pasteable setup prompts complete with the real repository URL. Keep user scores, generated music and environments outside version control.

Use an isolated Python environment. CI uses standard Python 3.12 and LilyPond 2.26.0. Install the payload's requirements, then run the following with that environment's Python:

```sh
python -m unittest discover -s tests -v
python skills/music-part-transcriber/scripts/doctor.py
python skills/music-part-transcriber/scripts/smoke_test.py
python scripts/check_installed_skill.py
```

For runtime discovery, invoke the selected environment's Python explicitly. On Windows, set `LY_TO_MUSICXML_LILYPOND_BIN` to LilyPond's executable; adding its bin directory to PATH can replace the dependency-bearing interpreter with bundled Python. `scripts/ci_lilypond.py` prepares hosted CI only.

For packaging changes, also test `gh skill install` from the local repository into a temporary custom directory and verify the installed payload there. Record local checks separately from hosted Windows/macOS CI and desktop musical acceptance. See the latest dated entries in TESTING.md for recorded evidence. Repository posts and pull-request messages require the user's approved draft.
