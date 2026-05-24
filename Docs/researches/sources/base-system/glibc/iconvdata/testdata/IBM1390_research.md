# Research: sources/base-system/glibc/iconvdata/testdata/IBM1390

Source group: `group-002321-574970776a6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/iconvdata/testdata/IBM1388..UTF8`
- Purpose: Golden UTF-8 expected output for the `IBM1388` iconv test corpus (used to validate `IBM1388 -> UTF8` conversion byte-for-byte).
- Important symbols/configuration: Very broad repertoire (controls, ASCII/fullwidth forms, Kana, Greek/Cyrillic, Arabic, large CJK blocks, compatibility forms, PUA). The breadth is the key signal: this file is coverage-oriented, not prose-oriented.
- Dependencies: Paired with `testdata/IBM1388` input; codec tables live in `iconvdata/ibm1388.h` and wrapper `ibm1388.c` (which uses shared stateful logic from `ibm1364.c`).
- Integration role: In `iconvdata/TESTS`, `IBM1388 ... N UTF8` marks it as non-ASCII-subset test data; `run-iconv-test.sh` converts forward to UTF-8, compares to this file (if present), then round-trips back and compares to original bytes.
- Risks: Easy to corrupt via editors (NUL/control chars, fullwidth spaces, normalization, font fallback confusion). Any reordering or “cleanup” breaks deterministic table validation.
- Study notes: Treat as binary-grade fixture; use byte-level tools (`cmp`/hex) for diffs, not visual diff.

### `sources/base-system/glibc/iconvdata/testdata/IBM1390`
- Purpose: Source-encoding fixture for `IBM1390` conversion tests (the input side of the pair; expected UTF-8 lives in `IBM1390..UTF8`).
- Important symbols/configuration: Contains explicit shift-state control bytes (`SO` `0x0E`, `SI` `0x0F`, visible as ``/``) consistent with IBM13xx stateful SBCS/DBCS handling; content is intentionally non-human-readable in UTF-8 viewers.
- Dependencies: `IBM1390` codec uses `ibm1390.c` + `ibm1390.h`, built on shared `ibm1364.c`; unlike `IBM1388`, `ibm1390.c` defines combined-character tables (`DB_TO_UCS4_COMB`, `UCS4_COMB_TO_DB`) and a wider UCS limit.
- Integration role: In `TESTS`, `IBM1390 ... N UTF8`; `run-iconv-test.sh` validates forward conversion against `IBM1390..UTF8` and reverse round-trip back to this exact file.
- Risks: State-machine sensitivity: dropping/changing `SO/SI` bytes can create false failures or mask real DBCS bugs. Text editors/transcoders may silently rewrite control bytes.
- Study notes: When debugging failures, inspect shift transitions first, then combined-mapping paths in `ibm1390.h`/`ibm1364.c`.

