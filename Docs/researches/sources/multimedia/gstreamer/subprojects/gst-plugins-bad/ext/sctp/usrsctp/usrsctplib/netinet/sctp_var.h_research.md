# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_var.h

Source group: `group-024327-42e3296d0905`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_var.h`

**Purpose**
- Core SCTP internal var/prototype header for kernel/userspace builds.
- Defines high-frequency helper macros for feature flags, socket-buffer accounting, memory-zone alloc/free, flight-size bookkeeping, and platform-specific API signatures.
- Declares SCTP entry points (`sctp_init`, `sctp_input`, `sctp_ctlinput`, `sctp_ctloutput`, `sctp_listen`, etc.) with heavy `#if` branching by OS/runtime.

**Important symbols / configuration**
- Feature toggles on endpoint/association:
  - `sctp_feature_on/off`, `sctp_stcb_feature_on/off`, `sctp_stcb_is_feature_on/off`.
  - Mobility flags: `sctp_mobility_feature_on/off`, `sctp_is_mobility_feature_on/off`.
- Buffer/window accounting:
  - `sctp_maxspace`, `sctp_sbspace`, `sctp_sbspace_failedmsgs`, `sctp_sbspace_sub`.
  - `sctp_sballoc` / `sctp_sbfree` update socket and per-association counters.
- Object lifecycle macros (zone allocator + counters):
  - `sctp_alloc/free_a_readq`, `sctp_alloc/free_a_strmoq`, `sctp_alloc/free_a_chunk`, `sctp_free_remote_addr`.
  - Includes cache behavior for per-association free chunk list and global free limits via sysctls.
- Flight tracking:
  - `sctp_flight_size_increase/decrease`, `sctp_total_flight_increase/decrease`.
  - Optional flight-spec logging path under `SCTP_FS_SPEC_LOG`.
- Path-failure helpers:
  - `SCTP_PF_ENABLED`, `SCTP_NET_IS_PF`.
- Build-time switches drive ABI/signature differences:
  - `__Userspace`, `_KERNEL`, `__FreeBSD__`, `_WIN32`, Apple version guards, `INET`, `INVARIANTS`, `SCTP_FS_SPEC_LOG`.

**Dependencies**
- Direct include: `netinet/sctp_uio.h`.
- Relies on many externally defined SCTP internals/macros/types:
  - Zone and counters (`SCTP_ZONE_*`, `SCTP_INCR_*`, `SCTP_DECR_*`, `SCTP_BASE_INFO`, `SCTP_BASE_SYSCTL`).
  - Atomic/socket/mbuf APIs (`atomic_add_int`, `SCTP_BUF_LEN`, `MSIZE`, `MT_*`, `TAILQ_*`).
  - Types (`socket`, `sockopt`, `mbuf`, `sctp_tcb`, `sctp_inpcb`, `sctp_nets`, `proc`, etc.).
  - Routing/refcount helpers (`RO_NHFREE`, `RTFREE`, `SCTP_DECREMENT_AND_CHECK_REFCOUNT`).

**Integration role**
- Acts as a contract layer between SCTP core implementation files and OS/network stack interfaces.
- Encodes performance-sensitive behavior as macros (avoids call overhead, enforces inline accounting patterns).
- Centralizes portability shims so callers compile against one header while behavior/signatures vary per target.

**Risks / sharp edges**
- Macro side effects and argument evaluation hazards; caller must pass safe lvalues/expressions.
- Locking assumptions are implicit (for example chunk free path asserts TCB lock when `_stcb` exists).
- Counter consistency risk if alloc/free macros are bypassed or mixed with raw frees.
- Platform-specific prototypes can drift and cause subtle compile/runtime mismatches across build targets.
- `sctp_free_a_strmoq` macro body references `stcb`/`sp` names instead of macro params, indicating context-sensitive dependency and potential misuse/fragility.

**Study notes**
- Trace each macro use site in `.c` files to verify required lock state and ownership conventions.
- Map build matrix (`__Userspace__`, FreeBSD, Apple, Windows) to actual compiled signatures before refactors.
- Validate per-association/global free-chunk cache thresholds against sysctl defaults to understand memory-pressure behavior.
- Review all paths updating `total_flight`/`flight_size` for retransmit, abandon, and window-probe correctness.

