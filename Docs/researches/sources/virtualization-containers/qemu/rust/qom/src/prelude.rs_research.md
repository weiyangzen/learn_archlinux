# Research: sources/virtualization-containers/qemu/rust/qom/src/prelude.rs

Source group: `group-036607-3242ddee4348`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/rust/qom/src/lib.rs`
- **Purpose**: Crate entrypoint for Rust QOM bindings; defines public surface and re-export strategy.
- **Important symbols/configuration**:
  - `pub use qemu_macros::Object;` re-exports derive/proc-macro used by downstream QOM types.
  - `pub use qom_sys as bindings;` exposes low-level FFI bindings under a stable crate-local name.
  - `#[rustfmt::skip] pub mod prelude;` intentionally preserves one-item-per-line prelude exports.
  - `mod qom; pub use qom::*;` makes `qom.rs` the primary API body.
- **Dependencies**: `qemu_macros`, `qom_sys`, internal `prelude` and `qom`.
- **Integration role**: Thin facade layer so callers import from one crate (`qom`) while still reaching both high-level traits and low-level bindings.
- **Risks**:
  - Heavy wildcard re-export (`pub use qom::*`) can make API growth broad and harder to audit for breakage.
- **Study notes**:
  - Start here to map the crate’s intended public API boundaries before diving into implementation details.

### `sources/virtualization-containers/qemu/rust/qom/src/prelude.rs`
- **Purpose**: Curated blanket-import module for common QOM traits/types/macros.
- **Important symbols/configuration**:
  - Re-exports core traits: `ObjectType`, `ObjectImpl`, `IsA`, `ObjectCast`, `ObjectMethods`, `ObjectClassMethods`, etc.
  - Re-exports lifecycle/layout helpers: `ParentField`, `ParentInit`, `Owned`.
  - Re-exports macro `qom_isa`.
- **Dependencies**: All exports sourced from `crate::qom`.
- **Integration role**: Ergonomic import path (`use qom::prelude::*`) for device/object implementations, reducing repetitive per-file imports.
- **Risks**:
  - Prelude imports can obscure which traits power which methods, making trait-resolution/debugging harder in complex generic code.
- **Study notes**:
  - Useful checklist of the “blessed” API set; compare against `qom.rs` to separate core primitives from optional internals.

### `sources/virtualization-containers/qemu/rust/qom/src/qom.rs`
- **Purpose**: Main safe-ish Rust abstraction over QEMU Object Model (QOM): type registration, inheritance/casting, lifecycle hooks, class/instance method plumbing, and refcounted ownership.
- **Important symbols/configuration**:
  - **Core type system**:
    - `unsafe trait ObjectType`: base contract for QOM-mapped Rust structs (`Class`, `TYPE_NAME`, object pointer conversion).
    - `unsafe trait IsA<P>` + `qom_isa!`: compile-time inheritance/upcast declarations based on struct prefix layout.
    - `unsafe trait InterfaceType`: class-side interface/vtable casting via `object_class_dynamic_cast`.
  - **Lifecycle/init mechanics**:
    - `ParentField<T>`: `ManuallyDrop` wrapper enforcing parent drop ordering expectations with QOM deinit.
    - `ParentInit<'init, T>`: generativity-style token to restrict parent-init access lifetime and prevent escape.
    - FFI trampolines: `rust_instance_init`, `rust_instance_post_init`, `rust_class_init`, `drop_object`, `rust_unparent_fn`.
    - `trait ObjectImpl`: Rust-defined QOM class contract, including `TYPE_INFO` static construction and optional hooks (`INSTANCE_INIT`, `CLASS_BASE_INIT`, `UNPARENT`, etc.).
  - **Casting and method dispatch**:
    - `ObjectDeref`, `ObjectCast` provide typed pointer conversion, `upcast`, `downcast`, `dynamic_cast`, `unsafe_cast`.
    - `ObjectMethods` / `ObjectClassMethods` provide inherited object APIs (`typename`, `get_class`, `new`).
  - **Ownership model**:
    - `Owned<T>`: QOM refcounted smart pointer (clone = `object_ref`, drop = `object_unref`).
    - Drop path asserts `bql::is_locked()`; creation via `ObjectClassMethods::new()` also asserts BQL.
  - **Exports/config**:
    - Re-exports `type_register_static`, `ObjectClass`.
    - Uses migration helper macros `impl_vmstate_pointer` / `impl_vmstate_transparent`.
- **Dependencies**:
  - FFI: `crate::bindings` (`object_new`, casts, ref/unref, `TypeInfo`, `ObjectClass`).
  - Internal/common infra: `common::Opaque`, `common::Wrapper` derive, `migration` macros, `bql`.
  - Std: pointer/lifetime primitives (`NonNull`, `MaybeUninit`, `PhantomData`, `ManuallyDrop`).
- **Integration role**:
  - Central bridge between QEMU C object system and Rust implementations.
  - Enables Rust device/object types to register with QOM while preserving C ABI expectations.
  - Provides shared traits that allow parent method inheritance and runtime dynamic casts across the object graph.
- **Risks**:
  - **Layout soundness is manual**: many guarantees depend on `#[repr(C)]` + “first field is parent” invariants; violations become UB.
  - **Unsafe trait contracts are critical**: incorrect `IsA`, `ObjectType`, or `ObjectImpl` impls can invalidate all safety assumptions.
  - **Initialization hazards**: `ParentInit` docs explicitly warn subclass fields may be uninitialized during parent interactions.
  - **Concurrency/locking correctness**: `Owned<T>::drop()` and `new()` require BQL lock; misuse can panic or race with QEMU expectations.
  - **Runtime cast failures**: dynamic/interface casts can return null; code panics in `InterfaceType::cast` if interface not present.
- **Study notes**:
  - Trace `ObjectImpl::TYPE_INFO` field-by-field against QEMU C `TypeInfo` usage to understand exact registration behavior.
  - Review call sites of `qom_isa!` and `ParentField` in concrete device types for real layout patterns.
  - Inspect `qemu_macros::Object` derive expansion to see how much unsafe boilerplate is auto-generated vs user-authored.

