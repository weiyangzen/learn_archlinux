# Research: sources/base-system/glibc/iconvdata/testdata/IBM1399

Source group: `group-002322-6be502f707bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM1390..UTF8`

- **Purpose:** Golden UTF-8 output fixture for IBM1390 conversion tests. `run-iconv-test.sh` converts `testdata/IBM1390` to UTF-8 and byte-compares against this file.
- **Important symbols/configuration:** Tied to `TESTS` entry `IBM1390  IBM1390  N  UTF8`, and converter module `ibm1390.c` (`CHARSET_NAME "IBM1390//"`, table symbols like `DB_TO_UCS4_COMB` / `UCS4_COMB_TO_DB`).
- **Dependencies:** `iconvdata/run-iconv-test.sh`, `iconvdata/TESTS`, `iconvdata/ibm1390.c`, `iconvdata/ibm1390.h`, and module registration in `gconv-modules-extra.conf`.
- **Integration role:** Acts as the oracle for forward conversion (`IBM1390 -> UTF8`) and indirectly for round-trip checks (`UTF8 -> IBM1390` back to original bytes).
- **Risks:**  
  - Any whitespace/newline/byte change breaks strict `cmp`-based tests.  
  - Contains combining marks, private-use, and broad script coverage; normalization/editor transformations can silently corrupt expectations.
- **Study notes:**  
  - File is UTF-8 text fixture (no SO/SI state bytes; starts with a NUL code point sample).  
  - Very broad repertoire coverage (control chars, Kana/Kanji, Cyrillic/Greek, symbols, PUA) indicates stress-testing mapping breadth, not just common characters.

## FILE: `sources/base-system/glibc/iconvdata/testdata/IBM1399`

- **Purpose:** Raw IBM1399-encoded input fixture used as source bytes for conversion tests.
- **Important symbols/configuration:** Bound to `TESTS` entry `IBM1399  IBM1399  N  UTF8`, converter `ibm1399.c` (`CHARSET_NAME "IBM1399//"`), and alias/module wiring in `gconv-modules-extra.conf` (`IBM-1399`, `CP1399`, `CSIBM1399`).
- **Dependencies:** `run-iconv-test.sh` uses this file as `-f IBM1399` input and compares output to `testdata/IBM1399..UTF8`; reverse conversion must recreate this file exactly.
- **Integration role:** Primary byte-level regression corpus for IBM1399 decoder/encoder, including shift-state behavior (SBCS/DBCS transitions) and edge mappings.
- **Risks:**  
  - Shift-state corruption is high impact: this fixture is SO/SI-heavy (counts observed equal at 22,101 each), so any unbalanced or shifted byte edit can cascade decoding failures.  
  - Binary-like content is fragile under text tooling/encoding conversion.  
  - Relevant to bug-prone paths for multi-code-point expansion (see `tst-bug33980.c`, DBCS `0xECB5` behavior).
- **Study notes:**  
  - Starts with structured byte patterns (`00 40 01 40 ...`) and frequent shift/control markers, confirming it is intentionally machine-oriented test input, not human-readable text.  
  - Size is larger than UTF-8 expected files due to embedded shift/control bytes and encoded-state scaffolding.

