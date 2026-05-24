# Research: sources/desktop/glib/girepository/giunresolvedinfo.h

Source group: `group-009821-6c55ec817b29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/girepository/gitypelib.c`
- **Purpose:** Core implementation of `GITypelib` loading, structural validation, lookup helpers, shared-library opening, and symbol resolution for binary `.typelib` data.
- **Important symbols/configuration:**
  - `G_DEFINE_BOXED_TYPE (GITypelib, ...)` exposes boxed lifetime semantics.
  - Validation pipeline: `gi_typelib_validate()` -> `validate_header()` / `validate_directory()` / `validate_attributes()`.
  - Blob validators per type (`validate_function_blob`, `validate_object_blob`, `validate_interface_blob`, etc.).
  - Hard ABI/layout guards via `G_STATIC_ASSERT(sizeof(...))` for all serialized blob structs.
  - Lookup APIs: `gi_typelib_get_dir_entry*()`, `gi_typelib_get_dir_entry_by_name()`, `..._by_gtype_name()`, `..._by_error_domain()`.
  - Dynamic loading path: `gi_typelib_do_dlopen()`, `load_one_shared_library()`, `gi_typelib_symbol()`.
- **Dependencies:** GLib core (`GError`, `GBytes`, `GQuark`, containers), GModule (`g_module_open/symbol/close`), internal typelib layout definitions from `gitypelib-internal.h`.
- **Integration role:** Central trust boundary between raw typelib bytes and higher-level `GI*Info` objects; every downstream introspection accessor assumes this parser/validator keeps offsets/types coherent.
- **Risks/limitations:**
  - `validate_union_blob()` is currently a stub (`return TRUE`), so union payload integrity is weakly checked.
  - Several `FIXME` comments (array length constraints, index ranges, argument/return pairing checks) indicate incomplete semantic validation.
  - `gi_typelib_get_dir_entry()` intentionally skips underflow checking; misuse can cause unsafe reads if called with invalid index.
  - Many checks are size/alignment-based but rely on trusted struct packing assumptions.
- **Study notes:** Start from header checks + static asserts to understand format contracts, then trace directory iteration and dispatch in `validate_blob()`. Compare validation coverage across blob kinds to identify hardening gaps.

---

## `sources/desktop/glib/girepository/gitypelib.h`
- **Purpose:** Public API surface for `GITypelib` construction, refcounting, namespace query, and runtime symbol lookup.
- **Important symbols/configuration:**
  - Opaque type `GITypelib`.
  - `GI_TYPE_TYPELIB`, `gi_typelib_get_type()`.
  - API: `gi_typelib_new_from_bytes()`, `gi_typelib_ref/unref()`, `gi_typelib_symbol()`, `gi_typelib_get_namespace()`.
  - Include guard policy enforces inclusion through `<girepository.h>`.
- **Dependencies:** GLib type system + visibility macros from `gi-visibility.h`.
- **Integration role:** ABI-stable boundary exposing only safe high-level operations over internal typelib data.
- **Risks:** Minimal API leaves validation control internal; callers rely on construction-time checks and cannot directly request partial validation behavior.
- **Study notes:** Read alongside `gitypelib.c` to map each public function to internal invariants and lazy module loading behavior.

---

## `sources/desktop/glib/girepository/gitypes.h`
- **Purpose:** Defines public core GI types, enums, flags, and foundational forward declarations for introspection metadata objects.
- **Important symbols/configuration:**
  - Forward-declared `GI*Info` classes and corresponding `get_type()` declarations.
  - `GIArgument` union for dynamic argument passing.
  - Transfer/direction/scope/type enums (`GITransfer`, `GIDirection`, `GIScopeType`, `GITypeTag`, etc.).
  - Flag enums: `GIFieldInfoFlags`, `GIVFuncInfoFlags`, `GIFunctionInfoFlags`.
  - `GI_TYPE_TAG_N_TYPES` macro used by validators (e.g., constant-size checks).
- **Dependencies:** `<glib.h>`, `<glib-object.h>`, stdint; visibility macros.
- **Integration role:** Shared type vocabulary used by all per-info modules and invocation paths; tightly coupled with typelib serialized tags.
- **Risks:** Enum evolution must stay synchronized with binary format and validation tables (e.g., value-size mapping in `gitypelib.c`).
- **Study notes:** Treat this as the semantic schema layer; verify each enum/flag consumer in implementation files for consistency.

---

## `sources/desktop/glib/girepository/giunioninfo.c`
- **Purpose:** Implements runtime accessors for union metadata (`GIUnionInfo`) backed by `UnionBlob` offsets in typelibs.
- **Important symbols/configuration:**
  - Field/method enumeration and access: `gi_union_info_get_n_fields/get_field`, `...get_n_methods/get_method`.
  - Discriminator APIs: `is_discriminated`, `get_discriminator_offset/type/value`.
  - Layout/property APIs: `get_size`, `get_alignment`, `get_copy_function_name`, `get_free_function_name`.
  - Class registration hook: `gi_union_info_class_init()` sets `GI_INFO_TYPE_UNION`.
- **Dependencies:** Base info factory/utilities (`gi_base_info_new`, `gi_base_info_find_method`), internal blob/header sizes.
- **Integration role:** Consumer-facing decoding layer over union blob layout; used by tooling/bindings to inspect discriminated unions.
- **Risks:**
  - No local bounds checks on index `n`; relies on callers and earlier typelib validation.
  - Hardcoded discriminator type offset (`rinfo->offset + 24`) depends on stable blob layout.
  - If validator coverage for unions is weak, these accessors may traverse malformed data.
- **Study notes:** Cross-check offset math with `UnionBlob` definition and any compiler/decompiler code generating union sections.

---

## `sources/desktop/glib/girepository/giunioninfo.h`
- **Purpose:** Public API declarations/macros for union introspection.
- **Important symbols/configuration:**
  - Type/cast/check macros: `GI_TYPE_UNION_INFO`, `GI_UNION_INFO`, `GI_IS_UNION_INFO`.
  - Accessor declarations mirroring `giunioninfo.c`.
- **Dependencies:** `gitypes.h`, GI visibility/inclusion conventions.
- **Integration role:** Stable header consumed by bindings and apps needing union metadata.
- **Risks:** API permits index-based retrieval without explicit bounds contract in signatures; misuse can propagate invalid accesses.
- **Study notes:** Read with `.c` implementation to understand memory ownership (`transfer full`/`none`) and expected unref patterns.

---

## `sources/desktop/glib/girepository/giunresolvedinfo.c`
- **Purpose:** Minimal type registration glue for `GIUnresolvedInfo`.
- **Important symbols/configuration:** `gi_unresolved_info_class_init()` assigns `GI_INFO_TYPE_UNRESOLVED`.
- **Dependencies:** Base info class infrastructure (`GIBaseInfoClass`).
- **Integration role:** Placeholder metadata class representing unresolved symbols in repository/type resolution workflows.
- **Risks:** No behavior beyond type tagging here; correctness depends on resolution paths elsewhere.
- **Study notes:** Investigate where unresolved infos are instantiated/consumed to understand fallback/error semantics.

---

## `sources/desktop/glib/girepository/giunresolvedinfo.h`
- **Purpose:** Public macro/type declaration surface for unresolved info objects.
- **Important symbols/configuration:** `GI_TYPE_UNRESOLVED_INFO`, `GI_UNRESOLVED_INFO`, `GI_IS_UNRESOLVED_INFO`.
- **Dependencies:** `gitypes.h`.
- **Integration role:** Enables runtime type checking/casting for unresolved metadata objects.
- **Risks:** No APIs beyond identification; callers must branch by info type and avoid assuming richer interface.
- **Study notes:** Useful mainly for RTTI checks in generic metadata traversal code.

---

## `sources/desktop/glib/girepository/givalueinfo.c`
- **Purpose:** Implements `GIValueInfo` enum/flags value accessor logic.
- **Important symbols/configuration:**
  - `gi_value_info_get_value()` reads `ValueBlob`, handling signed/unsigned representation via `unsigned_value` bit.
  - `gi_value_info_class_init()` sets `GI_INFO_TYPE_VALUE`.
- **Dependencies:** Internal blob layout, GI base info runtime.
- **Integration role:** Supplies concrete numeric constants for enum/flags members to language bindings/invocation helpers.
- **Risks:** Trusts blob validity and offset correctness; malformed typelibs can produce wrong sign interpretation if not validated earlier.
- **Study notes:** Verify how `unsigned_value` is authored during typelib compilation to ensure cross-language numeric fidelity.

---

## `sources/desktop/glib/girepository/givalueinfo.h`
- **Purpose:** Public API for enum value metadata retrieval.
- **Important symbols/configuration:** `GI_TYPE_VALUE_INFO`, cast/check macros, `gi_value_info_get_value()`.
- **Dependencies:** `gitypes.h`.
- **Integration role:** Small but critical API used when mapping introspected enums/flags to host language constants.
- **Risks:** Return type `int64_t` encodes both signed/unsigned 32-bit values; callers must preserve semantics when narrowing.
- **Study notes:** Pair with enum metadata APIs to reconstruct full enum definitions.

---

## `sources/desktop/glib/girepository/givfuncinfo.c`
- **Purpose:** Implements virtual function metadata queries, function-pointer address resolution from class/interface vtables, and invocation.
- **Important symbols/configuration:**
  - Search helper: `gi_base_info_find_vfunc()`.
  - Metadata accessors: `gi_vfunc_info_get_flags/offset/signal/invoker`.
  - Runtime resolution: `gi_vfunc_info_get_address()` maps vfunc name to struct field offset then dereferences implementor vtable.
  - Invocation bridge: `gi_vfunc_info_invoke()` delegates to `gi_callable_info_invoke()`.
  - Class hook: `gi_vfunc_info_class_init()` -> `GI_INFO_TYPE_VFUNC`.
- **Dependencies:** Object/interface/struct/field/callable info subsystems, GType runtime (`g_type_class_ref`, `g_type_interface_peek`), internal blobs.
- **Integration role:** Key bridge from static introspection metadata to executable vfunc dispatch.
- **Risks:**
  - Name-based vfunc-to-field matching is brittle if metadata names diverge from class struct field names.
  - `gi_vfunc_info_get_signal()` checks `class_closure` flag before returning by `blob->signal`; semantics depend on blob encoding correctness.
  - Multiple offset computations trust prior validation and blob sizes.
- **Study notes:** Trace `get_address()` carefully; it is the high-risk path where metadata and runtime type system meet and failures surface as invoke errors.

---

## `sources/desktop/glib/girepository/givfuncinfo.h`
- **Purpose:** Public API declarations for virtual function introspection and invocation.
- **Important symbols/configuration:** type/cast macros plus declarations for flags, offset, linked signal/invoker, address lookup, and invoke.
- **Dependencies:** `gitypes.h`, GLib/GObject types.
- **Integration role:** Binding-facing contract for vfunc reflection and call-through.
- **Risks:** Advanced API (`get_address`/`invoke`) requires correct implementor `GType` and exact argument marshaling; misuse is easy.
- **Study notes:** Use alongside callable and arg info APIs to build safe invocation wrappers.

---

## `sources/desktop/glib/girepository/gthash.c`
- **Purpose:** Builds and queries compact perfect-hash structures for fast typelib directory-name lookup.
- **Important symbols/configuration:**
  - Builder lifecycle: `gi_typelib_hash_builder_new/add_string/prepare/get_buffer_size/pack/destroy`.
  - Query path: `gi_typelib_hash_search()`.
  - Uses CMPH BDZ algorithm; packed memory format stores dirmap offset + serialized MPH + uint16 mapping table.
  - Alignment macro ensures uint32-safe packed layout.
- **Dependencies:** CMPH library (`cmph_*` APIs), GLib hash tables/alloc helpers, internal typelib use-sites (directory index section).
- **Integration role:** Performance optimization used by `gi_typelib_get_dir_entry_by_name()` when directory-index section exists.
- **Risks:**
  - External dependency (CMPH) availability/compatibility impacts build/runtime behavior.
  - Non-member lookup behavior intentionally collapses to entry 0 fallback and relies on caller’s final string compare for correctness.
  - Packed format relies on strict alignment assumptions.
- **Study notes:** Read with directory-index handling in `gitypelib.c`; correctness is “hash then verify by string compare,” not hash-only.

---

## `sources/desktop/glib/girepository/meson.build`
- **Purpose:** Build/install orchestration for GIRepository components, headers, static internals, shared library, tools, pkg-config metadata, and subdirs.
- **Important symbols/configuration:**
  - Generates/install `gi-visibility.h`.
  - Declares public headers including newly exposed `gitypelib.h`, `giunioninfo.h`, `giunresolvedinfo.h`, `givalueinfo.h`, `givfuncinfo.h`.
  - Builds `girepository-gthash` static lib and `girepository-internals` static lib.
  - Builds shared `girepository-2.0` from `girepo_sources` (includes files in this work item).
  - Compiler warning-flag conditionals for non-MSVC.
  - pkg-config variables: `girdir`, `typelibdir`, `gi_compile_repository`.
- **Dependencies:** GLib/GObject/GModule/GIO/libffi/CMPH; meson options like `gir_dir_prefix`, `enable_gir`, `build_tests`.
- **Integration role:** Defines how source modules are linked into final library ABI and developer-facing install artifacts.
- **Risks:**
  - Source list drift can silently omit new modules from shared lib.
  - Platform-specific warning/flag and path logic can create divergent build behavior.
  - `gir_dir_prefix` logic impacts install discovery paths for GIR/typelib consumers.
- **Study notes:** When analyzing runtime behavior, verify corresponding source inclusion and link dependency chain here first; many “missing symbol/feature” issues originate in build graph setup.

