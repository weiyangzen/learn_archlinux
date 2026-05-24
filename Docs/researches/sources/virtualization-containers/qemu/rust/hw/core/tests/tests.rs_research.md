# Research: sources/virtualization-containers/qemu/rust/hw/core/tests/tests.rs

Source group: `group-036598-35c23a426354`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/rust/hw/core/tests/tests.rs`

**Purpose**
- Compile-time and runtime sanity tests for Rust-side QEMU object model/device macros and trait wiring.
- Verifies basic object lifecycle (`new`, `drop`, `clone`), type identity (`typename`), inheritance, and cast behavior across `Object`/`DeviceState`/custom types.
- Confirms VMState declaration path is valid for a device implementing migration-related metadata.

**Important symbols / configuration**
- `VMSTATE`: `VMStateDescription<DummyState>` built via `VMStateDescriptionBuilder`, marked `.unmigratable()`.
- `DummyState`:
  - `#[derive(qom::Object, hwcore::Device)]`
  - Property: `migrate_clock` with rename `"migrate-clk"` and default `true`.
  - Implements `ObjectType`, `ObjectImpl`, `ResettablePhasesImpl`, `DeviceImpl` with `VMSTATE`.
- `DummyChildState`:
  - Inherits `DummyState` via `ParentField<DummyState>`.
  - Implements `ObjectType`, `ObjectImpl`, `ResettablePhasesImpl`, `DeviceImpl`.
- Type relationship macros:
  - `qom_isa!(DummyState: Object, DeviceState);`
  - `qom_isa!(DummyChildState: Object, DeviceState, DummyState);`
- `init_qom()`:
  - One-time module init guarded by `BqlCell<bool>`.
  - Calls `bql::start_test()` and unsafe `module_call_init(MODULE_INIT_QOM)` once.

**Dependencies**
- Rust std: `CStr`, `addr_of`.
- QEMU Rust crates/preludes: `bql`, `hwcore`, `migration`, `qom`.
- FFI bindings: `util::bindings::{module_call_init, module_init_type}`.
- Relies on derive macros and trait contracts from QEMU Rust infrastructure.

**Integration role**
- Sits in test suite for `hw/core` Rust code path.
- Acts as a regression guard for procedural macro output, object registration, trait/class init chaining, and cast APIs.
- Exercises QOM bootstrap path required before object creation in tests.

**Risks / sharp edges**
- Uses unsafe operations:
  - Raw pointer dereference in `test_cast`.
  - `unsafe_cast` intentionally wrong type (used only for pointer equality check).
  - Unsafe module init FFI call.
- Global one-time init via `BqlCell` can hide ordering/concurrency assumptions in broader test execution.
- `VMSTATE` is `unmigratable`; tests compile path only, not migration correctness.

**Study notes**
- Good reference for minimal custom QOM device/object definitions in Rust, including parent class chaining (`class_init` forwarding).
- Demonstrates cast API semantics:
  - `upcast` to base trait/object.
  - `dynamic_cast` failure path.
  - `downcast` success path.
- Highlights required init sequence (`start_test` + QOM module init) before constructing QOM objects.

