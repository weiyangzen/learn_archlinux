# Research: sources/security/gnutls/tests/mini-dtls-hello-verify-48.c

Source group: `group-026699-9471084079e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/key-usage-rsa.c`
- **Purpose:** Verifies key-usage enforcement for RSA key exchange when a certificate is unsuitable for digital signatures.
- **Important symbols/config:** `server_check()`, `client_check()`, `cert_callback()`, `%DEBUG_ALLOW_KEY_USAGE_VIOLATIONS`, `HANDSHAKE_EXPECT(... GNUTLS_E_NO_CIPHER_SUITES / GNUTLS_E_KEY_USAGE_VIOLATION)`.
- **Dependencies/integration:** Uses `utils.h` + `eagain-common.h` in-memory transport helpers; embeds test CA/server cert+key; uses `gnutls_pcert`/`gnutls_privkey` APIs for callback credential path.
- **Risks/study notes:** Global cached key/cert (`g_pkey`, `g_pcert`) must be cleaned; tests both server-side and client-side failure perspectives to catch regression in validation path ordering.

### `sources/security/gnutls/tests/keylog-env.c`
- **Purpose:** Confirms `SSLKEYLOGFILE` env var causes key log output with expected labels per TLS version.
- **Important symbols/config:** `run(...)`, `search_for_str(...)`; TLS1.2 expects `CLIENT_RANDOM`; TLS1.3 expects traffic/exporter secrets and excludes `CLIENT_RANDOM`.
- **Dependencies/integration:** `cert-common.h` cert fixtures + `test_cli_serv()` from test infra; uses temp file helpers (`get_tmpname`), `truncate()` between runs.
- **Risks/study notes:** Relies on global keylog handle behavior (“checked once, file kept open”); platform env handling split (`setenv` vs `_putenv`).

### `sources/security/gnutls/tests/keylog-func.c`
- **Purpose:** Tests per-session keylog callback API (`gnutls_session_set_keylog_function`) and callback call order.
- **Important symbols/config:** `keylog_func()` validates exact TLS1.3 label sequence and call count (expected `5`); `run("NORMAL:-VERS-ALL:+VERS-TLS1.3", 5)`.
- **Dependencies/integration:** Fork + `socketpair` client/server harness; uses `cert-common.h` cert/key; skipped unless Linux+GCC.
- **Risks/study notes:** Order-sensitive assertion may fail if implementation changes emission ordering; callback state stored via `gnutls_session_set_ptr`.

### `sources/security/gnutls/tests/ktls.sh`
- **Purpose:** Wrapper to run `gnutls_ktls` under system-priority config enabling kTLS.
- **Important symbols/config:** Writes config `[global]\nktls = true`; exports `GNUTLS_SYSTEM_PRIORITY_FILE` and `GNUTLS_SYSTEM_PRIORITY_FAIL_ON_INVALID=1`.
- **Dependencies/integration:** Sources `scripts/common.sh`; OS gating via `HOST_OS`, module check (`/proc/modules`), `kernel_version_check`.
- **Risks/study notes:** Hard skip (`77`) on unsupported kernels/modules; Linux module probe line is brittle to module naming/availability.

### `sources/security/gnutls/tests/ktls_keyupdate.sh`
- **Purpose:** Runs key-update-specific kTLS executable under gated kernel support.
- **Important symbols/config:** Same config mechanism as `ktls.sh`; executes `ktls_keyupdate`.
- **Dependencies/integration:** `scripts/common.sh`; Linux requires kernel `>= 6.14`; FreeBSD always skipped (key update unsupported).
- **Risks/study notes:** Very strict kernel gating can cause expected skips across CI matrices.

### `sources/security/gnutls/tests/ktls_utils.h`
- **Purpose:** Shared helpers for kTLS tests: non-blocking sockets and loopback TCP connected pair creation.
- **Important symbols/config:** `set_nonblocking()`, `create_socket_pair()`.
- **Dependencies/integration:** POSIX sockets/fcntl; expects `fail()`, `strerror`, `errno`, `close` from including translation unit.
- **Risks/study notes:** `setsockopt(... SO_REUSEADDR ...)` sets `opt=0` (likely unintended no-op); `listener` not explicitly closed after accept success.

### `sources/security/gnutls/tests/logfile-option.sh`
- **Purpose:** Validates CLI `--logfile` redirects output from stdout for PSK and X.509 sessions.
- **Important symbols/config:** Uses `gnutls-serv`/`gnutls-cli`; checks for “Handshake was completed” in expected output target; `ATTIME_VALID` adjusts for `time_t` size.
- **Dependencies/integration:** `scripts/common.sh` server launcher helpers (`GETPORT`, `launch_server`, `wait_server`); test cert/key assets from `doc/credentials`.
- **Risks/study notes:** Extensive temp-file and process handling; failures can leave stale files if interrupted.

### `sources/security/gnutls/tests/long-crl.sh`
- **Purpose:** Regression test for decoding a large DER CRL and matching expected PEM output.
- **Important symbols/config:** `certtool --crl-info --inder`; `check_if_equal ... "^warning"` ignores warning lines.
- **Dependencies/integration:** `certtool` binary required; common shell helpers.
- **Risks/study notes:** Sensitive to certtool output formatting drift (beyond ignored warning prefix).

### `sources/security/gnutls/tests/long-session-id.c`
- **Purpose:** Fuzz-style robustness test against oversized/malformed TLS ServerHello session ID handling.
- **Important symbols/config:** Fake server writes crafted TLS bytes (`SessionID=0xfe` + extra data); client expects `GNUTLS_E_RECEIVED_ILLEGAL_PARAMETER`.
- **Dependencies/integration:** Local socketpair + fork harness; uses `gnutls_ecc_curve_get()` post-handshake attempt to detect memory corruption symptoms.
- **Risks/study notes:** Uses deliberate crash (`SIGSEGV`) on unexpected behavior; brittle but effective for memory-safety regressions.

### `sources/security/gnutls/tests/mini-alpn.c`
- **Purpose:** Tests ALPN negotiation and server-side selection correctness.
- **Important symbols/config:** `gnutls_alpn_set_protocols`, `gnutls_alpn_get_selected_protocol`; server expects first configured protocol.
- **Dependencies/integration:** ANON-ECDH TLS1.0 test profile; multi-run with protocol pairs (`h2/http1.1`, `spdy` combos).
- **Risks/study notes:** Requires `ENABLE_ALPN`; intentionally uses broad/legacy priority string for compatibility testing.

### `sources/security/gnutls/tests/mini-chain-unsorted.c`
- **Purpose:** Ensures unsorted cert chains imported via PEM are accepted/handled correctly (sorted internally).
- **Important symbols/config:** `server_cert_pem` concatenates chain out of order (comments `0/3/1/2`).
- **Dependencies/integration:** TLS1.0 + RSA minimal handshake between forked client/server.
- **Risks/study notes:** Success criterion is handshake completion; does not independently inspect internal chain order.

### `sources/security/gnutls/tests/mini-dtls-discard.c`
- **Purpose:** Verifies `gnutls_record_discard_queued()` behavior when DTLS send returns `EAGAIN`.
- **Important symbols/config:** Custom `push()` alternates `EAGAIN`; client discards queued first record (`TXT1`) and sends second (`TXT2`); server must receive only `TXT2`.
- **Dependencies/integration:** DTLS1.0 and DTLS1.2 runs, ANON-ECDH.
- **Risks/study notes:** Depends on deterministic push counter behavior; catches queue management regressions.

### `sources/security/gnutls/tests/mini-dtls-fork.c`
- **Purpose:** Checks DTLS record I/O safety when send/recv are split across processes after `fork()`.
- **Important symbols/config:** `do_fork_stuff()` vs `do_reflect_stuff()`; `run(0)` and `run(1)` swap which side forks for split operations.
- **Dependencies/integration:** ECDHE-ECDSA DTLS with embedded EC cert; fork/socketpair harness.
- **Risks/study notes:** Concurrency/process-shared state assumptions are tested indirectly; timing via `sec_sleep()`.

### `sources/security/gnutls/tests/mini-dtls-fragments.c`
- **Purpose:** Comprehensive DTLS fragmentation/reassembly robustness suite, including malicious cases for known bug classes.
- **Important symbols/config:** In-memory queues (`c2s/s2c`), crafted injectors: `client_push_inj0`, `client_push_split_hello`, `..._bad_seq`; targeted tests `test_malicious1816()` and `test_malicious1811()`.
- **Dependencies/integration:** Uses `cert-common.h`, custom transport callbacks, explicit DTLS record/header manipulation helpers (`write_u24`, `write_u48`, etc.).
- **Risks/study notes:** High-value security regression coverage; sequence/message-seq invariants are central and easy to break during refactors.

### `sources/security/gnutls/tests/mini-dtls-heartbeat.c`
- **Purpose:** Validates DTLS heartbeat ping/pong both server-initiated and client-initiated.
- **Important symbols/config:** `gnutls_heartbeat_enable`, `gnutls_heartbeat_ping(... WAIT)`, handles `GNUTLS_E_HEARTBEAT_PING_RECEIVED`.
- **Dependencies/integration:** Requires `ENABLE_HEARTBEAT`; ANON-ECDH DTLS1.0 profile.
- **Risks/study notes:** Exercises control-path integration with `gnutls_record_recv`; useful for heartbeat state machine regressions.

### `sources/security/gnutls/tests/mini-dtls-hello-verify-48.c`
- **Purpose:** Negative test for malformed/invalid DTLS HelloVerifyRequest cookie prestate values.
- **Important symbols/config:** Server sets nonzero `prestate.record_seq` and `hsk_write_seq` before `gnutls_dtls_cookie_send`; client handshake must fail.
- **Dependencies/integration:** Cookie APIs (`gnutls_dtls_cookie_verify/send`), recv-with-timeout helper.
- **Risks/study notes:** Ensures client rejects invalid hello-verify flow; failure semantics validated by “server eventually times out/terminates as expected”.

### `sources/security/gnutls/tests/mini-dtls-hello-verify.c`
- **Purpose:** Positive DTLS cookie exchange test (stateless anti-DoS hello verify flow).
- **Important symbols/config:** Loop on `gnutls_dtls_cookie_verify`; send cookie until valid; then `gnutls_dtls_prestate_set` and complete handshake.
- **Dependencies/integration:** ANON-ECDH DTLS, manual MSG_PEEK parsing approach.
- **Risks/study notes:** Cookie loop capped (`csend > 2` fails) to catch endless-challenge regressions.

### `sources/security/gnutls/tests/mini-dtls-large.c`
- **Purpose:** Checks DTLS large-packet boundaries, MTU behavior, and cork/uncork semantics.
- **Important symbols/config:** Expects `GNUTLS_E_LARGE_PACKET` when > data MTU; tests after `gnutls_dtls_set_mtu(MAX_MTU)`; exercises `gnutls_record_cork/uncork`.
- **Dependencies/integration:** DTLS + heartbeat enabled; ANON-ECDH.
- **Risks/study notes:** Validates fragmentation limits and buffering behavior; catches regressions in record sizing logic.

### `sources/security/gnutls/tests/mini-dtls-lowmtu.c`
- **Purpose:** Tests handshake/data behavior with very low server MTU (`104`).
- **Important symbols/config:** Server `gnutls_dtls_set_mtu(104)`; uses ECDHE-ECDSA/GCM priority macro `AES_GCM`.
- **Dependencies/integration:** Both anon and certificate creds attached; fork/socketpair harness.
- **Risks/study notes:** Mixed credential setup broadens negotiation surface; global `mtu` captured but not asserted.

### `sources/security/gnutls/tests/mini-dtls-mtu.c`
- **Purpose:** Ensures server respects configured MTU when emitting DTLS packets.
- **Important symbols/config:** `SERVER_MTU=500`; client custom `pull` fails if received datagram exceeds MTU.
- **Dependencies/integration:** ECDHE-ECDSA cert auth over DTLS1.2; uses `select`-based pull-timeout callback.
- **Risks/study notes:** Focused transport-level assertion; catches over-packing/multiple-record packetization bugs.

### `sources/security/gnutls/tests/mini-dtls-record-asym.c`
- **Purpose:** Tests DTLS handshake robustness under asymmetric MTU and optionally packed handshake-record send.
- **Important symbols/config:** Server MTU `400`; optional custom `push()` caches several handshake messages then sends combined buffer.
- **Dependencies/integration:** ECDHE-ECDSA DTLS1.2 with poll-based client wait for readable socket.
- **Risks/study notes:** Exercises retransmit/readiness edge paths; useful for packet coalescing regressions.

### `sources/security/gnutls/tests/mini-dtls-record.c`
- **Purpose:** Validates DTLS record-sequence handling under duplicates/reordering.
- **Important symbols/config:** `odd_push()` reorders/sends duplicates according to `msg_seq[]`; client uses `gnutls_record_recv_seq` and checks against `recv_msg_seq[]`.
- **Dependencies/integration:** ANON-ECDH DTLS1.0, heartbeat enabled.
- **Risks/study notes:** Strong ordering oracle; global arrays/state make logic sensitive but explicitly regression-focused.

### `sources/security/gnutls/tests/mini-dtls-srtp.c`
- **Purpose:** Tests DTLS-SRTP profile negotiation and key extraction consistency.
- **Important symbols/config:** `gnutls_srtp_set_profile_direct` with NULL and AES128 profiles; `gnutls_srtp_get_keys`.
- **Dependencies/integration:** Requires `ENABLE_DTLS_SRTP`; ANON-ECDH DTLS1.0 handshake.
- **Risks/study notes:** Mostly handshake/key-derivation smoke test; debug output can aid triage for profile/keying failures.

### `sources/security/gnutls/tests/mini-dtls0-9.c`
- **Purpose:** Validates DTLS 0.9 premaster-secret injection path (`gnutls_session_set_premaster`) for CBC and GCM.
- **Important symbols/config:** Static `master` and `sess_id`; `%COMPAT` priorities enabling DTLS0.9; two runs with `(AES_128_CBC,SHA1)` and `(AES_128_GCM,AEAD)`.
- **Dependencies/integration:** Certificate creds only; no certificate verification logic.
- **Risks/study notes:** Legacy-protocol path; high regression risk due rarity and special APIs.

### `sources/security/gnutls/tests/mini-eagain-dtls.c`
- **Purpose:** Nonblocking DTLS handshake/data transfer test under `EAGAIN` conditions.
- **Important symbols/config:** `GNUTLS_NONBLOCK`, macros from `eagain-common.h` (`HANDSHAKE`, `TRANSFER`), ANON-DH with imported PKCS#3 DH params.
- **Dependencies/integration:** Shared simulated transport buffers from `eagain-common.h`.
- **Risks/study notes:** Good for state-machine progress guarantees; depends on macro harness behavior.

### `sources/security/gnutls/tests/mini-emsgsize-dtls.c`
- **Purpose:** Tests DTLS behavior when transport push fails with `EMSGSIZE` for datagrams >300 bytes.
- **Important symbols/config:** Custom `client_push_300` / `server_push_300` set transport errno; `HANDSHAKE_DTLS` macro; enforces negotiated DTLS1.2.
- **Dependencies/integration:** `eagain-common.h` with `IGNORE_PUSH`; ANON-DH credentials.
- **Risks/study notes:** Covers PMTU/fragmentation error propagation; essential for UDP transport correctness.

### `sources/security/gnutls/tests/mini-global-load.c`
- **Purpose:** Ensures library remains usable without explicit `gnutls_global_init()`.
- **Important symbols/config:** `start(prio)` runs handshakes for TLS1.1/1.2/1.3/NORMAL; only sets log hooks globally.
- **Dependencies/integration:** Uses in-memory push/pull from `eagain-common.h`; cert auth only.
- **Risks/study notes:** Implicit-init behavior can vary by build/runtime; regression here indicates global init assumptions leaked into APIs.

### `sources/security/gnutls/tests/mini-key-material.c`
- **Purpose:** Verifies `gnutls_record_get_state()` key/IV/seq outputs match PRF-derived key block and sequence progression.
- **Important symbols/config:** TLS1.0 AES-128-CBC/SHA1 anon handshake; checks read/write seq starts at 1 then write seq increments after sends.
- **Dependencies/integration:** Uses `pkcs3` DH params from test utilities.
- **Risks/study notes:** Cryptographic state-layout assertions are strict and valuable; tightly bound to TLS1.0 key schedule semantics.

### `sources/security/gnutls/tests/mini-loss-time.c`
- **Purpose:** Measures DTLS handshake timeout behavior under intentional packet loss.
- **Important symbols/config:** Custom `push()` drops configured packet; tests both client-waiting and server-waiting modes; expected elapsed ~25–40s (with retries).
- **Dependencies/integration:** Uses datagram socketpair and DTLS timeout config (`1s` retransmit, `30/32s` max).
- **Risks/study notes:** Time-based assertions are flaky under heavy load; mitigated via retry loop.

### `sources/security/gnutls/tests/mini-overhead.c`
- **Purpose:** Verifies DTLS data MTU overhead calculations for selected cipher/MAC combos.
- **Important symbols/config:** Sets MTU `1500`, checks `MTU - gnutls_dtls_get_data_mtu(session)` equals expected overhead (e.g., CBC/SHA1=65, GCM=37).
- **Dependencies/integration:** Runs cert+anon-enabled sessions with multiple priority strings; FIPS mode skips some ciphers.
- **Risks/study notes:** Hardcoded overhead values may need updates if record framing changes.

### `sources/security/gnutls/tests/mini-record-2.c`
- **Purpose:** Stress-tests record layer send/recv sizes across many TLS cipher suites.
- **Important symbols/config:** Sends payload sizes `1..16383` plus `21056` (expects split/truncation behavior to `16384` for most); mirrored checks server/client.
- **Dependencies/integration:** Broad priority matrix includes TLS1.0/1.2/1.3 and AEAD/non-AEAD; FIPS-gated skips.
- **Risks/study notes:** Large matrix gives broad coverage but can hide suite-specific intermittent failures.

### `sources/security/gnutls/tests/mini-record-failure.c`
- **Purpose:** Confirms modified record packets are detected as decryption failures across suites.
- **Important symbols/config:** `client_push` flips byte near end of ciphertext when `modify=1`; server expects `GNUTLS_E_DECRYPTION_FAILED`.
- **Dependencies/integration:** Uses cert fixtures from `cert-common.h`; tests with and without `%NO_ETM`.
- **Risks/study notes:** In-place mutation of send buffer assumes mutability; high-value integrity regression test.

### `sources/security/gnutls/tests/mini-record-range.c`
- **Purpose:** Tests length-hiding range send API (`gnutls_record_send_range`).
- **Important symbols/config:** `range.low=1024`, `range.high=3072`; tracks actual bytes on wire via push hook and asserts `total >= high`.
- **Dependencies/integration:** Requires `gnutls_record_can_use_length_hiding(session)` true; runs for TLS1.2 CBC and TLS1.3 AEAD profiles.
- **Risks/study notes:** Feature availability dependent on negotiated ciphersuite; test fails fast if hidden-length unsupported.

### `sources/security/gnutls/tests/mini-record.c`
- **Purpose:** Robustness test for DTLS receiver against intentionally malformed/truncated record lengths.
- **Important symbols/config:** `push_crippled` rewrites DTLS record length field and transmits altered lengths (`to_send` increments 0..63).
- **Dependencies/integration:** DTLS over `SOCK_DGRAM`; cert+anon creds; multiple cipher priorities.
- **Risks/study notes:** Mutates outgoing record header directly; useful for parser hardening and timeout/closure behavior.

### `sources/security/gnutls/tests/mini-server-name.c`
- **Purpose:** Tests SNI set/get behavior, including empty names and embedded-NUL rejection.
- **Important symbols/config:** public `gnutls_server_name_set/get` and internal `_gnutls_server_name_set_raw`; expects `GNUTLS_E_RECEIVED_DISALLOWED_NAME` for embedded NUL.
- **Dependencies/integration:** Uses `cert-common.h` fixtures; runs under TLS1.2, TLS1.3, and NORMAL.
- **Risks/study notes:** Internal raw API use intentionally bypasses normal validation to test parser defenses on server side.

