# Research: sources/base-system/curl/tests/libtest/mk-lib1521.pl

Source group: `group-001396-aad8703a7587`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/tests/libtest/lib694.c`
- **Purpose:** Regression-style libtest for HTTP auth reuse across two sequential `curl_easy_perform()` calls on one easy handle, verifying `CURLINFO_HTTPAUTH_USED`.
- **Important symbols/config:** `CURLOPT_HTTPAUTH` set to `CURLAUTH_BASIC | CURLAUTH_DIGEST | CURLAUTH_NTLM`, `CURLOPT_USERPWD`, `CURLINFO_HTTPAUTH_USED`, second URL via `libtest_arg2`.
- **Dependencies:** libcurl easy API; libtest harness helpers (`test_setopt`, `curl_mfprintf`, `TEST_ERR_*`), global init/cleanup lifecycle.
- **Integration role:** Confirms negotiated auth result and behavior when reusing a handle with a new URL (intended not to restart NTLM).
- **Risks:** If server does not select NTLM, test only prints warning and may still pass; behavior is environment/server-dependent.
- **Study notes:** Good example of checking runtime auth outcome via `getinfo` rather than assuming based on options.

## `sources/base-system/curl/tests/libtest/lib695.c`
- **Purpose:** Verifies MIME rewind/ownership correctness when reusing a previously posted MIME tree as subparts in a new MIME structure.
- **Important symbols/config:** `curl_mime_init`, `curl_mime_addpart`, `curl_mime_data`, `curl_mime_subparts`, `CURLOPT_MIMEPOST`; sink callback `write_it`.
- **Dependencies:** libcurl MIME API and easy API; libtest logging/return conventions.
- **Integration role:** Exercises transfer + structural reuse path that can regress if MIME read position/ownership handling is wrong.
- **Risks:** Log format typo (`"%sn"`); minimal validation beyond return codes.
- **Study notes:** Ownership transfer is explicit: after successful `curl_mime_subparts(part, mime1)`, code nulls `mime1` to avoid double free.

## `sources/base-system/curl/tests/libtest/lib751.c`
- **Purpose:** Stress setup of many easy handles (`1000`) in one multi handle, focused on init/add path without event loop execution.
- **Important symbols/config:** fixed URL `https://www.example.com/`, `curl_multi_add_handle`, looped easy init/setopt.
- **Dependencies:** libcurl multi + easy APIs.
- **Integration role:** Pressure test for handle creation/addition scalability and error handling paths.
- **Risks:** Cleanup calls `curl_multi_add_handle(multi, curls[i])` again instead of remove; likely deliberate misuse/edge test but unusual and potentially confusing.
- **Study notes:** Despite comment “without select()”, file mainly validates pre-transfer orchestration/cleanup behavior.

## `sources/base-system/curl/tests/libtest/lib753.c`
- **Purpose:** Multi/FTP lifecycle test for forcibly cleaning an in-progress easy handle without removing it from multi, then starting another transfer and ensuring no unsafe connection reuse.
- **Important symbols/config:** `t753_transfer_status`, paused write callback returning `CURL_READFUNC_PAUSE`, header callback watching `"230 Welcome you silly person\r\n"`, verbose debug via `libtest_debug_cb`, `curl_multi_wait` loop.
- **Dependencies:** libcurl easy/multi APIs; `testtrace.h` (`debug_config`, debug callback); harness macros (`easy_init`, `multi_add_handle`, `abort_on_test_timeout`).
- **Integration role:** Targets robustness of connection ownership/discard logic when client does “violent” cleanup mid-transfer.
- **Risks:** Header callback uses `strcmp` against non-null-terminated buffer pointer semantics; assumes exact line and server text.
- **Study notes:** Central assertion is behavioral (new connection command sequence) inferred from trace, not explicit protocol-state comparison in code.

## `sources/base-system/curl/tests/libtest/lib757.c`
- **Purpose:** Variant of MIME-reuse rewind test using callback-provided part data (`curl_mime_data_cb`) instead of static in-memory data setter.
- **Important symbols/config:** `read_757`, `seek_757`, `curl_mime_data_cb(part, len, read, seek, free, arg)`, second-phase `curl_mime_subparts`.
- **Dependencies:** libcurl MIME callback API; easy API; libtest harness.
- **Integration role:** Specifically validates rewind behavior with read/seek callbacks when MIME object is reused.
- **Risks:** `read_757` does not track stream position; always re-emits same payload when buffer fits, so it is simplistic and may mask nuanced streaming bugs.
- **Study notes:** Presence of seek callback returning `CURL_SEEKFUNC_OK` is key for rewind path coverage.

## `sources/base-system/curl/tests/libtest/lib758.c`
- **Purpose:** Validates that errors returned from `CURLMOPT_SOCKETFUNCTION`/`CURLMOPT_TIMERFUNCTION` abort transfer correctly, with OpenSSL 3 async-cert-verify simulation.
- **Important symbols/config:** compile guard `USE_OPENSSL` + `OPENSSL_VERSION_NUMBER >= 0x30000000L` (`T578_ENABLED` macro name), `t758_ctx` counters/limits, custom socket/timer callbacks, SSL cert verify callback using `SSL_set_retry_verify`, event loop with manual `select`.
- **Dependencies:** libcurl multi socket API, OpenSSL APIs (`SSL_CTX_set_cert_verify_callback` etc.), testtrace/debug harness, curl internal helper functions/macros available in tests (`curlx_now`, `select_test`, `res_global_init`).
- **Integration role:** High-value async/state-machine robustness test across timer/socket callback failure and TLS verification pauses.
- **Risks:** Complex stateful test can be brittle; `test_lib758()` currently invokes only `t758_one(URL, 0, 0)` (no forced callback failures), so “fail-at” matrix is not exercised here.
- **Study notes:** Useful reference for manual socket-action driving and for wakeup behavior during async cert verification.

## `sources/base-system/curl/tests/libtest/lib766.c`
- **Purpose:** Ensures transfer errors out when `CURLOPT_SOCKOPTFUNCTION` returns failure on accepted sockets.
- **Important symbols/config:** `sockopt_766` returns `1` for `CURLSOCKTYPE_ACCEPT`; FTP active mode via `CURLOPT_FTPPORT` set to `"-"`.
- **Dependencies:** libcurl easy API; test harness init/cleanup wrappers.
- **Integration role:** Negative-path callback contract test for socket option hook.
- **Risks:** Protocol/server/environment dependence (FTP active mode setup required).
- **Study notes:** Minimal and targeted: callback behavior is the core, transfer content is irrelevant.

## `sources/base-system/curl/tests/libtest/memptr.c`
- **Purpose:** Supplies global allocator callback symbols for libtests when linking against shared (non-static) libcurl.
- **Important symbols/config:** Defines `Curl_cmalloc`, `Curl_cfree`, `Curl_crealloc`, `Curl_cstrdup`, `Curl_ccalloc` unless `CURL_STATICLIB`; MSVC warning pragmas around dllimport identity.
- **Dependencies:** curl memory callback typedefs and `CURLX_STRDUP_LOW`.
- **Integration role:** Link-time glue so test-side memory hooks resolve in dynamic-link scenarios.
- **Risks:** Configuration-sensitive; wrong symbol visibility/ABI settings could break builds.
- **Study notes:** Pure support module, no runtime test logic.

## `sources/base-system/curl/tests/libtest/mk-lib1521.pl`
- **Purpose:** Code generator that parses `curl.h` and emits `lib1521.c` to fuzz/validate `curl_easy_setopt` and `curl_easy_getinfo` option handling across types.
- **Important symbols/config:** allowlists for expected error codes (`@bad_function_argument`, `@unsupported_protocol`, `@not_built_in_num`, etc.); generated helpers `err*`; parsing state machine handling comments/folded lines/deprecated macros.
- **Dependencies:** Perl core + `File::Temp`; relies on `curl.h` format conventions.
- **Integration role:** Keeps large API-coverage test auto-synced with option/info definitions rather than hand-maintained.
- **Risks:** Parser is regex-based and format-sensitive; unusual header formatting can break generation silently or incompletely.
- **Study notes:** Distinguishes “first setopt existence check” vs secondary value/null/edge checks; handles option types (`LONG`, `OFF_T`, pointers, callbacks, blobs) differently.

## `sources/base-system/curl/tests/libtest/test1013.pl`
- **Purpose:** Compares `curl --version` protocols/features against `curl-config --protocols/--features`.
- **Important symbols/config:** Args: `curl-config-script`, `curl-version-output-file`, `features|protocols`; lowercases protocol output from curl-config; sorts features to tolerate order mismatch.
- **Dependencies:** Shell invocation of `curl-config` via `sh`.
- **Integration role:** Packaging/build consistency check between runtime binary self-report and config script.
- **Risks:** Parsing assumes expected `curl --version` line format and simple space-separated lists.
- **Study notes:** Protocols keep order sensitivity; features explicitly made order-insensitive.

## `sources/base-system/curl/tests/libtest/test1022.pl`
- **Purpose:** Verifies `curl-config --version` or `--vernum` matches `curl --version`’s libcurl version.
- **Important symbols/config:** Extracts `libcurl/<version>` regex; for `vernum`, parses 6 hex chars into dotted decimal and strips `-DEV/-rc` suffix from runtime version.
- **Dependencies:** Shell invocation of `curl-config` and text parsing.
- **Integration role:** Detects mismatched installed tooling metadata.
- **Risks:** Strict format expectations (`libcurl X`, 6-hex vernum) may fail on nonstandard outputs.
- **Study notes:** Exits nonzero on mismatch or missing parsed version, acting as gate test.

## `sources/base-system/curl/tests/libtest/test307.pl`
- **Purpose:** Checks whether a curl executable reports `openssl` in `--engine list`.
- **Important symbols/config:** Runs `<curl> -s --engine list`; exits `0` on match, `1` if absent, `2` if command open fails.
- **Dependencies:** Runtime curl engine listing support.
- **Integration role:** Feature gating for tests requiring OpenSSL engine capability.
- **Risks:** String-match-based; depends on output wording.
- **Study notes:** Tiny probe script used as precondition check.

## `sources/base-system/curl/tests/libtest/test610.pl`
- **Purpose:** Portable helper for simple filesystem operations in tests.
- **Important symbols/config:** Command stream parser supporting `mkdir|rmdir|rm|move|gone`; supports multiple commands in one invocation.
- **Dependencies:** Perl `File::Copy` for `move`.
- **Integration role:** Cross-platform test orchestration utility replacing shell-fragile file ops.
- **Risks:** Minimal argument validation; malformed command sequences can shift args unexpectedly.
- **Study notes:** `gone` asserts nonexistence (`! -e`).

## `sources/base-system/curl/tests/libtest/test613.pl`
- **Purpose:** Prepares and postprocesses controlled directory fixtures for directory-listing/mtime tests (notably SFTP listing normalization).
- **Important symbols/config:** Modes `prepare|postprocess`; creates `asubdir`, `plainfile.txt`, `emptyfile.txt`, `rofile.txt`; fixed mtimes via `timegm`; Cygwin `chattr` handling; optional mtime verification; canonicalizes listing log format and sorts by filename substring.
- **Dependencies:** Perl `Time::Local`, filesystem permissions, optional `chattr`.
- **Integration role:** Stabilizes platform/server-dependent directory listing artifacts for deterministic comparisons.
- **Risks:** Regex-based log canonicalization may miss unexpected listing variants; platform-specific permission behavior can differ.
- **Study notes:** Intentional metadata scrubbing (owner/group/perms/date fields) is central to cross-environment reproducibility.

## `sources/base-system/curl/tests/libtest/testtrace.c`
- **Purpose:** Shared debug/trace utilities for libtests and client tests.
- **Important symbols/config:** Global `debug_config`; `debug_dump` (hex/ascii payload dump); `libtest_debug_cb` (timestamped curl debug callback); `cli_debug_cb` (human-readable prefixed stream with optional `[xfer-conn]` ids via `CURLINFO_XFER_ID`/`CURLINFO_CONN_ID`).
- **Dependencies:** `toolx_localtime`, `curlx_now`, libcurl debug callback API, stdio.
- **Integration role:** Standardized diagnostics for protocol/header/data tracing across tests.
- **Risks:** Static state in `cli_debug_cb` (`newl`, `traced_data`) is process-global and not thread-safe.
- **Study notes:** `nohex` mode changes width and line splitting behavior to improve readability for text payloads.

## `sources/base-system/curl/tests/libtest/testtrace.h`
- **Purpose:** Public header for test tracing helpers/config shared by libtests.
- **Important symbols/config:** `struct libtest_trace_cfg { tracetime, nohex }`, extern `debug_config`, declarations for `debug_dump`, `libtest_debug_cb`, `cli_debug_cb`.
- **Dependencies:** `first.h` for base test/libcurl types.
- **Integration role:** Single interface contract for attaching trace callbacks and settings.
- **Risks:** Global config object implies shared mutable state across tests in-process.
- **Study notes:** Distinguishes callback intent: `libtest_debug_cb` for libtests, `cli_debug_cb` for client-style tests.

## `sources/base-system/curl/tests/libtest/testutil.c`
- **Purpose:** Small utility implementations used by libtests.
- **Important symbols/config:** `tutil_suburl(base, i)` using `curl_maprintf("%s%.4d",...)`; `tutil_rlim2str` (when rlimit APIs available) with `RLIM_INFINITY` handling and type-width-sensitive formatting.
- **Dependencies:** curl string formatting helpers; optional `getrlimit/setrlimit` environment.
- **Integration role:** Avoids duplicated tiny helpers across tests.
- **Risks:** `tutil_suburl` caller must free returned allocation.
- **Study notes:** `tutil_rlim2str` is portability glue for resource-limit debug output.

## `sources/base-system/curl/tests/libtest/testutil.h`
- **Purpose:** Declarations for `testutil.c` helpers plus conditional resource includes.
- **Important symbols/config:** `tutil_suburl`, conditional `<sys/resource.h>`, conditional `tutil_rlim2str`.
- **Dependencies:** `first.h`, platform feature macros.
- **Integration role:** Shared include for tests needing URL suffix generation or rlimit printing.
- **Risks:** Feature-macro mismatch between compilation units could hide declarations.
- **Study notes:** Header keeps rlimit dependency optional and localized.

## `sources/base-system/curl/tests/libtest/unitcheck.h`
- **Purpose:** Assertion and test-structure macro framework for curl unit tests.
- **Important symbols/config:** Non-aborting `fail_if/fail_unless/fail/verify_memory`; aborting `abort_if/abort_unless/unittest_abort`; structured wrappers `UNITTEST_BEGIN*`/`UNITTEST_END*`; global `unitfail` convention.
- **Dependencies:** `first.h`; `unitprotos.h` when `BUILDING_LIBCURL`; `hexdump` helper expected in unit environment.
- **Integration role:** Provides consistent failure reporting, counting, and cleanup control flow (`goto unit_test_abort`) across unit tests.
- **Risks:** Macro control flow relies on local labels/variables (`unit_test_abort`, `unitfail`), easy to misuse if test file deviates from expected pattern.
- **Study notes:** Design intentionally separates “record failure and continue” from “abort current test step” semantics.

