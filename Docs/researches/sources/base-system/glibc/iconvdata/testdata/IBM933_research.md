# Research: sources/base-system/glibc/iconvdata/testdata/IBM933

Source group: `group-002324-78cfd410773a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM932..UTF8`

- **Purpose:** Golden UTF-8 output corpus for IBM932 conversion tests (legacy Japanese code page to Unicode).
- **Important symbols/configuration:** Very broad repertoire: ASCII variants, full-width forms, kana, kanji, Greek/Cyrillic, line-drawing, compatibility symbols, and large Private Use Area runs (`U+E000`-style glyphs shown as `...`).
- **Dependencies:** Paired with IBM932 converter tables/logic in `iconvdata` (notably `ibm932` gconv implementation and mapping headers), plus glibc iconv test harness.
- **Integration role:** Serves as expected-output fixture for regression tests validating byte→Unicode mapping stability.
- **Risks:**  
  - Editing in non-UTF-8-safe tools can silently corrupt thousands of code points.  
  - Normalization/transcoding can alter compatibility characters and full-width forms.  
  - PUA code points are implementation-specific; easy source of cross-platform mismatch.
- **Study notes:** Treat as immutable golden data; inspect with hex-aware/diff tools when debugging mapping changes.

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM933`

- **Purpose:** Raw IBM933 encoded test stream used as conversion input (Korean stateful EBCDIC family).
- **Important symbols/configuration:** Contains visible state-shift controls `0x0E/0x0F` (``/``) and mixed single-byte + double-byte segments; control-region coverage is intentional.
- **Dependencies:** IBM933 gconv module/table (`ibm933.c` + related headers) and iconv test runner.
- **Integration role:** Exercises parser/state machine behavior (shift in/out, transition boundaries, invalid/unassigned zones), not just static lookup.
- **Risks:**  
  - Text editors may reinterpret control bytes or line endings and break stateful semantics.  
  - Any dropped/inserted SI/SO byte can desynchronize the whole tail of decoding.  
  - Displayed form with separators (`@`) is not a safe editing representation.
- **Study notes:** Always analyze this file as binary/stateful input; verify with byte dumps and state-aware traces.

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM933..UTF8`

- **Purpose:** Expected UTF-8 decode result for `IBM933` input.
- **Important symbols/configuration:** Includes control chars, halfwidth/fullwidth forms, symbols, kana, Hangul jamo/syllables, CJK ideographs, and PUA blocks; unmapped bytes appear as substitution/control placeholders (`` etc.).
- **Dependencies:** Must stay aligned 1:1 with `IBM933` byte stream and IBM933 mapping tables.
- **Integration role:** Oracle for regression detection in IBM933 decoding and state-reset handling.
- **Risks:**  
  - Placeholder characters can hide whether failure is “invalid byte” vs “wrong mapped code point.”  
  - Unicode normalization or font fallback can make visual review misleading.
- **Study notes:** Debug by correlating SI/SO regions in input with output spans; don’t rely on rendered glyph similarity alone.

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM935`

- **Purpose:** Raw IBM935 encoded input fixture (Simplified Chinese stateful EBCDIC code page).
- **Important symbols/configuration:** Same stateful pattern as IBM933: SI/SO-delimited multibyte zones plus SBCS regions and control-byte coverage.
- **Dependencies:** IBM935 converter implementation/mapping tables (`ibm935.c`/header tables) and generic iconv gconv framework.
- **Integration role:** Validates state-machine decode correctness for CP935/CCSID935 paths, including boundary/reset behavior.
- **Risks:**  
  - Corrupting a single shift/control byte causes cascading decode errors.  
  - Treating the file as text can rewrite bytes above `0x7F` and invalidate fixture intent.
- **Study notes:** Keep binary fidelity; verify with `iconv -f IBM935 -t UTF-8` plus byte-level diff against expected output.

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM935..UTF8`

- **Purpose:** Golden UTF-8 output for the `IBM935` fixture.
- **Important symbols/configuration:** Contains extensive Simplified Chinese Han coverage plus punctuation, full-width Latin, kana/bopomofo blocks, math/symbol sets, and PUA tails.
- **Dependencies:** Directly coupled to IBM935 mapping tables and the stateful decode logic.
- **Integration role:** Primary expected-result file for IBM935 conversion regressions in glibc iconv tests.
- **Risks:**  
  - Large character diversity makes accidental “looks fine” review unreliable.  
  - Full-width/compatibility variants are easy to regress without obvious visual difference.
- **Study notes:** Use deterministic code point comparisons (not visual comparison) and preserve exact spacing/order since tests typically expect byte-for-byte output.

