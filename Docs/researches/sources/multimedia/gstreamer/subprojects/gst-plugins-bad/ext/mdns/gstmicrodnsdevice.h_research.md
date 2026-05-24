# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mdns/gstmicrodnsdevice.h

Source group: `group-024285-e8e65f17ef93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mdns/gstmicrodns.c`
### Purpose
Plugin entrypoint for the `microdns` GStreamer plugin. It only registers a device provider type.

### Important symbols / configuration
- `GST_DEVICE_PROVIDER_REGISTER_DEFINE(microdnsdeviceprovider, ..., GST_TYPE_MDNS_DEVICE_PROVIDER)`
- `plugin_init()` calls `GST_DEVICE_PROVIDER_REGISTER(...)`
- `GST_PLUGIN_DEFINE(...)` declares plugin metadata (`name=microdns`, LGPL, package fields)

### Dependencies
- Internal header: `gstmicrodnsdevice.h`
- GStreamer plugin/device-provider registration macros

### Integration role
Bridges GStreamer plugin loading to the actual provider implementation in `gstmicrodnsdevice.c`.

### Risks
- Minimal logic; low risk.
- Minor style artifact: double semicolon in `plugin_init` return line.

### Study notes
This file is purely registration glue; behavior lives in the provider/device implementation.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mdns/gstmicrodnsdevice.c`
### Purpose
Implements:
1. `GstMDNSDeviceProvider` that listens for mDNS RTSP services.
2. `GstMDNSDevice` objects representing discovered network sources.

### Important symbols / configuration
- Types:
  - `GstMDNSDeviceProvider` (`GstDeviceProvider` subclass)
  - `GstMDNSDevice` (`GstDevice` subclass)
  - `ListenerContext` (thread/shared state)
- Constants:
  - `LISTEN_INTERVAL_SECONDS = 2`
  - stale-device threshold: `4 * LISTEN_INTERVAL_SECONDS`
- Core functions:
  - Provider lifecycle: `gst_mdns_device_provider_start/stop`
  - Listener thread: `_listen`
  - libmicrodns hooks: `stop`, `callback`
  - Device housekeeping: `remove_old_devices`
  - URI->factory resolution: `get_factory_for_uri`
  - Device creation: `gst_mdns_device_new`
- Protocol filter:
  - Only services ending with `._rtsp._tcp.local`
  - Optional TXT `path=` appended to `rtsp://host:port[/path]`

### Dependencies
- External: `libmicrodns` (`mdns_init`, `mdns_listen`, `mdns_destroy`, `mdns_strerror`)
- GLib: `GThread`, `GMutex`, `GCond`, `GHashTable`, `GSequence`
- GStreamer core/device APIs (`GstDeviceProvider`, `GstDevice`, URI factory creation)

### Integration role
Acts as dynamic discovery backend for mDNS-advertised RTSP sources; discovered URIs are surfaced as `GstDevice` instances so the rest of GStreamer can instantiate matching source elements.

### Risks
- Concurrency complexity:
  - `stop()` is synchronous at provider API level but asynchronous in microdns loop, handled via per-start `ListenerContext`.
  - Multiple contexts may coexist briefly; correctness depends on lock/stop discipline.
- Callback early-exit behavior:
  - If no compatible factory for one URI, code `goto done` exits the whole callback batch, potentially skipping other valid entries in that batch.
- Error-path lifecycle:
  - `_listen` on init/listen error still waits for `stop` signal before freeing context; cleanup depends on caller eventually invoking provider stop.
- Performance:
  - `get_factory_for_uri` instantiates an element to discover factory (explicitly noted “slightly unoptimized”).
- Protocol scope:
  - Only RTSP service type is recognized; others are ignored by design.

### Study notes
- Device freshness is tracked by monotonic timestamps plus `GSequence` sorted by `last_seen`.
- Hash table key is URI string; this is the deduplication identity.
- `create_element` defers actual element creation to URI handlers, keeping provider generic.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mdns/gstmicrodnsdevice.h`
### Purpose
Public internal header declaring final GObject types for the mDNS provider and device.

### Important symbols / configuration
- `GST_TYPE_MDNS_DEVICE_PROVIDER`
- `G_DECLARE_FINAL_TYPE(..., GstMDNSDeviceProvider, ..., GstDeviceProvider)`
- `GST_TYPE_MDNS_DEVICE`
- `G_DECLARE_FINAL_TYPE(..., GstMDNSDevice, ..., GstDevice)`

### Dependencies
- `<gst/gst.h>` (brings in GStreamer + GObject base types used by declarations)

### Integration role
Shared type contract between plugin entrypoint and implementation; enables registration and casting macros.

### Risks
- Low risk; straightforward type declarations and include guard.

### Study notes
No behavior here; this file defines ABI/type identity surface for the module.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mdns/meson.build`
### Purpose
Build-system wiring for optional `gstmicrodns` plugin compilation and installation.

### Important symbols / configuration
- `microdns_dep = dependency('microdns', required: get_option('microdns'))`
- Source lists:
  - `microdns_sources`: `gstmicrodns.c`, `gstmicrodnsdevice.c`
  - `microdns_headers`: `gstmicrodnsdevice.h`
- Documentation source aggregation into `plugin_sources['microdns']`
- Conditional build:
  - If `microdns_dep.found()`, build shared library `gstmicrodns`
  - Uses `gst_plugins_bad_args`, `configinc`, dependencies `[gst_dep, microdns_dep]`
  - Installs to `plugins_install_dir`

### Dependencies
- Meson option `microdns`
- `gst_dep` and `microdns` system library
- Project-level vars (`configinc`, `plugins_install_dir`, `plugin_sources`, `plugins`)

### Integration role
Controls whether the plugin exists in a given build, based on microdns availability/option policy.

### Risks
- Feature availability is build-time conditional; runtime behavior differs across builds.
- If `required` option is enabled and dependency missing, configure-time failure is expected.

