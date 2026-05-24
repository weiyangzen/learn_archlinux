# Research: sources/base-system/glibc/iconv/tst-iconv-sticky-input-error.c

Source group: `group-002299-307c5c556eb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/iconv/skeleton.c`
- **Purpose:** Macro-driven shared implementation for gconv modules (init + main conversion function), used by many charset converters.
- **Important symbols/config:** `DEFINE_INIT`, `CHARSET_NAME`, `FROM_LOOP`/`TO_LOOP`, `SAVE_RESET_STATE`, `RESET_INPUT_BUFFER`, `EMIT_SHIFT_TO_INIT`, `STORE_REST`, `FROM_ONEBYTE`, `ONE_DIRECTION`, `FUNCTION_NAME`. Core function is `gconv` (or `FUNCTION_NAME`).
- **Dependencies:** `iconv/gconv_int.h`, `pointer_guard.h`, `dlfcn.h` (`PTR_DEMANGLE`, module chaining via `__gconv_step`/`__gconv_step_data`).
- **Integration role:** Acts as the conversion engine between module steps, including flush handling, downstream step invocation, error/status propagation, rollback/rerun on partial downstream consumption, and state carryover for incomplete input.
- **Risks:** Heavy macro customization can break invariants; rollback correctness depends on `SAVE_RESET_STATE` and loop behavior; `RESET_INPUT_BUFFER` is only safe under strict fixed-width assumptions; stateful/incomplete-input handling is subtle.
- **Study notes:** Trace paths for `do_flush`, `outbufstart != NULL` (error-handler mode), and `__GCONV_INCOMPLETE_INPUT` storage logic; these are key to most iconv corner-case bugs.

## `sources/base-system/glibc/iconv/strtab.c`
- **Purpose:** Build/deduplicate a C string table with offsets, used by iconv tooling (not runtime conversion path).
- **Important symbols/config:** `Strtab`, `Strent`, `strtabinit`, `strtabadd`, `strtabfinalize`, `strtaboffset`; reverse-string keying via `Strent.reverse`.
- **Dependencies:** libc alloc/string APIs, `sysconf(_SC_PAGESIZE)`, `xmalloc`.
- **Integration role:** Provides compact table construction where suffix/prefix relations can share storage; offsets are assigned during final traversal.
- **Risks:** Tree is intentionally unbalanced (not AVL/RB), so pathological insertion order can degrade performance; uses recursive tree operations; manual arena bookkeeping is error-prone.
- **Study notes:** Reverse-string comparison is central: it groups strings by reversed prefix (original suffix), enabling suffix-sharing offset tricks in `next` chains.

## `sources/base-system/glibc/iconv/test-gconv-modules`
- **Purpose:** Test-only `gconv-modules` config snippet.
- **Important symbols/config:** One `module` line mapping `TST-GCONV-INIT-FAILURE// -> UTF-8//` to `tst-gconv-init-failure-mod`.
- **Dependencies:** `GCONV_PATH` must point to directory containing this file and module `.so`.
- **Integration role:** Enables targeted loader behavior tests without touching system converter config.
- **Risks:** Misplaced file/path silently invalidates test setup.
- **Study notes:** Minimal but critical fixture for init-failure behavior tests.

## `sources/base-system/glibc/iconv/tst-gconv-init-failure-mod.c`
- **Purpose:** Fake gconv module whose `gconv_init` fails with `__GCONV_NOMEM`.
- **Important symbols/config:** Exports `gconv`, `gconv_init`, `gconv_end`; `gconv`/`gconv_end` call `FAIL_EXIT1` if invoked.
- **Dependencies:** `gconv.h`, glibc test support (`support/check.h`, `support/support.h`).
- **Integration role:** Asserts that failed module init does not proceed to conversion/end callbacks.
- **Risks:** None beyond test harness assumptions.
- **Study notes:** Encodes the expected lifecycle contract on init failure.

## `sources/base-system/glibc/iconv/tst-gconv-init-failure.c`
- **Purpose:** Regression test that `iconv_open` propagates init failure and does not call module end hook.
- **Important symbols/config:** `activate_test_gconv_modules` sets `GCONV_PATH` using `AT_EXECFN`; expects `iconv_open(...) == (iconv_t)-1` and `errno == ENOMEM`.
- **Dependencies:** `iconv.h`, `getauxval`, `dirname`, glibc test support.
- **Integration role:** End-to-end loader test for module init failure semantics.
- **Risks:** Requires `AT_EXECFN`; test marks unsupported otherwise.
- **Study notes:** Good reference for isolated gconv module injection in tests.

## `sources/base-system/glibc/iconv/tst-iconv-mt.c`
- **Purpose:** Multi-thread stress test for concurrent `iconv_open`/`iconv`/`iconv_close`.
- **Important symbols/config:** `TCOUNT=16`, two barriers (`sync`, `sync_half_pool`), staggered thread groups.
- **Dependencies:** pthread wrappers (`xthread`), iconv API, support checks.
- **Integration role:** Exercises global/iconv config concurrency paths and race-sensitive initialization.
- **Risks:** Scheduling-dependent; barriers reduce but do not eliminate nondeterminism.
- **Study notes:** Barrier choreography intentionally forces mixed-phase overlaps (open vs convert vs close).

## `sources/base-system/glibc/iconv/tst-iconv-opt.c`
- **Purpose:** Large option-parsing and behavior matrix for `//TRANSLIT` and `//IGNORE`.
- **Important symbols/config:** Helper `test_iconv`; many `tocode` variants (commas, extra slashes, case variants, misspellings); bug-19519 regression cases.
- **Dependencies:** iconv API, locale (`xsetlocale("en_US.UTF-8")`), support checks.
- **Integration role:** Guards parser normalization and semantics across valid/invalid UTF-8 and charset names containing `/`.
- **Risks:** Expectations tightly coupled to glibc-specific option semantics; brittle if policy changes.
- **Study notes:** Canonical behavior spec for option interactions and error/consumption expectations.

## `sources/base-system/glibc/iconv/tst-iconv-sticky-input-error.c`
- **Purpose:** Tests sticky illegal-input state (`__gconv_has_illegal_input`) relevant to `iconv -c` behavior.
- **Important symbols/config:** `one_direction` loops with bounded output chunks; uses internal `__gconv_create_spec`, `__gconv_open`, `conv_spec.ignore=true`.
- **Dependencies:** `gconv_int.h`, iconv API, support helpers, `libc-diag`.
- **Integration role:** Verifies internal state flagging across charset/ignore combinations and partial-buffer iteration.
- **Risks:** Uses internal interfaces (`__gconv_*`), so tightly coupled to glibc internals.
- **Study notes:** Important for distinguishing “error encountered sometime” from per-call return codes.

## `sources/base-system/glibc/iconv/tst-iconv1.c`
- **Purpose:** Basic smoke test for `UTF8 -> UCS4` conversion.
- **Important symbols/config:** Converts `"abcd"`; expects `iconv` success.
- **Dependencies:** iconv API, test skeleton.
- **Integration role:** Legacy baseline conversion sanity check.
- **Risks:** Minimal coverage (single simple input).
- **Study notes:** Useful as a minimal working iconv usage example.

## `sources/base-system/glibc/iconv/tst-iconv2.c`
- **Purpose:** Verify `E2BIG` behavior and pointer/length non-advancement on insufficient output buffer.
- **Important symbols/config:** `iconv_open("UCS4","WCHAR_T")`; output buffer length `3` for one wide char.
- **Dependencies:** iconv API, `mtrace`/`mcheck`.
- **Integration role:** Protects API contract on failed conversion due to output exhaustion.
- **Risks:** Assumes `wchar_t -> UCS4` needs at least 4 bytes (platform-consistent in glibc targets).
- **Study notes:** Clear reference for expected pointer semantics on `E2BIG`.

## `sources/base-system/glibc/iconv/tst-iconv3.c`
- **Purpose:** Large-buffer conversion success test (`UTF-8 -> UCS-4LE`).
- **Important symbols/config:** `BUFSIZE=10000`, all input bytes `'a'`.
- **Dependencies:** iconv API, test skeleton.
- **Integration role:** Guards against erroneous `E2BIG`/buffer accounting regressions in bulk conversion.
- **Risks:** Doesn’t validate output contents deeply; mainly pass/fail on conversion status.
- **Study notes:** Complements `tst-iconv2` (failure semantics) with high-volume success path.

## `sources/base-system/glibc/iconv/tst-iconv4.c`
- **Purpose:** Regression for BZ #9793 (transliteration expansion with too-small output buffer).
- **Important symbols/config:** `ASCII//TRANSLIT` from UTF-8 input `0xC2 0xAE` (`®`), output size 2 (< `(R)`).
- **Dependencies:** iconv API.
- **Integration role:** Ensures `E2BIG` with no input/output pointer advancement when transliteration cannot fit.
- **Risks:** Behavior tied to transliteration table output length.
- **Study notes:** Key for atomicity of transliteration writes.

## `sources/base-system/glibc/iconv/tst-iconv5.c`
- **Purpose:** Tests iconv with intentionally unaligned input/output buffers and round-trip conversions.
- **Important symbols/config:** `struct unalign`, `testcode[]` charset pairs, helper `convert` and `test_unalign`.
- **Dependencies:** iconv API, libc memory/string.
- **Integration role:** Validates converters tolerate unaligned addresses across builtin encodings.
- **Risks:** Manual buffer sizing and looping; typed as `iconv_t *ic` in code (unusual style) but used consistently.
- **Study notes:** Good target for architecture-specific alignment regression checks.

## `sources/base-system/glibc/iconv/tst-iconv6.c`
- **Purpose:** Tests `ucs4le_internal_loop` error handling for invalid UCS-4 code point.
- **Important symbols/config:** Input `{0x41, 0x80000000, 0x42}` (with endianness handling macro), expect `EILSEQ`.
- **Dependencies:** iconv API, endian/byteswap headers.
- **Integration role:** Verifies stop-at-invalid semantics and correct pointer/output positions after partial success.
- **Risks:** Endianness-specific setup must stay correct.
- **Study notes:** Strong partial-progress invariant test (first char converted, then fail exactly at invalid scalar).

## `sources/base-system/glibc/iconv/tst-iconv7.c`
- **Purpose:** Regression for BZ #18830: `//IGNORE` with multi-step conversion and buffer overflow interaction.
- **Important symbols/config:** `iconv_open("ASCII//IGNORE","ASCII")`; crafted input with `\266`; small output buffer.
- **Dependencies:** iconv API, support checks.
- **Integration role:** Ensures input is not over-consumed beyond what downstream output can hold.
- **Risks:** Depends on two-step conversion path (`ASCII -> INTERNAL -> ASCII`) remaining true.
- **Study notes:** Maps directly to `RESET_INPUT_BUFFER`/rollback correctness class.

## `sources/base-system/glibc/iconv/tst-iconv8.c`
- **Purpose:** Regression for BZ #26923 on `//IGNORE` with UCS4-related conversion and small output.
- **Important symbols/config:** `iconv_open("UTF-8//IGNORE","ISO-10646/UCS4/")`, input starts with irreversible sequence.
- **Dependencies:** iconv API, support checks.
- **Integration role:** Checks `E2BIG` handling does not mis-handle irreversible-leading input.
- **Risks:** Narrow assertion set (status only), limited pointer/output verification.
- **Study notes:** Complements `tst-iconv7` for a different converter chain.

## `sources/base-system/glibc/iconv/tst-iconv9.c`
- **Purpose:** Verifies behavior under locale `C.UTF-8` for transliteration and `default_missing`.
- **Important symbols/config:** `xsetlocale("C.UTF-8")`; tests `ISO-8859-1 -> ASCII//TRANSLIT,IGNORE` (`ü -> u`) and UTF-8 unknown char -> `?`.
- **Dependencies:** iconv API, locale setup, support checks.
- **Integration role:** Confirms locale-provided translit tables and fallback behavior are wired into iconv.
- **Risks:** Locale data dependent; can fail if locale packaging/config differs.
- **Study notes:** Useful for understanding locale-sensitive transliteration resolution.

## `sources/base-system/glibc/iconv/tst-iconv_prog-buffer.sh`
- **Purpose:** Extensive black-box test for `iconv_prog` file/buffer management and overwrite safety.
- **Important symbols/config:** `run_iconv`, `expect_exit`, `expect_files`, `check_out`; temporary corpus including invalid byte files and multibyte edge sequence; optional size doubling.
- **Dependencies:** Bash, `iconv_prog`, runtime wrapper (`ld.so`/test prefix), core utils (`cmp`, `mktemp`, `cat`, etc.).
- **Integration role:** Validates CLI behavior: in-place conversion, stdin handling, truncation semantics, error paths, `-c` effects, non-clobber guarantees, incomplete multibyte buffering.
- **Risks:** Complex script flow; failures can be environment-sensitive (wrappers, shell behavior).
- **Study notes:** High-value operational spec for `iconv(1)` file semantics, beyond library API tests.

## `sources/base-system/glibc/iconv/tst-iconv_prog.sh`
- **Purpose:** Detect hangs/crashes and check selected exit-code behavior of `iconv_prog` (bug 19519 context).
- **Important symbols/config:** Large `hangarray` of byte-pattern/charset/flag combos run under `timeout`; `testarray` for expected return codes.
- **Dependencies:** Bash, `timeout`, explicit `ld.so --library-path`, test wrapper env.
- **Integration role:** Regression shield against non-termination and severe failures across many legacy encodings/options.
- **Risks:** Huge static case list is maintenance-heavy; timeout-based tests can be flaky under extreme load.
- **Study notes:** Encodes historically problematic encoding combinations; good seed set for fuzz/CI triage.

## `sources/base-system/glibc/iconv/tst-iconvconfig.sh`
- **Purpose:** Regression test for iconvconfig handling of config symlinks (BZ #32339).
- **Important symbols/config:** Creates `gconv-modules.d` symlink to `gconv-modules-extra.conf`; runs `iconvconfig --nostdlib ... -o ...`; asserts no wrong nested output path exists.
- **Dependencies:** Bash, `iconvconfig`, runtime wrapper env.
- **Integration role:** Validates path resolution/symlink handling in cache generation.
- **Risks:** Cleanup trap is commented out, so temp dirs may leak in interrupted runs.
- **Study notes:** Small but targeted filesystem/path correctness check.

## `sources/base-system/glibc/iconv/tst-translit-locale`
- **Purpose:** Test locale definition with a multi-character transliteration rule.
- **Important symbols/config:** `translit_start ... "ÄÄ" "AA" ... translit_end` under `LC_CTYPE`.
- **Dependencies:** `localedef` consumption in companion shell test.
- **Integration role:** Provides custom translit table to trigger prefix-overlap edge cases.
- **Risks:** Locale only defines `LC_CTYPE`; expected warnings during build are handled by test script.
- **Study notes:** Minimal data file driving a specific transliteration matcher bug class.

## `sources/base-system/glibc/iconv/tst-translit-mchar.c`
- **Purpose:** Regression test for infinite-loop bug in multi-character transliteration matching.
- **Important symbols/config:** Locale `tst-translit`; converts UTF-8 input `"ÄÅ"` with `ASCII//TRANSLIT`; expects `iconv` completion.
- **Dependencies:** iconv API, locale setup, support checks.
- **Integration role:** Validates transliteration engine progress when input shares prefix with a rule but does not fully match.
- **Risks:** Return logic is minimal (`return n == 0`), focused on loop-termination behavior.
- **Study notes:** Directly exercises trie/prefix handling in translit matching.

## `sources/base-system/glibc/iconv/tst-translit-mchar.sh`
- **Purpose:** Builds the custom translit locale and runs `tst-translit-mchar`.
- **Important symbols/config:** Invokes `localedef` with `I18NPATH=../localedata`, output locale path under `${common_objpfx}iconv`; runs test with `LOCPATH`.
- **Dependencies:** POSIX shell, localedef binary, runtime wrapper env vars.
- **Integration role:** Test harness glue for locale-data-dependent transliteration regression.
- **Risks:** Environment/path wiring must be exact; localedef warnings are tolerated only up to specific return behavior.
- **Study notes:** Useful template for locale-backed iconv tests in glibc.

