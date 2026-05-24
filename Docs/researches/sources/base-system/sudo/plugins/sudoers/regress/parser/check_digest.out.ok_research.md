# Research: sources/base-system/sudo/plugins/sudoers/regress/parser/check_digest.out.ok

Source group: `group-008374-c5d04cbf7cca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/regress/parser/check_addr.c`
- Purpose: Regression test driver for `addr_matches()` using text fixtures that define local interfaces and expected allow/deny outcomes.
- Important symbols/configuration: `check_addr()` parses `address: addr[/mask] 1|0`; `set_interfaces()` handles `interfaces:` lines; success is `addr_matches(...) == ALLOW`; exits with error count.
- Dependencies: `sudoers.h`, `interfaces.h`, sudo utility APIs (`sudo_strtonum`, `sudo_warnx`, `sudo_fatalx`), libc I/O/string functions.
- Integration role: Parser/regression harness utility for sudoers network matching behavior; reads an external data file and prints aggregate pass rate.
- Risks: In-place mutation (`input[len] = '\0'`) requires mutable buffers; malformed lines mostly warn/continue (can hide fixture mistakes); only supports simple line format.
- Study notes: Good reference for expected test-file grammar and how interface context is switched between test blocks.

## FILE: `sources/base-system/sudo/plugins/sudoers/regress/parser/check_addr.in`
- Purpose: Fixture data for `check_addr.c`.
- Important symbols/configuration: Alternates `interfaces:` context lines and `address:` assertions with expected `1`/`0`.
- Dependencies: Consumed by `check_addr` parser format exactly.
- Integration role: Encodes baseline IPv4 subnet matching cases (direct subnet, CIDR, non-matching subnet, broader mask).
- Risks: No explicit invalid-input cases; comments/blank handling is lightly exercised.
- Study notes: Demonstrates that match behavior depends on current interface set, not global static expectations.

## FILE: `sources/base-system/sudo/plugins/sudoers/regress/parser/check_digest.c`
- Purpose: Generates file-based digest outputs for known test strings and compares indirectly via golden output (`.out.ok`) in test harness.
- Important symbols/configuration: Iterates `digest_type` from `0` to `SUDO_DIGEST_INVALID - 1`; uses `sudo_filedigest()`; includes classic NIST-style vectors plus one million `'a'`.
- Dependencies: `sudo_digest.h`, `parse.h` (`digest_type_to_name()`), sudo util/fatal/warn APIs, temp file + `write/lseek/close/unlink`.
- Integration role: Validates sudo’s digest implementation and algorithm registration/order through deterministic output.
- Risks: `tfd` is not initialized before `mkstemp`; if `mkstemp` fails, `if (tfd != -1)` is undefined behavior. Also depends on filesystem/temp-file behavior.
- Study notes: Output includes algorithm label + hex digest, making it suitable for golden-file diff testing.

## FILE: `sources/base-system/sudo/plugins/sudoers/regress/parser/check_digest.out.ok`
- Purpose: Golden expected output for `check_digest`.
- Important symbols/configuration: Canonical digests for `sha224`, `sha256`, `sha384`, `sha512` across fixed vectors.
- Dependencies: Must stay aligned with algorithm availability/order and output formatting in `check_digest.c`.
- Integration role: Baseline for regression diff; catches algorithm correctness and formatting regressions.
- Risks: Any added/removed digest type or changed naming/order will fail comparison even if cryptography is correct.
- Study notes: Values match standard published test vectors, so this file is also a quick sanity oracle.

## FILE: `sources/base-system/sudo/plugins/sudoers/regress/parser/check_fill.c`
- Purpose: Unit-style regression tests for parser token “fill” helpers (`fill`, `fill_cmnd`, `fill_args`) and escaping semantics.
- Important symbols/configuration: `struct fill_test`; datasets `txt_data`, `cmd_data`, `args_data`; `do_tests()` runner; parser stubs (`sudoerserror`, `sudoers_strict`, parser leak hooks) to isolate tested functions.
- Dependencies: `parse.h`, `toke.h`, `gram.h`, `sudo_plugin.h`, `sudo_util.h`, global `YYSTYPE sudoerslval`.
- Integration role: Verifies string unescaping/truncation behavior and command-arg concatenation logic used by sudoers parser.
- Risks: Diagnostic print uses `data[i].len` even when zero, so failure logs may show empty input text; `fill_args` intentionally accumulates state, making test ordering significant.
- Study notes: Distinguishes three escape policies clearly: general text (broad escapes + hex), command path (restricted escapes), command args (no unescape, append behavior).

## FILE: `sources/base-system/sudo/plugins/sudoers/regress/parser/check_gentime.c`
- Purpose: Regression tests for `parse_gentime()` (GeneralizedTime parsing to Unix epoch).
- Important symbols/configuration: `tests[]` includes valid/invalid forms, timezone suffixes (`Z`, offsets), fractional seconds with `.` and `,`; sets `TZ=EST5EST5` then `tzset()` for local-time cases.
- Dependencies: `parse.h` (`parse_gentime`), sudo util/debug headers, libc time/env APIs.
- Integration role: Ensures date/time parser consistency across accepted syntax variants and rejection cases.
- Risks: Local-time expectations rely on forced TZ behavior; environment/timezone handling differences could affect portability; hardcoded expected epochs require strict parser semantics.
- Study notes: Useful map of accepted grammar breadth (with/without seconds, fractional formats, explicit vs local TZ) and explicit invalid examples.

