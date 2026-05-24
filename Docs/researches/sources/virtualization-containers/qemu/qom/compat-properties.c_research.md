# Research: sources/virtualization-containers/qemu/qom/compat-properties.c

Source group: `group-036573-55904255a239`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/qom/compat-properties.c`
- **Purpose:** Maintains and applies global compatibility/default properties to QOM objects from three ordered sources: accelerator defaults, machine defaults, and legacy/sugar options.
- **Important symbols/config:**  
  - `static GPtrArray *object_compat_props[3]` defines precedence slots.  
  - `object_register_sugar_prop()` appends legacy/syntactic-sugar globals into slot `2`.  
  - `object_set_machine_compat_props()` and `object_set_accelerator_compat_props()` are one-shot setters (`assert` guarded).  
  - `object_apply_compat_props()` applies slots in order; later slots override earlier behavior.
- **Dependencies:** `qom/compat-properties.h`, `qom/qom-qobject.h`, `hw/core/qdev.h`, QAPI error helpers (`error_fatal`, `error_abort`).
- **Integration role:** Bridge between command-line compatibility knobs and runtime property application during object setup.
- **Risks:**  
  - One-shot init enforced by `assert`; repeated init aborts.  
  - Slot `2` uses `error_fatal` (hard-fail), others use `error_abort`; inconsistent policy is intentional but sharp.  
  - Global mutable state; ordering bugs can alter effective defaults.
- **Study notes:** Track call sites of `object_apply_compat_props()` and lifecycle of `GlobalProperty.used` to understand reporting/validation.

## `sources/virtualization-containers/qemu/qom/container.c`
- **Purpose:** Defines a minimal `TYPE_CONTAINER` QOM type used as a structural parent for object trees.
- **Important symbols/config:**  
  - `container_info` (`.name = TYPE_CONTAINER`, parent `TYPE_OBJECT`).  
  - `object_property_add_new_container()` creates a new container child and returns it.
- **Dependencies:** `qom/object.h`, module init (`qemu/module.h`, `type_init`).
- **Integration role:** Used by root/internal object hierarchy creation (notably in `object.c`) to group subsystems.
- **Risks:** Very low; primarily lifecycle semantics via child property ownership/refcount.
- **Study notes:** Compare with `object_root_initialize()` to see canonical container usage.

## `sources/virtualization-containers/qemu/qom/meson.build`
- **Purpose:** Build wiring for QOM sources.
- **Important symbols/config:**  
  - Core `qom_ss` includes `container.c`, `object.c`, `object_interfaces.c`, `qom-qobject.c`.  
  - `compat-properties.c` is gated by `if have_system`.  
  - QMP/HMP command files go to `qmp_ss` / `system_ss`.
- **Dependencies:** Meson targets `qom_ss`, `qmp_ss`, `system_ss`, generated headers `genh`.
- **Integration role:** Encodes feature split between system builds and broader QOM core.
- **Risks:** Mis-gating `compat-properties.c` can break system-only compatibility handling.
- **Study notes:** Verify `have_system` meaning in parent Meson context when porting or slimming builds.

## `sources/virtualization-containers/qemu/qom/object.c`
- **Purpose:** Core implementation of QEMU Object Model (type registry, class/object initialization, property system, object graph/path resolution, refcount lifecycle).
- **Important symbols/config:**  
  - Type system internals: `TypeImpl`, `InterfaceImpl`, `type_table`, `type_register_*`, `type_initialize()`.  
  - Object lifecycle: `object_initialize_with_type()`, `object_new*()`, `object_ref()/object_unref()`, `object_finalize()`.  
  - Casting: `object_dynamic_cast*()`, `object_class_dynamic_cast*()`, interface-aware ambiguity handling.  
  - Property framework: add/find/iter/set/get helpers for generic, string/bool/enum/tm, integer pointer-backed, alias, child, link properties.  
  - Path/tree APIs: root containers, `object_get_root()`, `object_resolve_path*()`, canonical path builders.  
  - Globals/compat glue: `object_apply_global_props()`.
- **Dependencies:** Heavy use of GLib containers, QAPI visitors, QObject wrappers, module loading hooks (`module_load_qom`), error/reporting/tracing infra.
- **Integration role:** Central runtime substrate for devices, backends, monitor/QMP introspection, and dynamic object creation across QEMU.
- **Risks:**  
  - Global mutable registry (`type_table`, `enumerating_types`) with ordering constraints.  
  - Many `assert`/`abort` paths for invariant violations (bad type names, missing parent/interface).  
  - Complex ownership semantics around child/link properties and strong links.  
  - Partial-path resolution can be ambiguous; callers must handle ambiguity correctly.
- **Study notes:**  
  - Follow init chain order: parent class copy -> interface materialization -> class base init -> class init -> instance init/post-init.  
  - Trace object graph safety via `object_property_del_all()` and child release hooks.  
  - Review `object_class_dynamic_cast()` interface ambiguity logic; subtle for multiple interface inheritance.

## `sources/virtualization-containers/qemu/qom/object_interfaces.c`
- **Purpose:** Implements `UserCreatable` interface utilities: parse/create/delete user-creatable QOM objects from CLI/QAPI/QMP-compatible inputs and print help/type options.
- **Important symbols/config:**  
  - Interface ops: `user_creatable_complete()`, `user_creatable_can_be_deleted()`.  
  - Creation paths: `user_creatable_add_type()`, `user_creatable_add_qapi()`, `user_creatable_add_from_str()`.  
  - Parsing/help: `user_creatable_parse_str()`, `object_property_help()`, `type_print_class_properties()`.  
  - Deletion/cleanup: `user_creatable_del()`, `user_creatable_cleanup()`.  
  - Registration: `TYPE_USER_CREATABLE` as interface type.
- **Dependencies:** QDict/QObject visitors, keyval/json parsing, id validation (`id_wellformed`), QEMU opts/config plumbing.
- **Integration role:** User-facing bridge from `-object`, monitor/QMP object add/del commands to QOM construction and property population.
- **Risks:**  
  - Input parsing differences (`from_json` vs keyval visitor) can change type coercion behavior.  
  - On failure paths, correctness depends on cleanup ordering (`object_property_del`, `object_unref`).  
  - ID validity and uniqueness rely on external checks/container insert behavior.
- **Study notes:** Examine how property application is visitor-driven (`object_set_properties_from_qdict`) to understand schema-driven validation.

## `sources/virtualization-containers/qemu/qom/qom-hmp-cmds.c`
- **Purpose:** Human Monitor Protocol commands for QOM inspection/mutation and object management.
- **Important symbols/config:**  
  - Property commands: `hmp_qom_list`, `hmp_qom_set`, `hmp_qom_get`.  
  - Tree introspection: `hmp_info_qom_tree` with recursive `print_qom_composition()`.  
  - Object lifecycle commands: `hmp_object_add`, `hmp_object_del`.  
  - Completion hooks: `object_add_completion`, `object_del_completion`.
- **Dependencies:** Monitor/HMP APIs, QMP command wrappers (`qmp_qom_*`), QOM core/object interfaces.
- **Integration role:** Operator tooling layer over QOM/QMP primitives.
- **Risks:**  
  - `hmp_qom_set` non-JSON path uses string parse semantics; JSON path uses QMP typed semantics.  
  - Ambiguous path handling in tree command is explicit warning/abort for action.
- **Study notes:** Compare HMP behavior with direct QMP commands to understand user-visible type handling differences.

## `sources/virtualization-containers/qemu/qom/qom-qmp-cmds.c`
- **Purpose:** QMP command implementations for QOM/property introspection, mutation, type listing, and object add/del.
- **Important symbols/config:**  
  - Resolver helper: `qom_resolve_path()` with explicit ambiguity/device-not-found errors.  
  - List/get/set APIs: `qmp_qom_list`, `qmp_qom_list_get`, `qmp_qom_set`, `qmp_qom_get`.  
  - Type/class introspection: `qmp_qom_list_types`, `qmp_qom_list_properties`, `qmp_device_list_properties`.  
  - Object management passthrough: `qmp_object_add`, `qmp_object_del`.
- **Dependencies:** QAPI-generated types/lists, QOM core, module loading (`module_load_qom_all()`), device typing.
- **Integration role:** Machine-facing management surface (automation/orchestration) for QOM state.
- **Risks:**  
  - Some list builders prepend; output order may be reverse/insertion-dependent.  
  - Property collection may include inherited/runtime properties; consumers should not assume stable ordering.  
  - `qmp_device_list_properties` filters specific properties by name, potentially fragile if conventions shift.
- **Study notes:** Check QAPI schema expectations for these commands to map error classes and payload shape.

## `sources/virtualization-containers/qemu/qom/qom-qobject.c`
- **Purpose:** Thin adapters between QOM property accessors and QObject/visitor representation.
- **Important symbols/config:**  
  - `object_property_set_qobject()` wraps input visitor.  
  - `object_property_get_qobject()` wraps output visitor + `visit_complete`.
- **Dependencies:** QAPI visitors, QObject types, QOM object/property API.
- **Integration role:** Shared conversion glue used by QMP/HMP/object interface layers.
- **Risks:** Minimal; correctness depends on visitor/property callbacks.
- **Study notes:** Useful entry point when tracing type conversion bugs between textual/JSON and internal property types.

## `sources/virtualization-containers/qemu/qom/trace-events`
- **Purpose:** Declares tracepoints for QOM cast assertions.
- **Important symbols/config:**  
  - `object_dynamic_cast_assert(...)`  
  - `object_class_dynamic_cast_assert(...)`
- **Dependencies:** QEMU tracing generation pipeline; consumed in `object.c`.
- **Integration role:** Debug observability for cast checks and failures.
- **Risks:** None functionally; trace volume could be high in debug scenarios.
- **Study notes:** Pair with `CONFIG_QOM_CAST_DEBUG` logic in `object.c` for full diagnostics path.

## `sources/virtualization-containers/qemu/qom/trace.h`
- **Purpose:** Includes generated trace header for QOM (`trace/trace-qom.h`).
- **Important symbols/config:** Single include bridge.
- **Dependencies:** Generated tracing artifacts from build system.
- **Integration role:** Compile-time hook enabling trace macro use in QOM sources.
- **Risks:** Build break if tracing generation/wiring is inconsistent.
- **Study notes:** Mostly infrastructural; key behavior is in `trace-events` + trace backend config.

