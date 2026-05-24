# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_bsd_addr.c

Source group: `group-024319-f6c496e900fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/meson.build`
- **Purpose:** Registers core usrsctp `netinet` source files for compilation in this subtree.
- **Important symbols/config:** `sources += files([...])` list defines compilation unit membership (ASCONF, AUTH, PCB, input/output, timers, userspace glue, etc.).
- **Dependencies:** Ties Meson build graph to all SCTP protocol implementation files.
- **Integration role:** This is the module boundary for the SCTP stack used by GStreamer’s SCTP extension.
- **Risks:** File list drift can silently omit new protocol features or leave dead code compiled.
- **Study notes:** Use this file as the entrypoint map for code navigation and ownership partitioning.

### `.../netinet/sctp.h`
- **Purpose:** Public/protocol-facing SCTP constants and wire structs (headers, chunk/param IDs, socket options, flags, error causes).
- **Important symbols/config:** `struct sctphdr`, `struct sctp_chunkhdr`, `struct sctp_paramhdr`; many `SCTP_*` socket options; chunk IDs (`SCTP_ASCONF`, `SCTP_AUTHENTICATION`, etc.); PCB/feature flags; logging flags.
- **Dependencies:** Includes `sctp_uio.h`; used broadly by input/output, socket option, auth, ASCONF, and user API paths.
- **Integration role:** Canonical ABI/protocol contract between stack internals and user/kernel API surfaces.
- **Risks:** Macro aliases/deprecations and large option namespace increase compatibility and maintenance complexity; packing/endian assumptions are critical.
- **Study notes:** Treat as authoritative reference for option numbers and chunk/error semantics before tracing behavior in `.c` files.

### `.../netinet/sctp_asconf.c`
- **Purpose:** Implements dynamic address reconfiguration (RFC 5061), ASCONF/ASCONF-ACK processing, queueing, retry/ack logic, and mobility/NAT-related address updates.
- **Important symbols/config:** `sctp_handle_asconf()`, `sctp_handle_asconf_ack()`, `sctp_compose_asconf()`, `sctp_asconf_queue_add()`, `sctp_asconf_send_nat_state_update()`, address-scoped helpers, iterator callbacks.
- **Dependencies:** Uses PCB/association state, timers, mbuf utilities, route/address management, output path (`sctp_send_asconf`, HB/timer controls), ULP notifications.
- **Integration role:** Bridges interface/address changes and per-association path state; feeds retransmission, primary-path changes, and peer sync.
- **Risks:** High state-machine complexity, many feature gates (`SCTP_MOBILITY_*`, NAT-friendly mode), heavy lock/refcount interactions, and error-path fragility. Endian/length validation code in error parsing deserves careful audit.
- **Study notes:** Follow lifecycle in order: queue (`*_queue_*`) -> compose/send -> ack processing -> cleanup. This file is central for multi-homing correctness.

### `.../netinet/sctp_asconf.h`
- **Purpose:** Exposes ASCONF API surface to the rest of usrsctp.
- **Important symbols/config:** Prototypes for compose/handle/ack, iterator callbacks, address-list checks, immediate retransmission helpers, NAT state update, pending-address query.
- **Dependencies:** Consumed by timer/output/address-management and association control code.
- **Integration role:** Contract layer for address reconfiguration orchestration.
- **Risks:** API breadth indicates tight coupling; changes here have wide ripple.
- **Study notes:** Use as call graph index for ASCONF flows.

### `.../netinet/sctp_auth.c`
- **Purpose:** Implements SCTP AUTH (RFC 4895-style): chunk/hmac/key list management, shared-key lifecycle, HMAC generation/verification, INIT auth parameter validation, auth notifications.
- **Important symbols/config:** `sctp_hmac*`, `sctp_compute_hashkey()`, `sctp_handle_auth()`, `sctp_fill_hmac_digest_m()`, key activation/deactivation APIs, `sctp_validate_init_auth_params()`, `sctp_initialize_auth_params()`.
- **Dependencies:** Crypto wrappers/macros from `sctp_os.h`, mbuf walkers, association/endpoint key stores, ULP notification path, stats/sysctl debug flags.
- **Integration role:** Security gate for authenticated chunks and key rotation across endpoint/association scopes.
- **Risks:** Subtle key cache/refcount correctness, mutable-key behavior in `sctp_compute_hmac*` (hashing may rewrite key buffer), compile-time fuzzing bypass in userspace (`FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`), and strict parameter validation impacting interoperability.
- **Study notes:** Separate concerns while reading: data structures/lists, crypto primitives, runtime verification path, then socket-option/key-management policy.

### `.../netinet/sctp_auth.h`
- **Purpose:** Declares AUTH data structures, constants, and exported APIs.
- **Important symbols/config:** `sctp_key_t`, `sctp_sharedkey_t`, `sctp_auth_chklist_t`, `sctp_hmaclist_t`, `sctp_authinfo_t`; digest/random constants; auth function prototypes.
- **Dependencies:** Included by protocol logic needing auth policy or cryptographic operations.
- **Integration role:** Shared interface between SCTP core and auth-specific implementation.
- **Risks:** Flexible-array and refcounted structs demand strict ownership discipline.
- **Study notes:** Keep this header open while tracing `sctp_auth.c` to map field semantics.

### `.../netinet/sctp_bsd_addr.c`
- **Purpose:** Platform-heavy address/VRF/interface integration layer, iterator thread management, mbuf allocation utility, optional packet logging ring buffer.
- **Important symbols/config:** `sctp_startup_iterator()`, `sctp_iterator_thread()`, `sctp_init_vrf_list()`, `sctp_addr_change()`, `sctp_get_mbuf_for_msg()`, `sctp_packet_log()`; many `MALLOC_DEFINE` pools.
- **Dependencies:** OS-specific network interface APIs (FreeBSD/Apple/userspace/Windows), global SCTP base vars, locks, iterator worker, ASCONF hooks.
- **Integration role:** Connects OS address events and interface inventory to SCTP control plane; foundational for memory allocation and background iterator execution.
- **Risks:** Many conditional compilation paths and stubs (`__Userspace__` no-op behaviors) can diverge; iterator/thread teardown correctness is critical; packet log concurrency is intricate.
- **Study notes:** Read by platform branch (`__Userspace__`, FreeBSD, Apple, Win32) to avoid mixing semantics.

### `.../netinet/sctp_bsd_addr.h`
- **Purpose:** Declarations for address/iterator utilities exposed from `sctp_bsd_addr.c`.
- **Important symbols/config:** `sctp_it_ctl`, iterator wake/start, address change hooks, packet logging API.
- **Dependencies:** Used by initialization/control code and platform glue.
- **Integration role:** Small but central declaration hub for address-event infrastructure.
- **Risks:** Header-gated APIs vary by platform macros; callsites must match build target.
- **Study notes:** Quick reference for non-protocol plumbing entrypoints.

### `.../netinet/sctp_callout.c`
- **Purpose:** Portable timer/callout implementation used where native kernel callouts are unavailable or abstracted.
- **Important symbols/config:** `sctp_os_timer_start/stop/init`, `sctp_handle_tick()`, userspace timer thread (`TIMEOUT_INTERVAL` 10ms), global `ticks`, `sctp_get_tick_count()`.
- **Dependencies:** Global callqueue in `SCTP_BASE_INFO`, timer queue lock macros from header, userspace threading primitives.
- **Integration role:** Drives SCTP retransmission/heartbeat/ASCONF/etc. timing by advancing tick-based scheduler.
- **Risks:** Linear queue scan each tick (scaling concern), coarse 10ms userspace granularity, clock drift/scheduling jitter under load.
- **Study notes:** Understand lock coverage comments: timer lock protects both queue and `sctp_os_timer_next` iterator state.

### `.../netinet/sctp_callout.h`
- **Purpose:** Timer abstraction interface and lock macro contract for callout subsystem.
- **Important symbols/config:** `struct sctp_callout`, `SCTP_CALLOUT_*` flags, `SCTP_OS_TIMER_*` macros, `SCTP_TICKS_PER_FASTTIMO`, userspace lock macro definitions.
- **Dependencies:** Included by timer users across SCTP stack; expects OS layer to provide lock objects/macros.
- **Integration role:** Uniform timer API boundary across kernel/userspace targets.
- **Risks:** Misconfigured lock macros or platform mutex semantics can break timer safety globally.
- **Study notes:** This header defines concurrency assumptions; verify it first when debugging timer races/deadlocks.

