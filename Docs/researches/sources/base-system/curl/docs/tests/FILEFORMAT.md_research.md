# Research: sources/base-system/curl/docs/tests/FILEFORMAT.md

Source group: `group-001329-97084c576ff7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/docs/tests/CI.md`

**Purpose**
- Defines how curl PRs are validated across CI systems and what contributors should inspect when failures occur.

**Important Symbols / Configuration**
- CI matrix expectations: multi-OS, multi-compiler, autotools/cmake, TLS backend coverage, test suite, dist tarball checks.
- Platforms called out: GitHub Actions (`.github/workflows`), AppVeyor (`appveyor.yml`), CircleCI (`.circleci/config.yml`).
- Operational reference: Test Clutch dashboard (`https://testclutch.curl.se/`).

**Dependencies**
- External CI providers (GHA, AppVeyor, CircleCI).
- Fuzzing + analyzer pipelines (clang-tidy, ASan/MSan/TSan, CodeQL, valgrind, torture).

**Integration Role**
- Contributor-facing triage guide for PR red X states.
- Connects failure categories to next inspection targets and clarifies known flaky Windows failure modes.

**Risks / Failure Modes**
- Flaky infra (package mirrors, virtualization slowness).
- Windows-specific intermittent hangs/aborts/crashes with listed exit codes.
- Potential confusion if contributors treat flaky signals as deterministic failures.

**Study Notes**
- Use this first when CI fails to classify failure type quickly.
- Pair with workflow files for exact job definitions and reproducibility.

---

## `sources/base-system/curl/docs/tests/FILEFORMAT.md`

**Purpose**
- Canonical specification of curl’s XML-like test case format (`tests/data/testNUM`) and preprocessing/runtime semantics.

**Important Symbols / Configuration**
- Core structure: `<testcase>` with `info`, `reply`, `client`, `verify`.
- Preprocessor directives/macros: `%b64[...]b64%`, `%hex[...]hex%`, `%repeat[...]%`, `%include`, `%includetext`, `%if/%else/%endif`, whitespace/special-char macros (`%CR`, `%SP`, `%TAB`, `%AMP`, `%LT`, `%GT`), `%days[NUM]`.
- Variable substitution catalog (ports, paths, feature-dependent values, runtime identity).
- High-impact sections:
  - `reply`: `<data>`, numbered `<dataNUM>`, `<servercmd>`, `<dns>`, protocol-specific behavior controls.
  - `client`: `<server>`, `<features>`, `<command>` options/attrs, `<tool>`, `<setenv>`, precheck/setup files/stdin.
  - `verify`: protocol/stdout/stderr/file assertions, stripping transforms, error code expectations, limits, DNS assertions.

**Dependencies**
- `runtests.pl` preprocess and execution pipeline.
- Test servers (HTTP/FTP/SMTP/etc.), optional DNS server behavior, debug/memdebug/valgrind-aware modes.
- Build features exposed through `<features>` gating.

**Integration Role**
- Central contract between test authors and harness behavior.
- Encodes cross-platform normalization controls (`mode="text"`, `crlf=...`) to keep tests stable across OSes/toolchains.

**Risks / Failure Modes**
- Fragility from newline handling (`nonewline`, `crlf=headers` “guessing” headers).
- Feature gating mismatches causing unintended skips.
- Complex auth/dataNUM sequencing can hide state-machine mistakes.
- Overuse of advanced strip/perl transforms can mask real regressions.

**Study Notes**
- For writing new tests: start minimal (`name`, `server/features`, `command`, `errorcode` + one primary verifier), then add advanced directives only when necessary.
- Cross-reference with `TEST-SUITE.md` for runtime behavior and server orchestration.

---

## `sources/base-system/curl/docs/tests/HTTP.md`

**Purpose**
- Documents the separate pytest-based HTTP suite (`tests/http`) that complements the classic `runtests.pl` suite with Apache/nghttpx-driven scenarios.

**Important Symbols / Configuration**
- Entry point: `pytest tests/http`, with `-v`, `-k`, repeat (`pytest-repeat`) patterns.
- Prereqs: Python deps (`tests/http/requirements.txt`), Apache httpd + dev files/modules (`mod_ssl`, `mod_http2`, `mod_proxy`), local curl build, optional HTTP/3-capable nghttpx.
- Configure hooks: `--with-test-nghttpx`, `--with-test-httpd`, `--with-test-caddy`, `--with-test-vsftpd`, `--with-test-danted`.
- Fixture model in `conftest.py`: `env`, `httpd`, `nghttpx`.
- Custom Apache module `mod_curltest` handlers:
  - `/curltest/echo` for request/response echoing.
  - `/curltest/tweak` for status/chunking/delay/error/ID shaping.

**Dependencies**
- Pytest ecosystem and plugins.
- Apache toolchain (`apxs`) to build `mod_curltest`.
- nghttpx for HTTP/3 path.

**Integration Role**
- Provides richer end-to-end HTTP behavior simulation than plain test servers, especially for timing/reload/chunking/error-path testing.
- Complements, not replaces, standard test suite coverage.

**Risks / Failure Modes**
- Environment-sensitive skips (missing modules/binaries/features).
- Flakiness in timing-sensitive tests (delays/chunk scheduling/reloads).
- Fixture misconfiguration can leave confusing failures if servers are unavailable.

**Study Notes**
- Use `-vvv` to capture curl trace artifacts under `tests/http/gen/curl`.
- Narrow failures quickly with `-k` expression and repeat-once-fail patterns (`--count`, `--maxfail=1`).

---

## `sources/base-system/curl/docs/tests/TEST-SUITE.md`

**Purpose**
- Top-level operational guide for running, debugging, and extending curl’s primary test framework (`make test` + `tests/runtests.pl`).

**Important Symbols / Configuration**
- Main commands: `make test`, targeted runs via `TFLAGS`, direct `./runtests.pl`.
- Required tooling list (perl/python/impacket/diff/stunnel/openssl/ssh/nghttpx).
- Advanced modes:
  - Event-based (`-e` / `--test-event`, debug builds; `--enable-libuv` needed with parallel event mode).
  - Duphandle mode (`--test-duphandle`).
  - Torture testing (`-t`), valgrind integration, memanalyze behavior in debug builds.
- Environment/config touchpoints: random test ports, `CURL_DNS_SERVER`, `NGHTTPX`, `CURL_DEBUG` filter-based logging.
- Test taxonomy: curl tests, libcurl tests (`tests/libtest`), unit tests (`tests/unit`), bundled executables/symbol renaming.

**Dependencies**
- Harness scripts and helper binaries built by `make test`.
- Local test servers, stunnel/OpenSSH/nghttpx, DNS harness behavior tied to debug/c-ares pathways.

**Integration Role**
- Authoritative bridge between build system and execution harness.
- Explains how file-format tests (`FILEFORMAT.md`) are actually run, observed, and debugged at scale.

**Risks / Failure Modes**
- Missing platform packages (notably impacket/SSH/nghttpx) causing broad skip/fail.
- Shell startup script noise breaking SSH/SFTP test channels.
- Misinterpreting debug-only features (event/duphandle/memory checks) on non-debug builds.
- DNS behavior differences between c-ares/getaddrinfo paths if build flags differ.

**Study Notes**
- After failures, prioritize `tests/log/` artifacts first.
- For coverage or robustness work, combine normal + torture runs before drawing conclusions.


