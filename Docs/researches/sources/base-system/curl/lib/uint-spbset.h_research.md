# Research: sources/base-system/curl/lib/uint-spbset.h

Source group: `group-001345-346b365d67a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/lib/telnet.c`
- **Purpose**: Full TELNET protocol handler for libcurl (`Curl_protocol_telnet`), including option negotiation, subnegotiation, terminal/env option handling, and interactive I/O loop.
- **Important symbols/config**:
  - `struct TELNET`: per-easy-handle TELNET session state (RFC1143 negotiation arrays, suboptions, dyn output buffer, FSM state).
  - RFC1143 states: `CURL_NO/YES/WANTYES/WANTNO`, queues `usq/himq`.
  - Receive FSM: `TelnetReceive` (`CURL_TS_DATA`, `IAC`, `WILL/WONT/DO/DONT`, `SB/SE`, etc.).
  - Meta storage key: `CURL_META_TELNET_EASY`.
  - Option parsing via `CURLOPT_TELNETOPTIONS` in `check_telnet_options()`.
- **Dependencies**: `transfer.h`/`Curl_xfer_recv|send`, `select.h` polling, socket I/O (`swrite`, `read`, `recv`/Winsock APIs), `arpa_telnet.h` constants, progress/meta APIs.
- **Integration role**: Implements both protocol handler entrypoints and protocol-specific data path; negotiates only after peer initiates (avoids accidental TELNET negotiation with non-TELNET servers).
- **Risks**:
  - Many direct `swrite()` calls do not handle partial writes explicitly.
  - Complex negotiation state machine is correctness-sensitive (racey/odd peers).
  - Option input restrictions are strict (non-ASCII rejected for key fields; embedded IAC disallowed).
  - Blocking-style loops (especially telnet interactive mode) rely on correct timeout/poll behavior.
- **Study notes**:
  - Start with `telnet_do()` control flow (Windows vs non-Windows branches).
  - Then trace `telrcv()` FSM + `rec_*()` negotiation handlers.
  - Finally review `check_telnet_options()` + `suboption()` for user-facing behavior.

## FILE: `sources/base-system/curl/lib/telnet.h`
- **Purpose**: Public internal declaration for TELNET protocol handler symbol.
- **Important symbols/config**: `extern const struct Curl_protocol Curl_protocol_telnet;`, gated by `#ifndef CURL_DISABLE_TELNET`.
- **Dependencies**: `Curl_protocol` type from core protocol framework.
- **Integration role**: Lets URL/protocol dispatch register and call TELNET implementation.
- **Risks**: Minimal; compile-time feature gating must stay consistent with `.c`.
- **Study notes**: Cross-check with protocol table wiring where schemes are registered.

## FILE: `sources/base-system/curl/lib/tftp.c`
- **Purpose**: TFTP protocol implementation (RRQ/WRQ/OACK/DATA/ACK/Error), with upload/download state machine over UDP.
- **Important symbols/config**:
  - `struct tftp_conn`: per-connection transfer state, packet buffers, block counters, retries, timeouts, pinned remote endpoint.
  - State/event enums: `tftp_state_t`, `tftp_event_t`.
  - Options: `blksize`, `tsize`, `timeout`; default block size `512`.
  - Meta key: `CURL_META_TFTP_CONN`.
- **Dependencies**: UDP socket I/O (`sendto`/`recvfrom`), progress APIs, URL decode, timeout helpers, connection meta/pollset integration.
- **Integration role**: Implements protocol callbacks (`setup_connection`, `do`, `connect_it`, `connecting`, `doing`, `pollset`) so TFTP can run in multi state machine and complete in DO/DOING.
- **Risks**:
  - Timeout/retry logic depends on `time()` seconds granularity.
  - No connection reuse by design (`connclose(conn, "TFTP")`) impacts performance but is expected for UDP/TFTP.
  - Strict packet parsing; malformed/short packets push timeout/error paths.
  - OACK handling rejects server `blksize` above requested (intentional but interoperability-sensitive).
- **Study notes**:
  - Read `tftp_state_machine()` plus `tftp_send_first()/tftp_rx()/tftp_tx()`.
  - Then inspect `tftp_receive_packet()` and `tftp_parse_option_ack()` for protocol compliance.
  - Follow timeout path via `tftp_state_timeout()` and retry fields.

## FILE: `sources/base-system/curl/lib/tftp.h`
- **Purpose**: TFTP protocol declarations and limits.
- **Important symbols/config**:
  - `Curl_protocol_tftp` extern (feature-gated by `CURL_DISABLE_TFTP`).
  - Global bounds: `TFTP_BLKSIZE_MIN 8`, `TFTP_BLKSIZE_MAX 65464`.
- **Dependencies**: core protocol framework.
- **Integration role**: Shared constants used by setopt validation / TFTP implementation.
- **Risks**: Bound mismatches with callers could cause parse/setopt inconsistencies.
- **Study notes**: Verify setopt path enforces these bounds before `tftp_connect()` uses requested size.

## FILE: `sources/base-system/curl/lib/thrdpool.c`
- **Purpose**: Generic internal worker thread pool with dynamic sizing, idle timeout, and join/detach destruction modes.
- **Important symbols/config**:
  - `struct curl_thrdpool`: callbacks, lock/condvars, active `slots`, `zombies`, min/max threads, idle timeout, refcount.
  - `struct thrdslot`: worker thread state, item description/timeout metadata for tracing.
  - Core APIs: `Curl_thrdpool_create/destroy/signal/await_idle/set_props`.
- **Dependencies**: `curl_threads` primitives, linked-list infra, timed waits, optional verbose tracing.
- **Integration role**: Base execution engine for queue-driven async subsystems (notably `thrdqueue`).
- **Risks**:
  - Callback contract is lock-sensitive (`fn_take`/`fn_return` under pool lock, `fn_process` outside lock).
  - Destroy with `join=false` detaches live threads; resource ownership relies on callback correctness.
  - Refcount/lifecycle (`thrdpool_unlink`) is subtle; misuse can cause leaks or premature free.
- **Study notes**:
  - Trace worker loop `thrdslot_run()` first.
  - Then read lifecycle paths: create/start, zombie join, destroy(join/detach), unlink/refcount.

## FILE: `sources/base-system/curl/lib/thrdpool.h`
- **Purpose**: Public internal contract for thread pool callbacks and APIs.
- **Important symbols/config**:
  - Callback types: `take/process/return`.
  - Pool properties: `min_threads`, `max_threads`, `idle_time_ms`.
  - Optional debug trace API.
- **Dependencies**: threading enabled via `USE_THREADS`.
- **Integration role**: Defines strict callback threading/ownership semantics for pool users.
- **Risks**: Misunderstanding callback lock context can deadlock or violate ownership.
- **Study notes**: Treat callback comments as normative behavior spec.

## FILE: `sources/base-system/curl/lib/thrdqueue.c`
- **Purpose**: Queue abstraction built on `thrdpool`; supports submit/process/collect workflow with optional per-item timeout and event callback.
- **Important symbols/config**:
  - `struct curl_thrdq`: send queue, receive queue, pool, callbacks, max queue length.
  - `struct thrdq_item`: item wrapper with description and timeout metadata.
  - APIs: `Curl_thrdq_create/destroy/send/recv/clear/set_props`.
- **Dependencies**: `thrdpool`, `llist`, mutex/cond primitives, timing helpers.
- **Integration role**: Producer/consumer bridge for async work inside libcurl components requiring threaded processing.
- **Risks**:
  - Timeout applies while waiting in send queue, not while executing.
  - Event callback can run on different threads; caller must be thread-safe.
  - `send()` returns `CURLE_AGAIN` when queue full; callers must handle backpressure.
- **Study notes**:
  - Read flow across `thrdq_tpool_take()` → `thrdq_tpool_process()` → `thrdq_tpool_return()`.
  - Then inspect ownership transitions in `send()`/`recv()` and destruction path.

## FILE: `sources/base-system/curl/lib/thrdqueue.h`
- **Purpose**: API contract for threaded queue wrapper.
- **Important symbols/config**:
  - Queue events enum (`CURL_THRDQ_EV_ITEM_DONE`).
  - Item `free/process` callbacks and event callback signatures.
  - Queue sizing/threading props and `timeout_ms` semantics in `send()`.
- **Dependencies**: `USE_THREADS`, timediff type.
- **Integration role**: Defines queue ownership and callback behavior for embedding components.
- **Risks**: Caller must treat callback execution as cross-thread and non-serialized.
- **Study notes**: Pay attention to ownership comments (“queue takes ownership” on send success).

## FILE: `sources/base-system/curl/lib/transfer.c`
- **Purpose**: Core transfer engine coordinating low-level send/recv, protocol response writing, pause/rate-limit handling, timeout enforcement, and pre-transfer setup.
- **Important symbols/config**:
  - Main loop: `Curl_sendrecv()` using `sendrecv_dl()` + `sendrecv_ul()`.
  - Transfer setup helpers: `Curl_xfer_setup_*`, `Curl_xfer_set_shutdown`.
  - I/O wrappers: `Curl_xfer_send/recv/write_resp/write_resp_hd`.
  - Preflight and retry: `Curl_pretransfer()`, `Curl_retry_request()`.
- **Dependencies**: connection filter stack, progress system, protocol handler callbacks (`write_resp*`), cookie/HSTS/resolve loading, HTTP/FTP-specific init paths.
- **Integration role**: Shared transport/runtime path for most protocols; protocol handlers hook behavior via `Curl_protocol` callbacks and connection indices.
- **Risks**:
  - Subtle EOS/`CURLE_AGAIN` interplay for multiplexed vs non-multiplexed connections.
  - Retry logic depends on byte counters and reuse flags; wrong flags can cause missed or unsafe retries.
  - Timeout and partial-file checks are centralized; protocol code must set expected sizes correctly.
- **Study notes**:
  - Follow `Curl_sendrecv()` top-down with `CURL_REQ_WANT_*` flags.
  - Then inspect `xfer_setup()` and shutdown paths to understand directionality semantics.
  - Finally review `Curl_pretransfer()` for state resets and side effects.

## FILE: `sources/base-system/curl/lib/transfer.h`
- **Purpose**: Declarations for the core transfer engine and transfer I/O helpers.
- **Important symbols/config**:
  - `Curl_headersep` macro for header matching.
  - Transfer lifecycle and setup APIs (`Curl_pretransfer`, `Curl_sendrecv`, `Curl_xfer_setup_*`).
  - Pause/query/flush/security helpers.
- **Dependencies**: `Curl_easy`, connection/protocol layer contracts.
- **Integration role**: Central interface used by protocol handlers and multi state machine.
- **Risks**: Incorrect use of setup/send/recv APIs can break transfer state invariants.
- **Study notes**: Pair each declaration with implementation in `transfer.c` when tracing behavior.

## FILE: `sources/base-system/curl/lib/uint-bset.c`
- **Purpose**: Dense fixed-capacity bitset for `uint32_t` values (0..nmax-1).
- **Important symbols/config**:
  - `struct uint32_bset` slots of `uint64_t`; `first_slot_used` optimization.
  - Core ops: init/resize/destroy/add/remove/contains/first/next/count/clear/empty.
  - Fallback bit primitives: `Curl_popcount64`, `Curl_ctz64` when platform macros absent.
- **Dependencies**: allocator helpers, portability macros (`CURL_POPCOUNT64`, `CURL_CTZ64`).
- **Integration role**: Utility container for fast membership/iteration in ID-heavy internals.
- **Risks**:
  - Not thread-safe.
  - Capacity-bound: `add` silently fails (`FALSE`) outside range.
  - Iteration correctness depends on callers honoring mutation semantics.
- **Study notes**: Understand `first` + `next` iteration contract and how `first_slot_used` affects scan cost.

## FILE: `sources/base-system/curl/lib/uint-bset.h`
- **Purpose**: API/spec for dense `uint32` bitset utility.
- **Important symbols/config**:
  - Declares container and operations.
  - Documents mutation-safe iteration behavior.
  - Provides fallback declarations for popcount/ctz helpers.
- **Dependencies**: `curl_setup.h` types/macros.
- **Integration role**: Shared utility abstraction for other internals.
- **Risks**: Misreading capacity semantics (`resize(nmax)` rounded to 64-bit slots).
- **Study notes**: Header comments clearly distinguish dense vs sparse alternative (`uint_spbset`).

## FILE: `sources/base-system/curl/lib/uint-hash.c`
- **Purpose**: Simple separate-chaining hash map keyed by `uint32_t`.
- **Important symbols/config**:
  - `struct uint_hash` with fixed slot count and optional value destructor.
  - Lazy table allocation on first `set`.
  - Ops: init/set/get/remove/visit/count/destroy.
- **Dependencies**: allocator helpers; debug init guards.
- **Integration role**: Lightweight keyed storage where integer IDs map to arbitrary pointers.
- **Risks**:
  - No resizing/rehash; performance depends on caller-chosen slot count.
  - Not thread-safe.
  - Destructor behavior on overwrite/remove must match caller ownership model.
- **Study notes**: Check overwrite semantics in `Curl_uint32_hash_set()` (old value destructor runs before replace).

## FILE: `sources/base-system/curl/lib/uint-hash.h`
- **Purpose**: Interface for `uint32_t` hash utility and visit callback.
- **Important symbols/config**:
  - `Curl_uint32_hash_dtor`, `Curl_uint32_hash_visit_cb`.
  - `struct uint_hash` layout and API set.
- **Dependencies**: core types.
- **Integration role**: Reusable map abstraction for modules needing sparse ID→pointer mapping.
- **Risks**: Caller must supply sensible `slots` and ownership-aware destructor.
- **Study notes**: Use `visit` for diagnostics/introspection; not safe for concurrent mutation.

## FILE: `sources/base-system/curl/lib/uint-spbset.c`
- **Purpose**: Sparse bitset for full `uint32_t` domain using linked chunks (efficient for few/clustered values).
- **Important symbols/config**:
  - `struct uint32_spbset_chunk` chunked 256-bit segments (`4 * 64` slots).
  - Sorted chunk list by `offset`; helper `uint32_spbset_get_chunk()`.
  - Ops mirror dense bitset: add/remove/contains/first/next/count/clear/destroy.
- **Dependencies**: dense bitset bit macros (`CURL_CTZ64`, `CURL_POPCOUNT64`), allocators.
- **Integration role**: Memory-efficient set where IDs are sparse/unbounded.
- **Risks**:
  - Not thread-safe.
  - No chunk compaction on remove (empty chunks can remain until clear/destroy).
  - Linked-list traversal cost grows with chunk count.
- **Study notes**: Focus on chunk insertion ordering and `next()` scan behavior across chunk boundaries.

## FILE: `sources/base-system/curl/lib/uint-spbset.h`
- **Purpose**: API/spec for sparse `uint32` bitset.
- **Important symbols/config**:
  - Chunk shape constants: `CURL_UINT32_SPBSET_CH_SLOTS` and mask.
  - Declares add/remove/contains/first/next/count lifecycle APIs.
- **Dependencies**: core types/macros.
- **Integration role**: Alternative to dense bitset when key space is huge but occupancy is low.
- **Risks**: Caller must choose this variant intentionally for sparsity tradeoff.
- **Study notes**: Header comments document mutation-safe iteration semantics.

## FILE: `sources/base-system/curl/lib/uint-table.c`
- **Purpose**: Dense `uint32_t` key table (`void*` array) with automatic free-key assignment.
- **Important symbols/config**:
  - `struct uint32_tbl`: rows array, entry destructor, counts, `last_key_added`.
  - Ops: init/resize/add/get/remove/contains/first/next/count/capacity/clear/destroy.
  - Key assignment is round-robin, never emits `UINT32_MAX`.
- **Dependencies**: allocator helpers, debug guards.
- **Integration role**: Fast O(1) key lookup where capacity is bounded and dense storage is acceptable.
- **Risks**:
  - Not thread-safe.
  - `resize` shrinking drops high-key entries (destructor invoked).
  - `add` fails when full; caller must handle no-space condition.
- **Study notes**: Track destructor invocation points (`clear_rows`) to avoid ownership mistakes.

## FILE: `sources/base-system/curl/lib/uint-table.h`
- **Purpose**: Interface and behavioral contract for uint32-key table utility.
- **Important symbols/config**:
  - Entry destructor typedef.
  - Capacity/count/get/add/remove/contains/iter APIs.
  - Iteration semantics under concurrent mutation (documented).
- **Dependencies**: core types/macros.
- **Integration role**: Standardized table API for modules that need compact ID-indexed storage.
- **Risks**: Header typo in comment (“tryn”) is cosmetic; semantics are in code.
- **Study notes**: Treat it as fixed-capacity key allocator + storage, not a hash/map replacement.

