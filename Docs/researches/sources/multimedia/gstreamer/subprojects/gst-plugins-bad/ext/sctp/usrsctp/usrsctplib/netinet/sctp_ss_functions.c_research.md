# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_ss_functions.c

Source group: `group-024324-9525506dc2a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sctp_pcb.h`
- **Purpose**: Core SCTP control-plane header defining endpoint (`sctp_inpcb`), association (`sctp_tcb`), global stack state (`sctp_base_info`/`sctp_epinfo`), VRF/interface/address tracking, and many cross-module APIs.
- **Important symbols/config**: `sctp_vrf`, `sctp_ifn`, `sctp_ifa`, `sctp_epinfo`, `sctp_pcb`, `sctp_inpcb`, `sctp_tcb`; hash macros `SCTP_PCBHASH_ALLADDR`/`SCTP_PCBHASH_ASOC`; platform lock-header selection (`sctp_lock_*.h`) via compile-time OS macros.
- **Dependencies**: Pulls in `sctp_os.h`, `sctp.h`, `sctp_constants.h`, `sctp_sysctl.h`, `sctp_structs.h`, `sctp_auth.h`; function declarations tie to address mgmt, association lookup, binding, timers, iterator framework.
- **Integration role**: This is the backbone ABI between SCTP subsystems (input/output, timers, auth, sysctl, socket API). Most SCTP C files depend on these structs and lock macros.
- **Risks**: Very high concurrency complexity (per-OS locking variants), refcount correctness, hash/list invariants, and large shared structs that are easy to desynchronize across modules.
- **Study notes**: Learn object ownership flow `inpcb -> tcb -> asoc/nets`; map lock domains (`INP`, `TCB`, global info/address locks) before changing lookup/move/free paths.

### `sctp_peeloff.c`
- **Purpose**: Implements SCTP peeloff (moving one association from a one-to-many socket to a dedicated socket).
- **Important symbols/config**: `sctp_can_peel_off()`, `sctp_do_peeloff()`, optional `sctp_get_peeloff()` under `HAVE_SCTP_PEELOFF_SOCKOPT`; state checks reject `SCTP_STATE_EMPTY/INUSE`.
- **Dependencies**: Uses association lookup/move helpers from PCB layer (`sctp_findassociation_ep_asocid`, `sctp_move_pcb_and_assoc`), auth copy helpers (`sctp_copy_*`), socket APIs (`sonewconn`, queue manipulation), lock macros and atomics.
- **Integration role**: Bridges socket-layer semantics with SCTP association internals; used by kernel/userspace API paths that expose peeloff behavior.
- **Risks**: Lock/refcount ordering around `stcb`, partial-copy of endpoint settings, and race windows while reparenting socket/association.
- **Study notes**: Trace exact sequence: validate -> clone/copy endpoint policy/auth -> move TCB hash ownership -> pull pending control data.

### `sctp_peeloff.h`
- **Purpose**: Public interface for peeloff operations and optional sockopt payload definition.
- **Important symbols/config**: `struct sctp_peeloff_opt`; prototypes gated by `_KERNEL`, `__Userspace__`, `HAVE_SCTP_PEELOFF_SOCKOPT`; Windows handle type differences.
- **Dependencies**: Depends on socket and SCTP types (`sctp_assoc_t`, `struct socket`, `struct proc` where applicable).
- **Integration role**: Contract between API layer and `sctp_peeloff.c`.
- **Risks**: ABI mismatch risk across platforms if handle/int field expectations diverge.
- **Study notes**: Check compile guards first when peeloff appears “missing” in a target build.

### `sctp_process_lock.h`
- **Purpose**: Lock/atomic macro layer for process-level/userspace builds (and Windows variants), abstracting SCTP lock primitives.
- **Important symbols/config**: Macros for INP/TCB/send locks, global info/address locks, iterator locks, socket buffer locks, and counter increments; major split on `SCTP_PER_SOCKET_LOCKING`.
- **Dependencies**: Requires atomic ops and base-info accessors (`SCTP_BASE_INFO`, `SCTP_BASE_SYSCTL`), pthread or Win32 sync primitives, optional invariant/logging macros.
- **Integration role**: Central synchronization shim used everywhere via lock macros from `sctp_pcb.h` include chain.
- **Risks**: Behavioral drift between platforms, no-op locking mode hazards, deadlock/assertion inconsistencies, and subtle differences between invariant/non-invariant builds.
- **Study notes**: Build a lock map by macro expansion for your platform; many correctness bugs are hidden in macro indirection.

### `sctp_sha1.c`
- **Purpose**: SHA-1 wrapper/implementation for SCTP auth support with backend selection.
- **Important symbols/config**: `sctp_sha1_init/update/final`; backend switches `SCTP_USE_NSS_SHA1`, `SCTP_USE_OPENSSL_SHA1`, fallback internal SHA-1 routine.
- **Dependencies**: NSS PK11 APIs, OpenSSL SHA APIs, or local implementation (`arpa/inet.h`/byte-order helpers).
- **Integration role**: Used by SCTP AUTH key/chunk authentication paths through unified digest API.
- **Risks**: Fallback code appears to encode only low 32 bits of bit-length (`running_total`), which is non-compliant for very large messages; SHA-1 itself is legacy-weak cryptographically.
- **Study notes**: Prefer external crypto backend in modern builds; verify message-size assumptions in AUTH usage if relying on fallback.

### `sctp_sha1.h`
- **Purpose**: Declares SHA-1 context abstraction and API prototypes for SCTP.
- **Important symbols/config**: `struct sctp_sha1_context` with backend-specific members; prototypes under `_KERNEL || __Userspace__`.
- **Dependencies**: Includes NSS/OpenSSL headers conditionally; uses `sys/types.h`.
- **Integration role**: Provides a stable digest interface regardless of selected crypto backend.
- **Risks**: Build-time backend macro mismatch can break struct/API expectations.
- **Study notes**: Keep compile flags and linked crypto library consistent across all SCTP objects.

### `sctp_ss_functions.c`
- **Purpose**: Implements stream scheduling algorithms and exports dispatch table `sctp_ss_functions[]`.
- **Important symbols/config**: Algorithms: default RR, strict RR (`sctp_ss_rr_add`), RR-per-packet (`rrp`), priority (`prio`), fair bandwidth (`fb`), FCFS; hooks for add/remove/select/scheduled/packet_done/value ops.
- **Dependencies**: Uses `sctp_association` scheduler state in `sctp_structs.h`, queue macros (`TAILQ_*`), `SCTP_BASE_SYSCTL(sctp_cmt_on_off)`, send lock macros.
- **Integration role**: Plug-in strategy layer for per-association outbound stream arbitration; selected by sysctl/default module config.
- **Risks**: Queue membership invariants are delicate (`tqe_next/tqe_prev` checks), CMT-aware destination filtering can starve streams if misused, and lock coverage depends on `holds_lock`.
- **Study notes**: When debugging send fairness/ordering, inspect `asoc->ss_data` (`locked_on_sending`, `last_out_stream`, wheel/list contents) plus selected module index.

### `sctp_structs.h`
- **Purpose**: Massive core data-model header for timers, iterators, network paths, chunks, stream queues, scheduler state, and full association state.
- **Important symbols/config**: `sctp_timer`, `sctp_iterator`, `sctp_nets`, `sctp_tmit_chunk`, `sctp_queued_to_read`, `sctp_stream_queue_pending`, scheduler parameter structs, `sctp_cc_functions`, `sctp_ss_functions`, `sctp_association`.
- **Dependencies**: Includes OS abstraction and protocol/auth headers; tightly coupled with PCB layer and virtually all SCTP runtime modules.
- **Integration role**: Defines the runtime state machine memory layout and callback vtables for congestion control and stream scheduling.
- **Risks**: High structural coupling, many feature flags/counters, platform-specific fields, and large mutable state that is hard to reason about under concurrency.
- **Study notes**: Treat `sctp_association` as the primary “state ledger”; map fields to lifecycle phases (setup, transmit, ack/retransmit, teardown) to reduce cognitive load.

### `sctp_sysctl.c`
- **Purpose**: Initializes SCTP tunables and implements platform-specific sysctl handlers (config, stats, assoc list export, UDP tunneling controls, trace buffer operations).
- **Important symbols/config**: `sctp_init_sysctls()`, `sctp_sysctl_handle_assoclist`, `sctp_sysctl_handle_stats`, `sctp_sysctl_handle_udp_tunneling`, auth/asconf validators; `SCTP_UINT_SYSCTL` macro-generated handlers.
- **Dependencies**: `sctp_sysctl.h` limits/defaults, PCB/global lock APIs, routing/address helpers, socket/sysctl kernel interfaces; heavy OS conditional code (FreeBSD/Apple/Windows/userspace).
- **Integration role**: Runtime control surface for SCTP behavior and observability; links admin configuration to stack internals.
- **Risks**: Long lock/unlock/output sequences in assoc dump are race-prone; cross-platform divergence increases maintenance risk; auth/asconf interdependency validation must stay consistent.
- **Study notes**: Start by reading `sctp_init_sysctls()` defaults, then inspect handler validation rules and side effects (especially UDP tunneling restart path).

### `sctp_sysctl.h`
- **Purpose**: Defines sysctl state container (`struct sctp_sysctl`) and the full matrix of tunable descriptors/min/max/default values.
- **Important symbols/config**: Fields for transport behavior (RTO, heartbeats, streams, CMT, CC/SS module defaults, NAT/UDP tunneling, logging, blackhole, etc.); `SCTPCTL_*` constants.
- **Dependencies**: Uses `sctp_constants.h` for many default macros; optional fields for debug/logging and OS-specific knobs.
- **Integration role**: Single source of truth for tunable metadata used by initialization and sysctl handlers.
- **Risks**: Misaligned min/max/default with runtime assumptions can cause invalid configs or behavior regressions; platform-specific ifdefs can hide missing fields.
- **Study notes**: For tuning work, pair each `SCTPCTL_*` constant here with its enforcement site in `sctp_sysctl.c` and consumption site in data path code.

