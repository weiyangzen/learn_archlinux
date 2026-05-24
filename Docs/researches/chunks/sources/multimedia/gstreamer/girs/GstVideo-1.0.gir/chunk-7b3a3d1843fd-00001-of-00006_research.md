## `sources/multimedia/gstreamer/girs/GstVideo-1.0.gir` (chunk `chunk-7b3a3d1843fd-00001-of-00006`)

### Purpose
This chunk is the beginning of the GObject-Introspection manifest for `GstVideo` (`libgstvideo-1.0.so.0`). It declares the language-binding surface for GStreamer video APIs: metadata structs, interfaces, enums/bitfields, constants, and many C helper macros.

### Important symbols and configuration
- **Repository/namespace setup**
  - Includes `Gst-1.0` and `GstBase-1.0`; package `gstreamer-video-1.0`; C include `gst/video/video.h`.
- **Metadata and ancillary data**
  - `GstAncillaryMeta` + `GstAncillaryMetaField` for SMPTE-291M ancillary payload carriage.
  - `gst_ancillary_meta_get_info()` for meta registration/introspection.
- **Color balance API**
  - `GstColorBalance` interface (`get_value`, `set_value`, `list_channels`, `value_changed`).
  - `GstColorBalanceChannel` class with `label`, `min_value`, `max_value`.
  - `GstColorBalanceType` enum (hardware vs software).
- **Navigation API (large portion of chunk)**
  - `GstNavigation` interface for UI input over pipelines (key/mouse/touch).
  - Event/message/query constructors/parsers (`event_new_*`, `event_parse_*`, `message_new_*`, `query_*`).
  - `send_event` is deprecated in favor of `send_event_simple` since 1.22.
  - Enums/bitfields: `NavigationCommand`, `NavigationEventType`, `NavigationMessageType`, `NavigationQueryType`, `NavigationModifierType`.
- **Video format/converter/config constants**
  - Caps/meta feature constants (`CAPS_FEATURE_*`, buffer pool options).
  - Video colorimetry strings (`bt709`, `bt2020`, `bt2100-*`, `sRGB`).
  - Converter option keys (`GstVideoConverter.*`: resampler, gamma, matrix, alpha, threads, async tasks, crop/dest rectangles).
  - Format catalog constants (`VIDEO_FORMATS_ALL_STR`, `VIDEO_FORMATS_ANY_STR`, `VIDEO_FORMAT_LAST`).
- **Codec/frame/element macro surface**
  - Macro exports for video decoder/encoder/filter/aggregator/frame/info helpers.
  - Decoder/encoder pad names and stream lock helpers.
- **Newer structs (v1.30)**
  - H.274 SEI-related structs (`GstH274*`) and `gst_h274_user_data_unregistered_copy/free`.
  - HDR10+ limits constants (`GST_VIDEO_HDR10_PLUS_*`).

### Dependencies
- Strong dependency on:
  - **GStreamer core/base types** (`GstEvent`, `GstMessage`, `GstQuery`, `GstMeta`, `GstPad`, `GstObject`).
  - **GLib/GObject** typing/signals/interfaces (`GTypeInterface`, `GObject`, `GList`, properties/signals).
- Generated from multiple gst-video headers (`colorbalance.h`, `navigation.h`, `video-format.h`, `video-converter.h`, `gstvideodecoder.h`, etc.).

### Integration role
- Acts as the authoritative introspection contract used by dynamic language bindings (PyGObject, Rust GIR-generated layers, etc.).
- Encodes API availability (`version="..."`) and deprecations, helping consumers gate features by runtime/library version.
- Connects low-level C ABI names to introspectable namespace symbols.

### Risks and caveats
- **Auto-generated file**: direct edits are non-source-of-truth.
- **Ownership/lifetime pitfalls** in bindings:
  - Many parse APIs return borrowed data vs owned objects; incorrect handling can cause leaks/use-after-free in wrapper code.
- **Version-gated APIs**: using 1.22/1.26/1.30 symbols on older runtimes will fail without guards.
- **Deprecated path**: `send_event` still present; new code should prefer `send_event_simple`.
- **Potential GIR oddities**: duplicated `NavigationModifierType.meta_mask` member appears in this chunk; binding generators should tolerate such inconsistencies.

### Study notes
- Treat this GIR as API index, then cross-check behavior in referenced C headers/sources for semantics.
- For downstream wrapper work, prioritize:
  1. Navigation event/message/query ownership semantics.
  2. Converter option key/value types and defaults.
  3. Version/deprecation matrix for runtime compatibility.
- Later chunks likely contain remaining class/record declarations; re-evaluate integration notes once full file is covered.
