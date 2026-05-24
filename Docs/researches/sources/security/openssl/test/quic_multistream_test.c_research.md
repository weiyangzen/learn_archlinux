# Research: sources/security/openssl/test/quic_multistream_test.c

Source group: `group-027099-d49015b896a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/quic_multistream_test.c`

- **Purpose**: Large QUIC end-to-end/scripted regression suite for multistream behavior, shutdown semantics, feature negotiation, threading modes, and malformed/fault-injected frame handling.
- **Core design**: A mini DSL (`script_op`, `OP_*` macros, `OPK_*` opcodes) drives `run_script_worker()`; each script is a deterministic scenario over client (`SSL*`) + test server (`QUIC_TSERVER*`).
- **Important symbols/config**:
  - `struct helper`/`helper_local`: owns sockets, BIOs, client/server handles, stream maps, fault injector, virtual time state, thread sync objects.
  - Stream naming/mapping via `STREAM_INFO` + `LHASH`.
  - ID helpers: `C_BIDI_ID`, `S_BIDI_ID`, `C_UNI_ID`, `S_UNI_ID`, `ANY_ID`.
  - Control toggles: blocking vs nonblocking, free-order variants, explicit/implicit event handling, tick inhibition.
  - Dynamic forbidden-frame tests: `forbidden_frame_types[]`, `test_dyn_frame_types()`.
- **Dependencies**:
  - Public OpenSSL QUIC/SSL APIs (`SSL_new_stream`, `SSL_accept_stream`, `SSL_poll`, `SSL_shutdown_ex`, feature getters/setters).
  - Internal QUIC test/server internals (`internal/quic_tserver.h`, `quic_channel`, `quic_engine`, wire helpers).
  - Fault harness (`helpers/quictestlib.h`, `QTEST_FAULT`, packet/handshake/datagram listeners).
- **Integration role**: This is a high-coverage behavioral gate for QUIC stream/state-machine correctness across normal flow, concurrency, edge conditions, and protocol violations.
- **Risks/fragility**:
  - Timing-sensitive logic (`OP_SLEEP`, polling loops, spin-again) may be flaky on slow/loaded CI.
  - Complex thread coordination (`s_lock/s_unlock`, server helper thread, child scripts) is race-prone.
  - Heavy use of internal headers couples test stability to internals.
  - Global/script-shared state (`do_mutation`, `hdr_to_free`, scratch/inject words) can be brittle if execution model changes.
- **Study notes**:
  - Read in layers: runner (`run_script_worker`) -> helper lifecycle (`helper_init/cleanup`) -> script families (basic streams, resets/shutdown, fault injection, transport parameter config).
  - Scripts `21+` are valuable protocol-negative references for expected QUIC close codes.
  - `test_script()` multiplies each script by `free_order` and `blocking` variants (except one redundant case).

---

## `sources/security/openssl/test/quic_newcid_test.c`

- **Purpose**: Validates handling of injected `NEW_CONNECTION_ID` and DCID migration behavior.
- **Important symbols/config**:
  - `add_ncid_frame_cb()`: prepends a synthetic NEW_CONNECTION_ID frame once.
  - `test_ncid_frame(int fail)`: runs success/failure variants (`ADD_ALL_TESTS(..., 2)`).
  - `conn_id`: expected replacement CID (`len=8`) used in non-fail path.
- **Dependencies**:
  - QUIC object/bootstrap helpers from `helpers/quictestlib.h`.
  - `QTEST_FAULT` packet injection.
  - `ossl_quic_tserver_set_new_local_cid()` to align server routing in success case.
- **Integration role**: Focused interoperability check that client can continue exchanging app data after NEW_CONNECTION_ID, and that mismatched server CID setup breaks as expected.
- **Risks/fragility**:
  - Assumes small writes are read “in one go”; comment acknowledges fragmentation risk.
  - Behavior depends on CID length/server receive path constraints.
- **Study notes**:
  - Compare `fail=0` vs `fail=1` path to understand required server-side CID state updates after NCID injection.

---

## `sources/security/openssl/test/quic_qlog_test.c`

- **Purpose**: Verifies qlog emission formatting/content and qlog filter parser semantics.
- **Important symbols/config**:
  - `expected[]`: byte-precise JSON-SEQ golden output (includes RS `0x1E` + newline framing).
  - `test_qlog()`: emits events via `QLOG_EVENT_*` macros and compares sink buffer exactly.
  - `filters[]` + `test_qlog_filter()`: table-driven validation of include/exclude filter grammar and effective event enablement.
  - `now()` callback + `last_time`: deterministic delta-time behavior.
- **Dependencies**:
  - Internal qlog API (`internal/qlog.h`), `BIO_s_mem`.
  - Event-type enums (`QLOG_EVENT_TYPE_*`).
- **Integration role**: Serves as serialization/contract test for qlog tooling compatibility and filter language behavior.
- **Risks/fragility**:
  - Exact byte golden output is sensitive to any legitimate formatting/ordering changes.
  - Filter tests encode parser policy tightly; small grammar adjustments can break many cases.
- **Study notes**:
  - Good reference for expected JSON-SEQ structure and filter language edge cases (wildcards, prefixes, invalid tokens).

---

## `sources/security/openssl/test/quic_rcidm_test.c`

- **Purpose**: Unit-tests receive-connection-ID manager (`QUIC_RCIDM`) state transitions.
- **Important symbols/config**:
  - `test_rcidm(int idx)`: three modes (client w/ ODCID, client w/ Retry ODCID, server/no ODCID).
  - Exercises `add_from_initial`, `add_from_ncid`, handshake-complete promotion, preferred-DCID change notifications, retire queue (`peek/pop`), and `request_roll`.
- **Dependencies**:
  - Internal RCIDM API (`internal/quic_rcidm.h`), connection-id compare helper.
- **Integration role**: Validates CID lifecycle bookkeeping that underpins migration/rotation behavior at transport layer.
- **Risks/fragility**:
  - Strongly tied to current sequencing semantics (e.g., when “preferred” switches, retire queue ordering).
  - Internal-only API test; refactors can require synchronized test rewrites.
- **Study notes**:
  - Track expected `num_active`, `num_retiring`, and preferred CID after each transition; this file is a concise state-machine spec for RCIDM behavior.

