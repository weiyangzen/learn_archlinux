# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/rtpsession.c

Source group: `group-025019-98d6acf663df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [rtpsession.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/rtpsession.c)
- **Purpose**: Implements `RTPSession` as the RTP/RTCP control plane for a session: source discovery, SSRC collision handling, RTP/RTCP ingest/egress, RTCP report generation, timeout cleanup, BYE scheduling, and AVPF-style early feedback.
- **Important symbols/config**:
  - Large signal surface (`on-new-ssrc`, `on-feedback-rtcp`, `send-rtcp-full`, `on-sending-nacks`, etc.) plus GObject properties for bandwidth/interval/profile/feedback behavior.
  - Defaults include RTCP MTU, min interval, probation/dropout/misorder windows, reduced-size RTCP, SR timestamp toggle, TWCC interval, NTP64 header-ext update, and inactive-source timeout behavior.
  - Core state machine fields: `next_rtcp_check_time`, `last_rtcp_*`, `next_early_rtcp_time`, `scheduled_bye`, `generation`, and per-source hash table.
- **Dependencies**: GLib/GObject threading + signals, GStreamer RTP/RTCP buffer APIs, `RTPSource` APIs, TWCC manager/stats (`rtptwcc`), RTP stats utilities.
- **Integration role**: Central coordinator between network-facing callbacks (`send_rtp`, `send_rtcp`, `process_rtp`, `sync_rtcp`) and per-SSRC state in `RTPSource`; intended to be driven by periodic timeout scheduling from upper layers.
- **Risks**:
  - Heavy lock/unlock around callbacks/signals requires strict reentrancy discipline.
  - Deprecated `GValueArray` still used for exported source/stats arrays.
  - Collision logic (`favor_new`, remembered addresses) is heuristic and can mis-handle NAT/path changes if misconfigured.
  - RTCP timing/early-feedback logic is complex (RFC3550/4585 style) and easy to regress.
  - Optional in-place NTP64 RTP header-extension rewriting mutates outgoing buffers and can zero extension if no NTP time.
- **Study notes**:
  - Trace main paths: `rtp_session_process_rtp()`, `rtp_session_process_rtcp()`, `rtp_session_on_timeout()`.
  - For feedback behavior, read `rtp_session_process_feedback()` + `session_nack()/session_fir()/session_pli()`.
  - For timing correctness, focus on `calculate_rtcp_interval()`, `is_rtcp_time()`, `rtp_session_request_early_rtcp()`.

### [rtpsession.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/rtpsession.h)
- **Purpose**: Public/semipublic interface and struct layout for `RTPSession`.
- **Important symbols/config**:
  - Callback contract (`RTPSessionCallbacks`) for RTP/RTCP send/process, caps lookup, timeout reconsideration, keyframe requests, NACK/TWCC notifications, and early-RTCP notification.
  - API for lifecycle, packet processing, timeout driving, early RTCP requests, key-unit/NACK requests, and caps updates.
  - Struct fields expose scheduler state, counters, bandwidth knobs, collision tracking, TWCC pointers, and per-callback user-data slots.
- **Dependencies**: `rtpsource.h`, `rtptwcc.h`, GStreamer core types.
- **Integration role**: Defines how higher-level RTP manager elements embed/control session behavior without using GObject signals for hot-path callbacks.
- **Risks**:
  - Struct is not opaque; internal-field coupling can make ABI/maintenance fragile.
  - Many callback hooks require caller correctness on time source and threading model.

### [rtpsource.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/rtpsource.c)
- **Purpose**: Implements per-SSRC `RTPSource` logic: packet validation/probation, sequence tracking, jitter/loss/bitrate stats, SR/RR bookkeeping, BYE state, collision-address memory, retained feedback, and NACK queues.
- **Important symbols/config**:
  - Probation + sequence logic (`RTP_DEFAULT_PROBATION`, dropout/misorder thresholds, `update_receiver_stats()`).
  - Stats generation in `rtp_source_create_stats()` includes sender/receiver counters, SR/RB data, RR list for internal sources, and feedback counters.
  - RTCP helpers: `rtp_source_process_sr/rb`, `rtp_source_get_new_sr/rb`, RTT derivation from LSR/DLSR.
  - Feedback state: retained RTCP queue with pruning window; sorted NACK storage with deadlines.
- **Dependencies**: GStreamer RTP/RTCP APIs, `rtpstats.h` utilities, socket-address helpers from `gstrtputils` via linked translation units.
- **Integration role**: Per-source data plane primitive used by `RTPSession`; pushes packets upward via callback and exposes stats/state for RTCP report construction.
- **Risks**:
  - Sequence/probation edge cases (reorder/jump/wrap) are intricate and sensitive.
  - Clock-rate discovery is deferred via caps callback; missing caps degrades jitter/SR interpolation quality.
  - Retained feedback and NACK arrays are stateful queues; misuse can cause growth or stale feedback behavior.
- **Study notes**:
  - Start with `rtp_source_process_rtp()` and `update_receiver_stats()` to understand validation.
  - Then follow SR/RR pair (`get_new_*` vs `process_*`) to map round-trip and report semantics.
  - Inspect reset/finalize paths for lifecycle and memory ownership expectations.

### [rtpsource.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/rtpmanager/rtpsource.h)
- **Purpose**: Declares `RTPSource` type, fields, and API used by session logic.
- **Important symbols/config**:
  - State macros: `RTP_SOURCE_IS_ACTIVE`, `RTP_SOURCE_IS_SENDER`, `RTP_SOURCE_IS_MARKED_BYE`.
  - Callback interface (`RTPSourceCallbacks`) for packet push + caps lookup.
  - Exposed struct includes transport addresses, probation/state flags, RTP timing fields, bitrate trackers, RR map, retained feedback queue, FIR/PLI/NACK state, and `disable_rtcp`.
- **Dependencies**: GStreamer core/RTP/net meta, GIO sockets, RTP stats types.
- **Integration role**: Shared contract between `RTPSession` and source implementation; enables direct field-level coordination in performance-sensitive paths.
- **Risks**:
  - Non-opaque struct encourages tight coupling and direct mutation outside invariants.
  - Thread-sensitive members (e.g., `received_rr`) rely on correct lock usage by callers/owner paths.

