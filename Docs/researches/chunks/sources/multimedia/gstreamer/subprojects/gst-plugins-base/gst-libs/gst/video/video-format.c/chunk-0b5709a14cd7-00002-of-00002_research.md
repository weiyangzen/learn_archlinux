## `video-format.c` (chunk `262144-267120`) — Raw format list generation and caps helpers

**Purpose**
- Builds and caches canonical `GstVideoFormat` arrays from string macros (`GST_VIDEO_FORMATS_ALL`, `GST_VIDEO_FORMATS_ANY`).
- Exposes public APIs to retrieve those arrays and construct `video/x-raw` `GstCaps` (optionally with `GstCapsFeatures`).

**Important symbols and behavior**
- `generate_video_formats(const gchar *formats)`: deserializes a list string into `GST_TYPE_LIST`, maps entries via `gst_video_format_from_string()`, asserts no `UNKNOWN`/`ENCODED`.
- Parser workaround: duplicates input string before `gst_value_deserialize()` due to known parser/static-string bug (issue link in comment).
- `gst_video_formats_raw(guint *len)`: one-time init via `GOnce`, returns cached raw formats.
- `gst_video_formats_any(guint *len)`: similar, but includes opaque/passthrough formats (e.g., `DMA_DRM`) via `GST_VIDEO_FORMATS_ANY`.
- `gst_video_make_raw_caps(...)`: thin wrapper to `_with_features`.
- `gst_video_make_raw_caps_with_features(...)`:
  - Validates `(formats && len>0) || (!formats && len==0)`.
  - Defaults to `gst_video_formats_raw()` when `formats == NULL`.
  - Encodes `format` field as `GST_TYPE_LIST` for multiple formats, string for single format.
  - Builds `video/x-raw` structure with broad ranges:
    - `width`: `1..G_MAXINT`
    - `height`: `1..G_MAXINT`
    - `framerate`: `0/1 .. G_MAXINT/1`
  - Applies optional caps features on index 0.

**Dependencies**
- GLib/GObject: `GValue`, `GOnce`, `g_once`, `g_return_val_if_fail`, `g_assert`, allocation helpers.
- GStreamer core/value/caps APIs: `gst_value_deserialize`, list helpers, `GstStructure`, `GstCaps`, `GstCapsFeatures`.
- Video format conversion helpers: `gst_video_format_from_string`, `gst_video_format_to_string`.

**Integration role**
- Central utility path for plugins/elements that need:
  - authoritative raw format enumerations,
  - generic `video/x-raw` template caps generation,
  - passthrough-compatible format lists via `*_any()`.

**Risks and edge cases**
- Heavy reliance on `g_assert` in generation path; malformed macro contents can abort in assert-enabled builds.
- Returned arrays are static cached pointers (`transfer none`); callers must not free/mutate.
- Broad caps ranges may require downstream narrowing to avoid over-advertising capabilities.
- Contract check forbids inconsistent `(formats,len)` combinations; misuse returns `NULL`.
- Single-format branch assumes valid index `formats[0]` after precondition.

**Study notes**
- Distinction between `raw` and `any` is important for negotiation vs passthrough template caps.
- `GOnce` pattern here is a standard thread-safe lazy singleton for immutable lookup data.
- The deserialize workaround indicates historical fragility in container-type parsing; keep in mind when refactoring string-backed value parsing paths.
