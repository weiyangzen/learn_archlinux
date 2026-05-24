# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_userspace.c

Source group: `group-024325-935ce22b4c2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_timer.c`

- **Purpose**: Core SCTP timer/timeout logic for association/path health, retransmission marking, RTO backoff, failover path selection, and timer-driven control chunk retransmits (INIT/COOKIE/ASCONF/SHUTDOWN/HEARTBEAT/PMTU/AUTOCLOSE).
- **Important symbols/config**:  
  `sctp_threshold_management()`, `sctp_find_alternate_net(mode 0/1/2)`, `sctp_mark_all_for_resend()`, `sctp_backoff_on_timeout()`, `sctp_t3rxt_timer()`, `sctp_heartbeat_timer()`, `sctp_pathmtu_timer()`, `sctp_autoclose_timer()`.  
  Uses `failure_threshold`, `pf_threshold`, `max_send_times`, `max_init_times`, `RTO/minrto/maxrto`, `SCTP_ADDR_*` path-state flags, PR-SCTP policies, and many `SCTP_BASE_SYSCTL(...)` logging toggles.
- **Dependencies**: Tight coupling to SCTP PCB/association/chunk/net structs, TAILQ queues, congestion-control callbacks (`cc_functions`), output/control helpers (`sctp_send_*`, `sctp_chunk_output`), address/route handling, and stats/logging macros.
- **Integration role**: This is the runtime policy engine behind reliability and path management. Other modules schedule timers; this file executes the corrective actions and state transitions when timers fire.
- **Risks**: Complex state machine with many platform `#if`s; queue/accounting mismatch risk (`flight_size`, `total_flight`, retrans counters); ref-count ownership when switching `whoTo`; subtle behavior differences for PF/CMT/PR-SCTP paths; recovery code paths under `INVARIANTS` differences.
- **Study notes**: Trace timer handlers in order of transport lifecycle (`t1init` -> `cookie` -> `t3rxt` -> `shutdown*`). Then focus on `sctp_mark_all_for_resend()` and `sctp_threshold_management()` since most edge behavior funnels through them.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_timer.h`

- **Purpose**: Public timer API header for SCTP stack internals.
- **Important symbols/config**: RTT smoothing constants `SCTP_RTT_SHIFT`, `SCTP_RTT_VAR_SHIFT`; prototypes for all timer handlers (`sctp_t3rxt_timer`, `sctp_t1init_timer`, `sctp_cookie_timer`, `sctp_heartbeat_timer`, `sctp_pathmtu_timer`, etc.); audit/iterator hooks.
- **Dependencies**: Requires kernel/userspace SCTP build context (`_KERNEL` or `__Userspace__`), and platform-specific declarations (notably Apple variants).
- **Integration role**: Contract boundary between timer scheduler/invokers and timer implementations in `sctp_timer.c`.
- **Risks**: Prototype drift risk if implementation changes without header sync; platform guard complexity can hide declarations per target.
- **Study notes**: Use this file as the function index before diving into `sctp_timer.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_uio.h`

- **Purpose**: Large SCTP user/kernel interface definition header (socket API structs, flags, notifications, socket options, stats, logging records, compatibility aliases).
- **Important symbols/config**:  
  API data structs (`sctp_sndrcvinfo`, `sctp_sndinfo`, `sctp_rcvinfo`, `sctp_prinfo`, `sctp_sendv_spa`), event/notification unions (`union sctp_notification` + `SCTP_*_EVENT` ids), socket-option structs (`sctp_paddrparams`, `sctp_rtoinfo`, `sctp_assocparams`, etc.), PR-SCTP policy macros, stats struct `sctpstat`, counter macros `SCTP_STAT_*`.
- **Dependencies**: Standard socket headers/types, kernel/userspace build guards, heavy OS conditionals for ABI/layout and byte-order helpers.
- **Integration role**: Shared ABI contract used by SCTP core, userspace wrappers, and applications consuming SCTP socket options/events.
- **Risks**: ABI fragility (padding/alignment, deprecated fields retained for compatibility), LP64 pointer comments indicate cross-arch sensitivity, high chance of regression if struct order/size changes.
- **Study notes**: Read in layers: flags/macros -> send/recv structs -> notifications -> socket options -> stats/logging. Track deprecated vs current APIs explicitly.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_userspace.c`

- **Purpose**: Userspace portability layer for thread creation/naming, MTU lookup, timing-safe compare fallback, and Windows-specific compatibility helpers.
- **Important symbols/config**:  
  `sctp_userspace_thread_create()`, `sctp_userspace_set_threadname()`, `sctp_userspace_get_mtu_from_ifn()` (POSIX/NaCl/Windows variants), `timingsafe_bcmp()` fallback, Windows helpers (`getwintimeofday`, `win_if_nametoindex`), legacy XP condition-variable emulation (`InitializeXPConditionVariable`, etc.).
- **Dependencies**: OS-specific APIs (`pthread_*`, `prctl`, `ioctl(SIOCGIFMTU)`, `GetAdaptersAddresses`, Win32 threading/sync/time APIs), compile-time platform guards.
- **Integration role**: Adapts SCTP core expectations to host OS facilities in userspace builds (including plugin-embedded usrsctp scenarios).
- **Risks**: Platform divergence and legacy branches (notably old Windows paths), error-handling inconsistencies across OSes, repeated socket open/close for MTU queries may affect performance.
- **Study notes**: Map each exported helper to its platform branch first; then verify behavior parity (return conventions, units, and failure values).

