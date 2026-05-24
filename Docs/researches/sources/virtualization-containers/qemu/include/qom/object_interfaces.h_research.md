# Research: sources/virtualization-containers/qemu/include/qom/object_interfaces.h

Source group: `group-036451-f76b9651410e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/qom/compat-properties.h`

- **Purpose**: Declares the QOM global compatibility-property mechanism used to apply machine/accelerator-wide property overrides to device objects at initialization time.
- **Important symbols / configuration**:
  - `GlobalProperty { driver, property, value, used, optional }`: declarative rule for setting a property on matching device type(s).
  - `object_set_machine_compat_props()` and `object_set_accelerator_compat_props()`: install compat property arrays into global state.
  - `object_register_sugar_prop()`: helper for registering a single compat-style property.
  - `object_apply_compat_props()` and `object_apply_global_props()`: apply properties to an `Object`; `object_apply_global_props()` reports via `Error **`.
  - Semantics note in header: failures are fatal for non-hotplugged devices when applying non-optional globals.
- **Dependencies**: Uses QOM `Object`, GLib `GPtrArray`, and QEMU `Error`.
- **Integration role**: Bridge between versioned machine/accelerator policy and per-device QOM property state, central to migration/backward-compat behavior.
- **Risks / sharp edges**:
  - Mis-typed `driver/property/value` strings silently break intent unless validated.
  - `optional=true` can mask regressions when properties disappear/rename.
  - Fatal error behavior for non-hotplugged devices can turn compat drift into boot-time failure.
- **Study notes**:
  - Trace where compat arrays are constructed per machine version.
  - Verify when `used` is marked and how unused globals are reported/logged.

## `sources/virtualization-containers/qemu/include/qom/object.h`

- **Purpose**: Core public API for QEMU Object Model (QOM): type registration, class/object casting, lifecycle, property system, object tree traversal/resolution, and link/child composition.
- **Important symbols / configuration**:
  - **Core structs**: `Object`, `ObjectClass`, `TypeInfo`, `ObjectProperty`, `InterfaceClass`, `InterfaceInfo`.
  - **Type macros**: `OBJECT_DECLARE_*`, `OBJECT_DEFINE_*`, `DEFINE_TYPES`, `OBJECT_CHECK`, `OBJECT_CLASS_CHECK`, `INTERFACE_CHECK`.
  - **Lifecycle APIs**: `object_new*`, `object_initialize*`, `object_ref/unref`, finalize hooks via `TypeInfo`.
  - **Class/type registry**: `type_register_static(_array)`, `object_class_by_name`, module-aware `module_object_class_by_name`.
  - **Property APIs**:
    - Generic add/find/get/set/iter (`object_property_*`, `object_class_property_*`).
    - Typed helpers (`_str`, `_bool`, `_int`, `_uint`, `_enum`, `_tm`, `_qobject` wrappers in another header).
    - Link/child modeling (`object_property_add_child`, `object_property_add_link`, flags like `OBJ_PROP_LINK_STRONG`).
  - **Path/object graph**: `object_get_root`, `/objects` and internal roots, `object_resolve_path*`, canonical path helpers.
- **Dependencies**:
  - QAPI/QObject/Visitor types (`QDict`, `QEnumLookup`, `QObject`, `Visitor`).
  - GLib containers/iterators (`GHashTable`, `GSList`, `GHashTableIter`).
  - QEMU module/type-init infra (`qemu/module.h`).
- **Integration role**: Foundational contract used by nearly every device/backend/subsystem; enables introspection, CLI/QMP object creation, property plumbing, and runtime polymorphism.
- **Risks / sharp edges**:
  - Reference ownership is subtle, especially links (`OBJ_PROP_LINK_STRONG`) and alias target lifetime requirements.
  - Path resolution ambiguity (`object_resolve_path`) can produce non-deterministic failures if tree naming is not disciplined.
  - Iteration constraints: mutating property/child sets during iterators is forbidden.
  - Cast assertions can abort under debug settings if wrong QOM types are passed.
  - `TypeInfo` lifetime assumptions: static storage expected for registered metadata/strings.
- **Study notes**:
  - Map a concrete device’s `OBJECT_DECLARE_*` + `OBJECT_DEFINE_*` flow to `TypeInfo`.
  - Follow object creation path with props (`object_new_with_props` → `user-creatable` completion if applicable).
  - Review how class properties vs instance properties are merged during iteration.

## `sources/virtualization-containers/qemu/include/qom/object_interfaces.h`

- **Purpose**: Declares the `TYPE_USER_CREATABLE` interface and helper APIs for creating/deleting QOM objects from CLI/QMP style inputs (`-object`, `object-add`).
- **Important symbols / configuration**:
  - `TYPE_USER_CREATABLE`, `UserCreatableClass`, `UserCreatable`.
  - Interface callbacks:
    - `complete(UserCreatable*, Error**)`: second-stage init after properties are set.
    - `can_be_deleted(UserCreatable*)`: veto-safe deletion check.
  - Wrapper functions: `user_creatable_complete()`, `user_creatable_can_be_deleted()`.
  - Creation/parsing APIs: `user_creatable_add_type`, `user_creatable_add_qapi`, `user_creatable_parse_str`, `user_creatable_add_from_str`, `user_creatable_process_cmdline`.
  - Help/cleanup/deletion: `user_creatable_print_help`, `user_creatable_del`, `user_creatable_cleanup`.
- **Dependencies**: QOM base (`qom/object.h`), generated QAPI types (`ObjectOptions`), visitor infra, options parsing (`QemuOpts` in declarations).
- **Integration role**: Main boundary between user-facing object specification (CLI/QMP/QAPI) and internal QOM instantiation lifecycle.
- **Risks / sharp edges**:
  - Objects created outside standard add paths must manually call completion wrapper when required.
  - Deletion safety depends on interface implementation correctness (`can_be_deleted`).
  - `process_cmdline` exits on failure/help; unsuitable outside startup parse context.
- **Study notes**:
  - Compare behavior of `*_add_type` vs `*_add_qapi` vs `*_add_from_str` to understand normalization path.
  - Check where help short-circuiting is handled to avoid accidental object creation.

## `sources/virtualization-containers/qemu/include/qom/qom-qobject.h`

- **Purpose**: Thin bridge for QOM properties to/from generic `QObject` values.
- **Important symbols / configuration**:
  - `object_property_get_qobject(Object*, const char*, Error**)`.
  - `object_property_set_qobject(Object*, const char*, QObject*, Error**)`.
- **Dependencies**: QOM `Object`, QAPI `QObject`, `Error`.
- **Integration role**: Enables generic QAPI/visitor-style tooling to interact with QOM properties without fixed scalar helper APIs.
- **Risks / sharp edges**:
  - Runtime type mismatches deferred to property conversion/validation paths.
  - Ownership/lifetime of returned or passed `QObject` must follow implementation contracts in corresponding `.c`.
- **Study notes**:
  - Inspect implementation for refcount/ownership semantics of returned `QObject`.
  - Cross-check with typed property APIs to decide when generic `QObject` path is preferable.

