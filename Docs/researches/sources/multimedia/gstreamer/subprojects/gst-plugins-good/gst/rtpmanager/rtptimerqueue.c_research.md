# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/rtptimerqueue.c

Source group: `group-025020-75cc023fd9c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `rtpstats.c`
**Purpose**
- Implements RTP/RTCP session statistics logic plus TWCC post-processing helpers.
- Covers packet-rate estimation, RTCP/BYE interval math, packet-loss computation, socket-address helpers, and TWCC summary structure generation.

**Important symbols/configuration**
- `gst_rtp_packet_rate_ctx_*`: pseudo-average packet rate tracking from seqnum + RTP timestamp.
- Dropout/misorder adaptation: `gst_rtp_packet_rate_ctx_get_max_dropout()` / `_get_max_misorder()` scale thresholds from estimated packet rate (`time_ms` window).
- `rtp_stats_set_bandwidths()`: resolves `rtp_bw`, `rtcp_bw`, sender (`rs`) / receiver (`rr`) split, including defaults and fraction forms.
- RTCP scheduling: `rtp_stats_calculate_rtcp_interval()`, `rtp_stats_add_rtcp_jitter()` (RFC3550-style compensation), `rtp_stats_calculate_bye_interval()`.
- TWCC stats pipeline:
  - `rtp_twcc_stats_process_packets()` appends packet history and computes windowed stats.
  - Window defaults to `300ms` (`stats->window_size` in constructor).

**Dependencies**
- GStreamer RTP helpers (`gst_rtp_buffer_compare_seqnum`, extended timestamp handling, scaling helpers).
- GLib containers/types (`GArray`, deprecated `GValueArray`).
- TWCC packet model from `rtptwcc.h`.

**Integration role**
- Provides core stat utilities likely consumed by RTP session/jitterbuffer control paths for timing, loss handling, and reporting.
- Exposes `GstStructure` outputs for telemetry/diagnostics (`RTPTWCCStats`, `RTPTWCCPackets`).

**Risks**
- Uses deprecated `GValueArray` (deprecation warnings disabled globally).
- Mixed signed/unsigned sentinel usage (`-1` in unsigned-like flows) can be fragile.
- TWCC moving window mutates packet history (`g_array_remove_range`), so consumers must treat stats as rolling, not cumulative.

**Study notes**
- Verify where packet-rate-derived dropout/misorder thresholds are applied in loss/reorder decision code.
- Confirm external configurability expectations for fixed TWCC `window_size` comment (`FIXME` present).

---

## FILE: `rtpstats.h`
**Purpose**
- Public data structures/constants/APIs for RTP source/session stats and TWCC stats processing.

**Important symbols/configuration**
- Core structs: `RTPPacketInfo`, `RTPSourceStats`, `RTPSessionStats`, `RTPPacketRateCtx`, `RTPTWCCStats`.
- RTCP defaults:
  - `RTP_STATS_BANDWIDTH` (64000), `RTP_STATS_RTCP_FRACTION` (0.05),
  - sender/receiver fractions (`0.25` / `0.75`),
  - `RTP_STATS_MIN_INTERVAL` (5s), `RTP_STATS_BYE_TIMEOUT`.
- Reorder/loss tolerance defaults/minimums:
  - `RTP_DEF_DROPOUT`/`RTP_MIN_DROPOUT`,
  - `RTP_DEF_MISORDER`/`RTP_MIN_MISORDER`.

**Dependencies**
- `gst/gst.h`, `gst/rtp/rtp.h`, `gio/gio.h`, network meta headers.
- Ties to TWCC API (`rtptwcc` packet type used via function signatures).

**Integration role**
- Contract layer for stats users across `rtpmanager` code.
- `RTPPacketInfo` is a central carrier for packet metadata through send/recv processing.

**Risks**
- ABI-sensitive structs are large and stateful; field-order/semantic changes are high impact.
- `RTPPacketInfo` mixes ownership-sensitive fields (`data`, `address`, `header_ext`) with timing/state, requiring strict lifecycle discipline.

**Study notes**
- Map each `RTPPacketInfo` field to producers/consumers to avoid stale assumptions about validity (e.g., `arrival_time` vs `current_time`).

---

## FILE: `rtptimerqueue.c`
**Purpose**
- Implements ordered timer queue for RTP packet lifecycle events (expected/lost/deadline/EOS), optimized for jitterbuffer-like scheduling.

**Important symbols/configuration**
- `RtpTimerQueue` internals:
  - doubly-linked ordered list (`GQueue timers`) for time order,
  - hash table (`seqnum -> timer`) for O(1) lookup.
- Ordering semantics:
  - earliest timeout at head;
  - tie-break by RTP seqnum using `gst_rtp_buffer_compare_seqnum`.
  - invalid timeout (`-1` / `GST_CLOCK_TIME_NONE`) handled specially and inserted via head-path logic.
- Key APIs:
  - create/find/peek: `rtp_timer_queue_new/find/peek_earliest`.
  - mutation: `insert`, `reschedule`, `unschedule`, `set_*`, `update_timer`.
  - expiry: `pop_until`, `remove_until`, `remove_all`.

**Dependencies**
- GLib object/container primitives (`GObject`, `GQueue`, `GHashTable`, `GList`).
- GStreamer RTP seqnum comparator.

**Integration role**
- Shared scheduling primitive for retransmission timing and output gating in RTP receive path.
- Encodes retransmission counters on timer objects (`num_rtx_retry`, `num_rtx_received`, `rtx_base/last`).

**Risks**
- `seqnum` uniqueness in hash table means special timers using sentinel seqnum (`-1` => 65535) can collide with real RTP seqnum space (comment already flags this).
- Internal list-pointer casting (`RtpTimer` overlays `GList`) is efficient but structure-layout fragile.
- No explicit locking; queue is not thread-safe by design.

**Study notes**
- Trace callers of `set_eos()` and deadline timer semantics to verify sentinel-seqnum collision cannot happen in practice.
- Review timeout sentinel handling consistency (`-1` vs `GST_CLOCK_TIME_NONE`) across call sites.

---

## FILE: `rtptimerqueue.h`
**Purpose**
- Declares `RtpTimerQueue` type, timer model, and queue API.

**Important symbols/configuration**
- `RtpTimerType` enum:
  - `RTP_TIMER_EXPECTED`, `RTP_TIMER_LOST`, `RTP_TIMER_DEADLINE`, `RTP_TIMER_EOS`.
- `RtpTimer` fields include ordering (`timeout`, `seqnum`) and RTX bookkeeping.
- Inline traversal helpers: `rtp_timer_get_next/prev`.

**Dependencies**
- GStreamer core (`gst/gst.h`) and GObject type macros.

**Integration role**
- Public interface boundary for all components that schedule packet-timeout related events.

**Risks**
- Public exposure of mutable `RtpTimer` struct allows misuse (direct mutation without reschedule).
- API assumes caller obeys queue ownership/queued invariants; many functions guard with runtime checks but not compile-time safety.

**Study notes**
- Prefer using `set_*` / `update_timer` helpers rather than direct field edits to maintain list/hash consistency.

---

## FILE: `rtptwcc.c`
**Purpose**
- Implements TWCC manager:
  - sender-side: write TWCC RTP header extension seqnums and track sent packets.
  - receiver-side: collect received TWCC seqnums, build RTCP TWCC feedback FCI.
  - parser-side: parse incoming TWCC feedback, reconstruct per-packet remote timing/loss status.

**Important symbols/configuration**
- Protocol constants:
  - `TWCC_EXTMAP_STR`, `REF_TIME_UNIT` (64ms), `DELTA_UNIT` (250us), `MAX_TS_DELTA`.
- Core state object `RTPTWCCManager`:
  - extension IDs, TWCC seq counters, MTU-derived `max_packets_per_rtcp`,
  - recv/sent packet arrays, RTCP feedback queue,
  - parse continuity state (`expected_parsed_seqnum`, `expected_parsed_fb_pkt_count`),
  - remote reference-time accumulation (`remote_ts_base`, `base_time_prev`).
- Feedback generation:
  - chunk encoding supports run-length and status-vector paths.
  - triggers: marker-based, interval-based, overflow-avoidance, or “many packets some lost”.
- Feedback parsing:
  - decodes FCI chunks + deltas into `RTPTWCCPacket` array,
  - back-fills local send metadata by seqnum match.

**Dependencies**
- GStreamer RTCP/RTP buffer APIs and bit reader/writer utilities.
- `gstrtputils.h` for extmap attribute lookup.
- `RTPPacketInfo`/`RTPTWCCPacket` from stats/twcc headers.

**Integration role**
- Main TWCC transport-feedback engine connecting RTP data path and RTCP control path.
- Produces consumable packet-level telemetry for congestion-control/statistics layers.

**Risks**
- Seqnum wrap/ordering logic is complex; subtle off-by-wrap behavior possible under reordering bursts.
- MTU capacity estimate is intentionally pessimistic but heuristic; malformed/edge packet mixes still rely on runtime fit check.
- Parser robustness: malformed FCI handling exists, but partial parses can yield truncated packet arrays.

**Study notes**
- Validate end-to-end behavior under high loss/reorder with wraparound near 16-bit seqnum boundaries.
- Inspect how `packet_count_no_marker` heuristic affects feedback cadence for codecs/streams with sparse marker usage.

---

## FILE: `rtptwcc.h`
**Purpose**
- Declares TWCC manager API and TWCC packet representation shared with stats layer.

**Important symbols/configuration**
- `RTPTWCCPacketStatus` values:
  - `NOT_RECV`, `SMALL_DELTA`, `LARGE_NEGATIVE_DELTA`.
- `RTPTWCCPacket` includes local/remote timestamps, deltas, status, seqnum, payload size/type.
- API surface:
  - ext-id parsing/config (`parse_recv_ext_id`, `parse_send_ext_id`, MTU/interval setters),
  - data-path hooks (`recv_packet`, `send_packet`),
  - RTCP feedback pull (`get_feedback`),
  - FCI parse (`parse_fci`).

**Dependencies**
- GStreamer RTP types and `rtpstats.h` (for `RTPPacketInfo` coupling).

**Integration role**
- Defines the TWCC contract between RTP session processing and higher-level stats/CC consumers.

**Risks**
- Tight coupling to `RTPPacketInfo` and mutable manager state implies ordering-sensitive API usage.
- `parse_fci` returns dynamically allocated `GArray`; caller ownership must be consistently handled.

**Study notes**
- Confirm caller ownership conventions for returned `GstBuffer*` feedback and parsed packet arrays in all call sites.

