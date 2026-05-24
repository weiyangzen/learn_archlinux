# Research: sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd/sd-event/event-source.h

Source group: `group-004056-fe14e2cee680`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `event-source.h`
**Purpose**
- Defines the internal data model for `sd-event`: event source kinds, wakeup discriminator tags, and per-subsystem state containers (`clock_data`, `signal_data`, `inode_data`, `inotify_data`).

**Important symbols / configuration**
- `EventSourceType`: canonical source taxonomy (`IO`, multiple `TIME_*`, `SIGNAL`, `CHILD`, `DEFER`, `POST`, `EXIT`, `INOTIFY`, `MEMORY_PRESSURE`).
- `WakeupType`: first-field discriminator used to safely cast `epoll_event.data.ptr` targets.
- `struct sd_event_source`: central object with lifecycle/refcount, scheduling state (`enabled`, `pending`, `priority`, prioq indices), rate-limit metadata, and type-specific union payload.
- Inotify model splits by inode (`inode_data`) and by priority-specific fd (`inotify_data`) with buffering and pending counters.
- `clock_data` maintains dual priority queues (`earliest`/`latest`) to represent dispatch windows.

**Dependencies**
- Linux primitives: `epoll`, `timerfd`, `wait`.
- Internal containers/utilities: `hashmap`, `list`, `prioq`, `ratelimit`, `inotify-util`, public `sd-event.h`.

**Integration role**
- Shared internal contract between `sd-event.c` and helper utilities.
- Enables generic epoll dispatch while preserving type-safe per-source behavior.

**Risks**
- Heavy statefulness: multiple bitfields/counters must stay consistent (`pending`, prioq indices, `registered`, ownership flags).
- Inotify lifecycle is subtle (`fd` deferred close, `wd` mapping, `n_pending` backpressure), easy to break with partial edits.
- Union layout requires strict `type` discipline; wrong access is catastrophic.

**Study notes**
- Trace how `wakeup` first-field tagging is consumed in `process_epoll`.
- Track which fields are valid per source type before modifying shared helper paths.
- Keep `NM_IGNORED` codepaths in mind when comparing against upstream systemd behavior.

---

## `event-util.c`
**Purpose**
- Provides utility wrappers around sd-event APIs, primarily timer-reset helpers; also defines hash ops for event-source keyed collections.

**Important symbols / configuration**
- `DEFINE_HASH_OPS_WITH_VALUE_DESTRUCTOR(... sd_event_source_disable_unref)`: hash values auto-disable+unref on destruction.
- `event_reset_time(...)`: reuse-or-create time source; supports `force_reset`, preserves callback (no setter API), updates userdata/priority/description.
- `event_reset_time_relative(...)`: computes absolute target via `sd_event_now` + `usec_add`, then delegates to `event_reset_time`.
- `SI_FLAG_FORWARD`/`SI_FLAG_POSITIVE` and signal-forwarding helpers exist but are under `#if 0 /* NM_IGNORED */`.

**Dependencies**
- `event-source.h`, `event-util.h`, logging/error helpers, fd/string utilities.
- Public sd-event API surface (`sd_event_add_time`, `sd_event_source_*` setters/getters).

**Integration role**
- Convenience layer used by higher-level code to avoid repetitive timer-source management.
- Encodes “if source exists and active, do nothing unless forced” semantics.

**Risks**
- Callback cannot be replaced on existing timer source; callers may wrongly assume reset swaps handlers.
- Clock mismatch on reuse returns `-EINVAL`; caller must not recycle one source across clock domains.
- Silent “no-op” when existing source is enabled and `force_reset=false` can hide logic bugs.

**Study notes**
- Check callsites for assumptions about callback replacement and forced resets.
- Review whether caller expects `created` return contract (`1` new, `0` reused) and handles both.

---

## `event-util.h`
**Purpose**
- Declares utility helpers for event source/time management and exported hash ops.

**Important symbols / configuration**
- `extern const struct hash_ops event_source_hash_ops`.
- `event_reset_time(...)`, `event_reset_time_relative(...)`.
- Inline `event_source_disable(...)` wrapper maps to `sd_event_source_set_enabled(..., SD_EVENT_OFF)`.
- Declares `event_add_time_change(...)`, while many other declarations are `NM_IGNORED` (`#if 0`).

**Dependencies**
- Public `sd-event.h`, hash funcs, pidref headers.

**Integration role**
- Public-ish utility header consumed by internal NetworkManager/systemd-adapt layers.

**Risks**
- Header advertises APIs that may be compiled out in this fork via `NM_IGNORED`; mismatch with upstream expectations is possible.
- Minimal inline wrappers hide error propagation unless caller checks return value.

**Study notes**
- Map declared symbols against build-enabled implementations before adding new users.
- Treat this as forked compatibility surface, not full upstream systemd API.

---

## `sd-event.c`
**Purpose**
- Core event loop engine: source creation, registration, state transitions, waiting/dispatching, timer coalescing, and cleanup.

**Important symbols / configuration**
- Core structs/state:
- `struct sd_event`: epoll fd, per-clock timerfd/prioqs, pending/prepare/exit queues, signal/inotify/child registries, lifecycle state machine.
- `event_source_type_table` + type/clock conversion helpers.
- Scheduling/comparison:
- `pending_prioq_compare`, `prepare_prioq_compare`, time prioq comparators, `sleep_between` wakeup coalescing with per-host perturbation.
- Lifecycle and registration:
- `source_new`, `source_disconnect`, `source_free`, `event_source_online/offline`, `sd_event_source_set_enabled`.
- Dispatch pipeline:
- `sd_event_prepare` -> `sd_event_wait` -> `sd_event_dispatch` -> `sd_event_run`/`sd_event_loop`.
- Processors:
- `process_epoll`, `process_io`, `process_signal`, `process_child`, `process_inotify`, `process_timer`, `process_watchdog`.
- Config/env knobs:
- `DEFAULT_ACCURACY_USEC`.
- `SD_EVENT_PROFILE_DELAYS` enables histogram logging.

**Dependencies**
- Linux syscalls/fds: epoll, timerfd, signalfd, inotify, pidfd, waitid.
- Many internal utility modules: memory/container/log/time/signal/fs/cgroup/psi helpers.
- Uses origin tracking (`origin_id`) to detect cross-process/thread misuse and return `-ECHILD` guards.

**Integration role**
- Central reactor abstraction used by libsystemd-compatible consumers in this repository.
- Bridges heterogeneous event producers (fd, timers, signals, children, inotify, memory pressure) into a unified priority/pending model.

**Risks**
- Complex invariants across queues and flags (`pending`, `ratelimited`, enabled mode, prioq indices) are fragile.
- Multiple ownership modes (`floating`, fd-owned flags, `process_owned`) can leak or double-close if altered carelessly.
- Reentrancy-safe unref/disconnect behavior during callbacks is subtle (`dispatching` shortcut path).
- Priority-threshold loop in `sd_event_wait` handles race between epoll and child events; changes here can regress ordering/starvation.
- Inotify buffering/backpressure (`n_pending`, `buffer_filled`, `n_busy`) is easy to break and may drop/duplicate events if mishandled.
- Large portions are `NM_IGNORED`; fork diverges from upstream API availability and behavior.

**Study notes**
- Treat `sd_event` as a state machine with strict phase transitions (`INITIAL`, `PREPARING`, `ARMED`, `PENDING`, `RUNNING`, `EXITING`, `FINISHED`).
- Follow one source type end-to-end (add -> arm/register -> pending -> dispatch -> cleanup) before editing shared helpers.
- Validate any change against both normal dispatch and callback-side unref/destroy paths.
- If extending enabled source types, update all relevant switch sites (register/unregister/offline/online/dispatch/getters).

