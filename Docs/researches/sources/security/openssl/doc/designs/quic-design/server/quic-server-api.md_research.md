# Research: sources/security/openssl/doc/designs/quic-design/server/quic-server-api.md

Source group: `group-026978-f3f4de8d0a23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/designs/quic-design/server/quic-polling.md`

- **Purpose**
  - Proposes a unified QUIC polling model for OpenSSL that can poll QUIC listener/connection/stream objects plus non-OpenSSL OS resources in one call.
  - Defines both external polling (app-driven) and internal polling (libssl-driven for blocking APIs), with hierarchical polling support.

- **Important symbols / configuration**
  - Core immediate API: `SSL_poll(SSL_POLL_ITEM*, ..., timeout, flags, result_count)`.
  - Retained API: `SSL_POLL_GROUP_change_poll(...)` with registration via `SSL_POLL_CHANGE` and event output via `SSL_POLL_EVENT`.
  - Poll descriptor extension: `BIO_POLL_DESCRIPTOR_TYPE_SSL` for `(SSL *)`.
  - Event bitmasks: `SSL_POLL_EVENT_*` (R/W/ER/EW/EC/ECD/EL/IC/ISB/ISU/OSB/OSU/F), plus composites (`RW`, `RWE`, etc.).
  - Control flags:
    - Immediate/retained common: `SSL_POLL_FLAG_NO_HANDLE_EVENTS`.
    - Retained-only: `SSL_POLL_FLAG_NO_POLL`.
    - Registered-event flags: `ONESHOT`, `DISPATCH`, `DISABLED`, `DELETE`, `UPDATE_COOKIE`.
  - Custom poller extension points: `SSL_POLL_METHOD`, `SSL_POLL_GROUP`, `SSL_CTX_set1_poll_method`, `SSL_set1_poll_method`.
  - Lifecycle callback proposal for safe deregistration and BIO-change tracking: `SSL_register_lifecycle_callback`, `SSL_unregister_lifecycle_callback`.

- **Dependencies**
  - Depends on QUIC hierarchy and event-leader concepts from server API design.
  - Depends on BIO polling abstractions (`BIO_POLL_DESCRIPTOR`, `BIO_get_[rw]poll_descriptor`).
  - Relies on QUIC event handling/ticking (`SSL_handle_events`, `SSL_get_event_timeout`).
  - OS polling backends assumed (`poll/select/epoll/kqueue`; Windows alternatives discussed).

- **Integration role**
  - Serves as the event multiplexing contract across:
    - QUIC object readiness (listener/connection/stream state).
    - Generic OS/socket readiness.
    - Multi-thread event distribution (retained mode `DISPATCH` anti-herd behavior).
  - Bridges internal blocking behavior and application-managed poll loops without forcing one model.

- **Risks / design tensions**
  - Immediate API inherits scan cost and thundering-herd limitations.
  - Retained API introduces higher complexity: registration lifecycle, rearming, error propagation via pseudo-events.
  - Resource lifetime hazards are explicit (must deregister OS handles before close; stale event records possible).
  - API surface is large and subtle (mask semantics, timeout semantics, non-maskable `F` failures).
  - Windows high-performance path leans on `IOCTL_AFD_POLL` (undocumented, though noted as widely used).
  - Draft-level inconsistencies/typos suggest care is needed when mapping to implementation (`ER`/`EW` wording, minor field-name mismatches in prose/macros).

- **Study notes**
  - Treat this as architecture/proposal, not guaranteed final ABI.
  - Focus first on event taxonomy and the distinction between:
    - resource exception events (`EC`/`ER`/`EW`/etc.) and
    - poller mechanism failure (`F`).
  - For implementation reading, track translation/reverse-translation pipeline and event-leader dedup logic, as it is central to correctness/performance.


## `sources/security/openssl/doc/designs/quic-design/server/quic-server-api.md`

- **Purpose**
  - Defines QUIC server-side API direction in OpenSSL: support accepting multiple clients on one UDP socket while preserving existing SSL-style APIs.
  - Chooses listener-as-`SSL`-subtype design (QLSO) over introducing a separate `SSL_LISTENER` object type.

- **Important symbols / configuration**
  - Construction and listener ops: `SSL_new_listener`, `SSL_listen`, `SSL_accept_connection`, `SSL_get_accept_connection_queue_len`.
  - Listener/client interplay: `SSL_new_from_listener` to create outgoing QCSOs from a listener context.
  - Introspection: `SSL_is_listener`, `SSL_get0_listener`, `SSL_get_peer_addr`.
  - Listener flags:
    - `SSL_LISTENER_FLAG_NO_ACCEPT` (client-only listener behavior).
    - `SSL_LISTENER_FLAG_SINGLE_CONN` (optimize for one-connection case).
  - `SSL_METHOD` behavior matrix is explicitly defined (`QUIC_client_method`, `QUIC_server_method`, etc.).

- **Dependencies**
  - Depends on internal QUIC refactor: split shared socket/demux responsibilities out of per-connection channel.
  - Introduces/uses internal mapping:
    - QLSO ↔ `QUIC_LISTENER` / `QUIC_PORT`
    - QCSO ↔ `QUIC_CONNECTION` / `QUIC_CHANNEL`
    - QSSO ↔ `QUIC_XSO` / `QUIC_STREAM`
  - Delegates full polling model details to separate polling design doc (the previous file).

- **Integration role**
  - Establishes object hierarchy and ownership model for multi-connection server operation.
  - Aligns listener handling with existing SSL non-blocking/event APIs to avoid duplicate abstractions.
  - Creates conceptual foundation for future domain-level aggregation (QDSO/`QUIC_DOMAIN`/`QUIC_ENGINE`) without committing immediate implementation.

- **Risks / design tensions**
  - Conceptual complexity rises with roles (`Port Leader`, `Event Leader`, `Domain`) and implicit internal objects.
  - Backward-compat behavior split (`SSL_new` implicit single-conn mode vs explicit listener mode) may be subtle for users.
  - Multi-socket support is intentionally deferred; current recommendation is multiple listeners plus polling.
  - Future transport-generalization (TLS-over-TCP/DTLS listeners) is plausible but adds cross-protocol semantic risk.

- **Study notes**
  - Primary architectural decision: reuse `SSL` object model for listeners to maximize API consistency and reduce duplicated polling/event APIs.
  - Key practical takeaway: listener-centric mode is the path for scalable multi-connection QUIC and cleaner termination handling.
  - Read together with polling design to understand how accepted connections, queueing, and readiness notification are intended to compose.

