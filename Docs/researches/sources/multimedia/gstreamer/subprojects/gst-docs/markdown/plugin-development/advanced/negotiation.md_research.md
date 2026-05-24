# Research: sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/negotiation.md

Source group: `group-023943-9303e2fbf0b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/allocation.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/allocation.md)
- **Purpose:** Advanced memory model for plugin authors: `GstMemory`, `GstBuffer`, `GstMeta`, `GstBufferPool`, and `GST_QUERY_ALLOCATION` negotiation.
- **Important symbols/configuration:** `gst_allocator_alloc`, `gst_memory_map/unmap`, `gst_buffer_make_writable`, `gst_buffer_add_meta`, `gst_meta_api_type_register`, `gst_meta_register`, pool config via `gst_buffer_pool_get/set_config`, `gst_buffer_pool_set_active`, allocation query helpers (`gst_query_*allocation*`), `GST_BUFFER_POOL_OPTION_VIDEO_META`.
- **Dependencies:** Core GStreamer (`gst/gst.h`), video meta/pool APIs (`gst/video/gstvideometa.h`, `gstvideopool.h`), Linux dmabuf alignment workflows.
- **Integration role:** Defines how upstream/downstream agree on buffer layout, allocator, metadata, and zero-copy pathways before streaming.
- **Risks:** Incorrect writability handling or map/unmap discipline can corrupt memory; bad pool lifecycle causes `GST_FLOW_FLUSHING`; metadata transform/free errors leak or duplicate state; docs contain `WRITEME` gaps (allocator/bufferpool implementation details incomplete).
- **Study notes:** Focus on ALLOCATION query decision flow and the two v4l2 import/export alignment patterns; they are practical zero-copy negotiation blueprints.

## [sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/clock.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/clock.md)
- **Purpose:** Explains clock-based synchronization contract across pipeline elements.
- **Important symbols/configuration:** `GstClock`, `gst_clock_get_time`, base-time, running-time formula, segment conversion via `gst_segment_to_running_time`, sink waiting primitives like `gst_clock_id_wait`.
- **Dependencies:** Pipeline clock/base-time distribution; SEGMENT events and timestamps (PTS/DTS).
- **Integration role:** Establishes timestamp obligations by element class (live/non-live sources, demuxers, muxers, decoders, sinks) so A/V sync is preserved.
- **Risks:** Wrong SEGMENT+timestamp semantics cause drift or burst playback; sinks not accounting for latency break sync.
- **Study notes:** Keep the three time domains straight: absolute-time, running-time, buffer running-time.

## [sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/dparams.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/dparams.md)
- **Purpose:** Describes legacy dynamic property control via `gstcontroller`.
- **Important symbols/configuration:** `GST_PARAM_CONTROLLABLE`, `gst_controller_init`, `gst_object_sync_values(element, timestamp)`.
- **Dependencies:** `gst/controller/gstcontroller.h` (0.10-era subsystem).
- **Integration role:** Historical guidance for time-varying parameter updates in processing loops.
- **Risks:** Document explicitly marked outdated (0.10); APIs/approach may not apply to 1.x code.
- **Study notes:** Treat as migration/reference context, not implementation source for modern plugins.

## [sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/events.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/events.md)
- **Purpose:** Event propagation model (downstream vs upstream), handling rules, and event semantics overview.
- **Important symbols/configuration:** `gst_pad_set_event_function`, `gst_pad_event_default`, `gst_pad_push_event`, `gst_pad_send_event`, event parsers/builders (`gst_event_parse_*`, `gst_event_new_*`), key events: `SEGMENT`, `CAPS`, `TAG`, `EOS`, `FLUSH_*`, `QOS`, `SEEK`, `NAVIGATION`.
- **Dependencies:** Pad threading model, segment/caps negotiation, QoS subsystem.
- **Integration role:** Core control plane for seeks, flushes, format transitions, metadata propagation, and interaction signals.
- **Risks:** Returning success without handling, not forwarding unknown events, or missing thread safety can break whole-pipeline behavior; several sections are `WRITEME` (Stream Start/TOC/Gap).
- **Study notes:** Memorize mandatory invariants: default-handle unprocessed events, unref replaced events, and lock for cross-thread callbacks.

## [sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/index.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/index.md)
- **Purpose:** Chapter index/positioning for advanced plugin topics.
- **Important symbols/configuration:** No APIs; conceptual entry point only.
- **Dependencies:** Links to all advanced subtopics.
- **Integration role:** Navigation context for the plugin-development advanced section.
- **Risks:** None technical; minimal content.
- **Study notes:** Use as roadmap, not as implementation guidance.

## [sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/interfaces.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/interfaces.md)
- **Purpose:** Why and how to implement GStreamer/GLib interfaces alongside properties.
- **Important symbols/configuration:** `GTypeInterface`, `g_type_add_interface_static`, `G_DEFINE_TYPE_WITH_CODE`, `G_IMPLEMENT_INTERFACE`; `GstVideoOverlay` methods/messages (`set_window_handle`, `gst_video_overlay_prepare_window_handle`, `gst_video_overlay_got_window_handle`).
- **Dependencies:** GLib type system, element lifecycle/events (especially CAPS for window sizing).
- **Integration role:** Enables richer runtime control contracts (URI/color-balance/overlay/navigation patterns), especially app-sink interaction for video windows.
- **Risks:** Interface dependency ordering errors cause assertions; multiple sections are `WRITEME` (URI/ColorBalance/Navigation).
- **Study notes:** Overlay section is the actionable part; interface methods complement, not replace, properties.

## [sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/media-types.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/media-types.md)
- **Purpose:** Policy and mechanics for media type definitions, properties, and typefinding.
- **Important symbols/configuration:** Naming guidance (`type/x-name`), caps property consistency, typefind APIs (`gst_type_find_peek`, `gst_type_find_suggest`, `GST_TYPE_FIND_REGISTER_DEFINE`, `GST_TYPEFIND_REGISTER`), large reference tables of known media types/properties.
- **Dependencies:** Shared ecosystem conventions, `gst-plugins-base` typefind registry location.
- **Integration role:** Ensures interoperable caps definitions so autoplugging and linking can work reliably.
- **Risks:** Inconsistent property names/types fragment interoperability; subtitle/other tables are effectively empty here (coverage gap).
- **Study notes:** Treat tables as broad historical catalog; verify modern canonical caps in current plugin code when implementing new formats.

## [sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/negotiation.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/negotiation.md)
- **Purpose:** Full caps-negotiation model: downstream suggests, upstream decides, renegotiation via `RECONFIGURE`.
- **Important symbols/configuration:** `gst_pad_use_fixed_caps`, `gst_pad_set_caps`, `GST_EVENT_CAPS`, `GST_EVENT_RECONFIGURE`, `GST_QUERY_CAPS`, `ACCEPT_CAPS`, `gst_pad_get_allowed_caps`, `gst_pad_fixate_caps`, `gst_pad_check_reconfigure`.
- **Dependencies:** Event/query subsystem, pad templates, transform logic in element event/query handlers.
- **Integration role:** Primary format-selection contract across source/transform/dynamic elements in push-mode, with notes on pull-mode.
- **Risks:** Mishandling RECONFIGURE responsibilities by negotiation type leads to dead renegotiation paths; pull-mode section marked `WRITEME` (incomplete guidance).
- **Study notes:** Classify element first (fixed/transform/dynamic), then implement matching query/event behavior.

## [sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/qos.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/qos.md)
- **Purpose:** Measuring lateness and adapting upstream behavior to keep real-time playback.
- **Important symbols/configuration:** `GST_EVENT_QOS`, `gst_event_parse_qos`, fields `type/proportion/diff/timestamp`, short-term drop heuristics (`timestamp + 2*diff + duration`), sink `throttle-time`, QOS bus messages.
- **Dependencies:** Clock sync at sinks, event propagation upstream, locking for shared QoS state.
- **Integration role:** Feedback loop for adaptive decode/process strategies and controlled throttling.
- **Risks:** Over-aggressive drops degrade quality; missing locks introduces race conditions; not forwarding QoS blocks adaptation upstream.
- **Study notes:** Separate emergency correction (jitter-based) from long-term correction (proportion-based).

## [sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/request.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/request.md)
- **Purpose:** Lifecycle and implementation patterns for `sometimes` and `request` pads.
- **Important symbols/configuration:** Pad template presences `GST_PAD_SOMETIMES`/`GST_PAD_REQUEST`, element vfuncs `request_new_pad` and `release_pad`, dynamic pad activation/add/remove.
- **Dependencies:** Stream parsing logic, element state transitions, pad list bookkeeping.
- **Integration role:** Enables runtime-varying topology (demux stream pads, mux/tee/input-selector multi-pad behavior).
- **Risks:** Incorrect disposal timing (e.g., removing sometimes pads at EOS) breaks seek/restart behavior; sample code stresses robust input validation for security.
- **Study notes:** Ownership is element-side; cleanup should align with stream-data disposal (typically PAUSED->READY), not EOS.

## [sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/scheduling.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/scheduling.md)
- **Purpose:** Push vs pull scheduling, pad activation, and task-driven dataflow.
- **Important symbols/configuration:** `gst_pad_set_activate_function`, `gst_pad_set_activatemode_function`, `gst_query_new_scheduling`, `gst_query_has_scheduling_mode_with_flags`, `gst_pad_start_task/stop/pause_task`, `gst_pad_pull_range`, `gst_pad_set_getrange_function`.
- **Dependencies:** READY->PAUSED activation sequence, upstream/downstream mode compatibility, task threading.
- **Integration role:** Governs who drives dataflow (upstream pushers vs pull-driving sinkpads/tasks) and when random-access is available.
- **Risks:** Incorrect mode fallback or task lifecycle handling causes stalls/deadlocks; elements often need dual-mode implementations in practice.
- **Study notes:** Distinguish “driving in pull mode” (task on sinkpad) from “being pull slave” (serving `_get_range` on srcpad).

## [sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/tagging.md](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/markdown/plugin-development/advanced/tagging.md)
- **Purpose:** Tag model (`metadata` vs `streaminfo`), reading/writing tags, and propagation in pipelines.
- **Important symbols/configuration:** `GstTagList`, `gst_tag_list_new/add`, `gst_tag_register`, TAG events/messages, `GstTagSetter` for application-provided tags and merge modes.
- **Dependencies:** Container-specific tag readers/writers, bus messaging via sinks.
- **Integration role:** Preserves descriptive stream data across decode/transcode/remux workflows.
- **Risks:** Example writer section is explicitly outdated/non-working for 1.0; type mismatches in tag values require conversion (`gst_value_transform`).
- **Study notes:** Modern implementations should follow current 1.x tag/event APIs and treat old code as conceptual only.

