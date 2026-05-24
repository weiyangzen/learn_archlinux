### `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstvalue.c` (chunk 1/2)

**Purpose**
- Core `GstValue` engine for GStreamer-specific `GValue` types and set-like operations.
- Implements type registration, compare/serialize/deserialize/hash/fixate/subset/union/intersect/subtract logic for many value kinds used in caps/structure negotiation.
- This chunk contains most primitives and dispatch infrastructure; file is truncated mid-type registration.

**Important symbols and configuration**
- Dispatch registries:
  - `gst_value_table`, `gst_value_hash_table`, `gst_value_tables_fundamental[]`
  - `gst_value_union_funcs`, `gst_value_intersect_funcs`, `gst_value_subtract_funcs`
- Type-operation function pointer contracts:
  - `GstValueUnionFunc`, `GstValueIntersectFunc`, `GstValueSubtractFunc`
- Internal list backing type:
  - `GstValueList` with small-inline + dynamic growth (`resize_value_list`)
  - Macros like `VALUE_LIST_ARRAY`, `VALUE_LIST_SIZE`, `VALUE_LIST_GET_VALUE`
- Parsing/serialization helpers:
  - `_priv_gst_value_parse_value`, `_priv_gst_value_parse_type_cast`, `_priv_gst_value_parse_range`
  - `gst_string_wrap` / `gst_string_unwrap`
  - Abbreviation map `_priv_gst_value_get_abbrs`, `_priv_gst_value_gtype_from_abbr`
- Value families implemented here:
  - List/array/unique-list, int/int64/double/fraction ranges, fraction, bitmask, flagset
  - `GstCaps`, `GstStructure`, `GstCapsFeatures`, `GstTagList`, `GstBuffer`, `GstSample`, `GDate`, `GstDateTime`, `GDateTime`, `GBytes`, `GStrv`
- Notable compile/runtime knobs:
  - `GLIB_DISABLE_DEPRECATION_WARNINGS` (legacy `GValueArray` handling kept)
  - Backward-compat serialization behavior via `GST_SERIALIZE_FLAG_BACKWARD_COMPAT`

**Dependencies**
- GLib/GObject internals (`GValue`, `GType`, `GTypeValueTable`, `GParamSpec`, `GFlagsClass`, `GEnumClass`).
- GStreamer core types/APIs (`GstCaps`, `GstStructure`, `GstSegment`, `GstTagList`, `GstBuffer`, `GstSample`, fraction/util math, dynamic type factory).
- Uses both generic GLib transforms and GStreamer-specific parse/serialize conventions.

**Integration role**
- Central value algebra used across caps negotiation, structure field parsing, plugin property exchange, launch-string parsing, and fixating unfixed media constraints.
- Bridges textual pipeline syntax to typed values and back.
- Defines equivalence/subset semantics that directly influence compatibility checks in negotiation paths.

**Risks and edge cases**
- Explicit thread-safety caveat for operations on the same `GValue`; registration functions are also documented as non-thread-safe at runtime.
- Several deserializers are intentionally unimplemented in this chunk (`*_deserialize_*range` for some range types), which can break round-tripping for those types.
- Some subtraction paths assert on unimplemented mixed-step range cases (`g_assert(FALSE)`), causing hard failure in debug builds.
- Equality/subset semantics are nuanced and non-intuitive in places (list vs scalar/range, strict subset behavior for fixed values, array ordering rules).
- String parsing allows legacy ambiguous behavior (quoted values interpreted as non-string under compatibility path), with warnings indicating behavioral transition.
- Manual memory ownership patterns (`_and_take_value`, `gst_value_move`, no-copy collect flags) are error-prone if mirrored incorrectly elsewhere.

**Study notes**
- Read this file as a dispatch system first: type lookup -> operation table -> specialized function.
- Keep three container semantics distinct:
  - `LIST` unordered-ish set-like behaviors in compare/intersect paths.
  - `ARRAY` ordered behavior.
  - `UNIQUE_LIST` deduplicated set behavior.
- Focus on how `gst_value_is_subset`, `gst_value_union`, `gst_value_intersect`, and `gst_value_subtract` compose; these define negotiation behavior more than raw comparison.
- Track “fixed vs unfixed” logic (`gst_value_is_fixed`, `gst_value_fixate`) since that is critical for final caps selection.
- Chunk ends during fundamental type registration macros (`FUNC_VALUE_GET_TYPE_CLASSED` usage), so final registrations/initialization wiring continue in chunk 2.
