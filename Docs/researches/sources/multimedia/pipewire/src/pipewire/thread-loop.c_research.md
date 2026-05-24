# Research: sources/multimedia/pipewire/src/pipewire/thread-loop.c

Source group: `group-025656-ece358d5e008`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/pipewire/stream.c`

**Purpose**
- Core `pw_stream` implementation: lifecycle (`new/connect/disconnect/destroy`), SPA node facade, parameter negotiation, buffer queueing, timing, and process triggering for capture/playback streams.

**Important symbols / configuration**
- Internal structs: `stream`, `buffer`, `queue`, `param`, `control`.
- Hard limits: `MAX_BUFFERS=64`, `MAX_VALUES=256`; ringbuffer mask `MASK_BUFFERS`.
- State helpers: `stream_set_state()`, `copy_position()`, `emit_node_info()`, `emit_port_info()`.
- Param path: `add_param()/clear_params()/update_params()`, `impl_set_param()`, `impl_port_set_param()`.
- Buffer path: `impl_port_use_buffers()`, `pw_stream_dequeue_buffer()`, `pw_stream_queue_buffer()`, `pw_stream_return_buffer()`, `clear_buffers()`.
- Processing path: `impl_node_process_input()` / `impl_node_process_output()`, `call_process()`, `pw_stream_trigger_process()`.
- Properties/env knobs in connect: stream flags + `PIPEWIRE_NODE`, `PIPEWIRE_AUTOCONNECT`, `PIPEWIRE_PROPS`, `PIPEWIRE_QUANTUM`, `PIPEWIRE_LATENCY`, `PIPEWIRE_RATE`; mlock behavior via context settings and stream props (`mem.allow-mlock`, `mem.warn-mlock`).

**Dependencies**
- Heavy SPA usage: pod/param parsing, node/io interfaces, ringbuffer, latency utils, atomic/seq macros.
- PipeWire core/node/proxy/factory/context APIs for exporting and driving stream-backed nodes.
- OS APIs: `mmap/munmap/mlock`, `clock_gettime`.

**Integration role**
- This is the high-level client stream API’s behavioral center; headers expose API, this file enforces threading expectations (`ensure_loop`), marshals events to app listeners, and bridges app callbacks to graph scheduling semantics.

**Risks**
- Concurrency complexity across main loop vs data loop vs RT callback paths (`pending_drain`, `trigger_done_rt`, atomic busy counters).
- Buffer lifecycle hazards if app misuses dequeue/queue ordering; code guards but still sensitive.
- `mlock` failures are tolerated but performance-sensitive.
- Behavior toggles by many flags/properties/env values; hard to reason about without full runtime config.

**Study notes**
- Read in passes: lifecycle first (`stream_new`, `pw_stream_connect`, disconnect/destroy), then process loop + queue semantics, then param/control negotiation.
- Track direction-dependent logic carefully; input/output semantics invert several queue paths.
- The adapter path for audio/video vs direct node path for other media types is central design split.

---

## `sources/multimedia/pipewire/src/pipewire/stream.h`

**Purpose**
- Public stream API contract and extensive behavioral docs for negotiation, buffer usage, timing, driving/lazy scheduling, and callbacks.

**Important symbols / configuration**
- Types: `enum pw_stream_state`, `struct pw_buffer`, `struct pw_stream_control`, `struct pw_time`, `struct pw_stream_events`.
- Flags: `enum pw_stream_flags` including RT/process/driver/trigger/async/early-process/rt-trigger-done.
- API surface: create/connect/update params/controls/buffer dequeue-queue/time/flush/trigger/rate.

**Dependencies**
- SPA buffer/param/pod command/event types; PipeWire loop/core/port headers.

**Integration role**
- Canonical user-facing API that maps to `stream.c` internals; docs explain expected callback threading and stream state transitions.

**Risks**
- Misinterpreting `PW_DIRECTION_*` wording can cause reversed app behavior.
- RT callbacks (`PW_STREAM_FLAG_RT_PROCESS`, `PW_STREAM_FLAG_RT_TRIGGER_DONE`) require strict RT-safe app code.

**Study notes**
- Keep this header paired with `stream.c` to map guarantees vs implementation details.
- `pw_time` docs are critical for sync/latency-sensitive applications.

---

## `sources/multimedia/pipewire/src/pipewire/thread-loop.c`

**Purpose**
- Implements `pw_thread_loop`: runs a `pw_loop` in a dedicated thread with lock/signal/wait helpers for synchronous-style use.

**Important symbols / configuration**
- `struct pw_thread_loop` fields: `loop`, `thread`, `running`, `start_signal`, `created`.
- Thread main: `do_loop()` iterates `pw_loop_iterate(..., -1)` until stop.
- Lifecycle: `pw_thread_loop_new(_full)`, `start`, `stop`, `destroy`.
- Sync API: `lock/unlock`, `signal/wait`, `timed_wait(_full)`, `accept`, `in_thread`.

**Dependencies**
- `pthread`, SPA thread support, PipeWire loop primitives.

**Integration role**
- Convenience threading wrapper used by apps/components that need PipeWire async internals without running their own event dispatch model.

**Risks**
- Stop must happen without lock held (documented in header); misuse can deadlock.
- `start_signal` property changes startup handshake behavior and can affect caller expectations.

**Study notes**
- Compare lock/signal semantics with plain `pw_loop` to understand added abstraction.
- Error behavior mainly logs + errno-style returns; caller must enforce discipline.

---

## `sources/multimedia/pipewire/src/pipewire/thread-loop.h`

**Purpose**
- Public API and usage guidance for threaded loop wrapper.

**Important symbols / configuration**
- `struct pw_thread_loop_events` (`destroy` only).
- APIs for create/start/stop/lock/wait/signal/timed wait/thread check.
- Documentation explicitly defines lock requirements and callback threading expectations.

**Dependencies**
- `pipewire/loop.h`.

**Integration role**
- Consumer-facing contract for `thread-loop.c`.

**Risks**
- API requires strict lock protocol; violating “must be called with loop locked” preconditions leads to races/deadlocks.

**Study notes**
- Treat this as operational guide; comments are as important as signatures.

---

## `sources/multimedia/pipewire/src/pipewire/thread.c`

**Purpose**
- Default thread utility implementation backing `spa_thread_utils` integration for PipeWire.

**Important symbols / configuration**
- `pw_thread_fill_attr()` reads `SPA_KEY_THREAD_STACK_SIZE`.
- `impl_create()` supports configurable thread creator pointer via `SPA_KEY_THREAD_CREATOR`.
- Optional thread settings from props: `SPA_KEY_THREAD_NAME`, `SPA_KEY_THREAD_AFFINITY`, `SPA_KEY_THREAD_RESET_ON_FORK`.
- RT APIs exist but default impl returns `-ENOTSUP` (`impl_acquire_rt/drop_rt`).
- Global provider: `pw_thread_utils_get()` returns static `default_impl`.

**Dependencies**
- `pthread`, CPU affinity APIs, SPA dict/json/thread utils.

**Integration role**
- Lower-level portability layer used indirectly by components like thread loop startup.

**Risks**
- RT priority acquisition is not implemented in default backend.
- Affinity parsing is permissive; malformed input mostly no-ops.
- Platform shims for `pthread_setname_np` are conditional and may differ by target.

**Study notes**
- If investigating RT behavior, this file shows why backend-specific thread utils may be needed.

---

## `sources/multimedia/pipewire/src/pipewire/thread.h`

**Purpose**
- Public thin wrapper API around `spa_thread_utils` with PipeWire defaults.

**Important symbols / configuration**
- Deprecated `pw_thread_utils_set()` (now no-op in implementation).
- Inline wrappers: create/join/get RT range/acquire/drop.
- `PW_API_THREAD_IMPL` allows header-only inline or exported mode.

**Dependencies**
- SPA thread support.

**Integration role**
- Convenience and ABI surface for thread utility access across PipeWire code/users.

**Risks**
- Callers expecting `pw_thread_utils_set()` to swap implementation will be surprised (deprecated behavior).

**Study notes**
- Pair with `thread.c` to understand actual backend immutability.

---

## `sources/multimedia/pipewire/src/pipewire/timer-queue.c`

**Purpose**
- Ordered timer queue built atop one loop timer source; schedules and dispatches user callbacks by earliest timeout.

**Important symbols / configuration**
- `struct pw_timer_queue`: loop, sorted entry list, `next_timeout`, timer source.
- Core flow: `pw_timer_queue_add()` inserts sorted by `timespec_compare()`, `rearm_timer()` arms/disarms loop timer, `timer_timeout()` pops one timer and invokes callback.
- Cancellation: `pw_timer_queue_cancel()` removes entry and rearms.

**Dependencies**
- `pw_loop_add_timer`, `pw_loop_update_timer`, SPA list, `CLOCK_MONOTONIC`.

**Integration role**
- Utility scheduling primitive for components needing many logical timers without many loop sources.

**Risks**
- Appears single-thread-assumed; no internal locking.
- Only one expired timer processed per callback; bursty queues depend on repeated rearms.
- `spa_list_append(&iter->link, ...)` relies on list macro semantics; correctness depends on SPA list implementation details.

**Study notes**
- New file (copyright 2025), worth extra review for maturity and edge cases.

---

## `sources/multimedia/pipewire/src/pipewire/timer-queue.h`

**Purpose**
- Public API/types for timer queue utility.

**Important symbols / configuration**
- `struct pw_timer` (intrusive link, owning queue pointer, timeout, callback/data, padding reserve).
- APIs: `new/destroy/add/cancel`.

**Dependencies**
- `pipewire/loop.h`.

**Integration role**
- Header contract for `timer-queue.c`.

**Risks**
- Intrusive `pw_timer` means caller must preserve object lifetime until fired/cancelled.

**Study notes**
- `padding[16]` suggests ABI/extensibility reservation; avoid depending on struct internals beyond documented fields.

---

## `sources/multimedia/pipewire/src/pipewire/type.h`

**Purpose**
- Declares PipeWire type namespace roots and type info lookup entrypoint.

**Important symbols / configuration**
- Namespace constants: `PW_TYPE_FIRST`, `PW_TYPE_INFO_*`.
- Function: `pw_type_info()`.

**Dependencies**
- SPA type system (`spa/utils/type.h`).

**Integration role**
- Shared metadata/type naming base used across API/debug/type introspection code.

**Risks**
- Minimal logic; mostly ABI/constant stability concern.

**Study notes**
- Useful reference when tracing debug/type name resolution paths.

---

## `sources/multimedia/pipewire/src/pipewire/utils.c`

**Purpose**
- Misc shared utilities: string splitting/strv helpers, JSON-relaxed string array parsing, randomness helpers, reallocarray compatibility.

**Important symbols / configuration**
- String APIs: `pw_split_walk`, `pw_split_strv`, `pw_split_ip`, `pw_strip`.
- Strv APIs: `pw_strv_parse`, `pw_strv_find`, `pw_strv_find_common`, `pw_free_strv`.
- Random APIs: `pw_getrandom`, fallback `pw_random`, init `pw_random_init`.
- Memory API: `pw_reallocarray` with overflow check fallback.

**Dependencies**
- SPA JSON/log/overflow helpers; OS random sources (`getrandom` or `/dev/urandom`).

**Integration role**
- Common helper library used broadly across PipeWire internals and possibly applications.

**Risks**
- `pw_random` fallback is explicitly weak PRNG; unsuitable for cryptographic use.
- `pw_split_strv` tokenization semantics keep remainder in final token when max hit; caller must understand behavior.
- `pw_strv_parse` logs parse warnings and may return empty array-like results after errors.

**Study notes**
- Good target for unit tests because behavior is deterministic and reused widely.

---

## `sources/multimedia/pipewire/src/pipewire/utils.h`

**Purpose**
- Public declarations/macros for utility functions and small portability helpers.

**Important symbols / configuration**
- Declares all split/strv/random/realloc helpers.
- Defines fallback `ENODATA` if absent.
- Convenience macros: `strndupa`, `strdupa`, `pw_rand32`, `PW_DEPRECATED(...)`.
- Auto-cleanup helper: `SPA_DEFINE_AUTO_CLEANUP(pw_strv, ...)`.

**Dependencies**
- SPA cleanup/defs/pod; libc headers.

**Integration role**
- Primary include for consumers of `utils.c` functionality.

**Risks**
- Stack-allocation macros (`strdupa/strndupa`) can be unsafe with unbounded input.
- `PW_DEPRECATED` macro behavior changes based on `PW_ENABLE_DEPRECATED`.

**Study notes**
- Check compile flags and deprecation mode when auditing warning behavior.

---

## `sources/multimedia/pipewire/src/pipewire/version.h.in`

**Purpose**
- Template header for generated version/API macros and runtime version check declarations.

**Important symbols / configuration**
- `pw_get_headers_version()` macro string from configure-time substitutions.
- Runtime functions: `pw_get_library_version()`, `pw_check_library_version(...)`.
- Macros: `PW_API_VERSION`, `PW_MAJOR/MINOR/MICRO`, `PW_CHECK_VERSION(...)`.

**Dependencies**
- Build-system substitution (`@PIPEWIRE_*@` placeholders).

**Integration role**
- Compile-time and runtime compatibility checks for apps/plugins.

**Risks**
- Header/library mismatch can mislead feature checks if consumers rely only on headers.
- Template file itself is not final installed header; generated output must be inspected in build artifacts.

**Study notes**
- Distinguish header version macro vs linked library runtime version function.

---

## `sources/multimedia/pipewire/src/pipewire/work-queue.c`

**Purpose**
- Deferred work queue tied to a loop event source; coordinates immediate, async-completion, and `-EBUSY` serialized work items.

**Important symbols / configuration**
- `struct work_item` fields: `obj`, `id`, `seq`, callback, result.
- `process_work_queue()` executes ready items; async items wait for `pw_work_queue_complete()`.
- `pw_work_queue_add()` behavior split:
- Async (`SPA_RESULT_IS_ASYNC`) waits by sequence.
- `-EBUSY` waits and only runs when at queue head.
- Other results queue for immediate event-driven callback.
- Cancellation/completion APIs wake event source for re-processing.

**Dependencies**
- SPA result/type macros, SPA intrusive lists, `pw_loop_add_event/signal_event`.

**Integration role**
- General deferred-callback mechanism to serialize object work across async boundaries in loop context.

**Risks**
- No explicit locking; assumes loop-thread ownership for queue mutation.
- `-EBUSY` head-of-queue rule can starve lower items if front item never becomes runnable.
- `counter` wraparound handling avoids `SPA_ID_INVALID` but still eventually reuses IDs.

**Study notes**
- Understand caller contracts for `obj` lifetime and `seq` completion delivery to avoid dangling callbacks.

---

## `sources/multimedia/pipewire/src/pipewire/work-queue.h`

**Purpose**
- Public API declarations for work queue utility.

**Important symbols / configuration**
- `pw_work_func_t(obj,data,res,id)`.
- APIs: `new/destroy/add/cancel/complete`.

**Dependencies**
- `pipewire/loop.h`.

**Integration role**
- Header contract consumed by internal modules that need deferred or async completion work dispatch.

**Risks**
- API does not enforce threading model; misuse outside loop discipline can race.

**Study notes**
- Pair with `work-queue.c` to understand exact `res` and callback timing semantics.

