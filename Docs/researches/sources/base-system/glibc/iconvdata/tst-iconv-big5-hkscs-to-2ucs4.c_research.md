# Research: sources/base-system/glibc/iconvdata/tst-iconv-big5-hkscs-to-2ucs4.c

Source group: `group-002312-a0d09ddbb75e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/iconvdata/run-iconv-test.sh`
- **Purpose:** Main shell harness for `iconv` regression data tests (`TESTS`, `TESTS2`) plus decoder crash smoke checks.
- **Key symbols/config:** `ICONV` command wraps `ld.so` with explicit `--library-path`; temp files `iconv-test.xxx/yyy`; `failed` accumulator; `subset`/`targets` fields from `TESTS`.
- **Dependencies:** Built artifacts (`elf/ld.so`, `iconv/iconv_prog`), `testdata/*`, charmaps under `../localedata/charmaps`, shell tools (`cmp`, `grep`).
- **Integration role:** Validates round-trip behavior, expected golden outputs, charmap-path conversions, endian/BOM handling, and decoder robustness for all configured modules.
- **Risks/notes:** Uses `eval` for command expansion; portability hacks around `echo -n`; relies on external variable `iconv_modules`; tests can silently skip missing testdata/charmap files.

### `sources/base-system/glibc/iconvdata/sami-ws2.c`
- **Purpose:** Thin wrapper defining WIN-SAMI-2 converter via shared 8-bit gap template.
- **Key symbols/config:** `TABLES <sami-ws2.h>`, `CHARSET_NAME "WIN-SAMI-2//"`, `HAS_HOLES 1`.
- **Dependencies:** Generated/maintained mapping header `sami-ws2.h`, generic engine `8bit-gap.c`.
- **Integration role:** Registers a stateless single-byte gconv module with sparse mapping support.
- **Risks/notes:** Real logic is in included table/template; mapping correctness depends entirely on header data.

### `sources/base-system/glibc/iconvdata/shift_jisx0213.c`
- **Purpose:** Stateful bidirectional converter between Shift_JISX0213 and UCS-4.
- **Key symbols/config:** `FROM_LOOP`/`TO_LOOP`, buffered state in `__count`, composition table (`comp_table_data`), row/column remapping for JISX0213 planes, `EMIT_SHIFT_TO_INIT`.
- **Dependencies:** `jisx0213.h` lookup functions/tables (`jisx0213_to_ucs4`, `ucs4_to_jisx0213`, combining table), iconv loop/skeleton framework.
- **Integration role:** Handles multibyte Japanese encoding including combining/sequenced Unicode mappings and flush semantics.
- **Risks/notes:** Complex state transitions and plane-2 remap arithmetic are bug-prone; E2BIG paths with queued output are critical for correctness and safety.

### `sources/base-system/glibc/iconvdata/t.61.c`
- **Purpose:** Full T.61-8BIT converter with combining-accent handling.
- **Key symbols/config:** Large `to_ucs4`, `to_ucs4_comb`, and `from_ucs4` tables; special handling for sparse code points (e.g., U+02C7/U+02D8..U+02DD/U+2126).
- **Dependencies:** iconv macro framework (`loop.c`, `skeleton.c`), standard error handlers (`STANDARD_*_ERR_HANDLER`).
- **Integration role:** Implements legacy telecom/teletex mapping both directions, including 2-byte composed sequences.
- **Risks/notes:** Table-heavy implementation risks silent mapping drift; combining lead-byte path (`0xC1..0xCF`) must preserve EINVAL/EILSEQ behavior precisely.

### `sources/base-system/glibc/iconvdata/tcvn5712-1.c`
- **Purpose:** Bidirectional TCVN5712-1 (Vietnamese) converter with canonical composition/decomposition support.
- **Key symbols/config:** Stateful pending-char model (`statep`), low/high byte maps, combining composition tables (`comp_table_data` + binary search), reverse map slices (`FROM_IDX_*`), `decomp_table`.
- **Dependencies:** iconv loop/skeleton framework; `abort` used for impossible switch default in combining classifier.
- **Integration role:** Supports Vietnamese precomposed and combining forms, including fallback decomposition when direct mapping absent.
- **Risks/notes:** Multiple binary-search blocks and many hand-coded ranges; correctness depends on sorted tables and index constants (`verify1/verify2` compile-time guards help).

### `sources/base-system/glibc/iconvdata/tis-620.c`
- **Purpose:** Thin TIS-620 converter wrapper.
- **Key symbols/config:** `TABLES <tis-620.h>`, `CHARSET_NAME "TIS-620//"`, `HAS_HOLES 1`.
- **Dependencies:** `tis-620.h` mapping data, shared `8bit-gap.c`.
- **Integration role:** Stateless Thai single-byte encoding module.
- **Risks/notes:** Behavior mostly data-driven; holes must match charmap expectations.

### `sources/base-system/glibc/iconvdata/tscii.c`
- **Purpose:** Stateful converter for Tamil TSCII, handling reorderings and multi-code-point expansions.
- **Key symbols/config:** Rich `__count` state encoding (different bit layouts per direction), `tscii_to_ucs4`, `tscii_next_state`, reverse tables (`ucs4_to_tscii`, consonant variants), extensive special-case logic.
- **Dependencies:** iconv core macros, asserts, Tamil mapping tables embedded in file.
- **Integration role:** Covers complex Tamil orthographic sequences (virama, pre-base vowel signs, ligature-like forms) beyond simple byte-to-codepoint mapping.
- **Risks/notes:** High complexity and asymmetric state encoding make flush/E2BIG/error paths fragile; many special cases mirror long-standing bug classes tested elsewhere.

### `sources/base-system/glibc/iconvdata/tst-bug33980.c`
- **Purpose:** Regression test for bug 33980 (IBM1390/IBM1399 combining expansion + small-buffer behavior).
- **Key symbols/config:** `test_one` sweeps `shift`, `truncate`, `outbufsize`; uses fault-adjacent buffer allocator to catch overwrite; explicit flush checks.
- **Dependencies:** `iconv`, glibc support test libs (`alloc_buffer`, `support_next_to_fault`, `TEST_*` macros).
- **Integration role:** Verifies no overrun, proper progress under E2BIG, and correct pending-state flush semantics.
- **Risks/notes:** Assumes known behavior for tiny buffers (`outbufsize < 3`); good template for stateful converter stress tests.

### `sources/base-system/glibc/iconvdata/tst-e2big.c`
- **Purpose:** Validates tricky E2BIG semantics when one source character expands to multiple Unicode code points.
- **Key symbols/config:** Generic `test()` checks both input/output progress consistency; specific vectors for `EUC-JISX0213` and `TSCII`.
- **Dependencies:** `iconv`, errno checks, simple stdio error reporting.
- **Integration role:** Guards contract: converter must not consume input without producing output (or vice versa) in invalid E2BIG edge cases.
- **Risks/notes:** Focused behavior test; not exhaustive for all stateful encodings.

### `sources/base-system/glibc/iconvdata/tst-iconv-big5-hkscs-to-2ucs4.c`
- **Purpose:** Regression test for BIG5-HKSCS bug 25734 (queued second wchar state reset).
- **Key symbols/config:** Four known multi-output byte pairs; dual-path testing (bulk + byte-by-byte `mbrtowc`); `mbsinit` state checks.
- **Dependencies:** locale setup (`zh_HK.BIG5-HKSCS`), libc multibyte APIs, support test macros.
- **Integration role:** Ensures converter emits exactly two Unicode chars then returns to initial state before next input char.
- **Risks/notes:** Locale availability is prerequisite; narrowly scoped to special-cased mappings.

### `sources/base-system/glibc/iconvdata/tst-iconv-iso-2022-cn-ext.c`
- **Purpose:** Memory-safety test: ensure ISO-2022-CN-EXT does not write past output buffer during designation/shift sequences.
- **Key symbols/config:** `mmap` two-page canary setup (`PROT_NONE` second page), varying tiny output windows, reset state after each failing call.
- **Dependencies:** `iconv`, `mmap/mprotect`, glibc support wrappers (`xmmap`, `xmprotect`, `xmunmap`).
- **Integration role:** Hardens bounds checking for state-switch escape emission paths (SO, SS2, SS3 designations).
- **Risks/notes:** Catches OOB writes via SIGSEGV boundary; excellent fuzz-adjacent deterministic safety test.

### `sources/base-system/glibc/iconvdata/tst-iconv4.c`
- **Purpose:** Regression test for incomplete input handling (`EINVAL`) converting from `UNICODE` to `ISO-8859-1`.
- **Key symbols/config:** Single input `"a"` and expected `iconv` failure with `errno == EINVAL`.
- **Dependencies:** `iconv`, test-skeleton harness.
- **Integration role:** Verifies converter rejects incomplete source multibyte units.
- **Risks/notes:** Contains likely bug/quirk: `outlen = sizeof (outptr)` (pointer size) instead of buffer size, but still enough for this specific negative-path check.

### `sources/base-system/glibc/iconvdata/tst-iconv6.c`
- **Purpose:** BZ #2569 regression around repeated open/close lifecycle.
- **Key symbols/config:** Open same conversion twice, close both, assert success.
- **Dependencies:** `iconv`, test-skeleton.
- **Integration role:** Basic module/resource management sanity check (descriptor independence).
- **Risks/notes:** Minimal functional coverage; mainly lifecycle leak/double-init guard.

### `sources/base-system/glibc/iconvdata/tst-iconv7.c`
- **Purpose:** Tests transliteration behavior and output correctness for `ISO-2022-JP//TRANSLIT`.
- **Key symbols/config:** Locale `de_DE.UTF-8`; two UTF-8 inputs; expected escape-sequence-rich outputs; expects `iconv` return count `1` (one non-identical conversion).
- **Dependencies:** `setlocale`, `iconv`, byte-level comparison.
- **Integration role:** Ensures translit path and stateful escape generation are stable across successive conversions on one descriptor.
- **Risks/notes:** Locale-dependent; exact escape output may be sensitive to transliteration table changes.

### `sources/base-system/glibc/iconvdata/tst-loading.c`
- **Purpose:** Stress test dynamic loading/unloading of many gconv modules.
- **Key symbols/config:** `TEST_ROUNDS 5000`; random load/unload of module list; conversion smoke test on load; `mtrace()` enabled.
- **Dependencies:** `iconv`, `mcheck/mtrace`, test-skeleton timeout.
- **Integration role:** Exercises module cache/refcount/lifetime and potential memory/resource leaks under churn.
- **Risks/notes:** Randomized but seeded deterministically; smoke conversion only, not deep charset correctness.

### `sources/base-system/glibc/iconvdata/tst-table-charmap.sh`
- **Purpose:** Converts glibc charmap text to normalized `0xBYTES<TAB>0xUNICODE` table format.
- **Key symbols/config:** `sed|grep|tr|sort|uniq` pipeline; strips `%IRREVERSIBLE%`; removes fake chars; uppercases hex; filters suspicious `0x00 -> nonzero` mappings.
- **Dependencies:** POSIX shell utilities, charmap input on stdin.
- **Integration role:** Feeds `tst-table.sh` comparison pipeline against iconv-generated tables.
- **Risks/notes:** Regex-based parser intentionally limited; does not understand charmap range syntax (handled specially later for GB18030).

### `sources/base-system/glibc/iconvdata/tst-table-from.c`
- **Purpose:** Exhaustively discovers byte-sequence→Unicode mappings using iconv (`charset -> UTF-8`) and prints table.
- **Key symbols/config:** Recursive brute force up to 4-byte inputs via nested loops; `try()` distinguishes invalid vs incomplete; `utf8_decode()` pretty-prints one or multiple code points.
- **Dependencies:** `iconv`, errno semantics, stdio.
- **Integration role:** Validates FROM_LOOP behavior and supplies forward table for charmap diffing.
- **Risks/notes:** Computationally heavy for multibyte/stateful-like encodings; assumes iconv reset/flush semantics are reliable each probe.

### `sources/base-system/glibc/iconvdata/tst-table-to.c`
- **Purpose:** Exhaustively probes Unicode→charset mappings (`UTF-8 -> charset`) and prints reversible mappings.
- **Key symbols/config:** Iterates code points up to BMP/full ranges depending on charset; special `no_tags` cutoff for encodings that drop tag chars.
- **Dependencies:** `iconv`, manual UTF-8 encoder in loop, errno handling.
- **Integration role:** Validates TO_LOOP behavior and produces inverse table for diff checks.
- **Risks/notes:** Very expensive for large ranges (especially GB18030/full Unicode); ignores transliteration cases (`result==0` only).

### `sources/base-system/glibc/iconvdata/tst-table.sh`
- **Purpose:** Per-charset orchestrator comparing iconv-generated tables vs charmap-derived expectations.
- **Key symbols/config:** Builds `.charmap.table`, `.table`, `.inverse.table`; applies optional `.precomposed`/`.irreversible` exception lists; GB18030-specific truncation/check logic.
- **Dependencies:** `tst-table-charmap.sh`, `tst-table-from`, `tst-table-to`, `diff/cmp/sort/uniq/grep`.
- **Integration role:** Central stateless-encoding conformance gate in both conversion directions.
- **Risks/notes:** Assumes exception files are accurate and maintained; GB18030 handling explicitly partial due to range syntax limitations.

### `sources/base-system/glibc/iconvdata/tst-tables.sh`
- **Purpose:** Batch driver running `tst-table.sh` across a curated charset list.
- **Key symbols/config:** Embedded manifest of testable stateless/small multibyte encodings; skips known-broken/unsupported/stateful entries via comments.
- **Dependencies:** `tst-table.sh`, full iconv module set, charset charmaps.
- **Integration role:** Repository-wide mapping consistency sweep aligned with `gconv-modules` ordering.
- **Risks/notes:** Long runtime (explicit warning for GB18030); exits on first failure, so parallel diagnosis requires reruns.

