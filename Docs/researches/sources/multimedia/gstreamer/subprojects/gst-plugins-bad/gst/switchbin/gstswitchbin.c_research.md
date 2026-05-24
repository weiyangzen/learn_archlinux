# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/switchbin/gstswitchbin.c

Source group: `group-024499-b235305e28a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/switchbin/gstswitchbin.c`

- **Purpose**: Implements `switchbin`, a `GstBin` that routes stream flow through one of N configurable “paths” based on incoming caps; supports true passthrough paths (`path->element == NULL`).
- **Important symbols/configuration**:
  - Core type/registration: `G_DEFINE_TYPE_WITH_CODE(GstSwitchBin, ...)`, `GST_ELEMENT_REGISTER_DEFINE(switchbin, ...)`.
  - Properties: `num-paths` (RW), `current-path` (RO, `G_MAXUINT` when none).
  - Pads: always-available ghost `sink`/`src` pads; internal `input_identity` as stable ingress.
  - Locking helpers: `PATH_LOCK`, `PATH_UNLOCK`, `PATH_UNLOCK_AND_CHECK` (+ deferred `current-path` notify via `path_changed`).
  - Path model: `GstSwitchBinPath` child objects (`element`, `caps`) exposed via `GstChildProxy`.
- **Dependencies**: GStreamer core (`GstBin`, `GstPad`, events/queries/probes, caps API), GLib/GObject (`GMutex`, properties, object lifecycle, child proxy).
- **Integration role**:
  - On `GST_EVENT_CAPS` at sink: finds first matching path by `gst_caps_can_intersect`, switches live path, errors with `GST_STREAM_ERROR_WRONG_TYPE` if no match.
  - Query handling (`CAPS`, `ACCEPT_CAPS`) computes/uses “allowed caps” by querying path elements (or peer pads for passthrough).
  - Hot-switching uses sink-pad blocking probe to avoid unsafe relinking during live dataflow.
- **Risks / caveats**:
  - Explicit limitation: path elements must expose static always `sink` + `src` pads (no request/sometimes pad support).
  - Complex locking/lifecycle interactions (`PATH_LOCK` + `GST_OBJECT_LOCK` + query callbacks) can be deadlock-prone if modified incautiously.
  - `switch_to_path` only unblocks sink when new path is non-NULL; failure paths rely on higher-level recovery.
  - Path caps changes are deferred in effect (“next stream”), which may surprise callers expecting immediate re-evaluation.
- **Study notes**:
  - Key execution path: `gst_switch_bin_sink_event` → `gst_switch_bin_select_path_for_caps` → `gst_switch_bin_switch_to_path`.
  - Key negotiation path: `gst_switch_bin_handle_query` → `gst_switch_bin_get_allowed_caps`.
  - Path element replacement safety is centralized in `gst_switch_bin_path_use_new_element` (temporarily detaches if currently active).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/switchbin/gstswitchbin.h`

- **Purpose**: Public/internal header defining `GstSwitchBin` and `GstSwitchBinPath` structs, type macros, and registration declarations.
- **Important symbols/configuration**:
  - Type macros for `GstSwitchBin` and runtime checks/casts.
  - `struct _GstSwitchBin` fields reveal architecture: `path_mutex`, `paths[]`, `current_path`, `input_identity`, ghost pads, `blocking_probe_id`, `last_caps`.
  - `struct _GstSwitchBinPath`: owned `element`, selection `caps`, back-pointer `bin`.
  - Declares `gst_switch_bin_get_type()`, `gst_switch_bin_path_get_type()`, `GST_ELEMENT_REGISTER_DECLARE(switchbin)`.
- **Dependencies**: `<gst/gst.h>`; standard GObject/GStreamer type system.
- **Integration role**: Contract between implementation files (`gstswitchbin.c`, `plugin.c`) and build/export boundary for element registration.
- **Risks / caveats**:
  - Structs are not opaque here, so internal layout changes can ripple to in-tree users relying on direct access.
  - `bin` back-pointer in path objects requires strict lifetime discipline (enforced in `.c`).
- **Study notes**:
  - Header mirrors the runtime design: central bin plus child path objects, with synchronization and dynamic relinking state baked into struct fields.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/switchbin/meson.build`

- **Purpose**: Meson build definition for the `switchbin` plugin library.
- **Important symbols/configuration**:
  - Sources: `gstswitchbin.c`, `plugin.c`; header: `gstswitchbin.h`.
  - Documentation source aggregation into `plugin_sources['switchbin']`.
  - Feature gate: `if get_option('switchbin').disabled() subdir_done()`.
  - Build target: `library('gstswitchbin', ...)` with `gst_plugins_bad_args`, `configinc`, `gst_dep`, installed into `plugins_install_dir`.
- **Dependencies**: Meson build system variables from parent project (`gst_dep`, `gst_plugins_bad_args`, install dirs/options).
- **Integration role**: Wires switchbin into gst-plugins-bad build and plugin installation pipeline.
- **Risks / caveats**:
  - If `switchbin` option is disabled, code is entirely excluded; downstream assumptions about availability must check plugin presence.
- **Study notes**:
  - Minimal standalone subdir; no extra docs/tests declared here beyond source-list metadata.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/switchbin/plugin.c`

- **Purpose**: Plugin entrypoint that registers the `switchbin` element with GStreamer.
- **Important symbols/configuration**:
  - `plugin_init()` returns `GST_ELEMENT_REGISTER(switchbin, plugin)`.
  - `GST_PLUGIN_DEFINE(...)` sets plugin metadata (`name: switchbin`, description, version/license/package/origin macros).
- **Dependencies**: `gstswitchbin.h`, GStreamer plugin registration macros, optional `config.h`.
- **Integration role**: Runtime discovery/registration bridge; without this file, compiled code would not load as a plugin element.
- **Risks / caveats**:
  - Registration success is single-point: if `GST_ELEMENT_REGISTER` fails, plugin init fails.
- **Study notes**:
  - Intentionally thin wrapper; all behavioral logic is in `gstswitchbin.c`.

