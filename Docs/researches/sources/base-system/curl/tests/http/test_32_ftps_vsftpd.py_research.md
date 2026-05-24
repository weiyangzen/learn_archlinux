# Research: sources/base-system/curl/tests/http/test_32_ftps_vsftpd.py

Source group: `group-001389-cf583969dfd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/tests/http/test_17_ssl_use.py`
- **Purpose:** End-to-end TLS behavior validation for curl HTTP stack: session reuse, SNI/hostname handling, cert validation failures, cipher selection, min/max TLS negotiation, pinning, OCSP status, and CA path behavior across backends.
- **Important symbols/config:** `TLSDefs` version/arg maps; `gen_test_17_07_list()` and `gen_test_17_09_list()` cartesian parameter generators; heavy use of `--tls-max`, `--tls13-ciphers`, `--ciphers`, `--pinnedpubkey`, `--cert-status`, `--ssl-sessions`; env vars like `CURL_DEBUG`, `GNUTLS_SYSTEM_PRIORITY_FILE`.
- **Dependencies:** `CurlClient`, `LocalClient`, `Env`, `httpd`, `nghttpx`; backend gates via `env.curl_uses_lib(...)`; protocol matrices from `Env.http_protos()` and H3 support.
- **Integration role:** Serves as backend-compatibility contract for TLS semantics under curl’s HTTP transports (h1/h2/h3), with explicit exceptions for known library/version gaps.
- **Risks:** High conditional complexity by TLS backend/version may hide regressions; assertions rely on specific exit codes and trace text; reuse/resumption expectations differ by backend and can be flaky.
- **Study notes:** The core oracle logic is in `test_17_09_ssl_min_max` (effective min/max computation) and `test_17_07_ssl_ciphers` (cipher/protocol fallback expectations).

## `sources/base-system/curl/tests/http/test_18_methods.py`
- **Purpose:** Verify HTTP method behavior for `DELETE`, including a specific HTTP/2 framing edge case (`204` with delayed empty DATA frame).
- **Important symbols/config:** `test_18_01_delete`, `test_18_02_delete_h2_special`; URL knobs `chunks`, `chunk_size=0`, `chunk_delay=10ms`.
- **Dependencies:** `CurlClient`, `Env`, `httpd`, `nghttpx`; h2 availability via `Env.have_h2_curl()`.
- **Integration role:** Protects curl response parsing correctness for valid-but-unusual h2 server framing.
- **Risks:** Timing-sensitive h2 test can be CI-sensitive; narrow scope (only DELETE) may miss other method/frame interactions.
- **Study notes:** Use this file as a minimal pattern for method-specific protocol edge-case tests.

## `sources/base-system/curl/tests/http/test_19_shutdown.py`
- **Purpose:** Validate connection shutdown behavior, especially graceful shutdown vs TCP RST emission, across serial/parallel/event/multiplexed flows.
- **Important symbols/config:** Env vars `CURL_GRACEFUL_SHUTDOWN`, `CURL_FORBID_REUSE`, `CURL_DBG_SOCK_RBLOCK`, `CURL_DEBUG`; trace regex checks for `[SHUTDOWN]`; `with_tcpdump=True`.
- **Dependencies:** `CurlClient`, `LocalClient`, `Env`, `httpd`, `nghttpx`, `tcpdump` availability, debug/verbose curl builds.
- **Integration role:** Regression guard for libcurl connection lifecycle and event-loop cleanup behavior.
- **Risks:** Network/timing/tcpdump dependence can cause host-specific flakiness; relies on debug trace formats.
- **Study notes:** `test_19_02_check_shutdown` vs `test_19_01_check_tcp_rst` is the key A/B proving graceful shutdown effect.

## `sources/base-system/curl/tests/http/test_20_websockets.py`
- **Purpose:** Validate curl WebSocket protocol support: handshake, ping/pong size limits, frame size/chunking behavior, large-frame send/recv paths, and proxy tunneling behavior.
- **Important symbols/config:** Class fixture `ws_echo` boots `ws_echo_server.py` via `subprocess`; `alloc_ports_and_do`; env knobs `CURL_WS_CHUNK_SIZE`, `CURL_WS_CHUNK_EAGAIN`; local example clients `cli_ws_pingpong` and `cli_ws_data`.
- **Dependencies:** `CurlClient`, `LocalClient`, `Env`, `testenv.ports`; ws protocol support gate `Env.curl_has_protocol('ws')`.
- **Integration role:** Exercises both CLI and libcurl WS APIs under realistic framing and blocking simulations (issue-regression style).
- **Risks:** External subprocess lifecycle and readiness polling may race; depends on example binaries being built.
- **Study notes:** Model split (`-1` multi-perform vs `-2` ws send/recv API) is important for coverage breadth.

## `sources/base-system/curl/tests/http/test_21_resolve.py`
- **Purpose:** Stress asynchronous DNS resolution behavior, failure handling, threading limits, and custom DNS override integration.
- **Important symbols/config:** Fixtures for `Dnsd`; env vars `CURL_DBG_RESOLV_FAIL_DELAY`, `CURL_DBG_RESOLV_FAIL_IPV6`, `CURL_DBG_RESOLV_MAX_THREADS`, `CURL_DNS_SERVER`, `CURL_QUICK_EXIT`; `.invalid` domain strategy.
- **Dependencies:** `CurlClient`, `LocalClient`, `Dnsd`, `Env`; requires debug curl + `AsynchDNS`.
- **Integration role:** Validates resolver pipeline correctness under serial/parallel load and IPv4/IPv6 race/delay scenarios.
- **Risks:** Duration-based assertion (`timedelta`) can be timing-noisy; behavior differs by resolver implementation/threading support.
- **Study notes:** `test_21_05_resolv_single_thread` is the most explicit concurrency-behavior assertion.

## `sources/base-system/curl/tests/http/test_22_httpsrr.py`
- **Purpose:** Validate HTTPS RR (SVCB/HTTPS record) impact on protocol negotiation decisions.
- **Important symbols/config:** `dnsd.set_answers(..., https=[...])` ALPN hints; env vars `CURL_DNS_SERVER`, `CURL_DBG_AWAIT_HTTPSRR`, `CURL_QUICK_EXIT`, `CURL_DEBUG=dns,https-connect`; checks `stats[0]['http_version']`.
- **Dependencies:** `CurlClient`, `Dnsd`, `Env`, optional `nghttpx` for h3 scenarios.
- **Integration role:** Ensures DNS-provided ALPN preferences can override/default transport selection logic.
- **Risks:** Coupled to current “ignore no-default-alpn” behavior; protocol expectation may shift with future HTTPSRR implementation changes.
- **Study notes:** Compare tests 22_02/22_03/22_04 to understand precedence between CLI options, RR target matching, and ALPN hints.

## `sources/base-system/curl/tests/http/test_30_vsftpd.py`
- **Purpose:** FTP (plaintext) interoperability suite against `vsftpd`: list/download/upload, serial vs parallel, active mode, ASCII mode, non-existent path handling, and shutdown packet hygiene.
- **Important symbols/config:** `VsFTPD` fixture lifecycle; helpers `check_downloads`, `check_upload`; options `--parallel`, `--ftp-port`, `--use-ascii`, tcpdump checks for RST absence on data ports.
- **Dependencies:** `CurlClient`, `LocalClient`, `VsFTPD`, `Env`, filesystem diffing (`filecmp`, `difflib`).
- **Integration role:** Baseline FTP transport correctness and behavior under common operation modes.
- **Risks:** Server behavior assumptions (control-channel closure style) are implementation-specific; large file tests may be slow/resource-sensitive.
- **Study notes:** The `total_connects` assertions encode expected control-connection reuse semantics.

## `sources/base-system/curl/tests/http/test_31_vsftpds.py`
- **Purpose:** FTP over explicit TLS (`ftp://` + AUTH TLS path via helper methods) against `vsftpd` with SSL enabled.
- **Important symbols/config:** Class static `SUPPORTS_SSL` memoizes SSL capability; `curl.ftp_ssl_get`/`curl.ftp_ssl_upload`; includes ASCII upload size-conversion assertion.
- **Dependencies:** Same as FTP suite plus SSL-capable `VsFTPD(with_ssl=True)`; debug/tcpdump for shutdown tests.
- **Integration role:** Confirms FTPS explicit-TLS behavior matches plaintext FTP functional expectations.
- **Risks:** Conditional skip state (`SUPPORTS_SSL`) can hide intermittent startup issues across runs; protocol numbering in test names includes duplicate numeric labels (organizational, not functional).
- **Study notes:** Compare with test_30 to isolate TLS-specific behavior deltas.

## `sources/base-system/curl/tests/http/test_32_ftps_vsftpd.py`
- **Purpose:** FTPS implicit TLS (`ftps://`) interoperability with `vsftpd`, mirroring test_31 coverage plus ftps/ftp compatibility reuse case.
- **Important symbols/config:** `VsFTPD(with_ssl=True, ssl_implicit=True)`; `test_32_03b_ftp_compat_ftps` checks connection reuse across `ftps://` then `ftp://`.
- **Dependencies:** `CurlClient`, `LocalClient`, `VsFTPD`, `Env`, tcpdump/debug gates.
- **Integration role:** Validates implicit-TLS codepath and compatibility/reuse semantics between ftp/ftps URL schemes.
- **Risks:** Reuse expectation across schemes is subtle and may vary with backend/policy changes; same timing/network fragility as other FTP shutdown tests.
- **Study notes:** `test_32_03b` is the unique behavioral addition versus test_31.

## `sources/base-system/curl/tests/http/test_40_socks.py`
- **Purpose:** Verify SOCKS4/SOCKS5 proxying for HTTP/HTTPS transfer paths, including serial download/upload workloads.
- **Important symbols/config:** `Dante` fixture; `socks_args=[--socks4|--socks5 127.0.0.1:port]`; h3 over SOCKS expected failure (`exit_code == 3`).
- **Dependencies:** `CurlClient`, `Dante`, `Env`, `httpd`; protocol sets from `Env.http_protos()` and `Env.http_h1_h2_protos()`.
- **Integration role:** Regression guard for proxy handshake/routing correctness and large payload handling through SOCKS.
- **Risks:** Proxy startup and network path variability; explicit h3 failure expectation may need updates if support expands.
- **Study notes:** Upload test validates body integrity by comparing echoed server response to source file content.

## `sources/base-system/curl/tests/http/test_50_scp.py`
- **Purpose:** SCP protocol auth and transfer validation: host verification policies, user auth failure, serial/parallel DL/UL, and content integrity checks.
- **Important symbols/config:** Uses `--knownhosts` vs `--insecure`, keypair args `--pubkey/--key`, and user identity `--user ${USER}:`; expects exit codes 60 and 67 for verification/login failures.
- **Dependencies:** `CurlClient`, `Sshd`, `Env`; protocol support gates for `scp` and sshd presence.
- **Integration role:** Covers libcurl SSH transport behavior for SCP path.
- **Risks:** Depends on local SSH key/test-account setup and host key fixtures; parallel path uses shared auth material and may expose race issues.
- **Study notes:** Integrity helpers (`check_downloads`, `check_upload`) are reused pattern across file-transfer suites.

## `sources/base-system/curl/tests/http/test_51_sftp.py`
- **Purpose:** SFTP analog of SCP suite: host verification, auth failure, serial/parallel DL/UL, integrity checks.
- **Important symbols/config:** Same SSH credential/known-host options and exit-code expectations as SCP; protocol gate is `sftp`.
- **Dependencies:** `CurlClient`, `Sshd`, `Env`; requires SFTP server support.
- **Integration role:** Validates SFTP-specific path while keeping auth and transfer contract consistent with SCP tests.
- **Risks:** Same environment/keying sensitivity as SCP; minor typo in skip reason (`sfto`) is harmless but indicates low-priority maintenance debt.
- **Study notes:** Best read side-by-side with test_50 to spot protocol-level differences versus shared SSH plumbing.

