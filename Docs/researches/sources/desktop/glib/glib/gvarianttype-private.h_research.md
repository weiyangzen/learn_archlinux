# Research: sources/desktop/glib/glib/gvarianttype-private.h

Source group: `group-009853-ee5c6a301f99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/gvariant.c`

**Purpose**
- Primary implementation of `GVariant` value construction, access, iteration, formatting, comparison, varargs marshalling, normalization, and dictionary/builder helpers.
- Bridges high-level public API (`gvariant.h`) to low-level serialized representation and type metadata (`gvariant-core`, serialiser helpers).

**Important symbols / configuration**
- Validation macros: `TYPE_CHECK`, `return_if_invalid_builder`, `return_if_invalid_dict`.
- Constructor/accessor generators: `NUMERIC_TYPE(...)`.
- Trust and serialization entry points: `g_variant_new_from_trusted()`, `g_variant_new_from_data()`, `g_variant_get_normal_form()`, `g_variant_byteswap()`.
- Container APIs: `g_variant_new_array/tuple/maybe/dict_entry`, `g_variant_lookup_value()` (linear scan), `g_variant_get_fixed_array()/new_fixed_array()`.
- Varargs engine: `g_variant_format_string_scan*`, `g_variant_check_format_string()`, `g_variant_valist_new/get/skip`.
- Iter/build/dict internals use stack/heap dual layouts with ABI-size static asserts and magic values (`GVSI_MAGIC`, `GVSB_MAGIC`, `GVSD_MAGIC`, plus `_PARTIAL` forms for init macros).

**Dependencies**
- Internal: `gvariant-internal.h`, `gvariant-core.h`, `gvariant-serialiser.h`.
- GLib runtime pieces: `GBytes`, `GHashTable`, `GString`, memory helpers, UTF-8/string utils.
- Relies on type system/query APIs (`GVariantType`, `GVariantTypeInfo`).

**Integration role**
- Backend for most public `GVariant`/`GVariantBuilder`/`GVariantIter`/`GVariantDict` functions declared in `gvariant.h`.
- Provides behavior contracts used by other GLib/GIO subsystems (notably D-Bus-ish object-path/signature handling and `{sv}` dictionary workflows).

**Risks / edge cases**
- `g_variant_lookup*()` is O(n) over dict entries; not ideal for many lookups.
- Varargs APIs are type-width sensitive; mismatched arguments are easy UB footguns.
- Borrowed-pointer formats (`&`) depend on variant lifetime/flattening.
- Equality fallback for untrusted data uses string print/compare (potentially expensive).
- `g_variant_compare()` double handling leaves NaN ordering undefined (documented).
- Builder/dict stack-vs-heap misuse can corrupt lifecycle if ref/unref APIs are mixed incorrectly.

**Study notes**
- Read in this order: numeric/string constructors → container constructors → iter/builder/dict → format-string scanner → varargs get/new → normalization/byteswap path.
- Pay attention to “trusted vs untrusted” branches; many safety/perf decisions hinge on that flag.

---

## `sources/desktop/glib/glib/gvariant.h`

**Purpose**
- Public API surface for `GVariant` and companion utility types (`GVariantIter`, `GVariantBuilder`, `GVariantDict`).
- Defines externally visible enums, opaque struct layouts, constructors/accessors, varargs APIs, parse/print/compare helpers.

**Important symbols / configuration**
- `GVariantClass` enum maps directly to top-level type characters (`'b'`, `'a'`, `'('`, etc.).
- Version/ABI gating via `GLIB_AVAILABLE_IN_*` and deprecation markers.
- Opaque-ish fixed-size structs (`GVariantIter`, `GVariantBuilder`, `GVariantDict`) preserve ABI while enabling stack allocation.
- Init macros with partial-magic contract:
  - `G_VARIANT_BUILDER_INIT(...)`, `G_VARIANT_BUILDER_INIT_UNSET()`
  - `G_VARIANT_DICT_INIT(...)`
- Parse error domain/types: `GVariantParseError`, `g_variant_parse_error_quark()`.

**Dependencies**
- Public dependencies: `gvarianttype.h`, `gstring.h`, `gbytes.h`.
- Requires inclusion discipline (`<glib.h>` guard).

**Integration role**
- Contract header consumed by applications and other GLib/GIO components.
- Declares functions implemented largely in `gvariant.c` plus other translation units (`gvariant-core`, parser code, etc.).

**Risks / edge cases**
- Varargs calls (`g_variant_new/get/...`) are powerful but easy to misuse due to C promotion and pointer ownership semantics.
- Init macros depend on static/lifetime-safe type pointers as documented.
- API mixes borrowed and owned returns; caller ownership discipline is critical.

**Study notes**
- Treat as the canonical API map; pair each declaration with `gvariant.c` implementation while studying.
- Version macros are useful for portability audits.

---

## `sources/desktop/glib/glib/gvarianttype-private.h`

**Purpose**
- Private inline helpers for fast equality/hash of `GVariantType` strings without full public parser overhead.

**Important symbols / configuration**
- `_g_variant_type_equal(type1, type2)`: compares type strings with nesting tracking.
- `_g_variant_type_hash(type)`: hash over normalized scanned type string progression.
- Both specially advance through repeated `'a'`/`'m'` prefixes and maintain bracket depth (`()`, `{}`) until full top-level type consumed.

**Dependencies**
- Private include of `gvarianttype.h`; intended for internal GLib use only.

**Integration role**
- Likely supports internal hash-table/cache paths where type strings are keys (fits with type-info caching behavior in `gvariant.c` docs/comments).

**Risks / edge cases**
- Assumes valid, well-formed type strings; malformed input could break depth logic.
- Internal-only header: behavior is not a stable public ABI/API contract.

**Study notes**
- Useful to understand type-cache performance characteristics and why canonical type-string traversal matters.

