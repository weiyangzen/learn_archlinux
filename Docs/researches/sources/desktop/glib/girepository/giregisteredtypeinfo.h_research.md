# Research: sources/desktop/glib/girepository/giregisteredtypeinfo.h

Source group: `group-009818-279a008c4388`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/girepository/gdump.c`
- **Purpose:** Implements `gi_repository_dump()` (or local `dump_irepository()` build variant) to read symbol directives and emit XML introspection dump for types, signals, properties, enums/flags, fundamentals, and error quarks.
- **Important symbols/config:** `GI_COMPILATION` conditional API/export behavior; helpers `invoke_get_type()`, `invoke_error_quark()`, `dump_type()` family, `value_to_string()`, `read_line()`/`write_all()`.
- **Dependencies:** GLib/GObject (`GType`, `GValue`, `GParamSpec`, signals), GModule (`g_module_symbol`), stdio file IO.
- **Integration role:** Bridge between runtime type system and serialized dump consumed by introspection toolchain/tests.
- **Risks:** Dynamic symbol lookup failures; XML schema fragility; duplicate-type suppression via pointer-key hash table; partial-write/read errors; reliance on type registration side effects in loaded process.
- **Study notes:** Track how each fundamental `GType` maps to XML tags; verify ownership/default-value serialization behavior for boxed/object/pointer defaults.

### `sources/desktop/glib/girepository/gi-dump-types.c`
- **Purpose:** Small CLI utility embedding `gdump.c` and dumping each provided `_get_type` symbol to stdout.
- **Important symbols/config:** `main()`, `invoke_get_type()`, `dump_type()`; directly includes `gdump.c` for reuse.
- **Dependencies:** GModule self-open, GI dump internals from included C file.
- **Integration role:** Dev/debug aid for quickly validating runtime type metadata without full dump file workflow.
- **Risks:** Minimal argument validation; symbol resolution errors only logged.
- **Study notes:** Useful smoke test for type registration and dump formatting logic.

### `sources/desktop/glib/girepository/giarginfo.c`
- **Purpose:** Runtime accessors for argument metadata (`GIArgInfo`) backed by typelib `ArgBlob`.
- **Important symbols/config:** Direction/nullable/optional/skip/ownership/scope getters; closure/destroy index APIs; `gi_arg_info_get_type_info()` and stack variant `gi_arg_info_load_type_info()`.
- **Dependencies:** `GIRealInfo`, `ArgBlob`, type-info constructors/init.
- **Integration role:** Core callable introspection path used by bindings and invocation.
- **Risks:** Heavy dependence on blob layout correctness and offset math; closure/destroy indices use signed sentinel semantics.
- **Study notes:** Compare heap-return APIs vs stack-init APIs for perf/lifetime tradeoffs.

### `sources/desktop/glib/girepository/giarginfo.h`
- **Purpose:** Public `GIArgInfo` API declarations and type-check/cast macros.
- **Important symbols/config:** `GI_TYPE_ARG_INFO`, `GI_ARG_INFO`, `GI_IS_ARG_INFO`; all getter prototypes.
- **Dependencies:** `gitypes.h`; inclusion guard requiring `<girepository.h>` or internal compilation.
- **Integration role:** Stable frontend contract for language bindings.
- **Risks:** None beyond ABI/API compatibility maintenance.
- **Study notes:** Availability annotations (`GI_AVAILABLE_IN_ALL`) indicate expected stability.

### `sources/desktop/glib/girepository/gibaseinfo-private.h`
- **Purpose:** Internal class/type machinery for `GIBaseInfo` subclasses and constructors.
- **Important symbols/config:** `_GIBaseInfoClass` with `info_type` and virtual `finalize`; `gi_base_info_init_types()`, `gi_base_info_type_register_static()`, `gi_base_info_new()`.
- **Dependencies:** GLib type system, private repository/typelib headers.
- **Integration role:** Foundation for all introspection info object instantiation and class metadata.
- **Risks:** Internal ABI sensitivity; class/init mismatches can corrupt all derived info objects.
- **Study notes:** Central map from `GIInfoType` enum to concrete GType.

### `sources/desktop/glib/girepository/gibaseinfo.c`
- **Purpose:** Implements fundamental `GIBaseInfo` type, refcount/lifecycle, subtype registration, info creation/clearing, name/namespace/deprecation/attribute queries.
- **Important symbols/config:** Fundamental type registration with custom `GTypeValueTable`; `INVALID_REFCOUNT` sentinel for stack-allocated infos; `gi_info_new_full()`, `gi_info_init()`, `gi_base_info_clear()`, `gi_info_from_entry()`, `gi_type_info_new()/init()`.
- **Dependencies:** GLib object/type internals, typelib blob structs (`Header`, `DirEntry`, etc.), repository lookups.
- **Integration role:** Primary object model layer between raw typelib bytes and higher-level GI APIs.
- **Risks:** Stack-vs-heap lifetime contract is strict; non-owning repository pointer can dangle if repository lifetime is mishandled; blob-type switches must stay in sync with typelib format.
- **Study notes:** Attribute iteration uses binary search over sorted `AttributeBlob`s; equality compares mapped data pointer + offset, not instance identity.

### `sources/desktop/glib/girepository/gibaseinfo.h`
- **Purpose:** Public base API for all GI info objects.
- **Important symbols/config:** `GIAttributeIter`/`GI_ATTRIBUTE_ITER_INIT`; ref/unref/clear, metadata getters, attribute iteration, equality.
- **Dependencies:** GObject + GI public type headers.
- **Integration role:** Common API surface consumed by all higher-level info-type users.
- **Risks:** Misuse of `clear` on heap objects or `unref` on stack objects.
- **Study notes:** Iteration API designed for stack iterator reuse and zero-copy name/value access.

### `sources/desktop/glib/girepository/gicallableinfo.c`
- **Purpose:** Implements callable metadata access and dynamic invocation via libffi.
- **Important symbols/config:** `signature_offset()`, throw/method checks, return/arg loaders, return-attribute iteration, async/sync/finish resolution APIs, `gi_callable_info_invoke()`, ffi return extraction helpers.
- **Dependencies:** libffi (`ffi_cif`, `ffi_call`), GI blobs (`FunctionBlob`, `VFuncBlob`, `SignatureBlob`, etc.), arg/type info APIs.
- **Integration role:** Core execution path for invoking introspected functions/callbacks and for binding generators/runtime.
- **Risks:** ABI-sensitive marshaling, argument count mismatch handling, in/out/inout index accounting, method implicit instance arg logic, GError tail-argument behavior.
- **Study notes:** Async linkage (`sync_or_async`, `finish`, `ASYNC_SENTINEL`) is metadata-driven and container-aware.

### `sources/desktop/glib/girepository/gicallableinfo.h`
- **Purpose:** Public callable API declarations.
- **Important symbols/config:** Cast/check macros, invoke API, return/arg accessors, async-related APIs (since 2.84).
- **Dependencies:** `gitypes.h`, `GIAttributeIter` via included umbrella headers.
- **Integration role:** Front-door for callable introspection and invocation features.
- **Risks:** Consumers must respect transfer/lifetime of returned infos.
- **Study notes:** Distinguishes metadata access (`get_*`) and stack-friendly forms (`load_*`).

### `sources/desktop/glib/girepository/gicallbackinfo.c`
- **Purpose:** Minimal subclass setup for callback info type.
- **Important symbols/config:** `gi_callback_info_class_init()` sets `GI_INFO_TYPE_CALLBACK`.
- **Dependencies:** Base info private type system.
- **Integration role:** Enables callback-specific runtime type identity in GI class hierarchy.
- **Risks:** None significant; mostly type registration glue.
- **Study notes:** Callback behavior mostly inherited from `GICallableInfo`.

### `sources/desktop/glib/girepository/gicallbackinfo.h`
- **Purpose:** Public type macros for `GICallbackInfo`.
- **Important symbols/config:** `GI_TYPE_CALLBACK_INFO`, cast/check macros.
- **Dependencies:** `gitypes.h`.
- **Integration role:** Allows bindings to test/cast callback metadata nodes.
- **Risks:** Low; API surface intentionally minimal.
- **Study notes:** Operational APIs come from callable/base layers.

### `sources/desktop/glib/girepository/giconstantinfo.c`
- **Purpose:** Implements constant type/value retrieval from typelib blobs.
- **Important symbols/config:** `gi_constant_info_get_type_info()`, `gi_constant_info_get_value()`, `gi_constant_info_free_value()`, `DO_ALIGNED_COPY`.
- **Dependencies:** `ConstantBlob`, type tags, GIArgument union.
- **Integration role:** Supplies constant metadata/value extraction to bindings/tools.
- **Risks:** Non-basic/composite constant support explicitly limited; pointer-valued constants allocate memory requiring paired free API.
- **Study notes:** 64-bit/float/double copied with `memcpy` for alignment safety.

### `sources/desktop/glib/girepository/giconstantinfo.h`
- **Purpose:** Public API for constant introspection.
- **Important symbols/config:** Type macros and prototypes for type info/value/free APIs.
- **Dependencies:** `gitypes.h`.
- **Integration role:** Binding-facing contract for constant access.
- **Risks:** Caller must use matching free path for pointer constants.
- **Study notes:** `get_value()` returns byte size of stored constant payload.

### `sources/desktop/glib/girepository/gienuminfo.c`
- **Purpose:** Enum metadata access: values, methods, storage type, optional error domain.
- **Important symbols/config:** `gi_enum_info_get_n_values/get_value`, `get_n_methods/get_method`, `get_storage_type`, `get_error_domain`.
- **Dependencies:** `EnumBlob`, header size fields, value/function info constructors.
- **Integration role:** Core enum/flags data path for bindings and marshalling.
- **Risks:** Offset arithmetic must match blob layout; storage-type caveat notes signedness may not perfectly reflect C compiler decisions.
- **Study notes:** Enum methods are laid out immediately after value blobs.

### `sources/desktop/glib/girepository/gienuminfo.h`
- **Purpose:** Public enum info API declarations.
- **Important symbols/config:** `GI_TYPE_ENUM_INFO` macros and method/value/storage/error-domain prototypes.
- **Dependencies:** `gitypes.h`.
- **Integration role:** Stable access to enum metadata.
- **Risks:** None beyond caller lifetime management.
- **Study notes:** Used by field/property/callable code when handling enum interface tags.

### `sources/desktop/glib/girepository/gifieldinfo.c`
- **Purpose:** Field metadata plus direct memory read/write helpers for simple field types.
- **Important symbols/config:** `gi_field_info_get_flags/size/offset/type_info`, `gi_field_info_get_field()`, `gi_field_info_set_field()`.
- **Dependencies:** `FieldBlob`, `GITypeInfo` APIs, enum info for interface-enum storage, GLib `G_STRUCT_MEMBER` macros.
- **Integration role:** Enables low-level field access for struct/union/object introspection users.
- **Risks:** Only partial type coverage; pointer/composite/object lifecycle is not fully managed; warnings for unexpected pointer/tag combinations; enum conversion uses `v_int` with known FIXME mismatch to 64-bit paths.
- **Study notes:** Handles embedded type blobs (`has_embedded_type`) and sets `type_is_embedded` marker on created type info.

### `sources/desktop/glib/girepository/gifieldinfo.h`
- **Purpose:** Public field API declarations.
- **Important symbols/config:** Field flags/size/offset/type getters and get/set field value APIs.
- **Dependencies:** `gitypes.h`.
- **Integration role:** Binding-facing field metadata and optional direct memory manipulation contract.
- **Risks:** Direct memory APIs are sharp tools; caller must ensure correct backing memory/object layout.
- **Study notes:** `get_field`/`set_field` are marked skip in docs for higher-level bindings.

### `sources/desktop/glib/girepository/giflagsinfo.c`
- **Purpose:** Minimal subclass marker for flags info type.
- **Important symbols/config:** `gi_flags_info_class_init()` sets `GI_INFO_TYPE_FLAGS`.
- **Dependencies:** Base info type system.
- **Integration role:** Distinguishes flags from enum at info-type level while sharing enum-like data model.
- **Risks:** Low.
- **Study notes:** Behavioral APIs largely inherited/shared with enum info layer.

### `sources/desktop/glib/girepository/giflagsinfo.h`
- **Purpose:** Public type macros for `GIFlagsInfo`.
- **Important symbols/config:** `GI_TYPE_FLAGS_INFO`, cast/check macros.
- **Dependencies:** `gitypes.h`.
- **Integration role:** Type identity for flags introspection nodes.
- **Risks:** Low.
- **Study notes:** No dedicated accessor API beyond enum-style accessors.

### `sources/desktop/glib/girepository/gifunctioninfo.c`
- **Purpose:** Function/method metadata and invoke wrapper over callable invocation.
- **Important symbols/config:** `gi_base_info_find_method()` linear lookup helper; `gi_function_info_get_symbol/flags/property/vfunc`; `gi_invoke_error_quark`; `gi_function_info_invoke()`.
- **Dependencies:** Function blobs, container object/interface APIs, typelib symbol resolution.
- **Integration role:** User-facing entry for invoking exported symbols described by typelib.
- **Risks:** Requires symbol availability in linked/loaded modules; flag interpretation drives method/constructor semantics; linear method lookup is O(n).
- **Study notes:** `invoke()` delegates marshaling to `gi_callable_info_invoke()` after resolving symbol pointer.

### `sources/desktop/glib/girepository/gifunctioninfo.h`
- **Purpose:** Public function info API + invoke error enum/quark.
- **Important symbols/config:** flags/symbol/property/vfunc/invoke prototypes; `GIInvokeError` values.
- **Dependencies:** `gitypes.h`.
- **Integration role:** Defines callable-by-symbol API contract and error surface.
- **Risks:** Consumers must map invoke argument arrays precisely to introspected signature.
- **Study notes:** Error taxonomy is small: failed, symbol not found, argument mismatch.

### `sources/desktop/glib/girepository/giinterfaceinfo.c`
- **Purpose:** Accessors for interface metadata: prerequisites, properties, methods, signals, vfuncs, constants, iface struct.
- **Important symbols/config:** `get_n_*`/`get_*` families plus `find_method/signal/vfunc`; offset calculations account for prerequisite table alignment (`+ (n_prereq % 2u)` padding).
- **Dependencies:** `InterfaceBlob`, header size fields, base info constructors and cross-entry resolution.
- **Integration role:** Main traversal API for interface declarations in typelib.
- **Risks:** Dense manual offset math is error-prone; search helpers are mostly linear scans.
- **Study notes:** Prerequisites returned as generic `GIBaseInfo*` because entries may be external/unresolved.

### `sources/desktop/glib/girepository/giinterfaceinfo.h`
- **Purpose:** Public interface info API declarations.
- **Important symbols/config:** prerequisite/property/method/signal/vfunc/constant/iface-struct accessors and finders.
- **Dependencies:** `gitypes.h`.
- **Integration role:** Binding-facing interface graph/navigation surface.
- **Risks:** Caller must unref every returned full-transfer info.
- **Study notes:** Find APIs are convenience wrappers around iterative scans.

### `sources/desktop/glib/girepository/ginvoke.c`
- **Purpose:** Generic closure marshalling between `GValue` and libffi call ABI.
- **Important symbols/config:** `value_to_ffi_type()`, `g_value_to_ffi_return_type()`, `g_value_from_ffi_value()`, `gi_cclosure_marshal_generic()`.
- **Dependencies:** GLib `GValue`, GClosure (`GCClosure`), libffi types/calls, `GIArgument`.
- **Integration role:** Runtime bridge for invoking closures/callbacks with dynamic type conversion.
- **Risks:** Fundamental-type-only coverage; unsupported types degrade to warnings/null pointers; ABI correctness depends on exact mapping tables.
- **Study notes:** Handles swapped closure data (`G_CCLOSURE_SWAP_DATA`) and special return-value storage cases.

### `sources/desktop/glib/girepository/giobjectinfo.c`
- **Purpose:** Rich object-type introspection: inheritance, interfaces, fields/properties/methods/signals/vfuncs/constants, class struct, and fundamental-type helper symbols.
- **Important symbols/config:** Many `get_n_*`/`get_*` APIs, `find_*` APIs (with interface search variants), `object_get_signal_offset()`, `_get_func()` parent-chain symbol resolver, ref/unref/value conversion function name/pointer getters.
- **Dependencies:** `ObjectBlob`, header size tables, interface/object helpers, typelib symbol resolution.
- **Integration role:** Central metadata API for GObject-like types consumed by bindings and invocation paths.
- **Risks:** Extensive offset arithmetic and mixed embedded callback sizing; linear searches; parent/interface traversal ownership handling is subtle; code readability issue in `find_method` offset expression (`+ + blob->n_field_callbacks`) could hide mistakes.
- **Study notes:** `_get_func()` intentionally searches top-down through parent chain to inherit ref/unref/value hooks for fundamental descendants.

### `sources/desktop/glib/girepository/giobjectinfo.h`
- **Purpose:** Public object info API declarations, including function-pointer typedefs for ref/unref and value conversion hooks.
- **Important symbols/config:** Object metadata accessors, finders with declarer out-param, hook name/pointer getters.
- **Dependencies:** `gitypes.h`, `GValue`.
- **Integration role:** Primary object graph API for consumers of GIRepository.
- **Risks:** Hook pointers may be `NULL`; callers must validate before invocation.
- **Study notes:** Distinguishes metadata names from resolved function pointers.

### `sources/desktop/glib/girepository/gipropertyinfo.c`
- **Purpose:** Property metadata accessors and linkage to accessor methods.
- **Important symbols/config:** `gi_property_info_get_flags/type_info/ownership_transfer/getter/setter`; sentinel `ACCESSOR_SENTINEL` handling.
- **Dependencies:** `PropertyBlob`, object/interface method lookup APIs.
- **Integration role:** Connects typed property metadata with callable getter/setter metadata.
- **Risks:** Getter/setter presence gated by both flags and sentinel index; container type assumptions (object/interface) must hold.
- **Study notes:** Transfer semantics separated from readability/writability flags.

### `sources/desktop/glib/girepository/gipropertyinfo.h`
- **Purpose:** Public property info API declarations.
- **Important symbols/config:** Macros and prototypes for flags, type, ownership, getter/setter.
- **Dependencies:** `gitypes.h`.
- **Integration role:** Stable property introspection API for bindings.
- **Risks:** Returned getter/setter may legitimately be `NULL` even for properties.
- **Study notes:** Mirrors runtime logic in `gipropertyinfo.c` closely.

### `sources/desktop/glib/girepository/giregisteredtypeinfo.c`
- **Purpose:** APIs for GI nodes that map to a `GType`: type name/init symbol lookup, runtime `GType` resolution, boxed-type detection.
- **Important symbols/config:** `get_type_name()`, `get_type_init_function_name()`, `get_g_type()` (including `"intern"` special-case), `is_boxed()`.
- **Dependencies:** `RegisteredTypeBlob`, struct/union blob flags, typelib symbol resolver.
- **Integration role:** Critical bridge from static typelib metadata to runtime registered type system.
- **Risks:** `get_g_type()` depends on loadable symbol availability and correct init symbol; boxed detection relies on blob type/unregistered flags.
- **Study notes:** `is_boxed()` intentionally excludes class/interface-associated gtype structs and unsupported “boxed other” categories.

### `sources/desktop/glib/girepository/giregisteredtypeinfo.h`
- **Purpose:** Public registered-type API declarations.
- **Important symbols/config:** Type macros and prototypes for name/init/gtype/boxed queries.
- **Dependencies:** GObject + `gitypes.h`.
- **Integration role:** Binding entry point to resolve `GType` identity from GI metadata.
- **Risks:** Runtime `GType` resolution can fail (`G_TYPE_NONE`) and must be handled by callers.
- **Study notes:** API is foundational for dispatching subtype-specific logic in bindings/tooling.

