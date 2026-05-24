# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/proxy/gstproxy-priv.h

Source group: `group-024486-f482e6c087f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/proxy/gstproxy-priv.h`

- **Purpose**: Internal-only bridge header for cross-element private access between `proxysink` and `proxysrc`.
- **Important symbols**:
  - `gst_proxy_sink_set_proxysrc(GstProxySink*, GstProxySrc*)`
  - `gst_proxy_sink_get_internal_sinkpad(GstProxySink*)`
  - `gst_proxy_src_get_internal_srcpad(GstProxySrc*)`
  - Marked `G_GNUC_INTERNAL` to keep symbols non-public.
- **Dependencies**: Includes both public headers `gstproxysrc.h` and `gstproxysink.h`.
- **Integration role**: Enables reciprocal linking and pad access without exposing internals in public API.
- **Risks**: Tight coupling between two element implementations; internal pad access can break if either internal pad model changes.
- **Study notes**: This file defines the minimal private ABI used by both `.c` files; track these functions first when tracing cross-pipeline behavior.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/proxy/gstproxy.c`

- **Purpose**: Plugin entrypoint and element registration unit.
- **Important symbols/configuration**:
  - `plugin_init()` registers `proxysrc` and `proxysink` via `GST_ELEMENT_REGISTER(...)`.
  - `GST_PLUGIN_DEFINE(...)` declares plugin metadata (`name=proxy`, description, version/license/package origin macros).
- **Dependencies**: Depends on the two element headers and GStreamer plugin macros.
- **Integration role**: Makes both elements discoverable as one plugin module (`gstproxy`).
- **Risks**: `ret |= ...` means success depends on registration behavior of both calls; check macro semantics when debugging load failures.
- **Study notes**: Start here when verifying plugin load/registry visibility.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/proxy/gstproxysink.c`

- **Purpose**: Implements `proxysink`, a sink-side proxy that forwards buffers/events/queries to a paired `proxysrc`.
- **Important symbols/configuration**:
  - Type/registration: `G_DEFINE_TYPE(...GST_TYPE_ELEMENT)`, `GST_ELEMENT_REGISTER_DEFINE(proxysink, ...)`.
  - Pad template: always-present sink pad with `GST_STATIC_CAPS_ANY`.
  - Core handlers: `gst_proxy_sink_sink_chain`, `_chain_list`, `_sink_event`, `_sink_query`.
  - Element vfuncs: `change_state`, `send_event`, `query`.
  - Sticky-event machinery: `copy_sticky_events`, `gst_proxy_sink_send_sticky_events`, flags `pending_sticky_events`, `sent_stream_start`, `sent_caps`.
  - Private API implementation: `gst_proxy_sink_get_internal_sinkpad`, `gst_proxy_sink_set_proxysrc`.
- **Dependencies**:
  - GStreamer core (`GstElement`, `GstPad`, events/queries/flow).
  - `GWeakRef` for non-owning peer reference to `GstProxySrc`.
  - Private bridge calls into `gst_proxy_src_get_internal_srcpad`.
- **Integration role**:
  - Accepts upstream media/control on sink pad.
  - Pushes to proxysrc internal src pad if connected; drops data if disconnected.
  - Posts EOS message locally with original event seqnum.
  - Acts as one endpoint of cross-pipeline coupling.
- **Risks**:
  - Chain functions always return `GST_FLOW_OK` even when downstream push returns error; upstream may not see backpressure/failure.
  - Disconnected state silently drops buffers/lists (intentional but easy to miss operationally).
  - Sticky-event replay logic is stateful; incorrect reset timing can cause missing stream-start/caps until retried.
- **Study notes**:
  - For data-loss/debug issues, inspect `src = g_weak_ref_get(&self->proxysrc)` branches and sticky-event pending flag behavior.
  - For control-path issues, compare upstream-vs-downstream filtering in `send_event`/`query`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/proxy/gstproxysink.h`

- **Purpose**: Public type declaration for `GstProxySink`.
- **Important symbols/configuration**:
  - Standard GObject/GStreamer type macros for `GST_TYPE_PROXY_SINK`.
  - `struct _GstProxySink` fields include:
    - `sinkpad`
    - weak peer `proxysrc`
    - sticky-event state flags (`pending_sticky_events`, `sent_stream_start`, `sent_caps`)
  - `GST_ELEMENT_REGISTER_DECLARE(proxysink)`.
- **Dependencies**: `<gst/gst.h>`.
- **Integration role**: Exposes element type to plugin/system while keeping peer-link helpers in private header.
- **Risks**: Struct includes private state directly in header (not opaque), increasing ABI sensitivity for field layout changes.
- **Study notes**: Use with `.c` implementation to map which flags govern sticky-event replay.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/proxy/gstproxysrc.c`

- **Purpose**: Implements `proxysrc`, a source-side proxy that receives from paired `proxysink` and decouples flow via internal queue.
- **Important symbols/configuration**:
  - Type/registration: `G_DEFINE_TYPE(...GST_TYPE_BIN)`, `GST_ELEMENT_REGISTER_DEFINE(proxysrc, ...)`.
  - Property: `PROP_PROXYSINK` (`"proxysink"`) to connect/disconnect matching sink.
  - Internal topology:
    - Creates `queue` element.
    - Exposes queue `src` as ghost pad `"src"`.
    - Creates `internal_srcpad` plus `dummy_sinkpad` hack to satisfy common-parent pad-link requirement before linking to queue sink.
  - Handlers:
    - Element vfuncs: `change_state`, `send_event`, `query`, `dispose`.
    - Internal pad handlers: `gst_proxy_src_internal_src_event/query` route back to proxysink peer.
  - Private API implementation: `gst_proxy_src_get_internal_srcpad`.
- **Dependencies**:
  - GStreamer bin/ghost-pad/queue mechanisms.
  - `GWeakRef` to paired `GstProxySink`.
  - Private bridge call `gst_proxy_sink_get_internal_sinkpad`.
- **Integration role**:
  - Second endpoint of proxy pair.
  - Provides decoupling boundary with queue between upstream producer pipeline and downstream consumer pipeline.
  - Synchronizes bidirectional control flow (events/queries) through paired internal pads.
- **Risks**:
  - Uses explicit “hack/workaround” parenting (`dummy_sinkpad`); fragile if pad-parenting assumptions change.
  - Queue behavior/capacity is implicit (default queue settings), so latency/memory/backpressure characteristics depend on queue defaults.
  - On `proxysink` property changes, correctness depends on weak-ref updates in both directions.
- **Study notes**:
  - Property setter logic is key for pair lifecycle.
  - State transition activates/deactivates `internal_srcpad`; inspect this first for preroll/startup anomalies.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/proxy/gstproxysrc.h`

- **Purpose**: Public type declaration for `GstProxySrc`.
- **Important symbols/configuration**:
  - Standard type macros for `GST_TYPE_PROXY_SRC`.
  - `struct _GstProxySrc` includes internal members:
    - `queue`, exposed `srcpad`
    - `internal_srcpad`, `dummy_sinkpad`
    - weak peer `proxysink`
  - `GST_ELEMENT_REGISTER_DECLARE(proxysrc)`.
- **Dependencies**: `<gst/gst.h>`.
- **Integration role**: Public element definition used by factory/type system; pairs with `proxysink` via property.
- **Risks**: Non-opaque struct exposes internal layout; ABI and refactoring constraints.
- **Study notes**: Header comments document intent of each internal member; useful map before reading init/dispose path.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/proxy/meson.build`

- **Purpose**: Build script for the `proxy` plugin module.
- **Important symbols/configuration**:
  - Source list: `gstproxy.c`, `gstproxysink.c`, `gstproxysrc.c`.
  - Header/doc list contributes to `plugin_sources['proxy']` for documentation/introspection bookkeeping.
  - Feature gate: `if get_option('proxy').disabled() subdir_done()`.
  - Library target: `library('gstproxy', ...)`, installed into `plugins_install_dir`.
  - Dependencies/flags: `gst_plugins_bad_args`, `configinc`, `gstbase_dep`.
- **Dependencies**: Meson build system + GStreamer plugin build variables from parent project.
- **Integration role**: Controls conditional inclusion, compilation, and installation of runtime plugin shared object.
- **Risks**:
  - Build entirely skipped when `proxy` option disabled.
  - Runtime availability depends on install path and plugin discovery config.
- **Study notes**: For “element not found” issues, verify this option and whether `gstproxy` was built/installed into scanned plugin directories.

