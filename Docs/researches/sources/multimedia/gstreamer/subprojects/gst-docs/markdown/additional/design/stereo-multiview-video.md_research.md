# Research: sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/stereo-multiview-video.md

Source group: `group-023930-f5f60e3e1a23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/progress.md`
- **Purpose:** Defines `PROGRESS` bus messages for long-running asynchronous element operations (DNS, connect, open/close, teardown) that are distinct from normal async state-change (`GST_STATE_CHANGE_ASYNC`) semantics.
- **Important symbols/config:** `GST_PROGRESS_TYPE_START|CONTINUE|CANCELED|ERROR|COMPLETE`; message fields `type`, `code`, `text`, `percent`, `timeout`; suggested codes like `"name-lookup"`, `"connect"`, `"request"`.
- **Dependencies:** Relies on bus message handling, element state transitions, thread-based cancellable I/O, and error posting order (`ERROR` message before `PROGRESS ERROR`).
- **Integration role:** Gives apps UI-visible progress, cancellation/timeout control, and pending-operation tracking during state transitions (notably READY↔PAUSED and PAUSED↔READY behavior).
- **Risks:** Inconsistent `code` usage across plugins can hurt interoperability; missing START/terminal pairing causes leaked “pending” ops; race-prone cancellation if thread lifecycle is not strict.
- **Study notes:** Compare with buffering-message behavior and with `states.md`/`stream-status.md` to separate “operation progress” from “thread status” and “state machine progress”.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/push-pull.md`
- **Purpose:** Explains push (`gst_pad_push`) vs pull (`gst_pad_pull_range`) dataflow and activation ordering implications.
- **Important symbols/config:** `gst_pad_check_pull_range()`, chain vs loop vs getrange pad functions, upstream/downstream activation expectations.
- **Dependencies:** Pad activation in element state changes, `GstBin` sink-to-source state propagation, peer pad capability checks.
- **Integration role:** Clarifies who drives transport (source in push, sink/downstream in pull) and when mixed-mode elements must adapt.
- **Risks:** Elements with getrange may be activated before full state change; multi-sink mode coercion can dead-end if pads disagree on pull support.
- **Study notes:** Pair with `scheduling.md` for full schedulability matrix and thread creation behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/qos.md`
- **Purpose:** Defines QoS measurement/control model for real-time pipelines via upstream QoS events and bus QoS messages.
- **Important symbols/config:** `GST_QOS_TYPE_OVERFLOW|UNDERFLOW|THROTTLE`; fields `timestamp`, `jitter`, `proportion`; `GST_MESSAGE_QOS` fields including `processed`, `dropped`, `quality`.
- **Dependencies:** Sink clock sync, running-time semantics, event propagation upstream, element-specific adaptation logic (basesink, transform, decoder, demuxer, source).
- **Integration role:** Provides short-term drop guidance and long-term rate correction loops to keep playback real-time.
- **Risks:** Wrong jitter/proportion math leads to oscillation; over-aggressive dropping harms A/V quality; ambiguity across live vs non-live reporters.
- **Study notes:** The equations are core; validate sign conventions and relation to `synchronisation.md` before implementing adaptive logic.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/query.md`
- **Purpose:** Describes query system for stream/pipeline introspection and capability negotiation.
- **Important symbols/config:** `GstQuery` (`GstMiniObject` + `GstStructure`), `GstPadQueryFunction`, standard query types (`POSITION`, `DURATION`, `SEEKING`, `ALLOCATION`, `SCHEDULING`, `CAPS`, etc.).
- **Dependencies:** Pad-level query handlers, related design specs (latency, buffering, negotiation, scheduling, bufferpool).
- **Integration role:** Uniform mechanism for runtime metadata lookup and conversion without out-of-band control channels.
- **Risks:** Unsupported queries returning FALSE can break higher-level bins if not gracefully handled; format conversion queries can be inconsistent across elements.
- **Study notes:** Cross-check each query type against linked design docs to understand expected fields and fallback behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/relations.md`
- **Purpose:** Formalizes object relationship patterns and lock/refcount rules in core object graph management.
- **Important symbols/config:** Parent-child, single-reffed, unreffed, double-reffed models; `_set_parent()`, `_unparent()`, lock ordering constraints.
- **Dependencies:** `GstObject` refcounting/floating refs, object/pad locks, signal emission timing.
- **Integration role:** Serves as concurrency/lifecycle contract for bins/elements/pads and shared attached objects.
- **Risks:** Deadlocks from wrong lock order; use-after-free around unparent/unref paths; signal-before-structure-update observation hazards.
- **Study notes:** Treat this as low-level correctness guidance; especially relevant for custom container-like elements and pad linking internals.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/rtp.md`
- **Purpose:** Designs RTP auxiliary streams, collision handling, and retransmission (RTX) behavior around `rtpbin`.
- **Important symbols/config:** `set-aux-send`, `set-aux-receive`; custom events `GstRTPCollision`, `GstRTPRetransmissionRequest`; `rtprtxsend/rtprtxreceive` packet/history/association logic.
- **Dependencies:** `rtpbin`, `gstrtpsession`, `ssrcdemux`, `gstrtpjitterbuffer`, RFC 4588 payload semantics, SDP payload-type mappings.
- **Integration role:** Enables generic aux-element insertion while keeping `rtpbin` protocol-agnostic; defines sender/receiver RTX pipelines and SSRC mapping.
- **Risks:** Mis-association of RTX SSRC/master SSRC under seqnum collisions; stale history sizing tradeoffs; collision handling must avoid full-session teardown.
- **Study notes:** Several parts are design-oriented and mention current limitations (`gst-launch` integration); verify against current plugin behavior before coding.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/scheduling.md`
- **Purpose:** Defines how pads schedule dataflow in push/pull modes and when pipelines are schedulable.
- **Important symbols/config:** Pad loop/chain/getrange functions; `SCHEDULING` query outputs `modes`, `flags`, `minsize`, `maxsize`, `align`; flags `SEEKABLE|SEQUENTIAL|BANDWIDTH_LIMITED`.
- **Dependencies:** Pad activation, task threads, upstream capability checks, element multi-sink coordination patterns.
- **Integration role:** Baseline for choosing thread ownership and transport style between adjacent elements.
- **Risks:** Non-schedulable pad capability combinations can silently break pipeline startup; multi-pad synchronization can deadlock without proper locking/conds.
- **Study notes:** The connection matrix and examples are useful for debugging “pipeline not running” despite valid caps negotiation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/seeking.md`
- **Purpose:** Specifies seek semantics, flags, segment vs non-segment behavior, and instant rate change workflow.
- **Important symbols/config:** `GST_SEEK_FLAG_FLUSH|SEGMENT|KEY_UNIT|ACCURATE|INSTANT_RATE_CHANGE|TRICKMODE_*`; bus message/event chain for instant rate (`INSTANT_RATE_REQUEST`, `INSTANT_RATE_SYNC_TIME`).
- **Dependencies:** Sink-driven upstream seek propagation, segment model, clock/running-time, demuxer/parser keyframe handling.
- **Integration role:** Core contract for playback control, scrubbing responsiveness, precise editing seeks, seamless looping.
- **Risks:** Misinterpreting `KEY_UNIT` vs `ACCURATE` causes wrong UX/perf; non-flushing seeks can appear stalled in PAUSED; instant-rate path only valid for constrained seek shape.
- **Study notes:** The section distinguishing data start vs segment start is essential for decoder clipping correctness.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/segments.md`
- **Purpose:** Explains segment concept and downstream clipping/sync behavior after seek.
- **Important symbols/config:** `SEGMENT`, `FLUSH_START/STOP`, segment start/stop/rate/stream_time, simplified sink render/position formulas.
- **Dependencies:** Demuxer seek implementation, decoder keyframe dependencies/B-frame reordering, sink clock synchronization.
- **Integration role:** Connects control-plane seek to data-plane buffer acceptance and timestamp-based rendering.
- **Risks:** Incorrect clipping around keyframe/backreference windows can leak pre-segment frames; stop-boundary handling with reordered codecs is error-prone.
- **Study notes:** Live-stream and looping sections are incomplete (`FIXME`), so this doc is partial for those cases.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/seqnums.md`
- **Purpose:** Defines sequence-number propagation across related events/messages to correlate one pipeline operation.
- **Important symbols/config:** Event/message seqnum generation and copying policy; scenarios for EOS and seek-derived flush/segment/EOS chains.
- **Dependencies:** Event forwarding/recreation logic in elements, bus message consumers, dedup handling in multi-pad elements.
- **Integration role:** Enables apps/elements to correlate outcomes (e.g., EOS cause) and suppress duplicate processing.
- **Risks:** Dropped seqnum propagation breaks operation tracing; ambiguous precedence when concurrent operations overlap (explicitly noted in open question).
- **Study notes:** Useful when implementing demuxers/sinks that synthesize events/messages from incoming control events.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/sparsestreams.md`
- **Purpose:** Discusses sparse data handling (subtitles, still frames, silence gaps) via segment updates and gap-like signaling.
- **Important symbols/config:** `SEGMENT` updates, `GAP` event (1.0), `DRAIN`, flush sequence around still-frame waits.
- **Dependencies:** Demuxer/overlay timing logic, sink synchronization, PLAYING-state clock availability.
- **Integration role:** Prevents pipeline stalling when streams are temporally sparse and supports intentional presentation pauses.
- **Risks:** Using waits outside PLAYING causes clock issues; missing flush after still-frame wait causes downstream lateness drops.
- **Study notes:** Historical references (`0.8` filler events) and `DRAIN` mention indicate parts are design-level, not always universally implemented.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/standards.md`
- **Purpose:** Ownership/refcount conventions for strings, objects, and iterators in manual-memory GStreamer APIs.
- **Important symbols/config:** Caller-owned inputs, copied string returns, refcounted object returns, iterator-returned refs/copies.
- **Dependencies:** GLib memory management (`g_free`, `_unref`), API contracts on getter functions.
- **Integration role:** Foundational coding standard reducing leaks and invalid frees across plugin code.
- **Risks:** Violations lead directly to leaks, double-frees, and lifetime bugs.
- **Study notes:** Short but fundamental; apply consistently with `relations.md` lock/ref patterns.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/states.md`
- **Purpose:** Full element/bin state-machine behavior, transition contracts, async semantics, and locking model.
- **Important symbols/config:** States `NULL/READY/PAUSED/PLAYING`; returns `SUCCESS/FAILURE/ASYNC/NO_PREROLL`; state vars `STATE`, `STATE_NEXT`, `STATE_PENDING`, `STATE_TARGET`, `STATE_RETURN`; `STATE_LOCK`.
- **Dependencies:** Pad activation/deactivation, streaming threads, clock/base_time management, bin child ordering and state messages.
- **Integration role:** Central lifecycle contract every element and container must follow.
- **Risks:** Incorrect async commit logic causes deadlocks or stuck transitions; wrong EOS handling across PAUSED/PLAYING violates bus semantics.
- **Study notes:** Upward vs downward async differences are subtle and high-impact for robust shutdown and live-source behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/stereo-multiview-video.md`
- **Purpose:** Proposal for stereoscopic/multiview signaling across encoded/raw video, caps/flags, buffer flags, and optional metadata.
- **Important symbols/config:** Proposed caps `multiview-mode`, `multiview-flags`; proposed buffer flags `GST_VIDEO_BUFFER_FLAG_MULTIPLE_VIEW`, `...FIRST_IN_BUNDLE`; optional `GstMultiviewMeta`.
- **Dependencies:** Demuxer/parser signaling, decoder propagation, GL upload/sink behavior, playbin overrides, container metadata (Matroska/SEI/SDP context).
- **Integration role:** Cross-layer scheme to preserve and render view semantics without forcing decode-time interpretation loss.
- **Risks:** Document is partly proposal/open-questions; naming/modes may not fully match final APIs; incomplete handling for advanced MVC and override workflows.
- **Study notes:** Treat as design history plus rationale; confirm current `GstVideoMultiview*` APIs before implementation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/stream-selection.md`
- **Purpose:** Defines modern stream discovery/selection APIs and behavior (`GstStream`, `GstStreamCollection`, select events/messages, selectable query).
- **Important symbols/config:** `GST_EVENT_SELECT_STREAMS`, `GST_MESSAGE_STREAM_COLLECTION`, `GST_MESSAGE_STREAMS_SELECTED`, `GST_QUERY_SELECTABLE`, `GST_BIN_FLAG_STREAMS_AWARE`.
- **Dependencies:** Demuxers/parsebin/decodebin3/urisourcebin/hlsdash-style sources, stream-start/caps/tags correlation via stream-id.
- **Integration role:** Separates “available streams” from “currently active pads,” enabling efficient dynamic switching and app-level control.
- **Risks:** Replacement-collection semantics and stream relationships/mutual exclusion are still evolving; backward-compat synthesis in parsebin can mask upstream gaps.
- **Study notes:** Includes concrete decodebin3 flows; also documents version gates (since 1.10, 1.22 additions).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/stream-status.md`
- **Purpose:** Defines `STREAM_STATUS` bus messages for streaming thread lifecycle/state transitions and app intervention points.
- **Important symbols/config:** Types `CREATE/ENTER/LEAVE/DESTROY/START/PAUSE/STOP`; fields `owner`, `object` (`GstTask/GThread`), `flow-return`, `reason`.
- **Dependencies:** `GstTask`, task pools, sync bus handlers, state transitions (notably READY→PAUSED thread setup).
- **Integration role:** Gives applications hooks for custom taskpool injection and runtime thread-priority management.
- **Risks:** Late/non-sync handling can miss creation-time customization window; misinterpreting `owner`/message source can cause wrong thread tuning.
- **Study notes:** Complements `progress.md`; this is thread lifecycle/status, not async operation progress.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/streams.md`
- **Purpose:** Minimal stream object flow contract: `STREAM_START`, `SEGMENT`, buffers, `EOS`.
- **Important symbols/config:** Running-time and stream-time formulas from segment fields (`rate`, `applied_rate`, `start/stop/time/base`), EOS clearing via `FLUSH_STOP`.
- **Dependencies:** Source/demux/parser event generation, sink/live-source clock sync, segment semantics.
- **Integration role:** Canonical ordering and interpretation of in-band stream control objects.
- **Risks:** Sending buffers after EOS or before required headers breaks downstream assumptions; mishandled clipping outside segment range causes sync drift.
- **Study notes:** Useful as quick reference; deeper timing math is expanded in `synchronisation.md`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/subtitle-overlays.md`
- **Purpose:** Rationale and API design behind `GstVideoOverlayCompositionMeta` for subtitle/logo overlays, especially with hardware-decoded non-raw video.
- **Important symbols/config:** `GstVideoOverlayComposition`/rectangle concepts, optional sink-side blending path, ALLOCATION-query based meta support.
- **Dependencies:** Subtitle renderers, sinks/backends (VAAPI/VDPAU/GL), buffer metadata propagation through intermediate elements.
- **Integration role:** Decouples subtitle-format decoding from backend-specific composition, avoiding forced raw-video roundtrips.
- **Risks:** Metadata loss if intermediate elements recreate buffers without copying meta; scaling/colorspace/PAR mismatch handling can degrade rendering.
- **Study notes:** Contains historical/proposed API sketches; verify against actual current `gstvideooverlaycomposition` API signatures.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/synchronisation.md`
- **Purpose:** Formal synchronization model connecting clock time, segment mapping, buffer timestamps, running-time, and stream-time.
- **Important symbols/config:** `absolute_time`, `base_time`, `C.running_time`, `B.running_time`, `B.sync_time`; formulas for positive/negative rate mapping.
- **Dependencies:** Pipeline clock selection/distribution, segment emission by demuxers/sources, sink waiting via clock IDs.
- **Integration role:** Mathematical backbone for A/V sync, seeking continuity, and accurate position reporting.
- **Risks:** Misusing stream-time for sync (explicitly discouraged) or mishandling negative rates/offsets causes timing errors.
- **Study notes:** Essential reference for sink, demux, and rate-control implementations; pair with `segments.md` and `seeking.md`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/toc.md`
- **Purpose:** Guidance for `GstToc` creation, hierarchy rules, TOC event/message handling, and format mapping considerations.
- **Important symbols/config:** `GstToc`, `GstTocEntry`, unique `uid`, entry types (`CHAPTER`/`EDITION`), `gst_event_new_toc_select`, TOC scope (global/current).
- **Dependencies:** Demuxers/extractors, sinks (posting TOC messages from downstream TOC events), applications selecting TOC entries.
- **Integration role:** Standardizes chapter/edition-like navigation metadata across formats.
- **Risks:** Invalid mixed hierarchy levels and non-unique UIDs break selection/navigation; ambiguity between global vs current TOC for transcode workflows.
- **Study notes:** Includes per-container capability survey and future ideas; some recommendations are aspirational rather than strict implemented behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/tracing.md`
- **Purpose:** Architecture for structured tracing via core hooks, tracer plugins, and log-consuming frontends.
- **Important symbols/config:** Env vars `GST_TRACERS`, proposed `GST_TRACE_CHANNEL`, tracer records (`gst_tracer_record_new/log`), hook points around core APIs.
- **Dependencies:** Core hook instrumentation, plugin feature loading, debug/log infrastructure, optional timers and signal-driven leak tracer behavior.
- **Integration role:** Enables observability (latency, stats, leaks, topology, resource use) for runtime and postmortem analysis.
- **Risks:** Performance overhead if hooks/tracers are heavy; API/docs include TODO/proposals and partially implemented tracers.
- **Study notes:** Good operational examples (`GST_TRACERS=...`) included; treat some sections as roadmap/history rather than guaranteed current interface.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/trickmodes.md`
- **Purpose:** Describes server-side and client-side trickmode playback strategies (fast/slow, forward/reverse) and seek integration.
- **Important symbols/config:** Seek rate/start/stop/flags; `SEGMENT` `rate` vs `applied_rate`; `SKIP` behavior; reverse-playback chunk/decoder/sink handling rules.
- **Dependencies:** Source/demux/decoder/sink cooperation, seek event flow, segment timing and resampling/retimestamping.
- **Integration role:** Provides system-level contract for non-1x playback in both playback and transcoding pipelines.
- **Risks:** Reverse mode is memory-intensive and complex with codec dependencies; inconsistent rate/applied_rate handling can double-apply transforms.
- **Study notes:** Use with `seeking.md` and `synchronisation.md`; check real plugin support per codec/source because doc describes idealized behavior.

