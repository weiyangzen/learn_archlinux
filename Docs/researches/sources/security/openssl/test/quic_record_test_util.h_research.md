# Research: sources/security/openssl/test/quic_record_test_util.h

Source group: `group-027100-3402d12119a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/test/quic_record_test.c`
- **Purpose:** Comprehensive QUIC record-layer test driver covering RX (parse/decrypt/depacketize), wire header encode/decode/header protection, and TX (encrypt/packetize/datagram output) against RFC vectors and real captures.
- **Important symbols/config:**
  - RX script VM: `rx_test_op`, `RX_TEST_OP_*`, `RX_OP_*` macros, `rx_run_script()`.
  - TX script VM: `tx_test_op`, `TX_TEST_OP_*`, `TX_OP_*` macros, `tx_run_script()`.
  - Header tests: `pkt_hdr_test`, `test_wire_pkt_hdr_actual()`, truncation behavior, `HPR_REPEAT_COUNT`, `HPR_CIPHER_COUNT`.
  - Key-update/epoch checks: `RX_OP_CHECK_KEY_EPOCH`, `RX_OP_CHECK_PKT_EPOCH`, `RX_OP_KEY_UPDATE_TIMEOUT`.
  - Deterministic time for RX/demux: `fake_time()`, `expected_time()`, `time_counter`.
- **Dependencies:**
  - Internal QUIC modules: demux (`quic_rx_depack`, `quic_record_rx`), TX/RX engines (`quic_record_tx`, `quic_record_rx`), key material helpers (`quic_ssl`), ACK/CC includes for linkage.
  - OpenSSL test framework: `testutil.h`, `WPACKET`, `PACKET`, `BIO_MSG`.
  - Local compare helper: `quic_record_test_util.h` (`cmp_pkt_hdr`).
- **Integration role:** Acts as a high-value interoperability and regression gate for QUIC packet processing; `setup_tests()` registers RX scripts, wire-header matrix tests, statistical header-protection validation, and TX scripts.
- **Risks/notes:**
  - Large embedded binary vectors are brittle to maintain and hard to audit manually.
  - Statistical header-protection test can be sensitive if test ordering/execution model changes (explicitly handled by making stats check the last index).
  - Randomized aspects (`test_random`) can complicate failure reproduction.
  - Potential macro issue: `TX_OP_CHECK_NO_DGRAM` expands to `TX_TEST_OP_CHECK_NO_PKT` (symbol not defined in shown constants); likely latent typo, may be harmless if unused.
- **Study notes:**
  - Script style is the main pattern: state mutation ops + inject/provide-secret/check ops.
  - Good reference for QUIC key phase transitions and deferred 1-RTT handling behavior in OpenSSL.
  - Header decode tests explicitly validate minimal truncation thresholds and malformed cases (fixed bit/version/reserved bits).

### FILE: `sources/security/openssl/test/quic_record_test_util.h`
- **Purpose:** Shared assertion helper for QUIC packet-header comparisons in tests.
- **Important symbols/config:**
  - `cmp_pkt_hdr(...)` checks all logical header fields, conn IDs, PN bytes, token handling, and optionally payload bytes.
  - Supports external expected payload (`b_data`, `b_len`) or uses `b->data/b->len`.
- **Dependencies:** `TEST_*` assertions and `ossl_quic_conn_id_eq`.
- **Integration role:** Centralizes strict structural equality logic used heavily by `quic_record_test.c`.
- **Risks/notes:** Compares full `pn` array width (`sizeof(a->pn)`), so callers depend on consistent struct zeroing/encoding behavior.
- **Study notes:** Useful to understand which `QUIC_PKT_HDR` fields OpenSSL treats as semantically relevant in tests.

### FILE: `sources/security/openssl/test/quic_srt_gen_test.c`
- **Purpose:** Validates stateless reset token generation determinism for known key/DCID vectors.
- **Important symbols/config:**
  - `struct test_case` with key material, `QUIC_CONN_ID`, expected `QUIC_STATELESS_RESET_TOKEN`.
  - `test_srt_gen()` computes token twice per case to confirm stable output/no hidden state drift.
- **Dependencies:** `internal/quic_srt_gen.h`, `testutil`.
- **Integration role:** Unit-level correctness guard for SRT derivation logic used by QUIC connection management.
- **Risks/notes:** Pure fixed-vector coverage; limited adversarial/invalid-input testing in this file.
- **Study notes:** Good quick reference for expected token derivation behavior across DCID lengths (including zero-length and max-length-ish example).

### FILE: `sources/security/openssl/test/quic_srtm_test.c`
- **Purpose:** Exercises Stateless Reset Token Map lifecycle: add/remove/cull/lookup semantics with sequence numbers and duplicate handling.
- **Important symbols/config:**
  - Core API under test: `ossl_quic_srtm_add/remove/cull/lookup`.
  - Uses synthetic opaque pointers (`ptrs + n`) and two close tokens (`token_1`, `token_2`) to validate disambiguation.
- **Dependencies:** `internal/quic_srtm.h`, `testutil`.
- **Integration role:** Verifies token-to-connection mapping behavior used during stateless reset processing.
- **Risks/notes:** Single test path; no concurrency stress despite map being security-sensitive lookup infrastructure.
- **Study notes:** Lookup assertions imply ordering/preference behavior by packet number window (`seq_num` constraints), useful for understanding anti-replay-ish selection policy.

### FILE: `sources/security/openssl/test/quic_stream_test.c`
- **Purpose:** Tests QUIC send-stream (`SSTREAM`) and receive-stream (`RSTREAM`) buffering, retransmission bookkeeping, FIN handling, random reordering, and optional single-copy read path.
- **Important symbols/config:**
  - Send-side: `ossl_quic_sstream_*` APIs (`append`, `get_stream_frame`, `mark_transmitted/lost/acked`, FIN APIs, buffer sizing).
  - Receive-side: `ossl_quic_rstream_*` APIs (`queue_data`, `peek/read`, `available`, `move_to_rbuf`, `resize_rbuf`, cleanse option).
  - Helpers: `compare_iov`, `test_single_copy_read`.
  - Test registration: deterministic simple tests + `100` randomized bulk/send and `100` randomized receive cases.
- **Dependencies:** `internal/quic_stream.h`, `internal/packet.h`, `testutil`.
- **Integration role:** Regression net for stream-level reliability semantics sitting above packet protection and below app I/O.
- **Risks/notes:**
  - Randomized tests can be flaky/harder to reproduce without seed capture.
  - Heavy path coverage but still single-threaded; race behavior not covered here.
- **Study notes:** Good executable spec for retransmit/ack state transitions and RBUF migration behavior.

### FILE: `sources/security/openssl/test/quic_tserver_test.c`
- **Purpose:** End-to-end QUIC client/server integration test over UDP using internal test server (`QUIC_TSERVER`) and OpenSSL QUIC client APIs, including thread-assist, fake time, and injected datagram mode.
- **Important symbols/config:**
  - Matrix dimensions: `thread_assisted`, `use_fake_time`, `use_inject` (`2*2*2` cases, with one invalid combo skipped).
  - Timing hooks: `fake_now`, `real_now`, `fake_time_lock`.
  - Core flow in `do_test()`: handshake, client write + server read, server echo + client read, EOS checks, optional idle-time survival in TA mode.
  - ALPN fixed to `ossltest`; cert/key provided via CLI args.
- **Dependencies:**
  - Public QUIC SSL APIs and internal tserver/thread-assist/time/socket helpers.
  - BIO datagram networking and optional `SSL_inject_net_dgram()` path.
- **Integration role:** High-level behavioral validation for real socket I/O plus alternate injection path; catches cross-layer regressions.
- **Risks/notes:**
  - Time-sensitive and networking-loop-heavy; potential CI flake risk.
  - Uses long timeout extensions for idle TA scenario; can hide slow regressions unless separately performance-tested.
- **Study notes:** Best reference in this set for how OpenSSL QUIC client event handling interacts with server ticking and fake time advancement.

