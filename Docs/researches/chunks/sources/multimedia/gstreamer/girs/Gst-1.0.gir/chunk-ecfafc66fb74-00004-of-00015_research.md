## CHUNK Notes — `sources/multimedia/gstreamer/girs/Gst-1.0.gir` (bytes 786432–1048576)

### Purpose
This chunk is GObject-Introspection metadata (`.gir`) for core GStreamer APIs. It defines callable surface, ownership semantics, versions/deprecations, and class/virtual-method contracts for:
- `GstDateTime`
- debug/logging categories and levels
- device discovery stack (`GstDevice`, `GstDeviceMonitor`, `GstDeviceProvider`, `GstDeviceProviderFactory`)
- dynamic type factory
- large parts of `GstElement` plus element/error/event macros and constants

### Important symbols and configuration
- **`GstDateTime` constructors/getters**: rich constructors (`new_from_unix_epoch_*`, `new_local_time`, `new_now_*`, `new_y/ym/ymd`) with partial-field support via `-1`, `has_*` guards, ISO8601 export, conversion to `GDateTime` only when fully defined.
- **Ownership annotations** are explicit and critical: many returns are `transfer-ownership="full"` and must be freed/unreffed.
- **Debug subsystem**:
  - `GstDebugCategory` APIs; `gst_debug_category_free` is deprecated and explicitly unsafe.
  - `GstDebugLevel` enum (NONE→MEMDUMP) + `get_name`.
  - Color flags/modes and graph detail flags for DOT dumps.
  - Newer message ID support (`gst_debug_message_get_id`, `GST_*_ID`, `*_ONCE*` macros, versions 1.22/1.28).
- **Device APIs**:
  - `GstDevice`: metadata/caps/properties access, element creation/reconfiguration hooks.
  - `GstDeviceMonitor`: filters, bus, async start behavior (`GST_MESSAGE_DEVICE_MONITOR_STARTED` since 1.28), show-all toggle.
  - `GstDeviceProvider`: singleton lifecycle (`start/stop` refcount-style), device add/remove/changed notifications, provider hiding/unhiding.
  - `GstDeviceProviderFactory`: discovery/instantiation/metadata and class filtering.
- **Element registration/classification**:
  - Registration macros (`GST_ELEMENT_REGISTER_*`) and `gst_element_register`.
  - Factory class/type constants (`DECODER`, `MUXER`, `HARDWARE`, media/type bitmasks, etc.).
  - Element metadata keys (`long-name`, `klass`, `description`, `author`, etc.).
- **`GstElement` class contract** (partial in this chunk): state transitions, event/query/message posting, pad request/release, bus/clock/context hooks, async/deprecated helper APIs.

### Dependencies and interactions
- Strong reliance on **GLib/GObject** (`GType`, `GList`, `gchar**`, `GDateTime`, signals/properties).
- Cross-links to core GStreamer objects: `GstObject`, `GstBus`, `GstCaps`, `GstStructure`, `GstPad`, `GstClock`, `GstMessage`, `GstEvent`, `GstPluginFeature`.
- Device stack integration path is clear: **ProviderFactory → Provider(s) → Monitor → Bus messages → App**.
- Introspection metadata feeds language bindings; many C macros are marked `introspectable="0"` and are C-only ergonomics.

### Risks / footguns
- **Memory management mistakes** from mixed transfer semantics (`full` vs `none`) can leak or double-free.
- **Partial datetime misuse**: getters may return `-1`; `to_g_date_time()` can fail unless year/month/day/hour/minute/second all set.
- **Thread-safety traps**: several `GST_ELEMENT_*` macros explicitly warn they are not thread-safe unless caller holds proper locks.
- **Lifecycle mismatch**: provider `start()`/`stop()` requires balanced calls due to singleton use-count behavior.
- **Async startup assumptions**: monitor startup changed in 1.28; code assuming immediate readiness may race unless waiting for monitor-started semantics.
- **Deprecated/unsafe APIs**: `gst_debug_category_free` warns about possible memory corruption; some element helpers deprecated in 1.28.

### Study notes
- Treat this file as **API contract**, not implementation logic.
- Prioritize reading corresponding C headers/sources named in `source-position` and doc filenames for behavior details.
- For compatibility work, pay attention to `version`/`deprecated-version` tags (notably 1.18, 1.20, 1.22, 1.24, 1.28).
- This chunk ends mid-`GstElement` docs; remaining element methods/flags are likely in following chunks.
