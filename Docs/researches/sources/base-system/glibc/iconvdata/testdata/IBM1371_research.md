# Research: sources/base-system/glibc/iconvdata/testdata/IBM1371

Source group: `group-002319-d9b740e1388b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM1371`

- **Purpose**: Test input corpus for the `IBM1371` iconv charset. It appears to be a raw/binary-like byte stream (not human-readable text) used to exercise many code points, including control bytes and high-byte ranges.
- **Important symbols/configuration**:
  - Contains NUL/control characters at the beginning and throughout.
  - Repeating marker-like patterns (`@`, control separators, `%`) suggest generated coverage structure rather than authored prose.
  - Not self-describing; mapping meaning comes from the paired expected-output file.
- **Dependencies**:
  - Depends on glibc iconv test harness logic in `iconvdata/testdata` that feeds this file through `IBM1371 -> UTF-8`.
  - Paired directly with `IBM1371..UTF8` as expected decoded output.
- **Integration role**:
  - Acts as the source-side fixture in round-trip/forward-conversion validation for the `IBM1371` converter.
- **Risks**:
  - Easy to corrupt via text editors (NUL/control bytes, encoding auto-conversion).
  - Any byte reordering or newline normalization can invalidate expected mappings.
  - Hard to review manually; silent corruption risk is high without byte-level diffing.
- **Study notes**:
  - Treat as binary; inspect with hex tools.
  - Validate only through conversion tests against the paired UTF-8 expected file, not visual inspection.

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM1371..UTF8`

- **Purpose**: Expected UTF-8 decode result for the `IBM1371` test corpus; canonical oracle for correctness checks.
- **Important symbols/configuration**:
  - Starts with control-character mappings, then ASCII/punctuation/fullwidth forms.
  - Broad multilingual coverage: Greek, Cyrillic, kana, bopomofo, symbols, box-drawing, CJK ideographs, compatibility forms, etc.
  - Includes very large private-use blocks (`U+E000` and onward), indicating IBM1371-specific vendor mappings are being asserted.
- **Dependencies**:
  - Consumed by the same iconv test harness as expected output corresponding to `IBM1371`.
  - Semantics depend on glibc’s IBM1371 mapping tables (converter implementation).
- **Integration role**:
  - Defines pass/fail truth for IBM1371 decoding behavior in regression tests.
  - Guards against accidental mapping-table drift across glibc updates.
- **Risks**:
  - Similar corruption risk from editor normalization (Unicode normalization, whitespace rewrites, charset conversion).
  - PUA mappings are implementation-specific; cross-implementation comparisons can be misleading.
  - Extremely large surface area makes manual auditing impractical without scripted diffs.
- **Study notes**:
  - Verify with deterministic tooling (byte-count + line/token alignment + conversion diff).
  - Keep this file immutable unless mapping-table changes are intentional and reviewed with regenerated fixtures.

