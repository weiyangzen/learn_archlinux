# Research: sources/security/openssl/ssl/quic/quic_reactor_wait_ctx.c

Source group: `group-027071-5cb531ef1386`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/ssl/quic/quic_port.c`
- **Purpose:** Central QUIC port orchestration: owns demux/SRTM/LCIDM, binds network BIOs, accepts/creates channels, dispatches incoming unknown-DCID packets, and propagates fatal network failure to all child channels.
- **Important symbols/config:** `INIT_DCID_LEN`, default transport params (`DEFAULT_IDLE_TIMEOUT`, RXFC windows, stream limits), `QUIC_VALIDATION_TOKEN`, token size bounds (`MARSHALLED_TOKEN_MAX_LEN`, `ENCRYPTED_TOKEN_MAX_LEN`), token lifetimes (`RETRY_LIFETIME`, `NEW_TOKEN_LIFETIME`), peeloff mode trapdoor.
- **Dependencies:** QUIC engine/reactor (`quic_engine_local.h`, `quic_reactor` APIs), demux/QRX/QTX/channel modules, LCIDM/SRTM, OpenSSL EVP+RAND for AES-256-GCM token protection, QUIC wire encode/decode helpers.
- **Integration role:** Entry point from engine tick (`ossl_quic_port_subtick`), pre-channel gate for Initial packet validation, Retry/version-negotiation emission, and incoming channel queueing (`incoming_channel_list`) for listener accept flow.
- **Risks/edge cases:**  
  - Token crypto context is shared at port scope; correctness assumes external serialization.  
  - Several TODOs: no Retry/VN rate limiting, weak/nonexistent EAGAIN retry strategy on `BIO_sendmmsg`.  
  - Retry/NEW_TOKEN validation tied to raw peer address bytes; NAT/address changes invalidate tokens.  
  - Windows-specific RX-before-first-send guard is critical; removing breaks client mode on Winsock.
- **Study notes:** Follow `port_default_packet_handler` as the key control-flow spine; then trace `port_bind_channel` + QRX ownership transfer (`qrx` vs `qrx_src`) for packet salvage semantics.

---

### `sources/security/openssl/ssl/quic/quic_port_local.h`
- **Purpose:** Private `QUIC_PORT` state layout and state enum for port/channel internals only.
- **Important symbols/config:** `QUIC_PORT_STATE_RUNNING/FAILED`; bitfields for `validate_addr`, `have_sent_any_pkt`, `allow_incoming`, addressed-mode flags, `bio_changed`; transport parameter cache; `token_ctx` for token AEAD.
- **Dependencies:** internal QUIC port/reactor/list types.
- **Integration role:** Defines shared mutable state consumed by `quic_port.c` and channel/engine internals.
- **Risks:** Many one-bit flags coordinate lifecycle and threading-sensitive behavior; regressions are likely if state transitions are modified without auditing all call sites.
- **Study notes:** Map each bitfield to its setter/caller in `quic_port.c` before changing behavior.

---

### `sources/security/openssl/ssl/quic/quic_rcidm.c`
- **Purpose:** Remote Connection ID manager (RCIDM) implementing ordered RCID consumption, rotation, and retirement under reordering.
- **Important symbols/config:** RCID state machine (`PENDING -> CUR -> RETIRING`), `PACKETS_PER_RCID` rotation policy, bootstrap sequence constants (`INITIAL_SEQ_NUM`, `PREF_ADDR_SEQ_NUM`), `retire_prior_to` watermark, `MAX_NUMBERED_RCIDS` safety cap.
- **Dependencies:** priority queue + intrusive lists, QUIC CID/frame types.
- **Integration role:** Supplies preferred TX DCID, tracks when it changes, and exposes retire-seq queue for RETIRE_CONN_ID emission by caller.
- **Risks:**  
  - Behavior is policy-driven (fixed packet-count roll), not adaptive.  
  - Caller must pop retiring entries; otherwise growth is bounded but can still throttle behavior.  
  - Handshake-gated logic: post-handshake transitions and pre-handshake bootstrap CIDs are intentionally constrained.
- **Study notes:** The invariants in `rcidm_check_rcid` are the best spec; treat them as executable documentation.

---

### `sources/security/openssl/ssl/quic/quic_reactor.c`
- **Purpose:** Core event reactor abstraction: maintains poll descriptors, tick scheduling, blocking wait loop, and cross-thread wakeup coordination.
- **Important symbols/config:** notifier-enabled mode (`QUIC_REACTOR_FLAG_USE_NOTIFIER`), `poll_two_fds` abstraction over `poll`/`select`, notifier two-phase unsignal protocol (`cur_blocking_waiters`, `signalled_notifier`).
- **Dependencies:** thread primitives, notifier subsystem, BIO poll descriptors, platform socket APIs (special Windows handling).
- **Integration role:** Drives engine/port/channel progress by repeatedly calling `tick_cb`, then waiting on network readiness/deadline/predicate.
- **Risks:**  
  - Complex concurrent notifier choreography; easy to introduce missed wakeups/spurious wake loops.  
  - Unlock/relock around OS poll is necessary but race-prone by design (acknowledged in comments).  
  - Windows socket reset suppression is operationally important for QUIC over UDP.
- **Study notes:** Read `ossl_quic_reactor_block_until_pred` and `rtor_notify_other_threads` together; they form the concurrency contract.

---

### `sources/security/openssl/ssl/quic/quic_reactor_wait_ctx.c`
- **Purpose:** Per-call-context helper to track nested blocking sections across one or more reactors.
- **Important symbols/config:** wait slots keyed by `QUIC_REACTOR *`, `blocking_count` reference count semantics.
- **Dependencies:** intrusive list macros, reactor enter/leave APIs.
- **Integration role:** Prevents mismatched enter/leave when higher-level code re-enters blocking waits on same reactor.
- **Risks:** Correctness relies on strict pairing; asserts catch misuse in debug but release behavior depends on callers being correct.
- **Study notes:** Minimal module; verify all enters/leaves are balanced in higher-level waiting code.

---

### `sources/security/openssl/ssl/quic/quic_record_rx.c`
- **Purpose:** QUIC receive record layer (QRX): parses datagrams, removes header protection, decrypts payloads, handles deferral, and outputs processed packets.
- **Important symbols/config:** `RXE` object/lists (`rx_free`, `rx_pending`), URXE queues (`urx_pending`, `urx_deferred`), forged packet counter limits, key-epoch handling, `allow_1rtt` gate.
- **Dependencies:** demux URXE lifecycle, wire decode, shared encryption-level state (`quic_record_shared`), EVP AEAD, list/ring utilities.
- **Integration role:** Serves channel RX path and also port-level pre-validation (`ossl_qrx_validate_initial_packet`) before channel creation.
- **Risks:**  
  - Memory retains decrypted data in realloc paths (commented); relies on lifecycle controls, not immediate cleansing.  
  - Deferred-queue pressure controlled by `max_deferred`; overflow drops datagrams.  
  - Security-sensitive split between pre-auth timing-safe logic and post-auth validation must remain intact.
- **Study notes:** `qrx_process_pkt` is the main path; `qrx_validate_initial_pkt` is a constrained variant used during stateless accept decisions.

---

### `sources/security/openssl/ssl/quic/quic_record_shared.c`
- **Purpose:** Shared QUIC RX/TX encryption-level state machine and key material lifecycle (provision, key update, cooldown, discard).
- **Important symbols/config:** HKDF labels (`"quic iv"`, `"quic key"`, `"quic hp"`, `"quic ku"`), EL states (`UNPROV/PROV_* /DISCARDED`), dual keyslots for RX 1-RTT updates.
- **Dependencies:** TLS 1.3 HKDF expansion, EVP cipher contexts, QUIC header protector helpers, suite metadata from record util.
- **Integration role:** Single source of truth for cipher/IV/tag/keyslot management used by both QRX and QTX.
- **Risks:**  
  - State-transition misuse can desync key epochs.  
  - TX/RX asymmetry is intentional; changes must preserve different keyslot semantics.  
  - Error paths must keep zeroization guarantees (`OPENSSL_cleanse`) intact.
- **Study notes:** Follow `ossl_qrl_enc_level_set_provide_secret` then key-update trio to understand epoch evolution.

---

### `sources/security/openssl/ssl/quic/quic_record_shared.h`
- **Purpose:** Public internal interface for shared record-layer encryption-level state and operations.
- **Important symbols/config:** `OSSL_QRL_ENC_LEVEL`, `OSSL_QRL_ENC_LEVEL_SET`, EL state constants, APIs for provision/update/discard/query.
- **Dependencies:** QUIC packet/type headers, OpenSSL EVP types.
- **Integration role:** Contract layer between RX/TX modules and shared crypto-state implementation.
- **Risks:** API permits invalid sequencing unless callers obey state protocol; implementation asserts/returns errors but integration discipline is required.
- **Study notes:** Use as map of legal lifecycle operations before reading RX/TX callers.

---

### `sources/security/openssl/ssl/quic/quic_record_tx.c`
- **Purpose:** QUIC transmit record layer (QTX): packet serialization, AEAD encryption, header protection, datagram coalescing, and BIO send batching.
- **Important symbols/config:** `QTX_DEFAULT_MTU`, TXE free/pending/constructor (`cons`) queues, `mdpl` and MTU clamping, send batch cap `MAX_MSGS_PER_SEND`, error codes (`QTX_FAIL_*`).
- **Dependencies:** shared EL crypto state, wire encoder, BIO datagram APIs, qlog helpers, optional packet mutator hooks for tests.
- **Integration role:** Accepts plaintext packet metadata from channel/packetizer, emits encrypted datagrams, reports queue metrics and key epoch counters.
- **Risks:**  
  - Coalescing correctness depends on address stability checks and finish boundaries.  
  - `BIO_sendmmsg` transient/permanent error interpretation governs retransmission behavior.  
  - Non-cleansing realloc comments mirror RX side for buffered packet data.
- **Study notes:** `ossl_qtx_write_pkt` + `ossl_qtx_flush_net` give the operational model (build datagrams first, flush later).

---

### `sources/security/openssl/ssl/quic/quic_record_util.c`
- **Purpose:** QUIC crypto utilities: HKDF extract wrapper, Initial secret derivation/provisioning for RX/TX, and ciphersuite metadata lookup.
- **Important symbols/config:** QUIC v1 initial salt, labels (`"client in"`, `"server in"`), per-suite limits (`max_pkt`, `max_forged_pkt`) and key/tag/IV sizes.
- **Dependencies:** EVP_KDF HKDF, TLS HKDF expansion helper, QRX/QTX provisioning APIs.
- **Integration role:** Bootstraps Initial keys from DCID and provides suite parameter authority used by shared/RX/TX paths.
- **Risks:** FIPS key-length check override (`OSSL_KDF_PARAM_FIPS_KEY_CHECK=0`) is deliberate for short DCIDs; changes here affect compliance/interop.
- **Study notes:** Suite table is the policy anchor for confidentiality/forgery bounds enforcement across RX/TX.

---

### `sources/security/openssl/ssl/quic/quic_rstream.c`
- **Purpose:** Receive stream reassembly/consumption layer for STREAM frame payloads with optional ring-buffer backing.
- **Important symbols/config:** `SFRAME_LIST` for sparse ordered frame ranges, `ring_buf` storage, head-record lock/release API, flow-control retire callback via `QUIC_RXFC`.
- **Dependencies:** stream-frame list utilities, ring buffer, RTT stats manager (`OSSL_STATM`) for flow control timing input.
- **Integration role:** Bridges packet/frame ingestion and application reads (`read`, `peek`, record lock/release), while retiring consumed bytes to RX flow control.
- **Risks:**  
  - Correctness depends on drop/offset accounting during partial reads and locked-head release.  
  - Resize forbidden while head locked; misuse can fail operations.  
  - Empty-frame handling is special-cased (FIN-only frame).
- **Study notes:** Compare `ossl_quic_rstream_read` vs `get_record/release_record` paths; they implement two different consumer models over same frame store.

