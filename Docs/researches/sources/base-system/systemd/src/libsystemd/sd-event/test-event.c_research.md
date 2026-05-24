# Research: sources/base-system/systemd/src/libsystemd/sd-event/test-event.c

Source group: `group-008702-83e48e27eaa8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-event/test-event.c`

### Purpose
Comprehensive unit/integration test suite for `sd-event` behavior in `libsystemd`. It validates core event-loop semantics plus regression paths for previously reported issues.

### Important symbols and configuration
- Test entry points: `TEST(basic)`, `TEST(sd_event_now)`, `TEST(rtqueue)`, `TEST(inotify)`, `TEST(pidfd)`, `TEST(ratelimit)`, `TEST(simple_timeout)`, `TEST(fork)`, `TEST(exit_on_idle)`, `TEST(defer_fair_scheduling)`, `TEST(child_autoreap_ebusy)`, etc.
- Event-source callbacks cover all major source types:
  - I/O: `io_handler`, `unref_handler`, `hup_callback`
  - Timers/defer/post/exit: `time_handler`, `defer_handler`, `post_handler`, `exit_handler`
  - Signals/children/pidfd: `signal_handler`, `child_handler`, `pidfd_handler`, `child_handler_wnowait`
  - Inotify: `inotify_handler`, `delete_self_handler`, issue-specific handlers
- Global test state flags/counters: `got_a/got_b/got_c/got_d/got_exit/got_post`, `n_rtqueue`, `expired`.
- Key constants/flags:
  - `CREATE_EVENTS_MAX` for stressing inotify create events
  - `SD_EVENT_ON`, `SD_EVENT_OFF`, `SD_EVENT_ONESHOT`
  - Priorities (`SD_EVENT_PRIORITY_*`)
  - Child watch flags: `WEXITED`, `WNOWAIT`
  - Ratelimit parameters via `sd_event_source_set_ratelimit()`
  - `sd_event_set_exit_on_idle(true)` semantics

### Dependencies
- Public API: `sd-event.h`
- Internal/systemd helpers: alloc/fd/fs/path/process/signal/pidfd/time/random utilities, test macros (`ASSERT_*`), logging.
- Kernel interfaces exercised indirectly:
  - `epoll`-style fd readiness
  - `signalfd` + queued RT signals
  - `inotify`
  - `pidfd_open`/pidfd wait paths
  - `waitid`, `fork`, signal disposition behavior (`SIGCHLD` autoreap)

### Integration role
- Acts as a high-coverage behavioral contract for `sd-event`.
- Validates interaction between event-source lifecycle and dispatch ordering (prepare/defer/post/exit, priorities, one-shot, self-unref).
- Guards regressions for concrete bugs (`#23826`, `#38265`).
- Confirms less common semantics (manual ratelimit leave, `WNOWAIT`, `exit_on_idle`, fairness among equal-priority defer sources).

### Risks and fragility points
- Timing-sensitive assertions (`usleep`, timeout checks) can be noisy on slow/loaded CI.
- Signal/inotify behavior is kernel/environment dependent; containerized CI may expose edge differences.
- Uses shared static globals across tests; not thread-safe if test execution model changes.
- Large inotify stress (`33000` creates) may trigger variable overflow behavior depending on kernel queue limits.
- Autoreap (`SIGCHLD=SIG_IGN`) assumptions rely on Linux-specific semantics.

### Study notes
- `TEST(basic)` is the best “map” of source ordering and lifecycle operations.
- `rtqueue` test clarifies priority and dropping behavior with non-RT vs RT-style queued delivery.
- Inotify tests are particularly useful for understanding buffering, watcher removal, and multi-source ordering.
- `exit_on_idle` and `defer_fair_scheduling` encode subtle scheduler guarantees worth referencing when changing dispatch logic.

