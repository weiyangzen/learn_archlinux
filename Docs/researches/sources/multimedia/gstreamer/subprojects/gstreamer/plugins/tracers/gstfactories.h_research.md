# Research: sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gstfactories.h

Source group: `group-025272-8d7b7024de37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gstdots.c`
- **Purpose:** Implements `dots` tracer (`GstDotsTracer`) that ensures a dot-output directory exists, optionally clears old `.dot` files, and composes with external `pipeline-snapshot` tracer for `gst-dots-viewer`.
- **Important symbols/config:** `GstDotsTracer` fields (`no_delete`, `features`, `output_dir`, `pipeline_snapshot_tracer`); feature flags `GST_DOTS_TRACER_FEATURE_DUMP` and `..._SNAPSHOT`; properties `no-delete` and construct-only `features`; env precedence: `GST_DEBUG_DUMP_DOT_DIR` then `g_get_user_cache_dir()/gstreamer-dots`.
- **Dependencies:** GStreamer tracer APIs, `GstRegistry`/`GstTracerFactory`, GLib/GIO FS APIs (`g_dir_*`, `g_mkdir_with_parents`, `g_setenv`), optional external `pipeline-snapshot` tracer from `rstracers`.
- **Integration role:** Early tracer setup side-effecting process env and filesystem; runtime composition with another tracer via factory lookup/load; registered via `gsttracers.c`.
- **Risks:** Recursive deletion targets all `.dot` files under chosen dir; directory creation/deletion failures are warning/debug only; runtime behavior differs by external tracer version (`dots-viewer-ws-url` property probed dynamically); global env mutation affects whole process.
- **Study notes:** Compare with Rust `gstdump.rs` behavior (comment references parity); feature default is snapshot-only (not dump+snapshot), so docs/expectations should be checked carefully.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gstfactories.c`
- **Purpose:** Implements `factories` tracer to log which plugin factories are actually used/loaded.
- **Important symbols/config:** `tr_factory_used` tracer record (`factory-used.class`); hooks `element-new` and `plugin-feature-loaded`; classification of non-element features into `typefind`, `device-provider`, `dynamic-type`, `tracer`.
- **Dependencies:** `GstElementFactory`, `GstPluginFeature`, `GstPlugin`; `gst_tracer_record_log`.
- **Integration role:** Produces structured telemetry consumable by tools like `gst-stats-1.0` to derive minimal plugin/element sets for custom builds.
- **Risks:** Uses `g_assert_not_reached()` on unexpected feature classes (debug-time abort risk if new feature type appears); element factories intentionally skipped in `plugin-feature-loaded` to avoid duplication.
- **Study notes:** Track how `source-module` is derived via `gst_plugin_get_source`; useful for mapping runtime usage back to source modules.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gstfactories.h`
- **Purpose:** Public/ABI header for `GstFactoriesTracer` type.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(GstFactoriesTracer, ...)`; opaque struct with `GstTracer` parent.
- **Dependencies:** Core GStreamer + tracer headers.
- **Integration role:** Enables type registration/use from plugin compilation unit.
- **Risks:** Minimal; mostly boilerplate type declaration.
- **Study notes:** Confirms no extra instance state beyond base `GstTracer`.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gstlatency.c`
- **Purpose:** Implements `latency` tracer measuring pipeline and per-element latency by injecting custom downstream events and correlating at pads; also traces reported latency query deltas.
- **Important symbols/config:** Flags type (`pipeline`, `element`, `reported`), property `flags` (construct-only); quarks `latency_probe_id`, `sub_latency_probe_id`, `drop_sub_latency_quark`; records `tr_latency`, `tr_element_latency`, `tr_element_reported_latency`; hooks for push/pull/event/query paths.
- **Dependencies:** Heavy use of pad/event/query APIs, qdata storage on pads, thread-local `GPrivate` stack for latency-query tracking.
- **Integration role:** Core tracer for transport-time and element-reported-latency observability across push and pull scheduling modes.
- **Risks:** Correlation model has known topology limitations (documented TODO around fan-in/fan-out); uses pointer-string IDs (`%p`) as identity; complex event filtering/probe logic can mis-correlate under dynamic relinking; stack cleanup on unlink is defensive but fragile.
- **Study notes:** Focus on `send_latency_probe` + `do_push_event_pre` + `calculate_latency` as main data path; reported-latency stack logic in `do_query_post` is separate and easy to analyze independently.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gstlatency.h`
- **Purpose:** Type/flag declarations for `GstLatencyTracer`.
- **Important symbols/config:** `GstLatencyTracerFlags` enum (`PIPELINE`, `ELEMENT`, `REPORTED_ELEMENT`); instance struct stores `flags`.
- **Dependencies:** GStreamer tracer base types.
- **Integration role:** Shared contract for implementation and registration.
- **Risks:** Manual macro-style type declarations (not `G_DECLARE_*`) are more error-prone to maintain but conventional in older code.
- **Study notes:** Header comment typo references `gstrusage.h`; functional impact none.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gstleaks.c`
- **Purpose:** Implements `leaks` tracer tracking lifetimes of `GstObject` and `GstMiniObject`, optionally ref/unref history + stack traces, with deinit reporting and action-signal APIs.
- **Important symbols/config:** Properties `filters`, `check-refs`, `stack-traces-flags`, `log-leaks-on-deinit`; action signals (`get-live-objects`, `log-live-objects`, `activity-*`); records `tr_alive`, `tr_refings`, `tr_added`, `tr_removed`; optional POSIX signal mode via `GST_LEAKS_TRACER_SIG` (SIGUSR1/SIGUSR2).
- **Dependencies:** GObject weak refs, GstMiniObject weak refs, hash tables/arrays/lists/locks, optional `glib-unix` + `pthread_atfork`.
- **Integration role:** Main runtime leak diagnostics surface, both log-based and programmatic (action signals), with checkpointing for interval-based object churn analysis.
- **Risks:** `get-live-objects` intentionally transfers/steals ownership assumptions and can cause undefined behavior if called while valid owners still exist; high memory/CPU overhead when full stack traces + ref tracking are enabled; multithreaded finalization race is detected but only warned.
- **Study notes:** Filtering supports unresolved type names via `unhandled_filter` and late expansion; this is important for plugin-load-order robustness.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gstleaks.h`
- **Purpose:** API and internal state layout for `GstLeaksTracer`.
- **Important symbols/config:** `GstLeaksStackTraceFlags` (`DISABLED=-1`, `NONE`, `FULL`), tracer struct fields for object tables, filter state, tracking sets, options, and action vfuncs in class struct.
- **Dependencies:** GStreamer tracer/GObject types.
- **Integration role:** Defines signal action function pointers and tracer private state consumed by implementation.
- **Risks:** Exposes substantial internal fields in header (not fully opaque), increasing ABI sensitivity.
- **Study notes:** `trace_flags` semantics map to `gst_debug_get_stack_trace()` behavior; `DISABLED` is distinct from `NONE`.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gstlog.c`
- **Purpose:** Implements `log` tracer that attaches to many tracer hooks and emits TRACE-level debug logs with hook payloads.
- **Important symbols/config:** Category wiring (`GST_BUFFER`, `GST_EVENT`, `query`, etc.); helper `do_log`; broad hook coverage for pad/buffer/event/query/element/bin/link lifecycle; optional `name` param parsed from tracer `params` string.
- **Dependencies:** GStreamer debug subsystem and tracer hook framework.
- **Integration role:** Generic low-level hook visibility tool, mainly for interactive debugging and log post-processing.
- **Risks:** Very high log volume/perf overhead; output mixed with non-tracer logs in same categories; usefulness depends on correct `GST_DEBUG` category/level configuration.
- **Study notes:** Constructed handler parses `"log,<params>"` into `GstStructure`; parameter handling is minimal by design.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gstlog.h`
- **Purpose:** Type declaration header for `GstLogTracer`.
- **Important symbols/config:** Standard macros + `GstLogTracer`/`GstLogTracerClass` structs.
- **Dependencies:** GStreamer tracer headers.
- **Integration role:** Compile-time type contract for `gstlog.c` and plugin registration.
- **Risks:** None beyond standard macro maintenance.
- **Study notes:** No custom instance fields; behavior is hook-registration only.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gstrusage.c`
- **Purpose:** Implements `rusage` tracer logging per-thread and per-process CPU usage over time windows.
- **Important symbols/config:** Records `thread-rusage.class` and `proc-rusage.class`; rolling-window helpers `GstTraceValues`/`update_trace_value`; hook fanout to many events to sample often; CPU calibration via `tproc_base` and main thread bootstrap.
- **Dependencies:** POSIX timing/resource APIs (`clock_gettime`, `getrusage`, `sysconf`, `unistd.h`), GLib TLS (`GPrivate`), GStreamer tracer logging.
- **Integration role:** Performance telemetry tracer for CPU load trends (average and current in per-mille).
- **Risks:** Sampling tied to hook frequency (workload-dependent bias); calibration comments note inconsistencies; fallback paths differ by platform capabilities (`RUSAGE_THREAD`, `CLOCK_*` availability).
- **Study notes:** `WINDOW_SUBDIV` throttles stored samples; current load is derived from window delta, not instantaneous scheduler metrics.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gstrusage.h`
- **Purpose:** Declarations for `GstRUsageTracer` and helper structs.
- **Important symbols/config:** `GstTraceValue` and `GstTraceValues` structs; tracer state fields `tvs_proc`, `main_thread_id`, `tproc_base`.
- **Dependencies:** GStreamer/GLib types.
- **Integration role:** Shared state contract between implementation helpers and class instance.
- **Risks:** Helper structs are exposed in header, so refactors have ABI implications.
- **Study notes:** Useful to understand rolling-window semantics before reading `update_trace_value()`.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gststats.c`
- **Purpose:** Implements `stats` tracer producing structured usage statistics for elements/pads, buffers, events, messages, and queries.
- **Important symbols/config:** Per-object qdata keyed by `data_quark`; incremental stable indices (`num_elements`, `num_pads`) instead of pointer identity; records `tr_new_element`, `tr_new_pad`, `tr_buffer`, `tr_event`, `tr_message`, `tr_element_query`, `tr_query`; hook set focused on push/pull/query/message/new-element paths.
- **Dependencies:** Pad/element traversal, buffer metadata access, tracer record system, GLib locks for qdata initialization.
- **Integration role:** Foundational telemetry stream for offline analysis tools; captures topology and runtime traffic characteristics.
- **Risks:** Time-accounting in `do_element_stats` is acknowledged as imperfect for mixed push/pull elements (demuxers, sync sinks); some parent traversal relies on ghost/proxy pad assumptions; uses `printf` for an edge case (inconsistent with normal logging path).
- **Study notes:** Separate “new-*” records provide identity map needed to interpret subsequent index-based records.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gststats.h`
- **Purpose:** Header for `GstStatsTracer` type.
- **Important symbols/config:** Instance fields only track counters `num_elements`, `num_pads`.
- **Dependencies:** GStreamer tracer base.
- **Integration role:** Defines minimal persistent state for index assignment.
- **Risks:** Counter overflow theoretically possible in extremely long-lived/high-churn runs (uses `guint`), though unlikely.
- **Study notes:** Most stats state is attached to runtime objects via qdata, not centralized in tracer struct.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/gsttracers.c`
- **Purpose:** Plugin entrypoint registering all core tracer types into one plugin (`coretracers`).
- **Important symbols/config:** `plugin_init()` registers `dots`, `latency`, `stats`, `leaks`, `factories`, plus conditional `log` (`!GST_DISABLE_GST_DEBUG`) and `rusage` (`HAVE_GETRUSAGE`); `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** All tracer headers and their `*_get_type()` exports.
- **Integration role:** Central composition point controlling which tracer modules are available at runtime.
- **Risks:** Any single `gst_tracer_register` failure aborts plugin init (all-or-nothing).
- **Study notes:** `gst_dots_tracer_get_type()` forward-declared because dots header is not included directly.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/tracers/meson.build`
- **Purpose:** Build orchestration for `gstcoretracers` plugin and documentation source mapping.
- **Important symbols/config:** Base sources include `gstdots`, `gstlatency`, `gstleaks`, `gststats`, `gsttracers`, `gstfactories`; conditional source inclusion: `gstlog.c` when `gst_debug`, `gstrusage.c` when `HAVE_GETRUSAGE`; gating on `coretracers` option and `tracer_hooks`; registers `plugin_sources['coretracers']`.
- **Dependencies:** Meson options/config data (`get_option('coretracers')`, `tracer_hooks`, `cdata.has('HAVE_GETRUSAGE')`), `gst_dep`, optional `threads` dependency.
- **Integration role:** Ensures feature-conditional compilation aligns with runtime registration guards in `gsttracers.c`.
- **Risks:** Misconfigured `tracer_hooks` with forced enable yields hard error; docs/source list must stay in sync manually.
- **Study notes:** Build-time conditions mirror C preprocessor conditions, reducing mismatch risk between compiled sources and registration logic.

