# Research: sources/base-system/glibc/stdio-common/translated_number_width.c

Source group: `group-002591-9b9baf1d5940`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/stdio-common/tiformat.c`
- **Purpose:** Massive regression corpus for `sprintf` integer formatting behavior (`%d/%ld/%x/%X/%o`, flags, width/precision, edge cases, GNU `%I`).
- **Key symbols/config:** `sprint_int_type`, `sprint_ints[]` test vector table, sentinel `{0}`, `__PCCNECV70__` conditional exclusion, `main` loop with `sprintf` + `strcmp`.
- **Dependencies:** `<stdio.h>`, `<string.h>`.
- **Integration role:** Legacy compatibility guardrail for glibc `printf` integer formatting semantics; catches parser/formatter regressions across many flag combinations.
- **Risks/study notes:** Contains many intentionally odd/legacy format combinations; also varargs type/format mismatches in some entries (e.g., `long` value with `%d/%x`) imply UB in strict C, so this is primarily practical regression coverage tied to historic ABI/compiler behavior.

### `sources/base-system/glibc/stdio-common/tllformat.c`
- **Purpose:** Focused `long long` variant of `tiformat` validating `%llx`/`%llu` for large 64-bit values.
- **Key symbols/config:** Same `sprint_int_type` pattern, small `sprint_ints[]`, sentinel `{0}`, simple pass/fail `main`.
- **Dependencies:** `<stdio.h>`, `<string.h>`.
- **Integration role:** Ensures 64-bit integer formatting correctness independent of the huge legacy int corpus.
- **Risks/study notes:** Small dataset (good for targeted bug checks, not broad combinatorial coverage).

### `sources/base-system/glibc/stdio-common/tmpdir.c`
- **Purpose:** Shared temp-directory/template resolver used by temp-name/file APIs.
- **Key symbols/config:** `direxists`, `__path_search`; `ISSLASH` macro per platform; fallback chain using `TMPDIR` (via `__libc_secure_getenv`), optional caller `dir`, Windows `GetTempPathA`, `P_tmpdir`, `/tmp`; prefix capped to 5 chars; writes `"...XXXXXX"` template.
- **Dependencies:** `tmpdir.h`, `stat` APIs, `errno`, `stdio`, `stdlib`, `string`; Windows code paths under `_WIN32`.
- **Integration role:** Central path policy for `tmpfile`, `tmpnam`, related tempname helpers.
- **Risks/study notes:** Correctness/security hinge on directory existence checks and secure env access; must preserve errno contracts (`ENOENT`, `EINVAL`) and buffer-size logic.

### `sources/base-system/glibc/stdio-common/tmpdir.h`
- **Purpose:** Internal declaration for temp path search helper.
- **Key symbols/config:** `__path_search(...)` with `attribute_hidden`.
- **Dependencies:** `<stdbool.h>`, `<stddef.h>`.
- **Integration role:** Common interface consumed by multiple stdio temp APIs.
- **Risks/study notes:** ABI/internal visibility matters; signature stability is important across internal callers.

### `sources/base-system/glibc/stdio-common/tmpfile.c`
- **Purpose:** POSIX/generic `tmpfile` implementation creating anonymous temporary `FILE*`.
- **Key symbols/config:** `tmpfile` (`__new_tmpfile` aliasing), `__gen_tempfd` fast path, fallback `__path_search` + `__gen_tempname(...,__GT_FILE)`, immediate `__unlink`, `__fdopen("w+b")`; `FLAGS` hook for variant builds.
- **Dependencies:** `fcntl`, `stdio`, `unistd`, `tmpdir.h`, internal I/O/tempname symbols.
- **Integration role:** Core stdio temp-file creation path; reused for `tmpfile64` via include-based specialization.
- **Risks/study notes:** Relies on Unix unlink-after-open semantics; behavior on non-POSIX backends depends on `__gen_tempfd`/platform glue.

### `sources/base-system/glibc/stdio-common/tmpfile64.c`
- **Purpose:** Large-file `tmpfile64` specialization.
- **Key symbols/config:** Defines `FLAGS=O_LARGEFILE`, remaps `tmpfile` to `tmpfile64`, then includes `tmpfile.c`.
- **Dependencies:** `<fcntl.h>`, compile-time `O_LARGEFILE`.
- **Integration role:** Reuses base implementation without duplication, enabling LFS-specific flags where needed.
- **Risks/study notes:** Include-based code generation is compact but can obscure control flow during maintenance.

### `sources/base-system/glibc/stdio-common/tmpnam.c`
- **Purpose:** Implements `tmpnam` (name generation only, no create).
- **Key symbols/config:** Static `tmpnam_buffer`, dual-buffer logic (`s` vs local temp), `__path_search`, `__gen_tempname(...,__GT_NOCREATE)`, `link_warning(tmpnam, ...)`.
- **Dependencies:** `stdio`, `string`, `tmpdir.h`.
- **Integration role:** Legacy API support.
- **Risks/study notes:** Classic TOCTOU insecurity; warning explicitly recommends `mkstemp`. Not thread-safe when `s == NULL` due static buffer.

### `sources/base-system/glibc/stdio-common/tmpnam_r.c`
- **Purpose:** Implements `tmpnam_r` (caller-provided buffer).
- **Key symbols/config:** Null-check `s`, `__path_search`, `__gen_tempname(...,__GT_NOCREATE)`, warning link.
- **Dependencies:** `stdio`, `tmpdir.h`.
- **Integration role:** Reentrant legacy alternative to `tmpnam`.
- **Risks/study notes:** Still insecure race-wise (name-only API); warning remains.

### `sources/base-system/glibc/stdio-common/translated_number_width.c`
- **Purpose:** Computes output byte width for locale-translated decimal digits in printf paths.
- **Key symbols/config:** `__translated_number_width(locale_t, first, last)`, `lc_ctype_data->outdigit_bytes_all_equal` fast path, per-digit summation fallback with `assert('0'..'9')`.
- **Dependencies:** locale internals (`localeinfo.h`), `printf.h`, `assert.h`.
- **Integration role:** Internal formatting utility for correct field width/padding with locale-specific outdigits.
- **Risks/study notes:** Uses glibc-private locale internals; assumes ASCII digit input slice and returns `int` (watch cumulative length bounds).

### `sources/base-system/glibc/stdio-common/tst-bz11319-fortify2.c`
- **Purpose:** Fortify-enabled variant of BZ 11319 regression test.
- **Key symbols/config:** Single include of `tst-bz11319.c`.
- **Dependencies:** Build-system fortify mode.
- **Integration role:** Verifies fortified `dprintf` path (`__dprintf_chk`) matches non-fortify behavior.
- **Risks/study notes:** Thin wrapper; meaningful behavior lives in included test.

### `sources/base-system/glibc/stdio-common/tst-bz11319.c`
- **Purpose:** Regression for bug 11319: writing with `dprintf` to read-only fd must fail with `EOF`.
- **Key symbols/config:** `do_test`, `create_temp_file`, `xopen(O_RDONLY)`, `TEST_COMPARE(dprintf(...), EOF)`.
- **Dependencies:** glibc support test framework (`check.h`, `temp_file.h`, `xunistd.h`).
- **Integration role:** Guards error-path contract for stdio formatted fd output, including fortified wrappers.
- **Risks/study notes:** Focused negative-path test; depends on expected `dprintf` return convention (`EOF`).

### `sources/base-system/glibc/stdio-common/tst-bz12701-c.c`
- **Purpose:** Regression/behavior test for `scanf` `%c` field width handling (BZ #12701), including `%0c`.
- **Key symbols/config:** `support_next_to_fault` guarded buffers, `xfmemopen` streams, repeated `fscanf("%...c%n")`, checks on `n`, consumed bytes, `ftell`, `feof`; warning suppression macros for `%0c`.
- **Dependencies:** stdio/string, libc diagnostics helpers, support test libs.
- **Integration role:** Validates parsing semantics and boundary behavior near EOF and near page boundaries.
- **Risks/study notes:** Encodes subtle expectations (`%0c` behavior, `%n` updates on EOF paths); useful when auditing scanf parser changes.

### `sources/base-system/glibc/stdio-common/tst-cookie.c`
- **Purpose:** Validates `fopencookie` callback plumbing and cookie identity propagation.
- **Key symbols/config:** Callback set (`cookieread/write/seek/close`), global call flags, `THE_COOKIE`, `do_test` using `xfread`/`fwrite`/`fseek`/`fclose`.
- **Dependencies:** stdio, `support/xstdio.h`, cookie I/O types.
- **Integration role:** Ensures stdio virtual file backend hooks are invoked correctly.
- **Risks/study notes:** Uses fixed pointer literal and side-effect globals; old-style harness (`test-skeleton.c`) and debug prints.

### `sources/base-system/glibc/stdio-common/tst-dprintf-length.c`
- **Purpose:** Confirms `dprintf` returns exact byte count and emits one packet-sized write in practice.
- **Key symbols/config:** `socketpair(AF_LOCAL, SOCK_DGRAM)`, `dprintf(...) == 14`, `read` + blob comparison.
- **Dependencies:** stdio/string, sockets, support/check.
- **Integration role:** Protects formatted-output length accounting and write aggregation expectations.
- **Risks/study notes:** Datagram socket choice is a practical proxy for single-write behavior.

### `sources/base-system/glibc/stdio-common/tst-errno-manual.py`
- **Purpose:** CI/tooling check that errno symbols in errlist are documented in manual texi.
- **Key symbols/config:** Regex parsers `RE_MANUAL`, `RE_ERRLIST`; `parse_manual`, `parse_errlist`; set difference and exit status.
- **Dependencies:** Python3 stdlib (`argparse`, `sys`, `re`).
- **Integration role:** Documentation consistency gate between generated errno lists and manual docs.
- **Risks/study notes:** Regex-based parsing is brittle to format/layout changes; output only reports missing-in-manual side.

### `sources/base-system/glibc/stdio-common/tst-fclose-devzero.c`
- **Purpose:** Regression test: `fclose` must succeed after reading `/dev/zero`, even when `ftello` on non-seekable stream fails with `ESPIPE`.
- **Key symbols/config:** Loop with/without `ftello`, `xfopen("/dev/zero","r")`, `xfread`, blob-zero check, direct `fclose`.
- **Dependencies:** errno/string/stdio, support check/xstdio.
- **Integration role:** Guards fclose state/offset logic on non-seekable input streams.
- **Risks/study notes:** Explicitly avoids `xfclose` because helper flushes and would test different behavior.

### `sources/base-system/glibc/stdio-common/tst-fclose-offset.c`
- **Purpose:** Extensive bug 12724 regression suite for file-offset synchronization between fd and `FILE*` on `fclose`.
- **Key symbols/config:** temp file + `fd`/`fd2` duplicates, many scenarios (`fdopen` read/write, no I/O, EOF reads, `fflush`, unbuffered mode, wide-char `fgetwc`), checks for closed `fd2` (`EBADF`) and expected offset on shared open file description.
- **Dependencies:** stdio/errno/wchar, support temp/xstdio/xunistd/check.
- **Integration role:** Encodes POSIX “active handle” offset rules and prevents regressions in stream-descriptor coordination.
- **Risks/study notes:** High-value behavioral spec test; subtle expectations tied to active-handle transitions and buffering mode.

### `sources/base-system/glibc/stdio-common/tst-fdopen.c`
- **Purpose:** Legacy bug test ensuring `fdopen` stream starts at current descriptor offset.
- **Key symbols/config:** Creates temp file via `mkstemp`, writes text, reopens RO fd, `lseek(fd,5)`, `fdopen(fd,"r")`, verifies next chars.
- **Dependencies:** stdio/stdlib/unistd/fcntl.
- **Integration role:** Basic conformance guard for `fdopen` position-indicator semantics.
- **Risks/study notes:** Uses ad-hoc `assert` macro/goto style and hardcoded `/tmp` template; simple but effective smoke test.

