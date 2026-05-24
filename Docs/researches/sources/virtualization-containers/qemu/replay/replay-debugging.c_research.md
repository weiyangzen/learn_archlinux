# Research: sources/virtualization-containers/qemu/replay/replay-debugging.c

Source group: `group-036574-e29d8714cdf4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/replay/meson.build`
- **Purpose:** Build wiring for replay subsystem sources.
- **Important symbols/configuration:** `system_ss.add(when: 'CONFIG_TCG', if_true: files(...), if_false: files('stubs-system.c'))`.
- **Dependencies:** Tied to `CONFIG_TCG` build option.
- **Integration role:** Compiles full replay implementation only for TCG builds; otherwise links replay stubs.
- **Risks:** Feature availability differs by build config; runtime commands may exist but report unsupported in stub mode.
- **Study notes:** This is the top-level feature gate for everything in this directory.

## `sources/virtualization-containers/qemu/replay/replay-audio.c`
- **Purpose:** Deterministic record/replay for audio input/output events.
- **Important symbols/configuration:** `replay_audio_out`, `replay_audio_in_start`, `replay_audio_in_sample_lr`, `replay_audio_in_finish`, `EVENT_AUDIO_OUT`, `EVENT_AUDIO_IN`, `replay_state.n_audio_samples`.
- **Dependencies:** `replay_mode`, replay mutex assertions, log I/O helpers (`replay_put_qword`, `replay_get_qword`), event sequencing APIs.
- **Integration role:** Captures audio-side nondeterminism into the replay log and restores sample stream during playback.
- **Risks:** Hard abort on missing events; strict sample-count invariant (`n_audio_samples`) can assert if producer/consumer logic diverges.
- **Study notes:** Input path is a mini protocol: start event with sample count, per-sample LR pairs, finish check.

## `sources/virtualization-containers/qemu/replay/replay-char.c`
- **Purpose:** Replay support for character device async reads and write/read-all sync events.
- **Important symbols/configuration:** `char_drivers` registry, `CharEvent`, `replay_register_char_driver`, `replay_chr_be_write`, `EVENT_CHAR_WRITE`, `EVENT_CHAR_READ_ALL`, `EVENT_CHAR_READ_ALL_ERROR`.
- **Dependencies:** `chardev/char.h`, async queue via `replay_add_event`, log serializers/deserializers.
- **Integration role:** Converts backend char traffic into replay events so guest-visible serial/console behavior is deterministic.
- **Risks:** Driver lookup failure exits process; `event->id` serialized as byte but stored as int (implicit range constraint); multiple error paths are fatal (`replay_sync_error`/`exit`).
- **Study notes:** There are two paths: async char-read events queued through replay-events, and direct sync events for write/read-all result reproduction.

## `sources/virtualization-containers/qemu/replay/replay-debugging.c`
- **Purpose:** Debugger-facing replay controls (info, seek, breakpoints, reverse step/continue).
- **Important symbols/configuration:** `replay_is_debugging`, `replay_last_breakpoint`, `replay_last_snapshot`, QMP/HMP handlers (`qmp_replay_*`, `hmp_replay_*`), `replay_seek`, `replay_break`, `replay_gdb_attached`.
- **Dependencies:** monitor/QMP APIs, runstate control (`vm_stop`, `vm_start`), timers, snapshot block/migration APIs.
- **Integration role:** Bridges replay engine instruction counters with user/debugger commands for deterministic time travel.
- **Risks:** Play-mode-only assumptions enforced by errors/asserts; snapshot discovery/load failures alter reverse-debug behavior; callback scheduling complexity around break timer.
- **Study notes:** Reverse continue searches backward using breakpoint memory and snapshot fallback, not full instruction-by-instruction reverse execution.

## `sources/virtualization-containers/qemu/replay/replay-events.c`
- **Purpose:** Central async event queueing, execution, serialization, and playback.
- **Important symbols/configuration:** `Event` queue (`QTAILQ`), `events_enabled`, `replay_add_event`, `replay_save_events`, `replay_read_events`, `ReplayAsyncEventKind`.
- **Dependencies:** AIO/BH, input subsystem, CPU exit (`cpu_exit(first_cpu)`), net/char replay helpers.
- **Integration role:** Normalizes async sources (BH, input, char, block, net) into a single replay stream and deterministic dispatch point.
- **Risks:** Invalid event kind exits; event matching for BH/BLOCK relies on IDs and queue state; immediate execution path when replay disabled may hide ordering bugs in non-replay mode.
- **Study notes:** In replay mode, events are queued and TCG is kicked out of execution loop to process them at controlled boundaries.

## `sources/virtualization-containers/qemu/replay/replay-input.c`
- **Purpose:** Serialization/deserialization for `InputEvent` and replay-aware input submission.
- **Important symbols/configuration:** `replay_save_input_event`, `replay_read_input_event`, `replay_input_event`, `replay_input_sync_event`, per-kind switch over key/btn/rel/abs/mtt.
- **Dependencies:** QAPI input structs, clone visitor (`QAPI_CLONE`), input send/sync impl functions.
- **Integration role:** Captures host input events into replay queue during record; suppresses live injection during playback.
- **Risks:** Enum evolution requires matching serializer updates; malformed log would mis-shape reconstructed events.
- **Study notes:** Uses stack temporary structs then clones into heap object, avoiding manual deep-allocation logic per variant.

## `sources/virtualization-containers/qemu/replay/replay-internal.c`
- **Purpose:** Low-level replay I/O, event framing, mutex/fairness primitives, and icount advancement core.
- **Important symbols/configuration:** `replay_file`, fair lock (`mutex_head`/`mutex_tail`), byte/word/dword/qword put/get APIs, `replay_fetch_data_kind`, `replay_finish_event`, `replay_advance_current_icount`.
- **Dependencies:** runstate stop requests, tracing hooks, main-loop notify, timer callback trigger for breakpoints.
- **Integration role:** Provides foundational binary log protocol + thread synchronization used by all replay modules.
- **Risks:** Read errors are fatal; write errors latched but non-fatal until later; ordering contract (“replay lock before BQL”) is strict and easy to violate in new code.
- **Study notes:** Instruction progress is encoded as `EVENT_INSTRUCTION` deltas; playback consumes deltas and signals iothread when reaching event boundaries.

## `sources/virtualization-containers/qemu/replay/replay-internal.h`
- **Purpose:** Internal replay ABI: event enums, global state struct, and cross-module function declarations.
- **Important symbols/configuration:** `ReplayAsyncEventKind`, `enum ReplayEvents`, `ReplayState` fields (notably `cached_clock`, `block_request_id`, `read_event_id`, `n_audio_samples`), `EVENT_*` ranges.
- **Dependencies:** External enums/macros (`SHUTDOWN_CAUSE__MAX`, `REPLAY_CLOCK_COUNT`, `CHECKPOINT_COUNT`) from other subsystems.
- **Integration role:** Defines the log format contract and interfaces all replay source files share.
- **Risks:** Event order/number changes require replay version bump (called out in comments); drift causes log incompatibility.
- **Study notes:** This file is the authoritative map for replay event space and should be read before changing serializer logic.

## `sources/virtualization-containers/qemu/replay/replay-net.c`
- **Purpose:** Replay support for network filter packet events.
- **Important symbols/configuration:** `ReplayNetState`, `NetEvent`, `replay_register_net`, `replay_net_packet_event`, `replay_event_net_{run,save,load}`.
- **Dependencies:** net filter chain APIs, iovec helpers (`iov_size`, `iov_to_buf`), async replay queue.
- **Integration role:** Captures packet payload+flags at filter boundary and re-injects deterministically in playback.
- **Risks:** Event `id` is `uint8_t` while registry index is int (overflow potential with many filters); unregister leaves holes (`NULL`) that run path assumes valid by id.
- **Study notes:** Playback reinjection uses `qemu_netfilter_pass_to_next`, preserving filter-chain semantics.

## `sources/virtualization-containers/qemu/replay/replay-random.c`
- **Purpose:** Deterministic handling of random bytes/results.
- **Important symbols/configuration:** `replay_save_random`, `replay_read_random`, `EVENT_RANDOM`.
- **Dependencies:** replay mutex, instruction accounting, array serialization.
- **Integration role:** Records RNG output and return code in record mode; replays exact bytes in play mode.
- **Risks:** Missing/random event mismatch is fatal; strict size equality assertion (`buf_size == len`) can abort on API misuse.
- **Study notes:** Caller-provided `len` is part of replay contract and must remain consistent across record/play builds.

## `sources/virtualization-containers/qemu/replay/replay-snapshot.c`
- **Purpose:** VMState integration for replay state and replay snapshot bootstrap.
- **Important symbols/configuration:** `vmstate_replay` (version 3), `replay_pre_save`, `replay_post_load`, `replay_vmstate_register`, `replay_vmstate_init`, `replay_can_snapshot`.
- **Dependencies:** migration VMState framework, snapshot save/load APIs, `replay_file` seek/tell.
- **Integration role:** Persists replay cursor/state across VM snapshots and initializes snapshot-based record/play sessions.
- **Risks:** File offset restore correctness is critical; load path behavior differs by replay mode; failures are fatal in init.
- **Study notes:** `replay_can_snapshot()` blocks snapshots when async replay events are pending, preventing inconsistent state capture.

## `sources/virtualization-containers/qemu/replay/replay-time.c`
- **Purpose:** Replay serialization of clock reads/writes.
- **Important symbols/configuration:** `replay_save_clock`, `replay_read_next_clock`, `replay_read_clock`, `EVENT_CLOCK + kind`, `replay_state.cached_clock`.
- **Dependencies:** replay file/mutex, icount advancement, event matching helpers.
- **Integration role:** Ensures time sources are deterministic under record/replay by logging clock values at specific icount positions.
- **Risks:** Assumes event-kind alignment (`assert(read_kind == kind)`); caller must pass consistent `raw_icount`.
- **Study notes:** Uses caller-supplied icount to avoid lock/order issues, instead of generic `replay_save_instructions()`.

## `sources/virtualization-containers/qemu/replay/replay.c`
- **Purpose:** Main replay lifecycle/orchestration: configure, start, event APIs, finish, sync-error diagnostics.
- **Important symbols/configuration:** `REPLAY_VERSION`, `ReplayMode replay_mode`, `ReplayState replay_state`, `replay_enable`, `replay_start`, `replay_finish`, `replay_next_event_is`, `replay_checkpoint`, `replay_async_events`.
- **Dependencies:** icount subsystem, runstate, main-loop, options parsing, replay internals/events/snapshot registration.
- **Integration role:** Acts as public replay control plane and compatibility boundary for log format/version.
- **Risks:** Version mismatch hard-fails; many sync mismatches abort; correctness depends on strict lock discipline and event order guarantees.
- **Study notes:** `replay_next_event_is` also drains shutdown events and triggers shutdown requests, so it is not a pure predicate.

## `sources/virtualization-containers/qemu/replay/stubs-system.c`
- **Purpose:** No-op/fallback replay API implementation when replay is not compiled in (`!CONFIG_TCG` path in this meson file).
- **Important symbols/configuration:** Stubbed `replay_*`, HMP/QMP commands return “replay support not available”.
- **Dependencies:** monitor/QMP error APIs, input send/sync direct calls.
- **Integration role:** Preserves link-time API surface while disabling replay behavior.
- **Risks:** Silent no-op for many calls may mask missing replay capability unless caller checks mode/command errors.
- **Study notes:** Input path still functions normally by directly forwarding events.

## `sources/virtualization-containers/qemu/replay/trace-events`
- **Purpose:** Tracepoint definitions for replay serialization/deserialization and icount/event progression.
- **Important symbols/configuration:** `replay_put_*`, `replay_get_*`, `replay_fetch_data_kind`, `replay_get_event`, `replay_advance_current_icount`.
- **Dependencies:** QEMU tracing infrastructure.
- **Integration role:** Observability hooks for debugging replay log corruption/order issues.
- **Risks:** No functional logic, but missing/changed trace schema can impact debug tooling expectations.
- **Study notes:** Covers primitive I/O values and event index/kind, useful for binary-log forensic analysis.

## `sources/virtualization-containers/qemu/replay/trace.h`
- **Purpose:** Replay-local include shim for generated trace header.
- **Important symbols/configuration:** `#include "trace/trace-replay.h"`.
- **Dependencies:** Trace generation pipeline producing `trace-replay.h`.
- **Integration role:** Allows replay sources to call trace macros without including generated path directly everywhere.
- **Risks:** Build break if trace generation naming/path changes.
- **Study notes:** Minimal file; significance is build coupling, not runtime behavior.

