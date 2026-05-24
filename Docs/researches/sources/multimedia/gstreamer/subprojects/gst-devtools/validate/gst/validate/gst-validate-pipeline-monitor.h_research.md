# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-pipeline-monitor.h

Source group: `group-023767-5ba20b83f28a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-pipeline-monitor.c`
- **Purpose:** Implements `GstValidatePipelineMonitor` (subclass of `GstValidateBinMonitor`) to observe pipeline runtime behavior and convert bus/runtime events into validate reports.
- **Important symbols/config:** `print_position()`, `_bus_handler()`, `_generate_not_negotiated_error_report()`, scenario creation in `gst_validate_pipeline_monitor_create_scenarios()`, verbosity property handling (`PROP_VERBOSITY`), `PRINT_POSITION_TIMEOUT`, env `GST_VALIDATE_SCENARIO`.
- **Dependencies:** Heavy coupling to monitor/reporting stack (`gst-validate-monitor*`, `gst-validate-report*`, pad monitor internals), GStreamer bus/query/caps APIs, JSON builder for launcher communication.
- **Integration role:** Main runtime bridge between live pipeline events and validate issue taxonomy (`MISSING_PLUGIN`, `NOT_NEGOTIATED`, `WARNING_ON_BUS`, etc.); also controls progress/position output and scenario attachment.
- **Risks:** Recursive pad traversal for negotiation diagnostics can be expensive on large graphs; some string allocations in negotiation-details paths appear not freed in all branches; behavior depends on deep-notify watch lifecycle and verbosity toggles.
- **Study notes:** Read this together with `gst-validate-pad-monitor` and `gst-validate-report.c`; negotiation-debug helpers are key for understanding why NOT_NEGOTIATED is made actionable.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-pipeline-monitor.h`
- **Purpose:** Public type/API declaration for pipeline monitor object.
- **Important symbols/config:** `GstValidatePipelineMonitor` fields (`print_pos_srcid`, `buffering`, `got_error`, playbin flags, `stream_collection`, `streams_selected`, `deep_notify_id`), constructor `gst_validate_pipeline_monitor_new()`.
- **Dependencies:** Inherits `GstValidateBinMonitor`; needs runner/monitor types.
- **Integration role:** ABI surface used by monitor factory and tools to create and inspect monitor state.
- **Risks:** Struct contains runtime state in public header; external code must treat as internal despite visibility.
- **Study notes:** Use as map for fields manipulated by `.c` bus handler.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-report.c`
- **Purpose:** Central reporting backend: issue registry, report object lifecycle, formatting/printing, optional JSON streaming to launcher, and runtime output routing.
- **Important symbols/config:** `gst_validate_report_init/deinit`, `gst_validate_send`, `gst_validate_report_new`, issue registration macros, `_gst_validate_flags`; env vars `GST_VALIDATE`, `GST_VALIDATE_SERVER`, `GST_VALIDATE_UUID`, `GST_VALIDATE_FILE`.
- **Dependencies:** GLib/GObject, GstMiniObject, JSON-GLib, socket I/O, reporter/runner/scenario APIs.
- **Integration role:** Defines canonical issue catalog and how reports are emitted (console/files/socket), including backtrace and dotfile-related formatting.
- **Risks:** Global mutable state (`_gst_validate_issues`, socket/log globals) is process-wide; initialization order matters; networking path retries async on pending writes and depends on stream lifetime.
- **Study notes:** This file is the “policy + transport” core; pair with `gst-validate-report.h` for issue IDs and with `runner.c` for aggregation behavior.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-report.h`
- **Purpose:** Public API/types for validate reporting and issue taxonomy.
- **Important symbols/config:** `GstValidateDebugFlags`, `GstValidateReportLevel`, many issue-id quark macros, `GstValidateIssue` and `GstValidateReport` structs, report/print/abort APIs.
- **Dependencies:** Reporter, runner, enums, GstMiniObject.
- **Integration role:** Shared contract used across monitors, reporters, runner, and scenario code to report consistent issue identities/severities.
- **Risks:** Issue summary text is semantically stable for testsuites (changing can break expectations).
- **Study notes:** Issue quark names encode area semantics (`buffer::`, `event::`, `runtime::`, `scenario::`).

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-reporter.c`
- **Purpose:** Implements `GstValidateReporter` interface behavior: report creation, dedup-per-issue, runner forwarding, interception hooks, and g_log capture.
- **Important symbols/config:** private store `reports` hash, `gst_validate_report_valist`, `gst_validate_reporter_set_handle_g_logs`, `gst_validate_reporter_get_reports[_count]`, weak-ref runner handling.
- **Dependencies:** `gst-validate-report.*`, runner API, GLib logging APIs.
- **Integration role:** Reporter is the source-side adapter used by monitors/actions/overrides to emit issues into the global runner pipeline.
- **Risks:** Global g_log handler is singleton-like (last setter wins); report-map access is locked but some lookup flow is split across lock scopes.
- **Study notes:** Understand interception return values (`DROP/KEEP/REPORT`) to follow why some reports do not reach runner.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-reporter.h`
- **Purpose:** Reporter interface declaration and reporting macros.
- **Important symbols/config:** `GST_VALIDATE_REPORT` / `GST_VALIDATE_REPORT_ACTION`, `GstValidateReporterInterface` virtuals (`intercept_report`, `get_reporting_level`, `get_pipeline`), public reporter APIs.
- **Dependencies:** report/runner/scenario headers.
- **Integration role:** Common abstraction for “who reported this issue” across validate components.
- **Risks:** Macro-based reporting assumes valid reporter cast and format arguments.
- **Study notes:** Start here before reading reporter implementation to understand virtual extension points.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-runner.c`
- **Purpose:** Implements validate run coordinator (`GstValidateRunner`, a `GstTracer`) that auto-monitors pipelines, aggregates reports, synthesizes output, and determines exit status.
- **Important symbols/config:** `gst_validate_runner_new`, `gst_validate_runner_add_report`, report synthesis (`reports_by_type`), expected-issue matching, env parsing `GST_VALIDATE_REPORTING_DETAILS`, tracing hook `element-new`.
- **Dependencies:** monitor factory, reporter/report APIs, override registry, tracer infrastructure.
- **Integration role:** Global execution hub: receives reports from reporters, applies reporting-detail policy, emits signals (`report-added`, `stopping`), prints final summary/exit code.
- **Risks:** Global state (`first_runner`, `element_created`) affects creation order and can abort process; expected-issues/config checks can hard-fail on mismatch/unused config.
- **Study notes:** Distinguish per-reporter dedup (`reporter.c`) vs runner-level synthesis (`runner.c`) for final output behavior.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-runner.h`
- **Purpose:** Public runner type/API definition.
- **Important symbols/config:** runner creation, report add/get APIs, print/exit APIs, reporting-level query APIs.
- **Dependencies:** `GstTracer`, report/enums headers.
- **Integration role:** External entry point for embedding validate monitoring in apps/tools.
- **Risks:** Caller must respect lifecycle order with pipeline/monitor objects.
- **Study notes:** Minimal API; most behavior configured indirectly through env/config structures.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-scenario.h`
- **Purpose:** Public API/types for scenario/action system used by validate scripted execution.
- **Important symbols/config:** `GstValidateAction`, `GstValidateActionType`, `GstValidateActionReturn`, action type flags, factory/registration/execute APIs, EOS handling lock macros.
- **Dependencies:** runner and shared validate types.
- **Integration role:** Defines executable scenario DSL model consumed by monitors and reporting/printing utilities.
- **Risks:** Many actions are expected to run in main context; thread usage is nuanced (not all action types are thread-safe).
- **Study notes:** This header is mostly contracts; implementation details (scheduling/execution rules) are elsewhere.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-types.h`
- **Purpose:** Lightweight forward declarations for scenario/action types.
- **Important symbols/config:** typedefs for `GstValidateScenario`, `GstValidateAction`, `GstValidateActionType`.
- **Dependencies:** none beyond C type system.
- **Integration role:** Breaks include cycles and reduces header coupling.
- **Risks:** None significant.
- **Study notes:** Include this when only pointers are needed.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-utils.c`
- **Purpose:** Utility layer for expression parsing, structure-file parsing/include handling, variable substitution, property setting helpers, time parsing, and fault-signal debug spin.
- **Important symbols/config:** `gst_validate_utils_parse_expression`, `_file_get_structures`, `gst_validate_structure_resolve_variables`, `gst_validate_set_globals`, `gst_validate_object_set_property_full`, `gst_validate_fail_on_missing_plugin`.
- **Dependencies:** GLib/GIO/GStreamer core, validate reporting/config APIs.
- **Integration role:** Shared plumbing used by scenario/config/testfile processing and runtime actions.
- **Risks:** Global mutable parser state (`_variables_regex`, `global_vars`) is process-wide; include recursion/cycles are not visibly guarded; expression parser uses `setjmp/longjmp` control flow.
- **Study notes:** Critical for understanding how `.scenario`/config files become `GstStructure`s and how `$(vars)` / `expr(...)` are resolved.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/gst-validate-utils.h`
- **Purpose:** Public declarations for validate utility functions and parser callbacks.
- **Important symbols/config:** parse/eval APIs, struct-file parse APIs, clocktime/property helpers, variable-resolution APIs, include-path callback typedef.
- **Dependencies:** scenario/reporter types, GLib/GIO/GStreamer.
- **Integration role:** Shared header for modules needing scenario/config parsing and runtime helper functions.
- **Risks:** Exposes low-level helpers; misuse (e.g., property setting without flags) can change runtime semantics.
- **Study notes:** API naming is mostly direct reflection of `.c` implementation.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/media-descriptor-parser.c`
- **Purpose:** XML parser that builds `GstValidateMediaDescriptor` tree (file/stream/segment/frame/tag nodes) using `GMarkup`.
- **Important symbols/config:** `deserialize_*` helpers, markup callbacks (`on_start_element_cb`, `on_end_element_cb`), constructors from file/XML string, stream/tag matching helpers.
- **Dependencies:** media-descriptor types, GMarkup, caps/tag/buffer APIs.
- **Integration role:** Supports media-check workflows by loading expected descriptor data and matching runtime streams/tags.
- **Risks:** Parsing logic assumes element ordering/context (e.g., segment/frame under current stream); malformed XML may produce partial/invalid state; strict caps equality may be brittle.
- **Study notes:** Good entry point for understanding legacy media descriptor comparison path.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/media-descriptor-parser.h`
- **Purpose:** Public type/API for media descriptor parser object.
- **Important symbols/config:** parser type macros, constructors (`_new`, `_new_from_xml`), stream/tag association checks, xml path getter.
- **Dependencies:** `media-descriptor.h`, GStreamer core.
- **Integration role:** Exposes parser service to validate components/tests needing descriptor-based checks.
- **Risks:** API does not expose detailed parse diagnostics beyond constructor `GError`.
- **Study notes:** Pair with `media-descriptor.h/.c` for node semantics and comparison behavior.

