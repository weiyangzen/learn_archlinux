# Research: sources/base-system/curl/tests/http/test_13_proxy_auth.py

Source group: `group-001388-67028ba2fe63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/tests/http/.gitignore`
- Purpose: Ignore generated local test artifacts.
- Important symbols/configuration: `config.ini`, `gen`.
- Dependencies: None.
- Integration role: Keeps build/test outputs out of VCS in this test subtree.
- Risks: If additional generated files appear and are not listed, repo can get noisy.
- Study notes: `config.ini` is generated from `config.ini.in`; `gen` is a runtime scratch dir used broadly by tests.

## FILE: `sources/base-system/curl/tests/http/CMakeLists.txt`
- Purpose: Discover required external server binaries and generate runtime test config.
- Important symbols/configuration: `find_program(...)` for `CADDY`, `VSFTPD`, `HTTPD`, `APXS`, `HTTPD_NGHTTPX`, `DANTED`, `SSHD`, `SFTPD`; `configure_file(config.ini.in -> config.ini)`.
- Dependencies: CMake, local system binaries.
- Integration role: Bridges host environment into Python test runtime via generated `config.ini`.
- Risks: Silent empty-string fallback can defer failures to runtime skips or setup-incomplete states.
- Study notes: Variables are explicitly documented as consumed by `config.ini.in`.

## FILE: `sources/base-system/curl/tests/http/Makefile.am`
- Purpose: Automake distribution manifest and lightweight test build orchestration.
- Important symbols/configuration: `TESTENV` list (test harness modules), `EXTRA_DIST` test scripts, `clean-local`, `check: libtests`.
- Dependencies: GNU Automake, `../libtest` target.
- Integration role: Ensures all HTTP test assets are shipped and libtest prerequisites run.
- Risks: Manual file lists can drift when tests/modules are added.
- Study notes: `clean-local` removes Python cache and `gen` outputs only, not full build tree.

## FILE: `sources/base-system/curl/tests/http/config.ini.in`
- Purpose: Template for runtime tool-path configuration consumed by test environment code.
- Important symbols/configuration: Sections `[httpd]`, `[nghttpx]`, `[caddy]`, `[vsftpd]`, `[danted]`, `[sshd]`; placeholders like `@HTTPD@`.
- Dependencies: Values substituted by CMake `configure_file`.
- Integration role: Central config handshake between build-system probe and Python fixtures.
- Risks: Empty substitutions are expected; callers must handle missing tools robustly.
- Study notes: This file is intentionally minimal and path-centric (no protocol behavior toggles).

## FILE: `sources/base-system/curl/tests/http/conftest.py`
- Purpose: Pytest session bootstrap for curl HTTP integration tests.
- Important symbols/configuration: fixtures `env_config`, `env`, `httpd`, `nghttpx`, `nghttpx_fwd`, `sshd`, autouse `server_reset`, report hook `pytest_report_header`.
- Dependencies: `pytest`, `testenv` package (`Env`, server wrappers), platform/build info file.
- Integration role: Owns lifecycle (setup/start/stop/reset) of shared servers and global skip gating.
- Risks: Shared session fixtures + mutable server config can cause inter-test coupling if reset logic misses edge cases.
- Study notes: `configures_httpd` / `configures_nghttpx` marker fixtures opt tests out of auto-reset to allow custom server config.

## FILE: `sources/base-system/curl/tests/http/requirements.txt`
- Purpose: Pins Python dependencies for reproducible test execution.
- Important symbols/configuration: exact versions of `cryptography`, `filelock`, `psutil`, `pytest`, `pytest-xdist`, `websockets`.
- Dependencies: Python packaging toolchain.
- Integration role: Stabilizes runtime behavior across CI/dev.
- Risks: Strict pins can age quickly; security or compatibility updates require manual refresh.
- Study notes: `pytest-xdist` implies intended parallel test support.

## FILE: `sources/base-system/curl/tests/http/scorecard.py`
- Purpose: CLI benchmark/scoring tool for curl HTTP protocol behavior/performance against local/remote servers.
- Important symbols/configuration: `Card` formatting/aggregation helpers; `ScoreRunner` run logic for handshakes/downloads/uploads/requests; `run_score`, `print_file`, `main` argparse.
- Dependencies: `testenv` (`Env`, `CurlClient`, `Httpd`, `NghttpxQuic`, `Caddy`, `Dante`, `RunProfile`), local test servers, curl features/libs.
- Integration role: Complements correctness tests with comparative performance telemetry and JSON/text reports.
- Risks: Timing-sensitive results; environment variance; large file generation; protocol/backend-specific flaky paths.
- Study notes: Supports protocol matrix (`h1/h2/h3`), proxy modes (`socks4/5`), parallel tuning, and `--limit-rate` validation-style scoring.

## FILE: `sources/base-system/curl/tests/http/test_01_basic.py`
- Purpose: Baseline protocol correctness tests (h1/h2/h3, headers, upgrades, large headers, method handling).
- Important symbols/configuration: `TestBasic`, extensive `pytest.mark.skipif`, `Env.http_protos()`, `CurlClient` checks for status/protocol/stats.
- Dependencies: `httpd`, optional `nghttpx`, curl SSL/h2/h3 features.
- Integration role: Foundational sanity suite before specialized scenarios.
- Risks: Version-gated server behavior (`httpd >= 2.4.64`) and protocol-specific error-code expectations can regress with backend changes.
- Study notes: Includes explicit tests for TE normalization and oversized-header failure modes (CURLE_HTTP2/CURLE_TOO_LARGE).

## FILE: `sources/base-system/curl/tests/http/test_02_download.py`
- Purpose: Broad download-path stress/feature coverage (serial, parallel, retries, early data, pause/resume, long URLs, compression).
- Important symbols/configuration: class fixture seeds varied file sizes + gzip bomb; heavy use of `LocalClient` helpers (`cli_hx_download`, etc.).
- Dependencies: `httpd`, `nghttpx`, optional local example clients, curl backend capabilities.
- Integration role: Main transfer-behavior regression net across protocol stacks.
- Risks: Many CI skips and backend-specific exceptions (mbedtls/quiche/wolfssl/gnutls) indicate flaky or platform-sensitive zones.
- Study notes: Valuable for connection reuse limits and edge-length URL behavior differences across h1/h2/h3.

## FILE: `sources/base-system/curl/tests/http/test_03_goaway.py`
- Purpose: Validate behavior when server reload/connection drain happens mid-transfer (GOAWAY/connection close handling).
- Important symbols/configuration: threaded long-running transfer + timed `httpd.reload()`.
- Dependencies: `httpd`, optional `nghttpx`, h2 support for first test.
- Integration role: Exercises reconnect/retry semantics under graceful server-side connection shutdown.
- Risks: Timing windows (`sleep`) can be brittle on slow/loaded systems.
- Study notes: H3 equivalent intentionally removed due to unreliable UDP/QUIC behavior in CI.

## FILE: `sources/base-system/curl/tests/http/test_04_stuttered.py`
- Purpose: Stress multiplexed transfer fairness/perf with tiny delayed chunks (“stuttered” responses).
- Important symbols/configuration: class-level skips for slow network/CI; helper `stats_spread`.
- Dependencies: `httpd`, `nghttpx`, multiplex protocols.
- Integration role: Detects scheduler/flow-control regressions under many interleaved small frames.
- Risks: Performance/timing variability; warning-based heuristics rather than strict upper bounds.
- Study notes: Warmup traffic intentionally primes Apache parallel-processing behavior before measured phase.

## FILE: `sources/base-system/curl/tests/http/test_05_errors.py`
- Purpose: Error-path validation (partial files, resets, retries, TLS shutdown anomalies, handshake EOF, downgrade behavior).
- Important symbols/configuration: suite-wide min `httpd` version gate; explicit acceptable exit-code sets.
- Dependencies: `httpd`, optional `nghttpx`, socket/threading for synthetic TLS EOF server.
- Integration role: Hardens failure semantics and retry policy correctness.
- Risks: Multiple acceptable exit codes per backend make assertions broad; can hide subtle regressions.
- Study notes: Good reference for expected curl codes in transport/protocol failure classes.

## FILE: `sources/base-system/curl/tests/http/test_06_eyeballs.py`
- Purpose: Happy-eyeballs, HTTP/3 fallback, Alt-Svc behavior, and timer-stat correctness tests.
- Important symbols/configuration: tests around `--http3-only`, `--http3`, Alt-Svc files, verbose trace pattern checks.
- Dependencies: h3-capable setup for many cases; async DNS + IPv6 for timer test.
- Integration role: Verifies protocol negotiation/fallback policy under partial failure.
- Risks: Network stack behavior differs by environment; some assertions branch for CI-specific unreachable handling.
- Study notes: Distinguishes strict-only (`--http3-only`) from fallback-permitting modes clearly.

## FILE: `sources/base-system/curl/tests/http/test_07_upload.py`
- Purpose: Upload-path coverage for POST/PUT/form, redirects, expect-100, pause/abort/disconnect, speed limits, early data.
- Important symbols/configuration: large fixture-generated payloads; helper validators (`check_download`, `check_downloads`); many local helper clients.
- Dependencies: `httpd`, optional `nghttpx`, curl protocol/backend features, local test binaries.
- Integration role: Primary regression suite for request-body sending state machines.
- Risks: High matrix complexity and backend-specific skips increase maintenance burden and flake risk.
- Study notes: Contains many issue-regression tests (`#10591`, `#11157`, `#15688`) useful for historical bug context.

## FILE: `sources/base-system/curl/tests/http/test_08_caddy.py`
- Purpose: Parallel/download/upload/early-data behavior validation against Caddy server.
- Important symbols/configuration: class fixture starts dedicated `Caddy`; local file corpus creation.
- Dependencies: Caddy binary/config support, SSL-capable curl, optional local clients.
- Integration role: Cross-server validation beyond Apache/nghttpx baseline.
- Risks: Early-data semantics differ by transport (explicitly expected for h3, not TCP), so assumptions are backend-specific.
- Study notes: Confirms protocol reuse/parallel expectations comparable to Apache tests.

## FILE: `sources/base-system/curl/tests/http/test_09_push.py`
- Purpose: Validate HTTP/2 Early Hints and server push interactions with Apache config.
- Important symbols/configuration: dynamic `httpd` config (`H2EarlyHints`, `H2PushResource`), `cli_h2_serverpush`.
- Dependencies: h2 curl support, configurable `httpd`, local push client binary.
- Integration role: Covers less-common h2 server-push signaling and client handling.
- Risks: Server-push ecosystems are declining; behavior may change or be disabled in future stacks.
- Study notes: Verifies both header-level 103 semantics and artifact presence from pushed resources.

## FILE: `sources/base-system/curl/tests/http/test_10_proxy.py`
- Purpose: Extensive proxy/proxytunnel matrix (HTTP/HTTPS proxy, h1/h2 tunnel, reuse rules, cipher-impact on reuse, IP-family handling).
- Important symbols/configuration: `get_tunnel_proto_used` trace parser; heavy `curl.get_proxy_args(...)` use.
- Dependencies: proxy-capable test env (`httpd`, `nghttpx_fwd`), SSL, debug/verbose curl for some checks.
- Integration role: Core validation of proxy transport and connection-cache policy.
- Risks: Large combinatorial matrix; backend/platform skip branches; trace-pattern dependence.
- Study notes: Useful map of when reuse is expected vs intentionally broken by TLS option differences.

## FILE: `sources/base-system/curl/tests/http/test_11_unix.py`
- Purpose: Unix domain socket behavior tests for HTTP/HTTPS/H3 and proxy-override semantics.
- Important symbols/configuration: `UDSFaker` minimal UNIX-socket HTTP responder; assertions on `remote_port/local_port == -1`.
- Dependencies: Unix sockets, `CurlClient`, local filesystem socket path.
- Integration role: Confirms non-TCP connect path stats and protocol error behavior.
- Risks: Unix-only assumptions; simplistic fake server may not cover nuanced HTTP semantics.
- Study notes: Demonstrates that proxy args should be ignored when `--unix-socket` is used.

## FILE: `sources/base-system/curl/tests/http/test_12_reuse.py`
- Purpose: Connection reuse behavior under server keep-alive constraints/timeouts.
- Important symbols/configuration: custom `httpd` config (`MaxKeepAliveRequests`, `KeepAliveTimeout`), request pacing via `--rate`.
- Dependencies: SSL curl, mutable `httpd` config.
- Integration role: Targeted reuse-policy regression checks for HTTP/1.1.
- Risks: Timing-dependent timeout test; behavior divergence explicitly version-gated for `httpd 2.5+`.
- Study notes: Good minimal suite for server-driven connection churn effects.

## FILE: `sources/base-system/curl/tests/http/test_13_proxy_auth.py`
- Purpose: Proxy authentication coverage (none/basic/negotiate; HTTP/HTTPS proxy; tunnel modes; mixed per-URL auth).
- Important symbols/configuration: `httpd.set_proxy_auth(True)`, tunnel proto trace parser, mixed `url_options` auth case.
- Dependencies: proxy setup completeness, optional SPNEGO, nghttpx for HTTPS-proxy paths.
- Integration role: Ensures proxy auth challenges and connection segregation behavior are correct.
- Risks: Feature-gated paths (SPNEGO, HTTPS-proxy, h2 tunnel) can be under-tested in minimal builds.
- Study notes: `test_13_10_tunnels_mixed_auth` is key for no-reuse across differing proxy credentials.

## FILE: `sources/base-system/curl/tests/http/test_14_auth.py`
- Purpose: End-server auth tests, mainly digest/basic with large credentials and protocol variations.
- Important symbols/configuration: restricted URLs `/restricted/digest/...`; large password scenarios up to 64KB.
- Dependencies: auth-configured `httpd`, digest feature in curl, h2/h3 support.
- Integration role: Validates auth header generation/handling and large-header boundary effects.
- Risks: Backend-specific large-request fragility (notably quiche/h3); expected failures vary by protocol.
- Study notes: Distinguishes digest (hash-based credential submission) from basic (raw credential header size pressure).

## FILE: `sources/base-system/curl/tests/http/test_15_tracing.py`
- Purpose: Validate debug trace formatting/filter controls.
- Important symbols/configuration: `--trace-config` combinations (`ids`, `time`, `all`, `-tcp`, `-time`) and regex checks.
- Dependencies: curl debug build; some cases require verbose strings.
- Integration role: Guards observability tooling relied on by other tests/debugging.
- Risks: Regex-coupled to exact trace format; format changes can break tests without runtime regressions.
- Study notes: Ensures category filtering actually suppresses/retains expected trace classes.

## FILE: `sources/base-system/curl/tests/http/test_16_info.py`
- Purpose: Validate curl per-transfer stats/info fields for download/upload/redirect/http scenarios.
- Important symbols/configuration: `check_stat`, `check_stat_positive`, timeline checks via `r.check_stats_timeline(idx)`.
- Dependencies: `httpd`, optional `nghttpx`, generated data files.
- Integration role: Verifies consistency and completeness of metrics surfaced to users/tools.
- Risks: Strict size expectations can be sensitive to server behavior changes (headers/body details).
- Study notes: Explicitly checks invariant `size_request >= size_upload` and protocol-dependent ports/IPs.

