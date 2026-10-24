# Support status (draft, 2026-10-23)

| Area | Status |
|---|---|
| Earlier macOS music-part workflow, LilyPond 2.26.0 | Exercised locally; human musical acceptance separate |
| This repository on macOS | See local test record in [TESTING.md](https://github.com/birchb/music-part-transcriber/blob/main/TESTING.md) |
| Windows unit/integration workflow | Passed hosted Windows/Python 3.12/LilyPond 2.26.0 checks; see TESTING.md |
| Windows setup instructions with a conductor | Not tested |
| MuseScore native output | Documented optional route; save/reopen/render procedure not tested by this draft |
| Arbitrary LilyPond constructs | No general compatibility claim |

After a GitHub push, inspect the actual Actions results; configuration alone is not a pass. The CI matrix downloads the official 2.26.0 Intel Mac/Windows archives and tests Python 3.12. The installer is CI-only; it is not an installation wizard for conductors. First hosted runs may expose packaging or path issues. CI tests tools and musical invariants on a synthetic fixture; a volunteer still needs to try Windows setup and import into their notation application.

A Windows volunteer report should include Windows, Python, LilyPond and notation-app versions; doctor/smoke results; exact failing step, if any; and comparison of source PDF with imported notation. Share only music they are permitted to redistribute. Record reported acceptance as applying to that app/version and passage.

Before public release: choose a license for new material; retain green hosted Mac/Windows runs; test a representative user-provided PDF with permission; have a Windows volunteer follow setup; resolve unsupported musical constructs and document known differences. None of these tasks requires purchasing a Windows laptop.
