## `gstqtmux.c` (chunk `ec15ad278dd2-00002-of-00002`)

### Purpose (in this chunk)
This section covers lifecycle hooks, subclass property wiring, and dynamic type registration for QT/MP4 muxer variants. It finalizes how `qtmux`-family elements are exposed as GStreamer plugin elements with per-format caps/property behavior.

### Important symbols and configuration
- `gst_qt_mux_start(GstAggregator *agg)`
  - Moves muxer state to `GST_QT_MUX_STATE_STARTED`.
  - Initializes and pushes a `GstSegment` in `GST_FORMAT_BYTES` via `gst_aggregator_update_segment()`, signaling byte-oriented downstream behavior and future seek expectations.
- `gst_qt_mux_stop(GstAggregator *agg)`
  - Calls `gst_qt_mux_reset(qtmux, TRUE)` for teardown/reset.
- Subclass property enum:
  - `PROP_SUBCLASS_STREAMABLE = 1`.
- `gst_qt_mux_subclass_set_property/get_property`
  - Thread-safe (`GST_OBJECT_LOCK/UNLOCK`) property access.
  - `streamable` is only mutable for `GST_QT_MUX_FORMAT_ISML`; other formats effectively treat it as deprecated/limited.
- `gst_qt_mux_subclass_class_init`
  - Installs `"streamable"` with format-sensitive metadata:
    - ISML: normal read/write construct property.
    - Other formats: deprecated flag + warning text.
- `gst_qt_mux_register(GstPlugin *plugin)`
  - Registers base type `GstBaseQTMux` (derived from `GST_TYPE_AGGREGATOR`).
  - Adds interfaces: `GST_TYPE_TAG_SETTER`, `GST_TYPE_TAG_XMP_WRITER`, `GST_TYPE_PRESET`.
  - Iterates `gst_qt_mux_format_list` to:
    - Build `GstQTMuxClassParams` caches (`src_caps`, audio/video/subtitle/caption sink caps).
    - Register per-format subclass types and element factories (`gst_element_register`).
  - Registers `GST_TAG_3GP_CLASSIFICATION`.
  - Calls `isomp4_element_init(plugin)`.
  - Export hook: `GST_ELEMENT_REGISTER_DEFINE_CUSTOM(qtmux, gst_qt_mux_register)`.

### Dependencies and interactions
- GStreamer core/object system:
  - `GObject` property machinery and type system (`g_type_register_static`, qdata).
  - `GstAggregator` base behavior and segment propagation.
  - Caps handling (`gst_static_caps_get`, `gst_caps_is_equal`, `gst_caps_unref`).
  - Plugin/element/tag registration APIs.
- Internal dependencies implied but not shown in chunk:
  - `gst_qt_mux_reset`, `gst_qt_mux_format_list`, `GstQTMuxClassParams`, `isomp4_element_init`, class/base init methods.

### Integration role
This is the plugin-facing registration layer that turns one muxer implementation family into multiple concrete elements (different format variants) with format-specific caps and property semantics. It bridges low-level muxer logic to runtime discoverability and negotiation in GStreamer pipelines.

### Risks / edge cases
- Property semantics split by format can confuse callers: `streamable` appears on all subclasses but is only truly valid for ISML in this path.
- Registration failure for any one subtype aborts (`return FALSE`), so one bad format entry can block all registrations.
- Caps cache ownership/lifetime relies on correct cleanup elsewhere (not visible in this chunk).
- Byte-segment assumption in `start` may be incompatible if downstream or pipeline expectations differ.

### Study notes
- Track where `gst_qt_mux_format_list` is defined to map each registered element name/type/caps matrix.
- Verify lifecycle symmetry by reviewing `gst_qt_mux_reset()` and disposal/finalize paths for caps/qdata cleanup.
- Check how fragmented MP4 mode relates to deprecated `streamable` wording in current versions.
- Review `isomp4_element_init()` for additional element/tag side effects beyond qtmux registration.
