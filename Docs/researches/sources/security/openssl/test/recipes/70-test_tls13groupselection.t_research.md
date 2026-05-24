# Research: sources/security/openssl/test/recipes/70-test_tls13groupselection.t

Source group: `group-027123-7d16fdab1f5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/70-test_expected_rpk.t`
- **Purpose:** Validates mutual TLS with expected raw public keys (RPK) for both TLS 1.2 and 1.3.
- **Important symbols/config:** `OPENSSL_MODULES`, `TLSProxy::Proxy`, client/server flags `-enable_*_rpk` and `-expected-rpks`, per-version SKIP blocks.
- **Dependencies:** `OpenSSL::Test`, `OpenSSL::Test::Utils`, `TLSProxy::Proxy`, `apps/server.pem`.
- **Integration role:** Regression guard for RPK verification-path behavior in both protocol versions.
- **Risks/study notes:** Uses `server.pem` as expected RPK input; correctness depends on TLSProxy semantics and feature gates (`module`, `sock`, `tls1_2`, `tls1_3`).

### `sources/security/openssl/test/recipes/70-test_key_share.t`
- **Purpose:** Exhaustive TLS 1.3 key_share negative/edge-case test matrix (25 tests).
- **Important symbols/config:** Large `testtype` enum, `direction`, `modify_key_shares_filter`, constants for groups (`X25519`, `P_256`, `FFDHE*`), crafted `pack`ed extensions.
- **Dependencies:** TLSProxy message mutation APIs, protocol feature checks (`tls1_3`, `ec`, `dh`, `ecx`, optionally `tls1_2`).
- **Integration role:** Core parser/validation robustness coverage for ClientHello/ServerHello/HRR key_share handling.
- **Risks/study notes:** Brittle to handshake ordering and default group assumptions; intentionally malformed binary payloads are high-value for parser hardening.

### `sources/security/openssl/test/recipes/70-test_npn.t`
- **Purpose:** Confirms client-side empty Next Protocol Negotiation message is tolerated in TLS 1.2.
- **Important symbols/config:** `npn_filter`, `MT_NEXT_PROTO`, `-nextprotoneg`, `-no_tls1_3`, `npnseen`.
- **Dependencies:** NPN-enabled build (`nextprotoneg`), TLSProxy.
- **Integration role:** Compatibility regression for legacy NPN edge behavior.
- **Risks/study notes:** Leans on TLSProxy repack quirk to generate empty NPN message.

### `sources/security/openssl/test/recipes/70-test_packet.t`
- **Purpose:** Thin harness wrapper for `packettest`.
- **Important symbols/config:** `simple_test("test_packet", "packettest")`.
- **Dependencies:** `OpenSSL::Test::Simple`.
- **Integration role:** Ensures packet utility tests are included in recipe runner.
- **Risks/study notes:** No local mutation logic; failures map to underlying C test.

### `sources/security/openssl/test/recipes/70-test_quic_cfq.t`
- **Purpose:** Runs `quic_cfq_test`.
- **Important symbols/config:** Skip on `disabled('quic')`.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** Recipe-level entry for QUIC CFQ component tests.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_quic_fc.t`
- **Purpose:** Runs `quic_fc_test`.
- **Important symbols/config:** QUIC feature gate.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** Flow-control component regression entrypoint.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_quic_fifd.t`
- **Purpose:** Runs `quic_fifd_test`.
- **Important symbols/config:** QUIC feature gate.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** FIFO/FD-related QUIC internals coverage hook.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_quic_lcidm.t`
- **Purpose:** Runs `quic_lcidm_test`.
- **Important symbols/config:** QUIC feature gate.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** Local CID manager test entrypoint.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_quic_multistream.t`
- **Purpose:** Runs multistream QUIC test plus optional qlog verification subtest.
- **Important symbols/config:** `QLOGDIR`, `OSSL_QFILTER`, `OSSL_RUN_CI_TESTS`, `verify-qlog.py`.
- **Dependencies:** QUIC; optional qlog and Python3.
- **Integration role:** Functional multi-stream behavior and trace-format validation in CI mode.
- **Risks/study notes:** Extra assertions are conditional; qlog checks can be skipped outside CI.

### `sources/security/openssl/test/recipes/70-test_quic_qlog.t`
- **Purpose:** Runs `quic_qlog_test`.
- **Important symbols/config:** gate on `disabled('qlog')`.
- **Dependencies:** qlog support.
- **Integration role:** Basic qlog subsystem sanity entrypoint.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_quic_radix.t`
- **Purpose:** Runs `quic_radix_test` with cert/key paths.
- **Important symbols/config:** passes `servercert.pem` + `serverkey.pem`.
- **Dependencies:** QUIC and test cert assets.
- **Integration role:** QUIC radix-structure test harness.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_quic_rcidm.t`
- **Purpose:** Runs `quic_rcidm_test`.
- **Important symbols/config:** QUIC feature gate.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** Remote CID manager entrypoint.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_quic_record.t`
- **Purpose:** Runs `quic_record_test`.
- **Important symbols/config:** skips in fuzz builds (`-DFUZZING_BUILD_MODE...` / `enable-fuzz-afl`).
- **Dependencies:** QUIC; non-fuzz config.
- **Integration role:** Record-layer behavior verification for QUIC stack.
- **Risks/study notes:** Explicitly excluded in fuzz configs.

### `sources/security/openssl/test/recipes/70-test_quic_srtm.t`
- **Purpose:** Runs `quic_srtm_test`.
- **Important symbols/config:** QUIC gate.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** SRT manager tests hook.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_quic_stream.t`
- **Purpose:** Runs `quic_stream_test`.
- **Important symbols/config:** QUIC gate.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** Stream API/internals sanity.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_quic_tserver.t`
- **Purpose:** Runs `quic_tserver_test` with test certs.
- **Important symbols/config:** cert/key args via `srctop_file`.
- **Dependencies:** QUIC + cert files.
- **Integration role:** Test server component integration.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_quic_txp.t`
- **Purpose:** Runs `quic_txp_test`.
- **Important symbols/config:** QUIC gate.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** TX packetization component entrypoint.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_quic_txpim.t`
- **Purpose:** Runs `quic_txpim_test`.
- **Important symbols/config:** QUIC gate.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** TXP intermediate module coverage.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_quic_wire.t`
- **Purpose:** Runs `quic_wire_test`.
- **Important symbols/config:** QUIC gate.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** Wire encoding/decoding regression hook.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_recordlen.t`
- **Purpose:** Runs `recordlentest` for TLS record length behavior.
- **Important symbols/config:** skips if all TLS protocols disabled.
- **Dependencies:** TLS support + `apps/server.pem`.
- **Integration role:** Low-level record size boundary validation.
- **Risks/study notes:** Wrapper around C test with cert inputs.

### `sources/security/openssl/test/recipes/70-test_renegotiation.t`
- **Purpose:** Validates renegotiation behavior and safeguards across TLS<=1.2 (plus RI/SCSV checks including TLS1.3 expectations).
- **Important symbols/config:** filters `reneg_scsv_filter`, `reneg_ext_filter`, `sigalgs_filter`; helper `success_or_closenotify`; 9 targeted tests incl. CVE-2021-3449 scenario.
- **Dependencies:** TLSProxy, protocol feature gates, `List::Util::first`.
- **Integration role:** Security-sensitive renegotiation compliance/regression suite.
- **Risks/study notes:** Mixes protocol-version logic and legacy behavior; sensitive to alert/closure semantics.

### `sources/security/openssl/test/recipes/70-test_servername.t`
- **Purpose:** Runs `servername_test` with cert pair.
- **Important symbols/config:** skip if no TLS protocols.
- **Dependencies:** `OpenSSL::Test::Simple`, TLS support.
- **Integration role:** SNI-related binary test integration.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_sslcbcpadding.t`
- **Purpose:** Tests acceptance of maximal CBC padding and rejection of malformed padding bytes in TLS1.2.
- **Important symbols/config:** `add_maximal_padding_filter`, `@test_offsets`, manual record construction with explicit IV/MAC/padding.
- **Dependencies:** TLSProxy record API, TLS1.2.
- **Integration role:** CBC padding-oracle hardening regression coverage.
- **Risks/study notes:** Assumes block size/MAC len constants (AES/SHA1); intentionally synthetic record crafting.

### `sources/security/openssl/test/recipes/70-test_sslcertstatus.t`
- **Purpose:** Checks that omitting `CertificateStatus` message can still be valid despite `status_request` signaling.
- **Important symbols/config:** `certstatus_filter` injects `EXT_STATUS_REQUEST` into ServerHello.
- **Dependencies:** OCSP + TLSProxy.
- **Integration role:** OCSP stapling protocol nuance regression.
- **Risks/study notes:** Focused on TLS<=1.2 style flow (`-no_tls1_3` on client).

### `sources/security/openssl/test/recipes/70-test_sslextension.t`
- **Purpose:** Validates extension handling correctness: duplicate extension rejection, unsolicited extension handling, zero-length extension block, TLS1.3/<=1.2 differences.
- **Important symbols/config:** multiple filters (`inject_duplicate_*`, `inject_unsolicited_extension`, `extension_filter`, `inject_cryptopro_extension`), `testtype` enum.
- **Dependencies:** TLSProxy, feature gates (`ct`, `ec`, `tls1_3`).
- **Integration role:** Parser and extension-policy hardening tests.
- **Risks/study notes:** Relies on flight/message indexing; typo-like state var (`sent_unsolisited_extension`) is internal but consistent.

### `sources/security/openssl/test/recipes/70-test_sslkeylogfile.t`
- **Purpose:** Verifies `SSLKEYLOGFILE` output matches `-keylogfile` output; checks Linux file mode `0600`.
- **Important symbols/config:** `IPC::Open3`, starts `s_server`/`s_client`, parses dynamic accept port, compares via `diff -I '^#.*$'`.
- **Dependencies:** `sslkeylog` feature; wrapper script `util/wrap.pl`; Linux-specific permission assertion.
- **Integration role:** Operational tooling/security behavior test for key logging.
- **Risks/study notes:** Process/pipe parsing can be timing-fragile; assumes expected server banner format.

### `sources/security/openssl/test/recipes/70-test_sslmessages.t`
- **Purpose:** Checks handshake message and extension presence for TLS<=1.2 scenarios across many handshake variants.
- **Important symbols/config:** shared `checkhandshake`, populated global `@handmessages` and `@extensions`, 21 tests incl. OCSP/ALPN/SCT/NPN/SRP/reneg.
- **Dependencies:** TLSProxy, `checkhandshake.pm`, feature gates.
- **Integration role:** Broad protocol conformance matrix for legacy TLS handshake traces.
- **Risks/study notes:** Heavily coupled to expected message ordering and extension bitmasks.

### `sources/security/openssl/test/recipes/70-test_sslrecords.t`
- **Purpose:** Extensive TLS/DTLS record-layer robustness suite (34 tests).
- **Important symbols/config:** filters for empty records, fragmented alerts, unknown record type, version tampering, TLS1.3 record-boundary/keyupdate misuse, DTLS empty app data.
- **Dependencies:** TLSProxy + `TLSProxy::Record`, protocol gates (`tls1_2`, `dtls1_2`, `tls1_3`, `ec`).
- **Integration role:** Critical low-level record parser/state machine defense regression coverage.
- **Risks/study notes:** Complex multi-mode logic; operator precedence in one `ok(...)` message concatenation is subtle and easy to misread.

### `sources/security/openssl/test/recipes/70-test_sslsessiontick.t`
- **Purpose:** Validates TLS<=1.2 session ticket extension/message semantics and resumption behavior.
- **Important symbols/config:** flags trackers (`chellotickext`, `shellotickext`, `ticketseen`, `fullhand`), filters for empty ticket injection and inconsistent server behavior.
- **Dependencies:** TLSProxy, temp session files.
- **Integration role:** Ticket negotiation/resumption consistency regression tests.
- **Risks/study notes:** Some manipulations assume ServerHello occupies exactly one record.

### `sources/security/openssl/test/recipes/70-test_sslsigalgs.t`
- **Purpose:** Large signature_algorithms/signature_algorithms_cert test matrix across TLS1.2/1.3.
- **Important symbols/config:** many `testtype`s, `modify_sigalgs_filter`, `modify_sigalgs_cert_filter`, `modify_cert_verify_sigalg`, `inject_unrecognized_sigalg`, randomized-case helper `randcase`.
- **Dependencies:** TLSProxy, feature gates (`ec`, `dh`, `ml-dsa`, `dsa`, TLS versions).
- **Integration role:** Signature negotiation correctness and downgrade/compatibility coverage, including ML-DSA and unrecognized values.
- **Risks/study notes:** Heavy binary extension crafting; cipher/security-level interactions are central to expected outcomes.

### `sources/security/openssl/test/recipes/70-test_sslsignature.t`
- **Purpose:** Corrupts signature-bearing handshake messages to ensure verification failures are enforced.
- **Important symbols/config:** `signature_filter`, test modes for server/client CertVerify and TLS1.2 ServerKeyExchange.
- **Dependencies:** TLSProxy; TLS feature availability.
- **Integration role:** Signature integrity enforcement regression.
- **Risks/study notes:** One TLS1.3 client-cert test intentionally commented due to known closure-semantics issue in `s_server`/TLSProxy.

### `sources/security/openssl/test/recipes/70-test_sslskewith0p.t`
- **Purpose:** Ensures invalid DH params (`p=0`) in ServerKeyExchange are rejected.
- **Important symbols/config:** `ske_0_p_filter`, anonymous DH cipher `ADH-AES128-SHA:@SECLEVEL=0`.
- **Dependencies:** DH support + TLSProxy.
- **Integration role:** Defensive parameter validation test for legacy DH handshake.
- **Risks/study notes:** Requires weak/legacy cipher setup to reach target path.

### `sources/security/openssl/test/recipes/70-test_sslversions.t`
- **Purpose:** Tests TLS1.3 `supported_versions` extension edge/error handling and fallback behavior.
- **Important symbols/config:** `testtype` enum; `modify_supported_versions_filter`; explicit checks of selected record version and `is_tls13()`.
- **Dependencies:** TLS1.1/1.2/1.3 all enabled + TLSProxy.
- **Integration role:** Version-negotiation correctness and malformed-extension handling.
- **Risks/study notes:** Alters ServerRandom to bypass downgrade sentinel effects for controlled testing.

### `sources/security/openssl/test/recipes/70-test_sslvertol.t`
- **Purpose:** Tests legacy ClientHello version tolerance without `supported_versions`.
- **Important symbols/config:** dynamic enabled-version list, `tls_version_below`, `vers_tolerance_filter`.
- **Dependencies:** TLSProxy and available protocol introspection.
- **Integration role:** Backward-compatible version negotiation behavior checks.
- **Risks/study notes:** Behavior depends on build-time enabled protocol set.

### `sources/security/openssl/test/recipes/70-test_tls13alerts.t`
- **Purpose:** Ensures server handles an unexpected unencrypted alert during TLS1.3 flow.
- **Important symbols/config:** `alert_filter` mutates Session ID length in flight 1 to trigger path.
- **Dependencies:** TLS1.3 + TLSProxy.
- **Integration role:** TLS1.3 alert-path robustness.
- **Risks/study notes:** Very targeted mutation; assumes specific message index.

### `sources/security/openssl/test/recipes/70-test_tls13certcomp.t`
- **Purpose:** TLS1.3 certificate compression handshake/extension matrix, including malformed `CompressedCertificate` length rejection.
- **Important symbols/config:** extensive `@handmessages/@extensions`; tests directional tx/rx cert-comp settings and client auth combos; `excessive_uncompressed_len_filter`.
- **Dependencies:** TLS1.3, EC, compression plus at least one algorithm (`brotli`/`zlib`/`zstd`), TLSProxy/checkhandshake.
- **Integration role:** Main protocol-level cert-compression conformance suite.
- **Risks/study notes:** High dependence on exact handshake structure and extension bitmasks.

### `sources/security/openssl/test/recipes/70-test_tls13cookie.t`
- **Purpose:** Validates HRR cookie insertion/echo and rejection of empty cookies.
- **Important symbols/config:** `COOKIE_*` modes, `cookie_filter`, key-share manipulations, `cookieseen`/`fatal_alert`.
- **Dependencies:** TLS1.3 + group support (`ec`/`dh`, optionally `ecx`).
- **Integration role:** HRR cookie compliance and decode-error path testing.
- **Risks/study notes:** Uses flight-number-sensitive logic and direct extension byte comparisons.

### `sources/security/openssl/test/recipes/70-test_tls13downgrade.t`
- **Purpose:** Tests downgrade sentinel handling and fallback behavior across TLS1.3/1.2/1.1.
- **Important symbols/config:** `DOWNGRADE_*` modes, `downgrade_filter`, `is_illegal_parameter_client_alert`.
- **Dependencies:** TLS1.3+1.2 (and optional 1.1) with TLSProxy.
- **Integration role:** Anti-downgrade security regression suite.
- **Risks/study notes:** Distinguishes genuine downgrade from protocol “holes” (disabled middle versions).

### `sources/security/openssl/test/recipes/70-test_tls13groupselection.t`
- **Purpose:** Wrapper for `tls13groupselection_test`.
- **Important symbols/config:** requires `tls1_3` and `ecx`.
- **Dependencies:** corresponding C test binary + certs.
- **Integration role:** Group-selection-specific TLS1.3 test hook.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_tls13hrr.t`
- **Purpose:** HRR-focused TLS1.3 negative tests (cipher changes, duplicate HRR, invalid groups, missing extensions).
- **Important symbols/config:** `hrr_filter`, `CHANGE_*`/`DUPLICATE_HRR` modes, alert checks for `unexpected_message`/`missing_extension`.
- **Dependencies:** TLS1.3 + TLSProxy.
- **Integration role:** HRR protocol invariants and client/server strictness regression.
- **Risks/study notes:** Heavily index/flight dependent; subtle record insertion logic for duplicate HRR.

### `sources/security/openssl/test/recipes/70-test_tls13kexmodes.t`
- **Purpose:** Tests `psk_kex_modes` semantics during TLS1.3 resumption and HRR combinations.
- **Important symbols/config:** `modify_kex_modes_filter`, mode enum (`DELETE_EXTENSION`, `EMPTY_EXTENSION`, etc.), checkhandshake masks.
- **Dependencies:** TLS1.3 + EC + TLSProxy/checkhandshake.
- **Integration role:** PSK/DHE mode negotiation correctness across resume/full/HRR flows.
- **Risks/study notes:** Session-file driven; outcomes depend on server flags like `-allow_no_dhe_kex` and preference settings.

### `sources/security/openssl/test/recipes/70-test_tls13messages.t`
- **Purpose:** Comprehensive TLS1.3 handshake message/extension matrix (default, resume, OCSP/client-auth, SNI/ALPN/SCT, HRR).
- **Important symbols/config:** large shared `@handmessages/@extensions` expectations; 17 tests via `checkhandshake`.
- **Dependencies:** TLS1.3 + EC + TLSProxy/checkhandshake + optional CT/OCSP.
- **Integration role:** Canonical TLS1.3 handshake trace conformance suite.
- **Risks/study notes:** Central regression surface; easy to break with intentional protocol evolution.

### `sources/security/openssl/test/recipes/70-test_tls13psk.t`
- **Purpose:** TLS1.3 PSK edge/failure scenarios beyond baseline PSK tests.
- **Important symbols/config:** `modify_psk_filter`, `remove_sig_algs_filter`, test modes for PSK ordering, second-CH behavior, too many PSKs.
- **Dependencies:** TLS1.3 + TLSProxy; session files; secondary no-cert proxy for PSK-only server path.
- **Integration role:** PSK binder/extension semantics and fallback behavior hardening.
- **Risks/study notes:** Some tests force early failure intentionally; second-ClientHello checks are structurally brittle.

### `sources/security/openssl/test/recipes/70-test_tls13ticket.t`
- **Purpose:** Wrapper for `tls13ticket_test`.
- **Important symbols/config:** requires `tls1_3`, `tls1_2`, `ecx`.
- **Dependencies:** test binary + certs.
- **Integration role:** Ticket behavior test entrypoint for TLS1.3.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_tlsextms.t`
- **Purpose:** Extended Master Secret (EMS) behavior tests across full/resumed handshakes and inconsistent extension cases.
- **Important symbols/config:** `extms_filter`, toggles `setrmextms`, state checks in `checkmessages`.
- **Dependencies:** TLS<=1.2 paths primarily (plus TLS1.3 sanity check), TLSProxy.
- **Integration role:** EMS compliance and resumption safety regression coverage.
- **Risks/study notes:** Relies on message-presence heuristics (`CLIENT_KEY_EXCHANGE` => full handshake).

### `sources/security/openssl/test/recipes/70-test_verify_extra.t`
- **Purpose:** Wrapper for `verify_extra_test`.
- **Important symbols/config:** passes `test/certs` directory.
- **Dependencies:** `OpenSSL::Test`.
- **Integration role:** Certificate verification extra-case test hook.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/70-test_wpacket.t`
- **Purpose:** Runs `wpackettest`; skips specific MSWin32/shared combination.
- **Important symbols/config:** conditional skip on Windows if not `disabled("shared")`.
- **Dependencies:** platform/build config.
- **Integration role:** WPACKET utility regression entrypoint.
- **Risks/study notes:** Platform-conditional behavior.

### `sources/security/openssl/test/recipes/71-test_ssl_ctx.t`
- **Purpose:** Wrapper for `ssl_ctx_test`.
- **Important symbols/config:** simple one-test plan.
- **Dependencies:** `OpenSSL::Test`.
- **Integration role:** SSL context API internals coverage hook.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/75-test_json_enc.t`
- **Purpose:** Runs `json_test` for JSON encoder used by qlog paths.
- **Important symbols/config:** skip if `disabled('qlog')`.
- **Dependencies:** qlog-enabled build.
- **Integration role:** Encoder correctness gate tied to QUIC logging support.
- **Risks/study notes:** Feature-coupled wrapper.

### `sources/security/openssl/test/recipes/75-test_quic_ackm.t`
- **Purpose:** Runs `quic_ackm_test`.
- **Important symbols/config:** QUIC gate.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** ACK manager regression hook.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/75-test_quic_cc.t`
- **Purpose:** Runs `quic_cc_test`.
- **Important symbols/config:** QUIC gate.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** Congestion control test entrypoint.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/75-test_quic_srt_gen.t`
- **Purpose:** Runs `quic_srt_gen_test`.
- **Important symbols/config:** QUIC gate.
- **Dependencies:** QUIC-enabled build.
- **Integration role:** SRT generation component coverage.
- **Risks/study notes:** Wrapper only.

### `sources/security/openssl/test/recipes/75-test_quicapi.t`
- **Purpose:** High-level QUIC API test with trace comparisons; runs default and optional FIPS variants.
- **Important symbols/config:** skips for no-QUIC, fuzz, no-ECH; `no_fips` logic; uses config files and trace data dir.
- **Dependencies:** QUIC, ECH, optional FIPS provider setup.
- **Integration role:** End-to-end QUIC API conformance + provider-profile validation.
- **Risks/study notes:** Many build-mode dependent skips; trace expectations sensitive to extension ordering.

### `sources/security/openssl/test/recipes/79-test_http.t`
- **Purpose:** Tests HTTP support plus OCSP server auto-port reporting format.
- **Important symbols/config:** in-test `openssl ocsp -index any -port 0` output regex (`ACCEPT ... PID=...`), then runs `http_test`.
- **Dependencies:** `http`, `sock`, `ocsp` features; CA cert asset.
- **Integration role:** CLI/HTTP utility behavior validation.
- **Risks/study notes:** Regex/output-format dependence can make this fragile across CLI output changes.

### `sources/security/openssl/test/recipes/80-test_ca.t`
- **Purpose:** Broad CA workflow integration test (`CA.pl`, signing, verify, precert, SM2, v3 extension checks, CRL generation date controls).
- **Important symbols/config:** environment `OPENSSL`, `OPENSSL_CONFIG`; helper subs (`yes`, `crl_field`, `human_time`, `rfc5280_time`); many revoke subtests with time formats.
- **Dependencies:** `CA.pl`, cert fixtures, optional `ct` and `sm2`, `Time::Local`.
- **Integration role:** End-to-end CA command behavior and CRL timestamp handling regression suite.
- **Risks/study notes:** Time-sensitive and Perl-version-sensitive (Y2038 handling); interactive signing emulated via repeated `"y"` pipe input.

### `sources/security/openssl/test/recipes/80-test_ca_internals.t`
- **Purpose:** Tests `ca_internals_test` command behavior for `do_updatedb` across boundary dates and unsupported command handling.
- **Important symbols/config:** table-driven `@updatedb_tests` with expected expired serials and 64-bit-time requirements; output parsing for `*=Expired`.
- **Dependencies:** `ca_internals_test`, `index.txt` fixture copies.
- **Integration role:** Internal CA database expiry logic regression at Y2K/Y2050 boundaries.
- **Risks/study notes:** Output text parsing is brittle; skip handling for platforms lacking required time support is embedded in tool output logic.

