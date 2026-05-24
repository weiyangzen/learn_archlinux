# Research: sources/security/openssl/test/rand_status_test.c

Source group: `group-027101-583abd905598`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/quic_txp_test.c`
- Purpose: Script-driven unit/integration test for QUIC TX packetiser behavior (frame scheduling, packet generation, frame ordering, flow control, encryption-level handling, padding/min-size rules).
- Important symbols/configuration: `struct helper` test harness; opcode DSL (`OPK_*`, `script_op`, `run_script`); 18 fixed scripts + dynamic script (`test_dyn_script_1`) for Initial+Handshake co-packing boundary cases; fixed IDs/tokens/secrets (`scid_1`, `dcid_1`, `secret_1`).
- Dependencies: internal QUIC components (`quic_txp`, `qtx`, `qrx`, `demux`, `ackm`, `stream_map`, `txfc/rxfc`, wire encoders/decoders), test utils (`testutil.h`, `quic_record_test_util.h`), BIO dgram pair.
- Integration role: Verifies interactions across TX scheduler, ACK manager, flow control, stream state machine, and wire codec by decoding emitted packets end-to-end via demux+QRX.
- Risks: Very stateful tests; brittle datagram-length bounds/order assumptions; dynamic script mutates shared static script array; `fake_now()` is real-time passthrough (timing nondeterminism risk). In the shown snippet, `max_streams_uni_rxfc` init/`statm_init` indentation/control flow should be double-checked for unintended logic.
- Study notes: Start from `run_script()` opcode switch to understand behavior coverage; then map each `script_N` to specific QUIC feature (ACK, CRYPTO, STREAM fairness, CLOSE, probes, token sizing).

## `sources/security/openssl/test/quic_txpim_test.c`
- Purpose: Focused test for TX packetiser instance metadata manager (`QUIC_TXPIM`) packet/chunk bookkeeping.
- Important symbols/configuration: `ossl_quic_txpim_pkt_alloc`, `ossl_quic_txpim_pkt_append_chunk`, `ossl_quic_txpim_pkt_get_chunks`, fixed arrays `pkts[10]`, `chunks[3]`.
- Dependencies: `internal/quic_txpim.h`, `internal/packet.h`, `testutil.h`.
- Integration role: Confirms chunk insertion/counting and chunk ordering semantics expected by higher TX machinery.
- Risks: Narrow coverage (single append pattern, small sizes, no failure-path stress).
- Study notes: Key invariant here is returned chunk ordering (`stream_id` sequence asserted as 98/99/100 despite insertion order).

## `sources/security/openssl/test/quic_wire_test.c`
- Purpose: Comprehensive wire-format encode/decode conformance and robustness tests for QUIC frames, packet number encoding, ACK parsing, retry integrity tag, and varint minimality.
- Important symbols/configuration: `encode_test_case` table (cases 1..23), truncation fuzz loop in `test_wire_encode`, `ack_cases`, `pn_tests`, `test_wire_retry_integrity_tag`, `test_wire_minimal`.
- Dependencies: `internal/quic_wire.h`, `internal/quic_wire_pkt.h`, packet/WPACKET helpers, QUIC retry integrity helpers.
- Integration role: Acts as correctness gate for low-level codec primitives used everywhere in QUIC stack.
- Risks: Golden-byte tests are precise but fragile to intentional encoding changes; truncation behavior requires careful maintenance of expected fail thresholds.
- Study notes: Best entry points are `test_wire_encode()` (generic harness) and ACK-specific `ack_generic_decode()` for arithmetic/validation invariants.

## `sources/security/openssl/test/quicapitest.c`
- Purpose: Large QUIC API behavior suite covering connection lifecycle, stream I/O, blocking/non-blocking semantics, error paths, ciphers, ALPN, PSK, client auth, listener/domain APIs, noisy transport, transport-parameter validation, and ECH.
- Important symbols/configuration: Many targeted tests (`test_quic_write_read`, `test_quic_forbidden_*`, `test_tparam`, `test_noisy_dgram`, `test_ssl_listen_ex`, `test_accept_stream`, `test_ech`, etc.); heavy use of `QTEST_FLAG_*`; provider/fips gating via `setup_tests()`.
- Dependencies: public SSL/QUIC APIs plus internal headers (`ssl_local.h`, `quic_channel_local.h`, `internal/quic_error.h`) and helper libs (`ssltestlib`, `quictestlib`).
- Integration role: Primary end-to-end API regression coverage tying protocol engine, SSL object model, transport simulation, provider behavior, and error reporting.
- Risks: High complexity and broad matrix (provider mode, blocking mode, optional features) can cause flaky behavior/time sensitivity; some tests rely on internal APIs and exact error strings.
- Study notes: Read `setup_tests()` first to map coverage; then focus on helper constructors (`create_quic_ssl_objects*`, `qtest_create_quic_objects`) to understand shared test topology.

## `sources/security/openssl/test/quicfaultstest.c`
- Purpose: Fault-injection tests validating QUIC robustness to malformed frames, missing handshake extensions, and corrupted packet/datagram delivery.
- Important symbols/configuration: fault callbacks (`add_unknown_frame_cb`, `drop_extensions_cb`, `on_packet_cipher_cb`, `on_datagram_cb`), global `docorrupt` toggle, expected transport/SSL errors.
- Dependencies: `helpers/quictestlib.h` fault API, `internal/quic_error.h`, SSL APIs.
- Integration role: Negative-path complement to normal QUIC API tests; verifies protocol error handling and retransmission behavior.
- Risks: Uses global mutable state (`docorrupt`) and random byte flip position (`test_random()`), which may complicate reproducibility if assumptions drift.
- Study notes: Compare `test_corrupted_data` idx 0/1 to see packet-level vs datagram-level corruption handling differences.

## `sources/security/openssl/test/rand_status_test.c`
- Purpose: Isolated sanity check that `RAND_status()` is true before other RNG consumers run.
- Important symbols/configuration: single test `test_rand_status`; dedicated executable expectation noted in comment.
- Dependencies: `<openssl/rand.h>`, `testutil.h`.
- Integration role: Guards initial RNG readiness assumptions used by other tests/components.
- Risks: Minimal functional depth; primarily environment/config dependent.
- Study notes: Keep this isolated ordering in mind when modifying test runners.

## `sources/security/openssl/test/rand_test.c`
- Purpose: RNG subsystem tests for deterministic test-rand inputs, nonce path, uniform/range helper bounds, FIPS health checks, random-provider override, and primary DRBG access.
- Important symbols/configuration: `test_rand`, `test_rand_uniform`, `fips_health_tests`, built-in provider hooks (`r_init`, `r_random_bytes`), config-driven setup and FIPS version guards.
- Dependencies: EVP_RAND APIs, provider APIs, internal rand helper (`crypto/rand.h`), provider/version helpers from test framework.
- Integration role: Validates both public RAND API behavior and provider-pluggable randomness pipeline.
- Risks: Version-conditional logic (`fips_provider_version_*`) can hide regressions on some builds; deterministic entropy injection must remain test-only.
- Study notes: Follow `setup_tests()` conditions to see which checks run under which provider/FIPS combinations.

## `sources/security/openssl/test/rc2test.c`
- Purpose: Legacy low-level RC2 known-answer tests (ECB encrypt/decrypt round-trip).
- Important symbols/configuration: static vectors (`RC2key`, `RC2plain`, `RC2cipher`), `test_rc2`, gated by `#ifndef OPENSSL_NO_RC2`.
- Dependencies: deprecated low-level RC2 API (`<openssl/rc2.h>`), internal deprecated allowance header.
- Integration role: Regression coverage for legacy cipher implementation correctness when enabled.
- Risks: Legacy/deprecated surface; limited mode coverage (ECB only).
- Study notes: Straight KAT harness; useful as baseline when touching low-level cipher internals.

## `sources/security/openssl/test/rc4test.c`
- Purpose: Legacy RC4 correctness tests including known vectors, partial processing boundaries, multi-call continuity, and bulk stream hash check.
- Important symbols/configuration: vector tables (`keys`, `data`, `output`), tests `test_rc4_encrypt`, `test_rc4_end_processing`, `test_rc4_multi_call`, `test_rc_bulk`; gated by `OPENSSL_NO_RC4`.
- Dependencies: deprecated RC4 and SHA1 low-level APIs (`<openssl/rc4.h>`, `<openssl/sha.h>`).
- Integration role: Ensures deterministic RC4 keystream behavior across usage patterns for compatibility builds.
- Risks: Depends on deprecated primitives; SHA1 usage is test-only but legacy.
- Study notes: `test_rc_bulk` is the strongest continuity/regression signal (long iterative stream behavior).

## `sources/security/openssl/test/rc5test.c`
- Purpose: Legacy RC5 known-answer tests for ECB and CBC across varied rounds/keys/IVs.
- Important symbols/configuration: large vector matrices (`rc5_cbc_*`), `test_rc5_ecb`, `test_rc5_cbc`, round control via `rc5_cbc_rounds`; gated by `OPENSSL_NO_RC5`.
- Dependencies: deprecated RC5 low-level API (`<openssl/rc5.h>`), internal deprecated allowance.
- Integration role: Compatibility regression suite for RC5 algorithm behavior when compiled in.
- Risks: Legacy algorithm with broad vector table can be maintenance-heavy; coverage is vector-based, not property-based.
- Study notes: CBC cases intentionally vary rounds and effective key lengths; useful for detecting schedule/round-count regressions quickly.

