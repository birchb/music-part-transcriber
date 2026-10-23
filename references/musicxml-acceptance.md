# MusicXML acceptance: span numbers and target applications

MusicXML slur `number` is a reusable overlap level **1–16**, not a globally unique identifier. See the W3C [number-level definition](https://www.w3.org/2021/06/musicxml40/musicxml-reference/data-types/number-level/) and [slur element](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/slur/).

The inherited converter allocated ever-increasing internal identities. A companion project found that an export could reimport with musicxml2ly yet crash MuseScore 4.7.5. Normalizing only slur number attributes allowed a full-part import and native save. That is converter metadata repair, distinct from correcting the source notes.

The vendored writer now maps internal identities to free levels per part. It releases stops before allocating starts on a shared note; holds active levels through continues; and rejects duplicate, unmatched, unclosed or more than 16 simultaneous slurs. The parser also rejects orphan stops instead of warning and dropping the endpoint. This is a sequential-document-order implementation; polyphonic stop-before-start serialization needs a richer model. Never use modulo arithmetic to renumber overlapping spans.

Tests include >16 sequential slurs, overlapping/nested lifetimes, same-note stop/start, continues, grace-bearing nodes and malformed endpoints. The integration fixture includes real LilyPond grace endpoints and 40 sequential ordinary slurs. The writer patch changes slur metadata only; compare endpoint locations and all other XML when reviewing it. Audit other numbered spans independently.

Before calling an export accepted in a notation application:

1. Validate XML well-formedness and the MusicXML schema; bounded slur checks alone are not full schema validation. Full schema validation remains a release task in this draft.
2. Verify musical invariants and compare every requested source system. A serializer fix does not validate the original reading.
3. Import the actual final XML in the target application/version, save a native file, reopen it, and export/render representative dense passages.
4. Record launch/import/reopen exit statuses, artifacts, measure totals and warnings separately. A saved ZIP/native archive or parseable reexport is useful evidence even when the application subsequently aborts; it is not a clean-exit acceptance pass.

Companion-project evidence included one clean initial baritone import, native files with intact ZIP structure and 355 measures, and successful parseable reexports, but repeated launches/reopens also ended with a mutex error (-6). No general clean-exit acceptance claim follows from those runs. A desktop-services initialization failure under a sandbox is also distinct from an import crash. Retain logs; do not infer a plugin's causality solely from its startup message.

The portable repository has not itself received a target-application acceptance test. If the app is unavailable, deliver an explicitly unaccepted draft with that gate recorded rather than equating compiler round-trip with application compatibility.
