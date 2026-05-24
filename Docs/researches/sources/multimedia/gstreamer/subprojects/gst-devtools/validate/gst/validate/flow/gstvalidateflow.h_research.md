# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/flow/gstvalidateflow.h

Source group: `group-023770-7b2e97b1bd66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/flow/formatting.c`
- **Purpose**: Converts `GstSegment`, `GstCaps`, `GstBuffer`, and `GstEvent` into deterministic log strings for validateflow expectation matching.
- **Important symbols/config**
  - `format_time`, `validate_flow_format_segment`, `validate_flow_format_caps`, `validate_flow_format_buffer`, `validate_flow_format_event`.
  - Field filtering via `use_field()` and per-event/per-buffer field lists from config (`logged-fields`, `ignored-fields`).
  - Checksum modes: `CHECKSUM_TYPE_NONE`, `AS_ID`, raw content (`HEX`/`TEXT`), or GLib checksums (`MD5/SHA*`).
  - Global checksum-id map: `static GstStructure *checksums_as_id` with `G_LOCK_DEFINE`.
  - Metadata formatting includes ROI, `GstAudioMeta`, and optionally filtered unregistered SEI UUIDs.
- **Dependencies**
  - Core GStreamer (`gst/gst.h`), video/audio meta APIs (`gst/video/*`, `gst/audio/gstaudiometa.h`), GLib string/type/checksum APIs, validate utility `gst_validate_utils_get_strv`.
- **Integration role**
  - Called by `gstvalidateflow.c` event/buffer handlers before writing logs.
  - Establishes canonical ordering by rebuilding structures/caps with sorted field names.
- **Risks**
  - `validate_flow_format_buffer` uses bitwise `|` for boolean branch (`HEX` vs `TEXT`); works but is error-prone style.
  - `checksums_as_id` is process-global and not explicitly deinitialized; can accumulate entries for long runs.
  - Output stability depends on exact string rendering (float formatting, enum nicknames, metadata content), so small upstream changes can invalidate expectations.
- **Study notes**
  - Backward-compat behavior is explicit (e.g., upstream event logging opt-in, CAPS semicolon quirk handled elsewhere).
  - Good place to inspect if expectation churn comes from caps/event field ordering or metadata verbosity.

## `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/flow/formatting.h`
- **Purpose**: Public/internal interface for formatting helpers and checksum mode constants.
- **Important symbols/config**
  - Declares checksum sentinel constants (`-1..-4`) and formatter APIs.
  - Declares `validate_flow_format_buffer(..., gboolean add_checksum, ...)`.
- **Dependencies**
  - `gst/gst.h`.
- **Integration role**
  - Included by `gstvalidateflow.c` and `formatting.c`.
- **Risks**
  - **Signature mismatch**: header declares `gboolean add_checksum`, implementation uses `gint checksum_type`. This is a correctness/maintenance hazard (type contract mismatch; could hide bugs or confuse callers).
- **Study notes**
  - Confirm and align prototype with implementation and call sites before refactors.

## `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/flow/gstvalidateflow.c`
- **Purpose**: Validateflow plugin override that records per-pad event/buffer flow, writes expectation or actual logs, and reports mismatches (live + final diff).
- **Important symbols/config**
  - `ValidateFlowOverride` state: pad selection, checksum mode, dirs/files, field filters, event filters, SEI UUID filters, live comparison state, async report synchronization.
  - `validate_flow_checksum_type_get_type()` registers enum values for config parsing.
  - Handlers: `validate_flow_override_event_handler`, `validate_flow_override_buffer_handler`.
  - File setup logic: `validate_flow_setup_files()` chooses expectation-vs-actual mode from `generate-expectations` and file existence.
  - Comparison/reporting: `validate_flow_override_vprintf()`, `report_mismatch_diff[_async]()`, `runner_stopping()`, `run_diff()`.
  - Action hook: `checkpoint` action writes markers into all flow logs.
- **Dependencies**
  - GStreamer validate framework (`validate.h`, report/internal/utils APIs), GLib threading/IO/process APIs, external `diff` and optional `bat` command for pretty diff output.
- **Integration role**
  - Registered through `gst_validate_flow_init()`, builds overrides from `validateflow` config structures, installs per-pad handlers, and integrates with runner lifecycle (`stopping` signal).
- **Risks**
  - **Mutex lifecycle issue**: `flow_mutex` is used (`g_mutex_lock`) but not initialized with `g_mutex_init` in `init`, and not cleared in `finalize`.
  - **Leak risk**: `flow->logged_fields` appears allocated but not freed in `finalize`.
  - External tool dependency: `run_diff()` assumes `diff`; `bat` is optional but may vary output in CI/debug environments.
  - Behavior depends heavily on config shape (`ignored-fields`, `logged-fields`, event type lists); malformed structures trigger runtime validation errors.
- **Study notes**
  - Live mismatch reporting is async and explicitly synchronized before shutdown to avoid use-after-free in shared validate globals.
  - Defaults auto-derive expectation/actual directories from `__filename__` and `GST_VALIDATE_LOGSDIR`, which is key when tests do not set paths explicitly.

## `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/flow/gstvalidateflow.h`
- **Purpose**: Type declaration header for `ValidateFlowOverride`.
- **Important symbols/config**
  - `G_DECLARE_FINAL_TYPE(ValidateFlowOverride, ..., GstValidateOverride)`.
- **Dependencies**
  - `gst/gst.h`, validate base type header.
- **Integration role**
  - Allows override type use/casts in implementation and any internal consumers.
- **Risks**
  - Minimal by itself; correctness depends on matching struct/class implementation in `.c`.
- **Study notes**
  - No include guard shown in snippet; may rely on project conventions or omitted context.

## `sources/multimedia/gstreamer/subprojects/gst-devtools/validate/gst/validate/flow/meson.build`
- **Purpose**: Builds and installs `gstvalidateflow` shared plugin.
- **Important symbols/config**
  - `shared_library('gstvalidateflow', 'gstvalidateflow.c', 'formatting.c', ...)`
  - `c_args: ['-DHAVE_CONFIG_H']`, install enabled to `validate_plugins_install_dir`.
  - Links against `gstvalidate` and depends on `gst`, `gst_pbutils`, `gio`.
- **Dependencies**
  - Meson targets/vars from surrounding gst-devtools build (`inc_dirs`, `gstvalidate`, `validate_plugins_install_dir`).
- **Integration role**
  - Produces loadable validate plugin used by gst-validate runtime.
- **Risks**
  - Runtime behavior depends on plugin discovery/install dir setup; misconfigured install path can make override unavailable.
- **Study notes**
  - Only two source files in this target, so formatter/override coupling is tight and straightforward to trace.

