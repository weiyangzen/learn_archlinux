# Research: sources/base-system/glibc/iconvdata/testdata/IBM1364

Source group: `group-002318-72b5bd90f44f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM1364`

- **Purpose**: Source-side test corpus for the `IBM1364` codec, used as input bytes in iconv regression checks.
- **Important symbols/config**: Content is effectively binary/byte-oriented (many control bytes and non-printables). The visible `@...` / `%` rhythm suggests a structured enumeration pattern (likely byte-grid coverage), not human prose.
- **Dependencies**: Depends on glibc iconv test machinery and the `IBM1364` charmaps/conversion tables under `iconvdata`.
- **Integration role**: Pairs with `IBM1364..UTF8` as “input bytes → expected Unicode text”, validating decoder correctness and mapping-table completeness.
- **Risks**: Very high risk of accidental corruption by editors/tools (newline changes, encoding conversion, control-byte stripping). Also easy to misread due to terminal/font rendering.
- **Study notes**: Treat as binary fixture. Inspect with byte-safe tools (`hexdump`, `od`, `xxd`) rather than text editors; compare by bytes, not rendered glyphs.

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM1364..UTF8`

- **Purpose**: Expected UTF-8 output for decoding the `IBM1364` test corpus.
- **Important symbols/config**: Filename convention `IBM1364..UTF8` encodes directionality. Content spans controls, punctuation, fullwidth forms, Hangul Jamo/syllables, CJK ideographs, math/symbol blocks, and long Private Use Area runs (`U+E000`-style glyphs).
- **Dependencies**: Consumed by the same iconv test harness as the oracle/output side; tied to Unicode mapping data in glibc for `IBM1364`.
- **Integration role**: Acts as the golden reference for conversion validation; catches incorrect mappings, gaps, and regressions in codec tables.
- **Risks**: Rendering-dependent review is unreliable (`�`/font fallbacks can hide true code points). Any Unicode normalization, whitespace edits, or charset mis-save can silently break tests.
- **Study notes**: Validate via code points and byte-level diffs, not visual similarity. Pay special attention to compatibility characters, fullwidth variants, and PUA entries since these are common regression hotspots.

