# Converter adapter

Vendored code is derived from [xvb8/ly-to-musicxml](https://github.com/xvb8/ly-to-musicxml), installed release 0.1.1, MIT license. Preserve its copyright and license. Local musical fixes cover grace pitches/slurs, directions preceding grace notes, rehearsal marks, instrument/octave transposition, forced accidentals, system breaks, terminal barlines and the TimeScaledMusic context-construction error. This draft adds bounded slur overlap levels and rejection of unmatched endpoints, and preserves grace attachments from LilyPond initialization clones. See [musicxml-acceptance.md](musicxml-acceptance.md). It also replaces personal hardcoded binary/helper paths with PATH/environment discovery and installed python-ly resources.

The original adapter was exercised in the macOS project; this repository's own support status is in support.md. Existing project tests depended on publisher-derived fixtures and were deliberately not copied. The new fixture is synthetic, exercising the important paths without redistributing music. Multi-score conversion can create additional export files; inspect every output and warning.

The helper `xml-export.ily` is part of [python-ly](https://pypi.org/project/python-ly/), pinned separately at 0.9.10. It is not copied into this repository. The adapter runs LilyPond in extraction mode, so compiler version and runtime resources matter. This route is distinct from python-ly's experimental direct MusicXML writer.

Reconcile local changes with upstream before proposing an upstream contribution. A passing smoke test supports only its exercised features; preserve real-source proof records separately.
