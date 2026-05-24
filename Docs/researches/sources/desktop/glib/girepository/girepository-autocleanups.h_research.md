# Research: sources/desktop/glib/girepository/girepository-autocleanups.h

Source group: `group-009819-33106393a12e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/girepository/girepository-autocleanups.h`
- **Purpose:** Defines GLib auto-cleanup hooks for GIRepository types so `g_autoptr()`/`g_auto()` can manage lifetime safely.
- **Important symbols/config:** `G_DEFINE_AUTOPTR_CLEANUP_FUNC(...)` for `GITypelib` and all `GIBaseInfo`-derived types; `G_DEFINE_AUTO_CLEANUP_CLEAR_FUNC` for stack-allocatable `GIArgInfo`/`GITypeInfo`.
- **Dependencies:** GLib auto-cleanup macros; `gi_typelib_unref`, `gi_base_info_unref`, `gi_base_info_clear`.
- **Integration role:** Convenience and safety layer included by public `girepository.h`; reduces manual unref/clear burden in callers and internals.
- **Risks:** Correctness depends on ownership model matching these cleanup funcs; scanner exclusion (`__GI_SCANNER__`) means this header is intentionally not for GI scanner parsing.
- **Study notes:** Distinguishes heap refcounted info (`unref`) vs stack-loaded lightweight info (`clear`).

## FILE: `sources/desktop/glib/girepository/girepository-private.h`
- **Purpose:** Internal type/layout contract for `GIBaseInfo` hierarchy and private constructors/helpers.
- **Important symbols/config:** Internal `struct _GIBaseInfo`; ABI lock with `G_STATIC_ASSERT(sizeof/align == GIBaseInfoStack)`; `GIInfoType` enum values intentionally aligned with typelib blob values (with skipped legacy slots).
- **Dependencies:** Public headers (`gibaseinfo.h`, `girepository.h`, `gitypelib.h`) + `gitypelib-internal.h`.
- **Integration role:** Shared internal ABI between repository lookup code and all info subclasses.
- **Risks:** Enum numeric stability is format-critical; `repository` is unreffed to avoid cycles, so lifetime discipline is required externally.
- **Study notes:** `GIArgInfo`/`GITypeInfo` are special: public struct definitions exist because they are stack-allocatable fast paths.

## FILE: `sources/desktop/glib/girepository/girepository.c`
- **Purpose:** Core runtime implementation for loading, registering, querying, and resolving typelibs/namespaces.
- **Important symbols/config:** `GIRepository` object state (search paths, loaded typelibs, lazy typelibs, caches); `require_internal*`, `register_internal`, dependency loaders, version discovery/sorting, symbol/type/domain lookup helpers.
- **Dependencies:** GLib/GObject/GModule, private base-info and typelib internals, platform-specific path logic (Windows/macOS).
- **Integration role:** Primary backend for public API in `girepository.h`; orchestrates namespace loading and metadata access for bindings/introspection consumers.
- **Risks:** `cached_shared_libraries` is repository-global, not namespace-scoped (possible stale result across namespaces); transitive dependency recursion has no explicit cycle break; heavy reliance on consistent typelib naming/version conventions.
- **Study notes:** Key behavioral contracts are deterministic namespace ordering (incl. Gio/GioUnix/GioWin32 preference), `GI_TYPELIB_PATH` precedence, and lazy-vs-eager namespace transitions.

## FILE: `sources/desktop/glib/girepository/girepository.h`
- **Purpose:** Public API surface for repository lifecycle, namespace loading, lookup, and metadata query.
- **Important symbols/config:** `GIRepository` final type; `GIRepositoryLoadFlags`; query/load APIs; error domain + `GIRepositoryError`; global default repository accessor.
- **Dependencies:** Public GI info-type headers, GLib/GObject/GModule, visibility macros.
- **Integration role:** Stable C API contract consumed by language bindings and introspection-aware libraries.
- **Risks:** Callers must obey “namespace must be loaded first” preconditions; error handling relies on correct `GError` usage.
- **Study notes:** Header includes auto-cleanups at end, so modern callers can use `g_autoptr(GIRepository)` and related types directly.

## FILE: `sources/desktop/glib/girepository/girffi.c`
- **Purpose:** Bridges introspection type metadata to libffi call ABI for dynamic invocation and callback closures.
- **Important symbols/config:** `gi_type_tag_get_ffi_type_internal`, callable arg/return ffi mapping, `gi_function_info_prep_invoker`, `gi_function_invoker_new_for_address`, closure create/get-address/destroy.
- **Dependencies:** `libffi`, typelib symbol resolution, GI callable/type info APIs.
- **Integration role:** Runtime invocation machinery used by bindings to call C APIs and expose callbacks without static wrappers.
- **Risks:** Ownership of `cif.arg_types` is manual and easy to misuse; enum handling forces 32-bit signed ABI path for interface enums/flags; some failure paths return `FALSE` without richly setting `GError`.
- **Study notes:** `GIClosureWrapper` stores both writable closure memory and executable trampoline address, which is essential for modern W^X closure APIs.

## FILE: `sources/desktop/glib/girepository/girffi.h`
- **Purpose:** Public declarations for libffi integration APIs and invoker/closure data structures.
- **Important symbols/config:** `GIFFIClosureCallback`, `GIFunctionInvoker`, `GIFFIReturnValue`, invoker prep/clear, closure lifecycle APIs.
- **Dependencies:** `ffi.h`, `girepository.h`.
- **Integration role:** Typed façade used by bindings/runtime bridges for call setup and callback marshalling.
- **Risks:** `GIFunctionInvoker` must be cleared (not freed as opaque object); closure returned by create API must be destroyed via matching destroy API.
- **Study notes:** `G_DEFINE_AUTO_CLEANUP_CLEAR_FUNC(GIFunctionInvoker, ...)` enables stack-safe invoker cleanup.

## FILE: `sources/desktop/glib/girepository/girmodule-private.h`
- **Purpose:** Internal IR module/build state structures for compiling parsed GIR into typelib bytes.
- **Important symbols/config:** `GIIrTypelibBuild`, `GIIrModule`; include-module aggregation metadata (`aliases`, pointer/disguised struct tables).
- **Dependencies:** GLib containers; `gitypelib-internal.h`.
- **Integration role:** Shared state contract between parser, node serializer, offsets calculator, and typelib builder.
- **Risks:** Struct fields are mutable/global within pipeline; correctness depends on strict ownership/lifetime discipline.
- **Study notes:** `include_modules` models transitive includes and is key for cross-namespace reference resolution during build.

## FILE: `sources/desktop/glib/girepository/girmodule.c`
- **Purpose:** Builds final typelib binary from IR module graph, including header, directory entries, attributes, and optional index section.
- **Important symbols/config:** `gi_ir_module_build_typelib`, restart-on-implicit-xref loop, dependency string serialization (`|`-separated), section allocation, hash index generation.
- **Dependencies:** IR node serialization (`girnode`), typelib hash builder internals, GLib allocation/containers.
- **Integration role:** Final “compiler” stage from parsed IR to `GITypelib` object.
- **Risks:** Complex offset math/realloc sequence is fragile; fatal paths call `exit(1)`; dependency string assembly logic is order-sensitive and can be subtle.
- **Study notes:** Two-pass-like behavior (initial build, possible restart if xrefs discovered) is central to handling late-discovered references.

## FILE: `sources/desktop/glib/girepository/girnode-private.h`
- **Purpose:** Defines full IR AST node model and serializer-related APIs for GIR-to-typelib conversion.
- **Important symbols/config:** `GIIrNode*` family, `GIIrNodeTypeId`, `GIIrOffsetsState`, per-node flags (ownership/nullable/async/etc.), build/size/find APIs.
- **Dependencies:** GLib and `girmodule-private.h`.
- **Integration role:** Canonical intermediate representation shared by parser, offsets computation, and binary serializer.
- **Risks:** Large mutable structs with bitfields and raw pointers are error-prone; ownership semantics are distributed across many node variants.
- **Study notes:** The type IDs intentionally mirror typelib blob categories (including legacy/placeholder slots), easing serialization mapping.

## FILE: `sources/desktop/glib/girepository/girnode.c`
- **Purpose:** Implements IR node allocation/freeing, size accounting, type serialization, and blob emission into typelib layout.
- **Important symbols/config:** `gi_ir_node_new/free`, `gi_ir_node_get_size/full_size`, `gi_ir_node_build_typelib`, string/type dedup stats, reference resolution helpers.
- **Dependencies:** `girepository-private.h`, typelib blob structs, offsets computation, GLib collections/strings.
- **Integration role:** Main lowering engine from semantic IR nodes to packed typelib binary records.
- **Risks:** Manual offset/capacity invariants are complex; many hard `g_error()` abort points; some fields remain marked FIXME (partial feature support).
- **Study notes:** Understand the dual cursors (`offset` inline blobs vs `offset2` trailing variable data/signatures) to reason about correctness and reserved-space checks.

## FILE: `sources/desktop/glib/girepository/giroffsets.c`
- **Purpose:** Computes ABI-relevant field offsets, aggregate size/alignment, and enum storage types for IR nodes.
- **Important symbols/config:** `compute_enum_storage_type`, `get_type_size_alignment`, struct/union offset calculators, recursion-state handling via `GIIrOffsetsState`.
- **Dependencies:** `girffi` for ffi sizes/alignment; IR node model.
- **Integration role:** Pre-serialization normalization so emitted struct/union metadata matches platform ABI.
- **Risks:** Recursive type graphs are only warning-handled and can degrade offset validity; repeated early-return paths around `IN_PROGRESS/COMPUTED` states are subtle and require careful stack-state auditing.
- **Study notes:** Enum storage inference intentionally probes compiler behavior through test enums rather than assuming fixed C enum width.

## FILE: `sources/desktop/glib/girepository/girparser-private.h`
- **Purpose:** Private interface for GIR XML parser object and parse entry points.
- **Important symbols/config:** `GIIrParser` lifecycle, debug include controls, parse-from-string/file APIs returning `GIIrModule`.
- **Dependencies:** GLib + `girmodule-private.h`.
- **Integration role:** Front-end parser feeding module IR into the build pipeline (`girnode`/`girmodule`).
- **Risks:** As private API, contract stability is internal-only; caller must manage parse errors and module lifetime correctly.
- **Study notes:** Include-path injection (`gi_ir_parser_set_includes`) is likely pivotal for resolving imported GIR namespaces during parsing.

