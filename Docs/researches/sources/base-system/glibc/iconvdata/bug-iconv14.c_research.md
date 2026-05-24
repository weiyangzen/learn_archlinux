# Research: sources/base-system/glibc/iconvdata/bug-iconv14.c

Source group: `group-002301-766acf77bab7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/iconvdata/bug-iconv12.c`
- **Purpose:** Regression test for BZ #19727; validates `iconv` behavior around UTF-16 surrogate range handling across UTF-8/16/32 and internal encodings.
- **Important symbols/config:** `run_conversion`, `do_test`, macros `RUN_UCS4_UTF32_INPUT`, `RUN_UTF16_INPUT`, `RUN_UTF8_3BYTE_INPUT`; expected errno split (`EILSEQ` for invalid sequences, `EINVAL` for incomplete surrogate pair input).
- **Dependencies:** `iconv_open/iconv/iconv_close`, `errno`, glibc test harness via `../test-skeleton.c`.
- **Integration role:** Broad matrix test to catch invalid direct-converter paths (comments call out arch/module-specific direct conversions, e.g. UTF-32→UTF-8/16 and UTF-16→UTF-8/32).
- **Risks:** Hardcoded byte-level tests can miss stateful edge cases beyond listed boundaries; fixed small output buffer (`16`) relies on short test inputs.
- **Study notes:** Good reference for errno semantics by malformed class: incomplete surrogate lead (`EINVAL`) vs illegal scalar (`EILSEQ`).

### `sources/base-system/glibc/iconvdata/bug-iconv13.c`
- **Purpose:** Regression test for BZ #24973 in EUC-KR conversion with `//IGNORE`, specifically avoiding overrun/crash on user-defined bytes plus trailing incomplete byte.
- **Important symbols/config:** `iconv_open("UTF-8//IGNORE","EUC-KR")`; input `{0xc9,0xa1,0x00,0xfe}`; expects `iconv == -1`, `errno == EINVAL`, and exactly one output byte produced (converted NUL).
- **Dependencies:** `support/check.h` test macros, iconv APIs.
- **Integration role:** Verifies ordering of checks (incomplete-sequence handling before skip rules) and safe buffer accounting under ignore mode.
- **Risks:** Very targeted; does not cover broader EUC-KR tables or multi-error streams.
- **Study notes:** Demonstrates that `//IGNORE` does not suppress `EINVAL` for trailing partial sequence.

### `sources/base-system/glibc/iconvdata/bug-iconv14.c`
- **Purpose:** Regression for BZ #27256 (ISO-2022-JP-3 assertion issue with two-character sequence and pending state output).
- **Important symbols/config:** `with_escape_sequence`, `with_flush`; two pathways to reset state (explicit escape in input vs `iconv(..., NULL, 0, ...)` flush); checks exact UTF-8 bytes and that second flush emits nothing.
- **Dependencies:** stateful `iconv`, `support/check.h`.
- **Integration role:** Validates state machine correctness and one-time emission of pending composed character.
- **Risks:** Byte expectations are exact and encoding-module-specific; could require updates if canonical mapping behavior changes.
- **Study notes:** Useful exemplar for testing partial-output (`E2BIG`) followed by state-reset completion.

### `sources/base-system/glibc/iconvdata/bug-iconv15.c`
- **Purpose:** Regression for BZ #28524; ensures ISO-2022-JP-3 reset does not emit spurious NUL.
- **Important symbols/config:** feeds escape `"\x1b(I"` to change internal state; then flush call `iconv(cd, NULL, NULL, ...)`; asserts output buffer remains untouched.
- **Dependencies:** `iconv`, `support/check.h`.
- **Integration role:** Guards flush/reset behavior for stateful decoders.
- **Risks:** Minimal output buffer (1 byte) is intentional but narrow; tests only one state transition.
- **Study notes:** Pairs naturally with `bug-iconv14.c` as complementary pending-output/reset correctness checks.

### `sources/base-system/glibc/iconvdata/bug-iconv2.c`
- **Purpose:** Old crash regression around iconv module load/unload/reload lifecycle.
- **Important symbols/config:** loads dummy converters (`ISO_8859-*`), opens/closes `EUC-JP`, unloads dummies, reopens `EUC-JP`, then converts `"foobar"`.
- **Dependencies:** plain iconv API, stdio/stdlib.
- **Integration role:** Exercises converter cache/module reference management across repeated open/close cycles.
- **Risks:** Not integrated with `support/check`; prints and exits directly; weak diagnostics if behavior regresses subtly.
- **Study notes:** Historical-style reproducer test rather than strict assertion-heavy unit test.

### `sources/base-system/glibc/iconvdata/bug-iconv3.c`
- **Purpose:** Regression for deadlock/hang when `libpthread` is dynamically loaded after iconv initialization.
- **Important symbols/config:** first `iconv_open`, then `dlopen(LIBPTHREAD_SO, RTLD_NOW)`, then second `iconv_open`; comment documents prior lock initialization bug.
- **Dependencies:** `dlopen/dlerror`, `gnu/lib-names.h`, iconv, glibc `test-skeleton`.
- **Integration role:** Verifies iconv internal locking remains valid with late pthread availability.
- **Risks:** Environment-dependent (`dlopen` of pthread SONAME); may be brittle on platforms with different threading linkage behavior.
- **Study notes:** Key concurrency-initialization regression pattern in glibc internals.

### `sources/base-system/glibc/iconvdata/bug-iconv4.c`
- **Purpose:** Tests `E2BIG` handling and non-consuming semantics for too-small output buffers in UCS-2BE→EUC-TW/EUC-JP conversion.
- **Important symbols/config:** `xiconv` runs with `out_size` 4 then 1; expects success with enough space and `E2BIG` with short space.
- **Dependencies:** iconv, errno, string/stdio.
- **Integration role:** Confirms consistent short-buffer behavior across two destination encodings.
- **Risks:** Test messaging references specific expected behavior but return logic is compact and slightly opaque; not using harness macros.
- **Study notes:** Good minimal pattern for checking `E2BIG` without overconsumption assumptions hidden in code paths.

### `sources/base-system/glibc/iconvdata/bug-iconv5.c`
- **Purpose:** Regression around converter state reset for `"unicode"`→`"utf-8"` conversion with BOM-containing UTF-16 data.
- **Important symbols/config:** converts `uint16_t us[] = {0xfeff, 'A','B','C'}` twice with explicit reset call `iconv(cd, NULL, NULL, NULL, NULL)` between runs; both runs must consume all input and output 3 bytes.
- **Dependencies:** iconv, glibc `test-skeleton`.
- **Integration role:** Ensures state reset is clean and deterministic across repeated conversions with same descriptor.
- **Risks:** Uses `"unicode"` alias semantics; portability outside glibc iconv naming may differ.
- **Study notes:** Focuses on flush/reset idempotence plus BOM handling consistency.

### `sources/base-system/glibc/iconvdata/bug-iconv6.c`
- **Purpose:** Regression-style check for UTF-8→`ISO-2022-JP//TRANSLIT` behavior under constrained output size.
- **Important symbols/config:** locale set to `de_DE.UTF-8`; input is fixed multibyte sequence; output buffer size equals input size; expects `E2BIG` as acceptable outcome.
- **Dependencies:** `setlocale`, iconv, errno, glibc `test-skeleton`.
- **Integration role:** Exercises transliteration plus stateful target encoding under buffer pressure.
- **Risks:** Locale dependency (`de_DE.UTF-8` availability); result logic is pass-on-`E2BIG`, fail on successful full conversion.
- **Study notes:** Indicates transliteration can expand output enough to trigger `E2BIG`.

### `sources/base-system/glibc/iconvdata/bug-iconv8.c`
- **Purpose:** BZ #12601 regression: invalid/unassigned CP932 sequence should raise `EILSEQ` **without consuming input**.
- **Important symbols/config:** input `"\x83\xd9"`; expects `ret == -1`, `errno == EILSEQ`, `inbytesleft == 2`, and `inbuf` unchanged.
- **Dependencies:** iconv, errno, glibc test harness.
- **Integration role:** Enforces parser contract on illegal sequence handling and pointer/length rollback semantics.
- **Risks:** Uses CP932-specific unassigned code-point behavior.
- **Study notes:** Strong example of “error without consumption” expectation in decoder APIs.

### `sources/base-system/glibc/iconvdata/bug-iconv9.c`
- **Purpose:** BZ #12814 regression for UTF-8→ISO-2022-JP-2 mapping of Euro sign and exact escape-sequence output.
- **Important symbols/config:** input Euro UTF-8 bytes; expects `n == 0`, full input consumed, output exactly `"\x1b\x2e\x46\x1b\x4e\x24"`.
- **Dependencies:** iconv, `memcmp`, glibc `test-skeleton`.
- **Integration role:** Validates designated character set switching/output composition for stateful ISO-2022-JP-2 encoder.
- **Risks:** Exact-byte assertion can break if mapping policy changes, even if still standards-compatible by alternative path.
- **Study notes:** Useful for checking encoder shift/escape correctness, not just semantic character equivalence.

### `sources/base-system/glibc/iconvdata/cns11643.h`
- **Purpose:** Shared inline conversion helpers and table declarations for CNS 11643 ↔ UCS4 mappings across multiple planes.
- **Important symbols/config:** extern mapping tables (`__cns11643*l*_to_ucs4_tab`, `__cns11643*_from_ucs4*`), inline `cns11643_to_ucs4`, inline `ucs4_to_cns11643`; returns `__UNKNOWN_10646_CHAR` for unmappable/invalid and `0` for insufficient input/output space.
- **Dependencies:** `stdint.h`; requires external definitions/macros (notably `__UNKNOWN_10646_CHAR`) and table objects from generated mapping units.
- **Integration role:** Core low-level mapping logic used by CNS-related iconv modules; includes strict byte-range validation and plane/index bounds checks.
- **Risks:** Dense switch/range logic with hardcoded bounds is maintenance-sensitive; subtle off-by-one or table-size drift would corrupt mappings.
- **Study notes:** Distinguish sentinel meanings carefully: `0` means “need more bytes/space”, unknown-char sentinel means “invalid/unmapped”.

