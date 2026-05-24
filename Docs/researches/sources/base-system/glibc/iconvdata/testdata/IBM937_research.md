# Research: sources/base-system/glibc/iconvdata/testdata/IBM937

Source group: `group-002325-0bd2498f99f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM937`

- **Purpose**
  - Binary input corpus for `iconv` regression tests of charset `IBM937` (DBCS/EBCDIC-style multibyte fixture).
  - Used as source bytes in `run-iconv-test.sh` test loop (`testdata/$from`).

- **Important symbols / structure**
  - Raw binary, no text headers (`file` reports `data`).
  - Size: `102087` bytes.
  - Visible repeating `0x40` separators and many high-byte values indicate table-driven encoded stream, not human-editable content.

- **Dependencies**
  - Consumed by `iconv/iconv_prog` via `run-iconv-test.sh`.
  - Paired with expected UTF-8 output file `IBM937..UTF8`.
  - Tied to `iconvdata/TESTS` entry: `IBM937 IBM937 N UTF8`.

- **Integration role**
  - Provides deterministic forward (`IBM937 -> UTF8`) and reverse round-trip fixture checks.
  - Also participates in charmap-based path when matching charmaps exist.

- **Risks**
  - Any byte edit is high-risk: silently changes expected conversion graph and can break multi-step round-trip assertions.
  - Opaque binary format makes manual review difficult; corruption is easy to miss without `cmp`/test execution.

- **Study notes**
  - Treat as golden test vector, not generated artifact to “clean up”.
  - Validate changes only through `run-iconv-test.sh` and related iconv tests, never by visual diff.

---

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM937..UTF8`

- **Purpose**
  - Expected UTF-8 output for converting `testdata/IBM937` from `IBM937` to `UTF8`.
  - Serves as oracle file for byte-for-byte `cmp` checks.

- **Important symbols / structure**
  - Raw data file with newline/space-separated Unicode text stream (includes ASCII controls, CJK, kana, symbols, and large private-use-area runs).
  - Size: `81911` bytes.
  - Contains replacement/control markers (rendered as `` in the dump) and extensive compatibility/PUA coverage.

- **Dependencies**
  - Read by `run-iconv-test.sh` in checks:
    - forward output compare (`cmp $temp1 testdata/$from..$t`)
    - reverse conversion consistency.
  - Mapped by `TESTS` target `UTF8` for `IBM937`.

- **Integration role**
  - Defines canonical expected Unicode mapping behavior for `IBM937` decoder.
  - Locks down compatibility mappings and vendor-specific code points.

- **Risks**
  - Locale/editor normalization (newline/style/encoding transforms) would invalidate binary `cmp`.
  - PUA-heavy sections can hide subtle regressions if tooling displays glyph fallback instead of code-point identity.

- **Study notes**
  - Use binary-safe tooling (`cmp`, `xxd`, `iconv`) when inspecting.
  - If mapping tables change, regenerate/verify in a controlled way; do not hand-edit.

---

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM939`

- **Purpose**
  - Binary input corpus for charset `IBM939` in iconv regression testing, analogous to `IBM937`.
  - Exercises Japanese EBCDIC-stateful mapping behavior through fixed byte sequences.

- **Important symbols / structure**
  - Raw binary (`file` => `data`).
  - Size: `59776` bytes.
  - Starts with same control-byte pattern as IBM937 (`00 40 01 40 ...`), then diverges in mapping payload.

- **Dependencies**
  - Referenced in `iconvdata/TESTS` as `IBM939 IBM939 N UTF8`.
  - Consumed by `run-iconv-test.sh` with expected pair `testdata/IBM939..UTF8` (present in tree).

- **Integration role**
  - Golden source fixture for forward/backward iconv checks involving IBM939 module.
  - Part of broader legacy-charset coverage in `iconvdata` tests.

- **Risks**
  - Like IBM937, tiny binary drift causes widespread expected-output mismatch.
  - Because this charset is marked non-ASCII-subset (`N`), assumptions based on ASCII roundtrips are unsafe.

- **Study notes**
  - Keep fixture immutable unless intentionally updating mapping expectations.
  - Verify with full iconv test harness; do not rely on rendered textual dump for correctness.

