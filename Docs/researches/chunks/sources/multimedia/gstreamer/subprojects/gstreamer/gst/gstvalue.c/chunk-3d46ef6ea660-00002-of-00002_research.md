## `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstvalue.c` (CHUNK: 262144-278714)

### Purpose in this chunk
- Implements late-stage setup of GStreamer’s `GValue` extension system: serialization tables, transform functions, set/range algebra hooks, dynamic `GstFlagSet` subclass registration, and generic value hashing.
- This is effectively the registration hub that makes custom GST value types interoperable with GLib `GValue` infrastructure.

### Important symbols and configuration
- Macros:
- `SERIAL_VTABLE`, `SERIAL_VTABLE_PSPEC` build `GstValueTable` descriptors.
- `REGISTER_SERIALIZATION*` variants register type handlers with different capabilities (full, no-compare, compare-only, pspec-deserialize path, const type id).
- Startup sizing constants:
- `GST_VALUE_TABLE_DEFAULT_SIZE=40`
- `GST_VALUE_UNION_TABLE_DEFAULT_SIZE=8`
- `GST_VALUE_INTERSECT_TABLE_DEFAULT_SIZE=4`
- `GST_VALUE_SUBTRACT_TABLE_DEFAULT_SIZE=16`
- Init entrypoint:
- `_priv_gst_value_initialize()` allocates global registries (`GArray`/`GHashTable`) and registers:
- per-type serialize/deserialize/compare/hash handlers,
- `GValue` transform funcs (string/fraction/bitmask/date/list conversions),
- union/intersect/subtract dispatch funcs for range/list/set-like types.
- Flagset dynamic type support:
- `gst_flagset_class_init()` stores `flags_type` in class metadata.
- `gst_flagset_register()` creates a runtime subclass of `GST_TYPE_FLAG_SET` for pretty-printing flags.
- Hash API:
- `gst_value_hash(const GValue*, guint*)` computes hash consistent with `gst_value_compare()` rules, including normalization for singleton lists and integer/int64 ranges.

### Dependencies
- GLib/GObject: `GType`, `GValue`, `GTypeInfo`, `g_type_register_static`, `g_value_register_transform_func`, `GArray`, `GHashTable`.
- GStreamer core types/APIs: ranges (`GST_TYPE_*_RANGE`), list/array/set types, caps/structure/tag/sample/buffer/date-time/segment/etc.
- Internal helper functions referenced here but defined elsewhere: `gst_value_register`, `gst_value_register_union_func`, `gst_value_register_intersect_func`, `gst_value_register_subtract_func`, all `gst_value_*` compare/serialize/deserialize/hash/transform functions.

### Integration role
- Central wiring point that defines how heterogeneous GST values are converted, compared, merged, intersected, subtracted, serialized, and hashed.
- Directly impacts caps negotiation behavior and any subsystem relying on value algebra/equality semantics.
- The `gst_value_hash()` behavior is intentionally aligned with comparison equivalence classes, enabling hash-based containers to behave consistently.

### Risks and edge cases
- Equality-hash coupling is subtle: special handling (`{x}` list vs `x`, range normalization) must remain in sync with compare semantics or container bugs appear.
- Types with no registered hash/serialization path return `FALSE` in `gst_value_hash()`, so callers must handle non-hashable values robustly.
- Registration coverage is broad but manual; missing registrations can silently degrade functionality.
- Runtime-generated flagset subtype names (`"%sSet"`) rely on type-name uniqueness.
- Dev-only size sanity checks are guarded by `#if GST_VERSION_NANO == 1`; production builds won’t warn if startup table sizing drifts.

### Study notes
- Follow up in full file on:
- `gst_value_compare()` equivalence rules to verify complete hash consistency.
- Lookup path in `gst_value_hash_lookup_type()` and how fallback for enums/flags is resolved.
- Dispatch resolution logic for union/intersect/subtract tables and precedence/order behavior.
- Initialization lifecycle guarantees for `_priv_gst_value_initialize()` (idempotence/thread-safety expectations).
