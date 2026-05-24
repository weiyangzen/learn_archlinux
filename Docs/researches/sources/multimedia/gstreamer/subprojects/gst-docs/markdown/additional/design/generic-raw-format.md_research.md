# Research: sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/generic-raw-format.md

Source group: `group-023928-1a402288127b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/MT-refcounting.md`
- **Purpose:** Thread-safety model for GStreamer API/object access.
- **Important symbols/config:** Refcount rules, `_get_writable()`, parent-owned mutable children, `GST_OBJECT_LOCK()/UNLOCK()`, floating refs + `_sink()`, `_object_set_parent()/_object_unparent()`, list `cookie`, `GstIterator`.
- **Dependencies:** Relies on miniobject/object refcounting conventions and [relations](additional/design/relations.md).
- **Integration role:** Core design contract for plugin/app authors doing concurrent access, ownership transfer, and property/list access.
- **Risks:** Stale pointers after unlock, deadlocks from non-recursive mutexes, child mutation when parent refcount > 1, misuse of floating ownership.
- **Study notes:** Treat unlocked values as snapshots; ref/copy before leaving critical sections.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/TODO.md`
- **Purpose:** Backlog of API/ABI, implementation, and design improvements.
- **Important symbols/config:** Event return-value struct idea, `_pad_push_event()` return modernization, query accuracy flags, serialization cleanup, state-awareness issues in bins, QoS/BUFFERSIZE work.
- **Dependencies:** References [qos](additional/design/qos.md); mixes open items and “Fixed in 1.0” history.
- **Integration role:** Historical roadmap and unresolved design pressure points.
- **Risks:** Some items are stale or superseded; must verify against current code before acting.
- **Study notes:** Separate “active TODO” vs “historical fixed” before deriving action items.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/activation.md`
- **Purpose:** Pad activation/deactivation behavior across READY/PAUSED and PUSH/PULL scheduling.
- **Important symbols/config:** `gst_pad_set_active()`, `activate()`, `activate_mode()`, `GST_PAD_MODE_PUSH/PULL`, upstream pre-activation in pull mode.
- **Dependencies:** Tied to state-change ordering and scheduling queries.
- **Integration role:** Explains why pull-mode activation propagates upstream before upstream element state transitions complete.
- **Risks:** Custom activation mistakes can break pull chains; mode-switching section is explicitly under-documented.
- **Study notes:** In PUSH, downstream readiness precedes source task start; in PULL, readiness must propagate to all reachable pads.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/adaptive-demuxer.md`
- **Purpose:** Architecture of new adaptive demuxers (`dashdemux2/hlsdemux2/mssdemux2`) and why legacy design was replaced.
- **Important symbols/config:** `GstAdaptiveDemuxTrack`, `GstAdaptiveDemuxStream`, `OutputSlot`, input/output periods, download/scheduling/output threads, `GST_EVENT_SELECT_STREAMS`.
- **Dependencies:** Requires streams-aware `playbin3`/`uridecodebin3`; uses `parsebin`; download helper uses `libsoup`.
- **Integration role:** Base class centralizes buffering, selection, output timing; subclasses decide next fragment selection policy.
- **Risks:** Not compatible with legacy `playbin`; period transitions and switch buffering logic are complexity hotspots.
- **Study notes:** Key abstraction is track (user-facing) vs download stream (manifest/protocol-facing).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/audiosinks.md`
- **Purpose:** Audio sink/ringbuffer base design for push, pull, clocking, and DMA.
- **Important symbols/config:** `basesink` → `audiobasesink` → `audiosink`, ringbuffer `segsize/segtotal`, play pointer, lock-free pointer math, callback-driven fill.
- **Dependencies:** Works with sink scheduling model and latency/clock mechanisms.
- **Integration role:** Provides sample-accurate timing and unified behavior for chain/getrange/DMA-backed sinks.
- **Risks:** Underruns become silence; getrange mode assumes timely upstream response.
- **Study notes:** Push mode tends toward fuller buffer; pull mode tends toward minimal queueing/latency.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/buffer.md`
- **Purpose:** `GstBuffer` memory/metadata model and data access behavior.
- **Important symbols/config:** Writable checks, `gst_buffer_make_writable()`, memory array ops (`insert/remove/peek`), map/unmap merge semantics, subbuffer/span.
- **Dependencies:** `GstMemory`/`GstMiniObject` lifecycle and memory flags.
- **Integration role:** Enables zero-copy-ish multi-block payload composition and metadata-preserving slicing/copying.
- **Risks:** Multi-memory map/write can trigger merges/copies; assumptions about contiguous data can be costly.
- **Study notes:** Single-memory buffer path is optimized; multi-memory path may allocate/merge.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/buffering.md`
- **Purpose:** Core buffering policy, message/query contracts, and app control strategies.
- **Important symbols/config:** `GST_MESSAGE_BUFFERING` fields (`buffer-percent`, mode, rates, left), `BUFFERING` query fields/ranges, modes (`stream/download/timeshift/live`).
- **Dependencies:** Source/buffer elements (e.g., queue2), app state machine behavior.
- **Integration role:** Defines when apps pause/resume non-live pipelines and how advanced buffering decisions are made.
- **Risks:** Wrong app handling causes starvation or unnecessary pauses; live-mode exception is easy to mishandle.
- **Study notes:** “Simple buffering” is baseline required behavior for non-live apps.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/bufferpool.md`
- **Purpose:** Buffer pool design + ALLOCATION negotiation protocol.
- **Important symbols/config:** `GstBufferPool` active/inactive states, `GST_QUERY_ALLOCATION`, pool/allocator/meta arrays, acquire flags (`DONTWAIT`, key/discont hints), `RECONFIGURE`.
- **Dependencies:** Caps negotiation, allocator/meta APIs, upstream/downstream renegotiation flow.
- **Integration role:** Core mechanism for performance and zero-copy transfer contracts.
- **Risks:** Blocking on max buffers, old-pool drain during renegotiation, shutdown unblocking correctness.
- **Study notes:** Inactive pool returns `GST_FLOW_FLUSHING`, which is central to graceful stop paths.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/caps.md`
- **Purpose:** Formal semantics of caps operations and compatibility.
- **Important symbols/config:** Fixate/subset/equality/intersection/union/subtraction; `ANY` vs `EMPTY`; caps features compatibility.
- **Dependencies:** Negotiation flow and `CAPS`/`ACCEPT_CAPS` queries.
- **Integration role:** Canonical type-system rules used by linking and runtime negotiation.
- **Risks:** Non-intuitive “empty field” subset/superset semantics can cause logic errors.
- **Study notes:** Structure order encodes preference; fixating keeps first structure precedence.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/caps_grammar.md`
- **Purpose:** String grammar for caps/structure serialization.
- **Important symbols/config:** `LIST`, `UNIQUE_LIST`, `ARRAY`, `RANGE`, `QUALIFIED_VALUE`, typed/auto values, canonical examples.
- **Dependencies:** Caps parser/serializer behavior.
- **Integration role:** Shared textual representation for tooling, CLI, logs, tests.
- **Risks:** Complex container typing/escaping is error-prone; malformed strings can silently change inferred types.
- **Study notes:** Distinguish fixed vs non-fixed containers when reasoning about negotiation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/clocks.md`
- **Purpose:** Clock model, selection lifecycle, and wait APIs.
- **Important symbols/config:** `absolute_time`, `base_time`, `GstClockID` (single/periodic), `wait()/wait_async()/unschedule()`, `NEW_CLOCK`, `CLOCK_LOST`.
- **Dependencies:** Pipeline state changes and synchronization docs.
- **Integration role:** Global timing backbone across elements.
- **Risks:** Async callbacks can run on arbitrary threads; unscheduled IDs are one-shot invalidated.
- **Study notes:** Clock callbacks are absolute-time based, not stream-time aware by themselves.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/context.md`
- **Purpose:** Context sharing (device/display handles etc.) between app, bins, and elements.
- **Important symbols/config:** `GstContext`, `GST_QUERY_CONTEXT`, `GST_MESSAGE_NEED_CONTEXT`, `GST_MESSAGE_HAVE_CONTEXT`, `gst_element_set_context()`.
- **Dependencies:** Bin propagation logic and bus messaging.
- **Integration role:** Standardized out-of-band resource propagation path.
- **Risks:** Context type collisions without namespacing; late context setup can trigger fallback creation.
- **Study notes:** Element lookup order is local context → downstream query → upstream query → NEED_CONTEXT → self-create.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/controller.md`
- **Purpose:** Time-based property automation subsystem.
- **Important symbols/config:** `GST_PARAM_CONTROLLABLE`, `gst_object_sync_values(self, timestamp)`, `GstControlSource`, `GstControlBinding`, interpolation/LFO/direct bindings.
- **Dependencies:** Element processing loop must call sync before reading controlled properties.
- **Integration role:** Reusable automation engine for DAW/editor-style control curves.
- **Risks:** Missing sync call yields stale parameters; value-range semantics are flagged as TODO.
- **Study notes:** One source can drive multiple properties via per-binding scaling/conversion.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/conventions.md`
- **Purpose:** Documentation shorthand and diagram conventions.
- **Important symbols/config:** Prefix-stripped object/function naming, enum/macros uppercase conventions, ASCII diagram symbols.
- **Dependencies:** Used across docs for brevity.
- **Integration role:** Reduces verbosity and keeps architecture docs readable.
- **Risks:** Ambiguity if reader forgets local context/prefix stripping.
- **Study notes:** Asterisk prefix in text denotes function naming shorthand.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/decodebin.md`
- **Purpose:** `decodebin` autoplugging model, grouping, and multistream queueing behavior.
- **Important symbols/config:** Typefind start, target caps, signals (`autoplug-continue/factories/select`), `DecodeGroup`, `GstMultiQueue`, unknown-type signaling.
- **Dependencies:** Registry ranks/caps, parser-decoder compatibility, dynamic pad handling.
- **Integration role:** High-level decode orchestration for varied media topologies.
- **Risks:** Parser stream-format choice may block optimal decoder unless assisted filtering is used.
- **Study notes:** Group blocking/drain semantics prevent mixed-generation pad races.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/dmabuf.md`
- **Purpose:** DMABuf/DRM PRIME negotiation and representation rules.
- **Important symbols/config:** `memory:DMABuf`, `format=DMA_DRM`, `drm-format=FOURCC[:MODIFIER]`, linear-modifier omission rule, `GstDrmVideoInfo`, `GstVideoMeta`.
- **Dependencies:** DRM fourcc/modifier model, caps negotiation, ALLOCATION, importer/exporter APIs.
- **Integration role:** Cross-module zero-copy path for GPU/device memory sharing.
- **Risks:** Wrong modifier assumptions can corrupt rendering; mapping DMABuf on CPU can be expensive/bad.
- **Study notes:** `drm-format` syntax is only valid under `memory:DMABuf` feature.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/draft-klass.md`
- **Purpose:** Proposed keyword taxonomy for element `klass` strings.
- **Important symbols/config:** Unordered `keyword/keyword/...`; functional/media/extra categories; suggested keyword sets.
- **Dependencies:** Registry search/filter use cases.
- **Integration role:** Enables app-side discovery beyond caps matching.
- **Risks:** Draft and non-enforced; inconsistent existing klass strings are expected.
- **Study notes:** Slash is separator, not hierarchy.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/draft-metadata.md`
- **Purpose:** Review of metadata handling and proposals for preserving unmapped tags.
- **Important symbols/config:** `GST_EVENT_TAG`, `GST_MESSAGE_TAG`, `GstTagSetter`, proposed `GST_TAG_SYSTEM_*` blobs, possible tag-support query.
- **Dependencies:** Demux/mux/tagsetter behavior and tag mapping coverage.
- **Integration role:** Identifies transcoding/remux metadata-loss gaps and potential protocol extensions.
- **Risks:** Draft status; open issues unresolved; app expectations about serialized tags may be unmet.
- **Study notes:** Distinguishes unknown-tag preservation from “known but not serialized” reporting.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/draft-push-pull.md`
- **Purpose:** Deprecated draft on scheduling-mode selection responsibilities.
- **Important symbols/config:** `pull_range()` capability granularity (offset/size/alignment/min/max), element-driven selection proposal.
- **Dependencies:** Historical scheduling query ideas.
- **Integration role:** Captures rationale behind shifting mode choice away from simplistic core heuristics.
- **Risks:** Explicitly deprecated; not normative for current implementations.
- **Study notes:** Useful mainly as historical context for modern activation/scheduling behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/draft-tagreading.md`
- **Purpose:** Draft proposal for fast metadata-only reading path (`tagreadbin` + interface).
- **Important symbols/config:** Tag-reading mode property, `done` signal, optional cache API, rank recommendations.
- **Dependencies:** Demux/parser/tag plugins and potential new interface location.
- **Integration role:** Intended optimization for media-library scanning workflows.
- **Risks:** Draft/unimplemented assumptions; two-phase tag-reading and caching semantics unresolved.
- **Study notes:** Main pain point is avoiding full demux/preroll cost for metadata extraction.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/dynamic.md`
- **Purpose:** Stub introducing dynamic pipeline manipulation topics.
- **Important symbols/config:** Mentions pad blocking, playback segments, streaming vs app threads.
- **Dependencies:** Other detailed docs cover these mechanisms.
- **Integration role:** Placeholder entry point.
- **Risks:** Extremely incomplete; not sufficient as implementation guidance.
- **Study notes:** Use as index pointer, not as spec.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/element-sink.md`
- **Purpose:** Sink-element state/preroll/flush behavior model with pseudocode.
- **Important symbols/config:** Mandatory `ASYNC` to PAUSED, `PREROLL_LOCK`/`STREAM_LOCK`, queueing prerollable objects, clock sync, flush handling.
- **Dependencies:** Segment clipping, event ordering, clock waits, base sink semantics.
- **Integration role:** Explains why sinks are special and where preroll completion is committed.
- **Risks:** Lock ordering complexity and interruption paths can deadlock if misapplied; TODO notes potential lock simplification.
- **Study notes:** EOS and first preroll buffer/event are central to state commit behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/element-source.md`
- **Purpose:** Source-element taxonomy (seekable, block, live) and scheduling/timestamp rules.
- **Important symbols/config:** `GstBaseSrc`, `GstPushSrc`, getrange vs push task, live definition (pause loses data), running-time timestamp formula.
- **Dependencies:** Activation and buffering/latency docs.
- **Integration role:** Base guidance for implementing source classes correctly.
- **Risks:** Misclassifying live behavior breaks latency/timestamp/state expectations.
- **Study notes:** Sources with getrange must still support push scheduling mode.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/element-transform.md`
- **Purpose:** Transform-element negotiation, processing modes, and allocation strategy.
- **Important symbols/config:** `transform()`/`transform_ip()`, `transform_caps()`, `fixate_caps()`, `set_caps()`, `find_transform()`, `transform_size()`/`get_unit_size()`.
- **Dependencies:** Caps negotiation, bufferpool allocation, RECONFIGURE handling.
- **Integration role:** Canonical behavior for converters/filters between two caps domains.
- **Risks:** Wrong mode assumptions (passthrough/in-place/copy) cause extra copies or failures on non-writable/size mismatch.
- **Study notes:** Passthrough short-circuit is preferred when peer accepts unchanged caps.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/encoding.md`
- **Purpose:** Proposal for `EncodeBin` + encoding profile ecosystem.
- **Important symbols/config:** `GstEncodingProfile`/stream profiles, mux/encoder presets, target/category taxonomy, multipass fields.
- **Dependencies:** `GstTagSetter`, `GstPreset`, `GstPbUtils`, plugin availability tooling.
- **Integration role:** Seeks unified app-facing encoding pipeline construction and profile portability.
- **Risks:** Large proposal with unresolved storage/preset semantics; some referenced research links are obsolete.
- **Study notes:** Distinguishes raw transform/encode path from passthrough parser/remux path.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/events.md`
- **Purpose:** Event model semantics (serialization, sticky behavior, direction, flush/seek lifecycle).
- **Important symbols/config:** Core events list, sticky propagation rules, `FLUSH_START/STOP`, `SEGMENT`, `EOS`, `SEEK`, `LATENCY`, `RECONFIGURE`.
- **Dependencies:** Stream lock semantics, clock/sync, seeking and latency docs.
- **Integration role:** Defines control-plane behavior parallel to buffer flow.
- **Risks:** Incorrect lock/flush ordering causes deadlocks or stale EOS/segment states.
- **Study notes:** Seek-with-flush sequence is explicitly serialized around `STREAM_LOCK`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/framestep.md`
- **Purpose:** Frame stepping design in PAUSED/PLAYING with sink-local low-latency control.
- **Important symbols/config:** `GST_EVENT_STEP` fields (`format/amount/rate/flush/intermediate`), `GST_MESSAGE_STEP_START`, `GST_MESSAGE_STEP_DONE`.
- **Dependencies:** Existing seek/segment setup and sink sync behavior.
- **Integration role:** Fine-grained playback control for editors/analysis UIs.
- **Risks:** Multi-sink alignment is app responsibility; large steps require sufficient queueing.
- **Study notes:** Direction changes still depend on seek or extra caching strategy.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/generic-raw-format.md`
- **Purpose:** Design for `GST_VIDEO_FORMAT_GENERIC` parametric raw video support.
- **Important symbols/config:** `component-definition`, sampling/interleave/block/endianness fields, `GstGenericVideoParams`, `gst_video_info_from_caps_extended()`, extension-pointer lifecycle APIs.
- **Dependencies:** ISO/IEC 23001-17 + MXF mapping, `GstVideoInfo` internals, videoconvert pack/unpack integration.
- **Integration role:** Avoids enum explosion while enabling broad raw-format negotiation.
- **Risks:** Copy-safety pitfalls for GENERIC-aware struct assignment, `GstVideoFrame` plane-limit constraints, unsupported parameter combinations.
- **Study notes:** Gatekeeper pattern is key: legacy `gst_video_info_from_caps()` rejects GENERIC.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/gstbin.md`
- **Purpose:** `GstBin` as container, state distributor, and message collator.
- **Important symbols/config:** Child add/remove/get APIs, child-bus vs external bus, EOS aggregation, segment start/done aggregation, duration cache invalidation.
- **Dependencies:** Parent-child relations and state-machine behavior.
- **Integration role:** Structural and control aggregation layer for pipelines/subpipelines.
- **Risks:** Special EOS/segment handling can surprise apps expecting raw child message flow.
- **Study notes:** Cached duration is invalidated by `GST_MESSAGE_DURATION_CHANGED`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/gstbus.md`
- **Purpose:** Thread-safe message delivery bridge from streaming threads to application context.
- **Important symbols/config:** `gst_bus_post/peek/pop/poll`, `GSource` integration, optional sync handler, bus flushing on READY→NULL.
- **Dependencies:** Bin/pipeline lifecycle and message ownership refs.
- **Integration role:** Central app-observable event queue.
- **Risks:** Unpopped messages accumulate; sync handler exposes multithreaded callback context.
- **Study notes:** Flushing breaks circular refs so pipelines can be destroyed cleanly.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/additional/design/gstelement.md`
- **Purpose:** Core `GstElement` object role, naming, pad ownership, and hierarchy basics.
- **Important symbols/config:** Parent-scoped name uniqueness, pad list/counters, add/get/iterate pad APIs, `new_pad` signal, ghost-pad reference.
- **Dependencies:** `GstObject`, `GstPad`, bin hierarchy, state docs.
- **Integration role:** Foundational abstraction for all pipeline nodes.
- **Risks:** Some API naming/examples appear historical; verify modern function names when implementing.
- **Study notes:** Element identity is path-based globally, name-based within parent.

