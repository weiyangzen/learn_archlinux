# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_cc_functions.c

Source group: `group-024320-ea9487104fdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_cc_functions.c`

- **Purpose:** Implements SCTP congestion-control behavior per path (`struct sctp_nets`) across key events: init, SACK processing, fast retransmit recovery, timeout, ECN, packet-drop feedback, and output burst limiting.
- **Important symbols/config:**
  - Core helpers: `sctp_enforce_cwnd_limit()`, `sctp_set_initial_cc_param()`, `sctp_cwnd_update_after_sack_common()`.
  - RTCC logic: `cc_bw_limit()`, `cc_bw_increase()/decrease()/same()`, RTCC state fields under `net->cc_mod.rtcc`.
  - Alternative CC algorithms: HS-TCP (`sctp_hs_*`) and H-TCP (`sctp_htcp_*`, `htcp_*` helpers).
  - CMT variants: `SCTP_CMT_RPV1`, `SCTP_CMT_RPV2`, `SCTP_CMT_MPTCP` with aggregate metrics (`t_ssthresh`, `t_ucwnd_sbw`, `mptcp_like_alpha`).
  - Tunables via `SCTP_BASE_SYSCTL(...)` (initial cwnd, ABC factor, RTCC thresholds, logging flags, DCCC ECN).
- **Dependencies:**
  - SCTP core structs and queues: `sctp_tcb`, `sctp_association`, `sctp_nets`, `TAILQ`.
  - Timers/stats/logging: `sctp_timer_start/stop`, `SCTP_STAT_INCR`, `sctp_log_cwnd`.
  - Constants from `sctp_constants.h` and headers like `sctp_header.h` (e.g., MTU/header sizing).
  - Optional FreeBSD DTrace probes (`SDT_PROBE5`) for CWND/RTT debugging.
- **Integration role:** This is the policy layer plugged into the SCTP stack via `const struct sctp_cc_functions sctp_cc_functions[]`, exposing multiple CC profiles (base/Reno-like, HS-TCP, H-TCP, RTCC) through function-pointer sets.
- **Risks / caveats:**
  - Very stateful logic with many mode flags (`fast_retran_loss_recovery`, CMT mode, RTCC mode); regression risk is high if one path is modified.
  - Integer arithmetic/truncation in cwnd math (including shifts and division by RTT-like values) can produce edge-case behavior.
  - Some comments explicitly note unfinished/debug areas (`CMT fast recovery code. Need to debug.`).
  - Behavior depends heavily on sysctl defaults; tuning drift can materially change throughput/fairness.
- **Study notes:** Read top-down by event flow (init → SACK growth → FR/timeout backoff). Then compare per-algorithm handlers and finally map how selection happens in `sctp_cc_functions[]`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_constants.h`

- **Purpose:** Central constant/macro catalog for SCTP protocol behavior, defaults, limits, state flags, timer IDs, logging IDs, and helper macros used across the stack.
- **Important symbols/config:**
  - Congestion-related defaults and IDs: `SCTP_INITIAL_CWND`, `SCTP_DEF_MAX_BURST`, `SCTP_CWND_LOG_*`.
  - HTCP constants consumed by CC code: `ALPHA_BASE`, `BETA_MIN`, `BETA_MAX`.
  - Timer enums and validity checks: `SCTP_TIMER_TYPE_*`, `SCTP_IS_TIMER_TYPE_VALID`.
  - Sequence comparison and mapping helpers: `SCTP_TSN_GT/GE`, `SCTP_CALC_TSN_TO_GAP`, mapping bit macros.
  - Protocol/feature constants: parameter types, stream reset constants, state/substate flags, address flags.
- **Dependencies:** Pulled by most SCTP modules; assumes platform symbols (`hz`, kernel/userspace macros, socket wake APIs).
- **Integration role:** Defines shared ABI-ish values and behavioral defaults that keep modules consistent (input/output, timers, CC, logging, auth, reassembly).
- **Risks / caveats:**
  - Large set of magic numbers and compile-time switches; accidental edits can cause broad cross-module behavior changes.
  - Old comments and legacy compatibility choices can obscure current runtime behavior.
  - Platform-conditional branches can diverge semantics between kernel/userspace builds.
- **Study notes:** Treat as reference, not narrative code. Build a small index by domain (timers, states, logging, CC, TSN ops) for faster navigation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_crc32.c`

- **Purpose:** Implements SCTP CRC32c checksum computation and finalization for SCTP packets, including mbuf-chain traversal and kernel delayed-checksum insertion.
- **Important symbols/config:**
  - Table-driven CRC engines: `sctp_crc32c_sb8_64_bit()` (slicing-by-8), `singletable_crc32c()`, `multitable_crc32c()`.
  - Public checksum APIs: `calculate_crc32c()` (userspace-exported), `sctp_finalize_crc32c()`, `sctp_calculate_cksum()`.
  - FreeBSD kernel hook: `sctp_delayed_cksum()` writes checksum into SCTP header.
  - Large precomputed tables `sctp_crc_tableil8_o*` and `sctp_crc_c`.
- **Dependencies:**
  - Platform headers and mbuf APIs.
  - Endianness macros (`BYTE_ORDER`, `BIG_ENDIAN`) and SCTP headers.
- **Integration role:** Used by send/receive packet paths (and firewall hook path per comment) to ensure SCTP checksum correctness in network byte order.
- **Risks / caveats:**
  - Performance-sensitive and low-level; pointer casting/alignment assumptions must remain valid.
  - Endianness handling is explicit and easy to break with “cleanup” refactors.
  - Table corruption or wrong polynomial assumptions would silently break interoperability.
- **Study notes:** Verify flow as `init (0xffffffff) -> incremental update over buffers -> finalize (complement + endian handling)`; that sequence is the critical invariant.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_crc32.h`

- **Purpose:** Declares CRC32c APIs for kernel/userspace consumers.
- **Important symbols/config:**
  - Kernel prototypes: `sctp_calculate_cksum()`, optional `sctp_delayed_cksum()`.
  - Userspace prototypes: `calculate_crc32c()`, `sctp_finalize_crc32c()`, `sctp_calculate_cksum()`.
  - Build guards for `_KERNEL`, `__Userspace__`, and FreeBSD-specific SCTP support.
- **Dependencies:** Requires `struct mbuf` visibility in kernel contexts and matching function definitions in `sctp_crc32.c`.
- **Integration role:** Boundary header between SCTP core/transmit code and checksum implementation.
- **Risks / caveats:** Interface split by build mode means mismatched compile flags can hide required symbols.
- **Study notes:** Keep kernel/userspace API differences in mind when tracing call sites.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_header.h`

- **Purpose:** Defines packed on-wire SCTP parameter/chunk structures and related layout constants for protocol parsing/serialization.
- **Important symbols/config:**
  - Core chunk/param structs: data (`sctp_data_chunk`, `sctp_idata_chunk`), init/cookie, sack/nr-sack, heartbeat, abort/shutdown, ECN/CWR, ASCONF, FORWARD-TSN, AUTH, stream reset.
  - Cookie and protocol metadata: `struct sctp_state_cookie`, reset result codes, overhead macros (`SCTP_MAX_OVERHEAD`, etc.).
  - Packing controls: `SCTP_PACKED`, platform-specific `#pragma pack`.
- **Dependencies:** Includes `sctp.h` and `sctp_constants.h`; relies on common SCTP header types (`sctphdr`, `sctp_chunkhdr`, `sctp_paramhdr`).
- **Integration role:** Shared protocol schema used by input parsing, output construction, cookie handling, ASCONF, PR-SCTP, AUTH, and stream-reset logic.
- **Risks / caveats:**
  - Binary layout is critical; any field/order/packing change impacts wire compatibility.
  - Variable-length trailing arrays require strict bounds checking in callers.
  - `struct timeval` and mixed platform packing in cookie structures can be portability-sensitive.
- **Study notes:** Use alongside RFC chunk format diagrams; map each struct to its chunk type and expected variable-length tail parsing rules.

