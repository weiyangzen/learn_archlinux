# Research: sources/virtualization-containers/qemu/rust/migration/src/migratable.rs

Source group: `group-036603-0ee2a3b65590`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/rust/migration/src/lib.rs`
- Purpose: crate entrypoint that defines public API surface for Rust-side QEMU migration helpers.
- Important symbols/configuration: re-exports `migration_sys` as `bindings`, re-exports derive macro `qemu_macros::ToMigrationState`, exposes `migratable`, `vmstate`, and a prelude module; `#[rustfmt::skip]` keeps one-item-per-use layout for prelude readability.
- Dependencies: `migration_sys` (FFI bindings), `qemu_macros` (proc macro), internal modules.
- Integration role: acts as the stable import hub for downstream device/model crates (`use migration::prelude::*` style).
- Risks: API break risk is concentrated here because re-export changes alter downstream paths.
- Study notes: this file is minimal by design; real behavior lives in `migratable.rs` and `vmstate.rs`.

## `sources/virtualization-containers/qemu/rust/migration/src/migratable.rs`
- Purpose: defines migration-state conversion traits and `Migratable<T>` wrapper that bridges Rust interior-mutability patterns to QEMU C vmstate callbacks.
- Important symbols/configuration: `ToMigrationState` (snapshot + mutable restore), `ToMigrationStateShared` (restore via shared ref), blanket impls for primitives/arrays/`Mutex`/`BqlRefCell`/`Arc`, special `util::timer::Timer` mapping to `i64`, `Migratable<T>` lifecycle hooks `pre_save/post_save/pre_load/post_load`, static `VMSD` via `VMStateDescriptionBuilder`.
- Dependencies: `bql` (`BqlCell`, `BqlRefCell` + BQL discipline), `common::Zeroable`, FFI `bindings::VMStateField`, macros `vmstate_of!` and `vmstate_fields_ref!`, trait `VMState`, error `InvalidError`.
- Integration role: provides the canonical pattern for device runtime state that cannot be directly serialized by C vmstate (locks/refcells/shared ownership) while still fitting QEMU migration callback model.
- Risks: uses raw pointer ownership handoff (`Box::into_raw`/`from_raw`) and null sentinel; correctness depends on exact callback sequencing and no double invocation. Multiple `unwrap()` on locks can panic on poisoning. `version_id` is currently mostly pass-through, so versioned schema migrations rely on implementers.
- Study notes: key mental model is two-state mode: runtime object always live, temporary heap-allocated migrated snapshot only live during save/load callbacks.

## `sources/virtualization-containers/qemu/rust/migration/src/prelude.rs`
- Purpose: curated blanket-import surface for common migration tasks.
- Important symbols/configuration: re-exports `VMState`, `VMStateDescription`, `VMStateDescriptionBuilder`, `Migratable`, `ToMigrationState`, and macro helpers (`impl_vmstate_*`, `vmstate_*`).
- Dependencies: thin re-export layer over `vmstate` and `migratable`.
- Integration role: reduces import boilerplate in device crates and nudges users toward supported macro/trait paths.
- Risks: prelude drift can create inconsistent coding style if key items are omitted or renamed.
- Study notes: no runtime logic; purely ergonomics/API discoverability.

## `sources/virtualization-containers/qemu/rust/migration/src/vmstate.rs`
- Purpose: core type-safe Rust framework for constructing QEMU `VMStateDescription`/`VMStateField` metadata and callback wiring, plus compatibility macros mirroring C vmstate macros.
- Important symbols/configuration: unsafe trait `VMState` (`BASE`, `VARRAY_FLAG`), macros `vmstate_of!`, `vmstate_fields!`, `vmstate_subsections!`, `vmstate_validate!`, impl helpers (`impl_vmstate_forward`, `impl_vmstate_transparent`, `impl_vmstate_bitsized`, `impl_vmstate_struct`, pointer/array/scalar impls), `VMStateDescriptionBuilder<T>` fluent const builder, callback trampolines converting Rust results to negative errno, `InvalidError`.
- Dependencies: `migration_sys` bindings (flags/info structs), `common` (`FnCall`, errno conversion, `Zeroable`), `bilge` (bitsized support), `util::timer::Timer`, std FFI primitives.
- Integration role: this is the foundational contract layer that all migratable Rust device state depends on; it maps Rust type info and closures to C ABI structures QEMU migration engine consumes.
- Risks: extensive `unsafe` and FFI pointer casting; trait impl correctness is critical because metadata is consumed by C introspection. Const-time panics enforce terminators and required fields but can fail at compile time with opaque errors. Callback `version_id` conversion assumes `c_int -> u8` fits.
- Study notes: split thinking into three layers: type metadata (`VMState`), declaration macros (field/subsection composition), and runtime callback bridge (`VMStateDescriptionBuilder` + trampolines).

