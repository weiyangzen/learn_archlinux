# Research: sources/base-system/curl/tests/tftpserver.pl

Source group: `group-001376-70e7458ec542`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/tests/test1707.pl`
- Purpose: Verifies `curl -h <opt>` output matches the corresponding option block in a text reference file.
- Important symbols/config: CLI args are `curl` binary path, option (`-x` or `--long`), and doc file path; derives `shortopt`, `longopt`, and `fullopt`; scans `curl -h all` to map short/long forms.
- Dependencies: External `curl` executable and a help text file with option sections formatted as indented option headers.
- Integration role: Consistency check between runtime help output and maintained option docs, likely used in test/doc validation pipelines.
- Risks: Parsing is format-fragile (regex depends on spacing/layout); if `-h all` format changes, mapping can fail silently. Diagnostic byte-diff path uses `print` with format placeholders (not `printf`), so column diagnostics may be malformed.
- Study notes: Key flow is `run help -> resolve canonical option label -> extract doc block -> line-count and line-by-line diff`.

### `sources/base-system/curl/tests/test745.pl`
- Purpose: Cross-checks option type-check coverage against declared curl/multi option enums.
- Important symbols/config: `$root` repo root arg; `%typecheck` from `include/curl/typecheck-gcc.h`; `%enum` from `include/curl/curl.h` and `include/curl/multi.h`; filters out simple numeric-like option types (`LONG`, `VALUES`, `BLOB`, `OFF_T`).
- Dependencies: Curl headers under `$root/include/curl/`.
- Integration role: Guardrail to keep GCC type-check macro coverage aligned with exported option definitions.
- Risks: Hardcoded exceptions (`CURLOPT_SOCKS5_GSSAPI_SERVICE`, conversion callbacks) must be maintained manually; regex-based parsing can miss macro/layout changes.
- Study notes: Reports both directions of drift: “checked but not declared” and “declared but not checked”.

### `sources/base-system/curl/tests/test971.pl`
- Purpose: Validates option-version documentation consistency between an aggregate options list and per-option markdown files.
- Important symbols/config: Args are `$opts` aggregate file, `$cmddir` option docs dir, `$versions` release list; `%oiv` maps option -> declared version; `%file` tracks existing option files; `allversions()` populates `%pastversion`.
- Dependencies: `allversions` Perl module plus filesystem docs in `$cmddir`.
- Integration role: Documentation QA for option introduction versions and file/list completeness.
- Risks: Heavily format-dependent (`(.*) +([0-9.]+)` and `^Added:`); renamed option files or altered markdown structure will generate false positives.
- Study notes: Performs bidirectional checks: every file must be listed, every listed option must have a file, and versions must be valid and matching.

### `sources/base-system/curl/tests/testcurl.pl`
- Purpose: Master autobuild/autotest driver for curl source trees (git or snapshot), intended for periodic unattended runs.
- Important symbols/config: Parses many CLI switches (`--configure`, `--target`, `--nogitpull`, `--crosscompile`, `--runtestopts`, etc.); uses setup persistence file; platform-specific `binext/libext/confheader`; logs environment and build/test phases.
- Dependencies: Perl core modules (`Cwd`, `File::Path`, `File::Spec`), toolchain (`git`, `autoreconf`, `make`/`gmake`/`nmake`, configure scripts), optional embedded `ares` subtree.
- Integration role: End-to-end CI-style orchestrator: update source, generate build files, configure/build curl (+ optional ares/examples), run tests, produce log lines consumed by external autobuild reporting.
- Risks: Uses `eval` on setup-file contents (`name='...'` etc.), which is code-injection-prone if file is untrusted; aggressive cleanup (`build-*`, `buildlog-*`) can remove local artifacts; final exit path calls `mydie("ending nicely")` which exits nonzero by design, so consumers must rely on log parsing rather than process exit code.
- Study notes: `mydie` centralizes cleanup and terminates; `grepfile`-based log heuristics decide whether tests “ran” and “passed”.

### `sources/base-system/curl/tests/testutil.pm`
- Purpose: Shared utility module for curl test suite command execution, logging, and test-data templating/substitution.
- Important symbols/config: Exported helpers include `runclient`, `runclientoutput`, `exerunner`, `subtextfile`, `subchars`, `subbase64`, `subnewlines`, `subsha256base64file`, `substrippemfile`; logging via optional callback (`setlogfunc`) or buffered store (`clearlogs`).
- Dependencies: `Digest::SHA`, `MIME::Base64`, and `globalconfig` vars (`$torture`, `$verbose`, `$dev_null`).
- Integration role: Core text-preprocessing and process-launch layer used by multiple test runners.
- Risks: Extensive regex-driven templating is order-sensitive; `subnewlines` uses module-global `$prevupdate` state, which can create cross-call coupling if callers assume stateless behavior.
- Study notes: Supports custom placeholders for includes, hex/base64 transforms, repeated payloads, date offsets, file hashing, and PEM-body stripping.

### `sources/base-system/curl/tests/tftpserver.pl`
- Purpose: Thin launcher/wrapper for the test TFTP daemon executable.
- Important symbols/config: CLI options for pid/port/log files, log dir, srcdir, IPv4/IPv6, port, server instance id; defaults `port=8997`, `ipvnum=4`, `idnum=1`.
- Dependencies: `serverhelp` module functions `server_pidfilename`, `server_logfilename`, `server_exe`; underlying `tftpd` test server binary.
- Integration role: Normalizes argument handling and file naming, then `exec`s real server process for suite-managed server lifecycles.
- Risks: Unknown args only warn and continue; `--portfile` may be omitted but still passed as an empty quoted value.
- Study notes: Uses `exec("exec ...")` so wrapper process is replaced; no post-launch supervision in this script.

### `sources/base-system/curl/tests/util.py`
- Purpose: Python helper utilities, mainly extracting `<reply><data>` blocks from curl test data files.
- Important symbols/config: `REPLY_DATA` regex (`DOTALL`) captures payload inside `<reply><data...>...</data>`; `TestData.get_test_data()` loads `test{number}` file in ASCII and returns left-stripped captured data.
- Dependencies: Python stdlib (`logging`, `os`, `re`).
- Integration role: Used by Python-side test tooling that needs canonical reply payload extraction.
- Risks: Regex assumes specific XML-like structure and can fail on layout/schema variants; ASCII decoding will fail on non-ASCII test content.
- Study notes: `ClosingFileHandler` reopens log file per emit, likely to avoid persistent file handles across process/thread boundaries.

### `sources/base-system/curl/tests/valgrind.pm`
- Purpose: Minimal parser helper for valgrind output files.
- Important symbols/config: Single exported function `valgrindparse($file)` returning all lines or `undef` on open failure.
- Dependencies: Perl IO; `File::Basename` is imported but unused in this snippet.
- Integration role: Simple reusable reader for higher-level valgrind result handling.
- Risks: No structured parsing or validation; callers must interpret raw lines and distinguish missing-file vs empty-file cases.
- Study notes: Intentionally thin abstraction; behavior is “best effort” with silent return on open failure.

### `sources/base-system/curl/tests/valgrind.supp`
- Purpose: Valgrind suppression rules for known third-party/system-origin issues during curl runs.
- Important symbols/config: Named suppression blocks for zstd and libidn cases (plus libc `inet_pton6` overlap), matching stack frames and error classes (`Memcheck:Cond`, `Addr4`, `Overlap`).
- Dependencies: Valgrind memcheck suppression mechanism; stack signatures vary by distro/compiler/version.
- Integration role: Reduces false-positive noise so CI/test runs focus on actionable curl defects.
- Risks: Stack-frame matching can go stale with toolchain/library updates, causing suppression misses or overbroad masking.
- Study notes: Multiple near-duplicate libidn suppressions indicate adaptation to inlining/optimization differences across builds.

