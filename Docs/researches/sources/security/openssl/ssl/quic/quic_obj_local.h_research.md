# Research: sources/security/openssl/ssl/quic/quic_obj_local.h

Source group: `group-027070-1e65bf09f447`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/ssl/quic/quic_impl.c`

- **Purpose**
  - Main QUIC libssl API personality implementation for connection/listener/domain/stream SSL objects (QCSO/QLSO/QDSO/QSSO).
  - Bridges public SSL APIs (`SSL_new`, `SSL_read`, `SSL_write`, `SSL_shutdown`, listener accept APIs, polling/value APIs) to QUIC internals (`QUIC_CHANNEL`, `QUIC_PORT`, `QUIC_ENGINE`, reactor).

- **Important symbols / configuration**
  - `QCTX`: central dispatch context (resolved object pointers + mode flags like `in_io`).
  - `expect_quic_as()` + `QCTX_*` flags: type-gated API dispatch, optional lock acquisition, optional auto default-stream creation.
  - Error split:
    - `QUIC_RAISE_NORMAL_ERROR` updates `last_error` for `SSL_get_error`.
    - `QUIC_RAISE_NON_NORMAL_ERROR` raises `ERR` stack errors and sets `SSL_ERROR_SSL`.
  - Default stream mechanics:
    - Deferred creation via `qc_try_create_default_xso_for_write()` / `qc_wait_for_default_xso_for_read()`.
    - `qc_set_default_xso*()` handles ref-cycle avoidance between QC and default XSO.
  - Blocking model:
    - `qctx_blocking()`, `block_until_pred()`, `qctx_maybe_autotick()`, event-handling mode (`IMPLICIT/EXPLICIT/INHERIT`).
  - I/O semantics:
    - Write paths: blocking, nonblocking EPW, nonblocking AON (`aon_write_*`).
    - Read path enforces stream state checks and propagates FIN/reset semantics.
  - Lifecycle/control:
    - constructors (`ossl_quic_new`, listener/domain variants), teardown (`ossl_quic_free`, `qc_cleanup`), shutdown phases in `ossl_quic_conn_shutdown`.

- **Dependencies**
  - Internal QUIC subsystems: channel, stream map, reactor, engine, port, demux, statm, FC, thread-assist.
  - TLS handshake layer via internal `SSL_CONNECTION` (`qc->tls`).
  - Threading/mutex APIs and OpenSSL error/refcount/BIO facilities.

- **Integration role**
  - This is the top orchestration layer where almost all public QUIC SSL method calls terminate.
  - Enforces API contract consistency (object type, lock discipline, error model, blocking behavior) before invoking lower QUIC components.

- **Risks / sharp edges**
  - Complex lock/error interaction (`QCTX_LOCK`, `QCTX_IO`) can cause subtle `SSL_get_error` regressions if misused.
  - Refcount transitions around default XSO and listener-shared resources are delicate; regressions can create leaks/UAF.
  - Shutdown has multi-phase behavior + flags; easy to break nonblocking progress semantics.
  - AON write retry invariants (`BAD_WRITE_RETRY`) are strict and can be accidentally violated by caller patterns.
  - Mixed ownership when peeling off/accepting listener connections (`pending`, shared engine/port/mutex) is high-risk code.

- **Study notes**
  - Start with `expect_quic_as()` and `QCTX` to understand every API entry point.
  - Trace one end-to-end flow each for: handshake (`ossl_quic_do_handshake`), write (`ossl_quic_write_flags`), read (`quic_read`), and shutdown.
  - Map object ownership transitions (`new/free`, listener/shared domain, default stream attach/detach) before modifying code.

---

## `sources/security/openssl/ssl/quic/quic_lcidm.c`

- **Purpose**
  - QUIC Local Connection ID Manager: generate, enroll, lookup, retire, and cull local CIDs per connection.

- **Important symbols / configuration**
  - `QUIC_LCIDM`: global manager with two LHASH tables:
    - CID -> `QUIC_LCID`
    - `opaque` connection key -> `QUIC_LCIDM_CONN`
  - `QUIC_LCID` types: `LCID_TYPE_ODCID`, `LCID_TYPE_INITIAL`, `LCID_TYPE_NCID`.
  - Hashing: SipHash keyed by random `hash_key[2]` (`RAND_bytes_ex`) to reduce hash collision abuse.
  - Sequence management:
    - ODCID uses fixed `LCIDM_ODCID_SEQ_NUM`.
    - Generated IDs use per-connection `next_seq_num`.

- **Dependencies**
  - `internal/quic_types.h`, `quic_vlint.h`, SipHash, LHASH, RAND, OpenSSL alloc/ref/error.
  - QUIC CID helpers (`ossl_quic_conn_id_eq`, random CID generation).

- **Integration role**
  - Supports QUIC transport CID lifecycle requirements (initial CID, NEW_CONNECTION_ID issuance, RETIRE_CONNECTION_ID processing).
  - `opaque` binds CIDs to higher-level connection/channel identity without embedding transport details.

- **Risks / sharp edges**
  - Non-thread-safe on its own (no internal locking); callers must serialize access.
  - `ossl_quic_lcidm_bind_channel()` deletes whole conn on insert failure path; behavior must remain intentional.
  - Retirement logic excludes ODCID and rejects retire if target equals packet DCID (protocol guard); easy to break with refactors.
  - Collision retry cap (`MAX_RETRIES=8`) can fail under extreme entropy issues/fuzzing scenarios.

- **Study notes**
  - Focus on dual-index invariants: every `QUIC_LCID` must exist in both global and per-conn tables.
  - Review `ossl_quic_lcidm_retire()` and `retire_for_conn()` for protocol-correct retirement order (lowest seq < `retire_prior_to`).

---

## `sources/security/openssl/ssl/quic/quic_local.h`

- **Purpose**
  - Core internal QUIC APL object structure definitions and shared declarations used by QUIC SSL implementation.

- **Important symbols / configuration**
  - `struct quic_xso_st` (QSSO): stream wrapper state, AON write tracking, per-stream mode/options, `last_error`.
  - `struct quic_conn_st` (QCSO): connection wrapper holding `tls`, `listener/domain`, `engine/port/ch`, default stream policy/state, shutdown flags.
  - `struct quic_listener_st` (QLSO), `struct quic_domain_st` (QDSO): listener/domain wrappers.
  - `IMPLEMENT_quic_meth_func` macro: builds `SSL_METHOD` tables wired to QUIC method functions.

- **Dependencies**
  - Pulls nearly all QUIC internal modules (`channel`, `reactor`, `thread_assist`, `stream`, FC, TLS bridge) and `ssl_local.h`.

- **Integration role**
  - Defines the in-memory contract that `quic_impl.c`, `quic_obj.c`, and method wiring rely on.
  - Central place for state flags that drive runtime behavior (default stream creation, blocking, shutdown, listener pending semantics).

- **Risks / sharp edges**
  - Bitfield/state proliferation; semantic drift between comments and usage is a likely maintenance hazard.
  - `QUIC_CONNECTION` comment notes about channel instantiation timing vs current code paths should be kept synchronized.

- **Study notes**
  - Track each field’s owner and mutation sites before changing lifecycle logic.
  - AON-related fields in `quic_xso_st` are critical for `SSL_MODE_ENABLE_PARTIAL_WRITE` compatibility.

---

## `sources/security/openssl/ssl/quic/quic_method.c`

- **Purpose**
  - Defines exported QUIC `SSL_METHOD` constructors using `IMPLEMENT_quic_meth_func`.

- **Important symbols / configuration**
  - Methods:
    - `OSSL_QUIC_method`
    - `OSSL_QUIC_client_method`
    - `OSSL_QUIC_client_thread_method`
    - `OSSL_QUIC_server_method`
  - All use `OSSL_QUIC_ANY_VERSION`; role is selected by subsequent `SSL_set_accept_state` / `SSL_set_connect_state` or method-specific accept/connect function pointers.

- **Dependencies**
  - `quic_local.h` macro and QUIC method function symbols.

- **Integration role**
  - Entry point mapping for users selecting QUIC method via `SSL_CTX_new`/`SSL_new` family.

- **Risks / sharp edges**
  - Wrong method/object pairing is guarded later (`ossl_quic_new` rejects `OSSL_QUIC_server_method` in `SSL_new` path); this split behavior can surprise users.

- **Study notes**
  - This file is thin by design; behavior mostly comes from macro expansion in `quic_local.h` and functions in `quic_impl.c`.

---

## `sources/security/openssl/ssl/quic/quic_obj.c`

- **Purpose**
  - Implements `QUIC_OBJ` base-object initialization, hierarchy cache resolution, and blocking capability/desire logic.

- **Important symbols / configuration**
  - `ossl_quic_obj_init()`: initializes SSL base + QUIC hierarchy metadata (parent, leader roles, engine/port cache, domain flags).
  - `obj_update_cache()`: resolves/caches event leader and port leader by climbing `parent_obj`.
  - Blocking APIs:
    - `ossl_quic_obj_can_support_blocking()`
    - `ossl_quic_obj_desires_blocking()`
    - `ossl_quic_obj_blocking()`
    - `ossl_quic_obj_set_blocking_mode()`
  - Handshake layer accessor: `ossl_quic_obj_get0_handshake_layer()` only returns for QCSO.

- **Dependencies**
  - `quic_obj_local.h`, `quic_local.h`, internal SSL unwrap helpers, reactor/engine poll descriptor updates.

- **Integration role**
  - Foundational utility consumed throughout `quic_impl.c` for leader/resource lookup and blocking semantics inheritance.

- **Risks / sharp edges**
  - Correctness depends on parent hierarchy invariants (`init_done`, event leader at root).
  - Blocking decision is dynamic (requested mode + pollability); assumptions about stable mode can be wrong across BIO changes.

- **Study notes**
  - Understand distinction between “desires blocking” and “can support blocking” before debugging wait behavior.

---

## `sources/security/openssl/ssl/quic/quic_obj_local.h`

- **Purpose**
  - Internal definition of `QUIC_OBJ` base type and inline helpers for leader/resource resolution in QUIC APL object hierarchies.

- **Important symbols / configuration**
  - `struct quic_obj_st` fields:
    - Parent linkage, cached leaders, engine/port pointers.
    - Role flags (`is_event_leader`, `is_port_leader`), domain flags.
    - inherited behavior controls (`req_blocking_mode`, `event_handling_mode`).
  - Blocking mode enum: `INHERIT`, `NONBLOCKING`, `BLOCKING`.
  - Core API declarations (`ossl_quic_obj_init`, blocking helpers, handshake-layer accessor).
  - Convenience inlines for mutex/reactor/libctx/propq and leader SSL retrieval.

- **Dependencies**
  - Internal predefs, engine interfaces, `ssl_local.h`.

- **Integration role**
  - Shared contract between object-implementation layer (`quic_obj.c`) and high-level API layer (`quic_impl.c`).
  - Encodes dynamic “leader role” model (event/port leadership not fixed by object type).

- **Risks / sharp edges**
  - Cached leader assumptions require disciplined updates when hierarchy changes.
  - Event handling mode inheritance mirrors blocking-mode inheritance; both can be misread if caller expects per-object absolute settings.

- **Study notes**
  - Use the hierarchy legend in comments as the mental model; most subtle behavior in QUIC object routing comes from this file.

