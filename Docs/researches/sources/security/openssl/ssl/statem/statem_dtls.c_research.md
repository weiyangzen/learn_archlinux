# Research: sources/security/openssl/ssl/statem/statem_dtls.c

Source group: `group-027079-e39699930dbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/ssl/statem/statem_clnt.c`

- **Purpose**: Main client-side TLS/DTLS handshake state machine implementation. It drives read/write state transitions, constructs outbound handshake messages, parses inbound server messages, and performs post-processing (key schedule, certificate checks, session handling).
- **Important symbols/configuration**:
  - Transition engines: `ossl_statem_client_read_transition()`, `ossl_statem_client13_read_transition()`, `ossl_statem_client_write_transition()`, `ossl_statem_client13_write_transition()`.
  - Work hooks: `ossl_statem_client_pre_work()`, `ossl_statem_client_post_work()`, `ossl_statem_client_post_process_message()`.
  - Message dispatch: `ossl_statem_client_construct_message()`, `ossl_statem_client_process_message()`, `ossl_statem_client_max_message_size()`.
  - ClientHello/ECH path: `tls_construct_client_hello()` and `_aux` variant with inner/outer CH processing, transcript handling, HPKE encrypt path.
  - ServerHello/HRR path: `tls_process_server_hello()`, `tls_process_as_hello_retry_request()`.
  - Cert/key exchange path: server cert/RPK/compressed cert handlers, SKE/CKE handlers (`*_dhe`, `*_ecdhe`, `*_rsa`, `*_psk`, `*_srp`, `*_gost*`), and `tls_client_key_exchange_post_work()`.
  - Post-handshake controls: key update, PHA (post-handshake auth), NewSessionTicket, early data transitions.
  - Build-time feature gates: `OPENSSL_NO_ECH`, `OPENSSL_NO_COMP_ALG`, `OPENSSL_NO_SCTP`, `OPENSSL_NO_SRP`, `OPENSSL_NO_GOST`, `OPENSSL_NO_OCSP`, `OPENSSL_NO_NEXTPROTONEG`, `OPENSSL_NO_COMP`.
- **Dependencies**:
  - Internal SSL/state machinery (`ssl_local.h`, `statem_local.h`) and record-layer/key schedule callbacks via `ssl->method->ssl3_enc`.
  - Packet serializers/parsers (`PACKET`, `WPACKET`), extension framework (`tls_collect_extensions`, `tls_parse_all_extensions`, context validation).
  - Crypto primitives via EVP/BN/X509/OCSP and RNG.
  - DTLS-specific paths and SCTP hooks.
- **Integration role**:
  - Central client handshake orchestrator between record I/O, transcript hashing, extension negotiation, certificate verification, and session cache/ticket lifecycle.
  - Converts negotiated cipher/version/auth choices into concrete message sequence and key transitions for TLS 1.2/1.3 and DTLS.
- **Risks / sharp edges**:
  - Very high state complexity (TLS1.2, TLS1.3, DTLS, resumption, early data, PHA, HRR, ECH); transition mistakes can cause interop or security failures.
  - ECH path is intricate (inner/outer CH generation + transcript swap/reset); easy to regress if touching ClientHello or transcript logic.
  - Many legacy/optional KEX/auth branches (SRP/PSK/GOST/compression/NPN) increase test surface and dead-path risk.
  - Frequent manual memory ownership transitions (`OPENSSL_free`, `OPENSSL_clear_free`, duplicated sessions/tickets) require careful audit for leaks/UAF.
  - Critical security checks rely on exact ordering (cipher consistency, sigalg checks, record boundary checks, cert type/cipher compatibility).
- **Study notes**:
  - Read this file as pipelines: transition tables first, then message construction/processing dispatch, then per-message handlers.
  - Track mutations of key fields: `s->statem.hand_state`, `s->hit`, `s->session`, `s->s3.tmp.*`, `s->early_data_state`, `s->post_handshake_auth`.
  - For TLS1.3, follow ServerHello→EncryptedExtensions→(Cert*)→Finished and key changes around CCS/early-data/middlebox compat.
  - For ECH, isolate the inner/outer CH flow and transcript buffer operations before modifying anything.

## FILE: `sources/security/openssl/ssl/statem/statem_dtls.c`

- **Purpose**: DTLS transport/state support layer for handshake message fragmentation, reassembly, out-of-order buffering, retransmission, and CCS reordering tolerance on top of UDP semantics.
- **Important symbols/configuration**:
  - Fragment tracking macros: `RSMBLY_BITMASK_*`, `bitmask_start_values`, `bitmask_end_values`.
  - CCS timing logic: `dtls_ccs_expected()`.
  - Write path/fragmentation: `dtls1_do_write()`, `dtls1_fix_message_header()`, `dtls1_write_message_header()`.
  - Read/reassembly path: `dtls_get_message()`, `dtls_get_message_body()`, `dtls_get_reassembled_message()`, `dtls1_reassemble_fragment()`, `dtls1_process_out_of_seq_message()`, `dtls1_retrieve_buffered_fragment()`.
  - Retransmission queue: `dtls1_buffer_message()`, `dtls1_retransmit_message()`, `dtls1_retransmit_buffered_messages()`, priority via `dtls1_get_queue_priority()`.
  - Header encode/decode helpers: `dtls1_set_message_header*()`, `dtls1_get_message_header()`, `dtls1_set_handshake_header()`, `dtls1_close_construct_packet()`.
  - Optional SCTP path: `dtls_wait_for_dry()`.
- **Dependencies**:
  - Generic SSL state machine and record read/write methods.
  - DTLS queues (`pqueue`, `pitem`, `hm_fragment`) and handshake sequence counters.
  - BIO MTU querying and datagram controls (`BIO_CTRL_DGRAM_MTU_EXCEEDED`, flush/pending APIs).
- **Integration role**:
  - Adapts TLS handshake semantics to unreliable/reordered datagram delivery.
  - Buffers sent handshake records for timeout-driven retransmit and buffers received future fragments/messages until sequence is ready.
  - Ensures transcript/MAC updates remain consistent despite fragmentation/retransmits.
- **Risks / sharp edges**:
  - MTU/fragment-size math is delicate; mistakes can cause stalls, truncation, or repeated retries.
  - Queue and reassembly bookkeeping is complex; risk of stale-fragment handling bugs or memory growth under adversarial traffic.
  - Sequence-reset logic for retransmitted initial `ClientHello` (HelloVerify path) is subtle and regression-prone.
  - CCS buffering/replay depends on precise state expectations; wrong predicates can desync cipher-state transitions.
- **Study notes**:
  - Trace one handshake end-to-end with fragmentation enabled: message creation, buffering, retransmit, receive reassembly, then state-machine delivery.
  - Focus on invariants: fragment bounds (`frag_off + frag_len <= msg_len`), max message length, monotonic handshake seq handling.
  - When debugging, inspect `s->d1->handshake_read_seq`, `next_handshake_write_seq`, buffered/sent queues, and `has_change_cipher_spec` together.

