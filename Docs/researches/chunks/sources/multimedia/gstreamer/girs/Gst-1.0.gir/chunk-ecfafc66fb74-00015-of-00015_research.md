## CHUNK: `sources/multimedia/gstreamer/girs/Gst-1.0.gir` (chunk-ecfafc66fb74-00015-of-00015)

### Purpose
This final chunk is API-introspection metadata (GIR XML) for late-stage GStreamer core APIs, mainly:
- Tag metadata registration/query (`gst_tag_*`)
- TOC/tracing/typefind/plugin-registry utilities
- URI parsing/validation helpers
- Generic utility math/conversion/scaling helpers (`gst_util_*`)
- `GValue` algebra/serialization/range/caps helpers (`gst_value_*`)
- Version/query helpers (`gst_version`, `gst_version_string`)

It defines callable surface for language bindings, with ownership, nullability, deprecation, and version annotations.

### Important symbols and configuration metadata
- Ownership/lifetime annotations are central: `transfer-ownership`, `caller-allocates`, nullable/allow-none, and `scope` for callbacks.
- Migration hints: many C functions are marked `moved-to` (OO-style binding targets), e.g. `TagList.copy_value`, `Uri.from_string`, `TypeFind.register`.
- Availability guards: `version="1.6"`, `1.12`, `1.18`, `1.24`, `1.26`, `1.28` mark API introduction points.
- Introspection gaps: several macros are `introspectable="0"` (e.g., `gst_value_set_buffer`, `gst_toc_ref`), so bindings may need manual wrappers.
- Explicit deprecation: `gst_uri_construct` deprecated in favor of `GstURI` APIs.

### Dependencies
- Heavy GLib/GObject coupling: `GType`, `GValue`, `GParamSpec`, `GDestroyNotify`, `GList`, `GQuark`.
- Core GStreamer domain types: `GstTagList`, `GstToc`, `GstTracer`, `GstPlugin`, `GstCaps`, `GstStructure`, `GstBuffer`, `GstSample`, `GstUri`.
- Callback-based extension points: tag merge funcs, typefind funcs, tracer hooks.

### Integration role
- Serves as the binding contract between C GStreamer and higher-level languages.
- Encodes behavioral expectations that runtime code relies on (copy/ref semantics, atomic replacement behavior, plugin API marking, registry update cautions).
- Exposes generic math/value primitives used across negotiation, caps handling, timestamps, and event sequencing.

### Risks / sharp edges
- Memory/ref bugs if binding/runtime ignores transfer rules (notably `*_get_*` returning borrowed refs vs `*_set_*` taking refs).
- Silent failure APIs (`gst_util_set_object_arg`, `gst_util_set_value_from_string`) can hide configuration errors.
- `gst_update_registry()` explicitly non-atomic/non-thread-safe; unsafe during active dynamic pipelines.
- Scaling/fraction APIs can overflow or be slow with large operands; some return saturating `G_MAXUINT64`.
- Macros excluded from introspection may create feature gaps/inconsistent behavior in non-C bindings.
- URI parsing differences (`from_string` vs `from_string_escaped`) can break credential/fragment handling if misused.

### Study notes
- For binding work, audit this chunk first for `transfer-ownership` + `introspectable="0"` mismatches.
- For plugin authors, focus on `type_find_register`, plugin API marking (`gst_type_mark_as_plugin_api`), and tag registration merge semantics.
- For pipeline/caps logic, prioritize `gst_value_*` set/intersect/union/subtract/fixate + fraction/range helpers.
- For runtime operations, treat `gst_update_registry` as maintenance-time only, not hot-path.
