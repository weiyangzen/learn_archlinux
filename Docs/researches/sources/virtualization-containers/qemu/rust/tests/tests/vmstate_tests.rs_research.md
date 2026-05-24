# Research: sources/virtualization-containers/qemu/rust/tests/tests/vmstate_tests.rs

Source group: `group-036611-209a419a8726`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/rust/tests/tests/vmstate_tests.rs`

**Purpose**
- Validates Rust `vmstate_*` macro expansion against expected QEMU C `VMSTATE_*` semantics.
- Asserts generated `VMStateField` metadata (name, offsets, flags, `info`, `vmsd`, version gating, terminator handling) for multiple patterns: scalar, unused buffers, variable arrays, struct arrays, pointers, array-of-pointers, and validate callbacks.

**Important symbols / configuration**
- `FOO_ARRAY_MAX = 3`: shared fixed array bound used across all fixtures.
- Fixture structs: `FooA`, `FooB`, `FooC`, `FooD` model different VMSTATE macro families.
- Static descriptions: `VMSTATE_FOOA`, `VMSTATE_FOOB`, `VMSTATE_FOOC`, `VMSTATE_FOOD` built with `VMStateDescriptionBuilder`.
- Macros under test:
  - `vmstate_of!` with scalar, array, varray, multiply, wrapper, and version forms.
  - `vmstate_unused!` for skipped serialized bytes.
  - `vmstate_validate!` for `field_exists`/validation callbacks.
  - `impl_vmstate_struct!`, `impl_vmstate_forward!` for struct registration/forwarding.
- Terminator expectation: last `VMStateField` should be `VMStateFlags::VMS_END`.

**Dependencies**
- `migration` crate (`bindings`, `prelude`, `vmstate::VMStateField`) is the core dependency.
- `bql::prelude::*` for `BqlCell` wrapper behavior.
- `common::Opaque` for wrapped pointer-array forwarding case.
- Uses `unsafe` heavily for FFI-level inspection (`slice::from_raw_parts`, C strings, function pointers).

**Integration role**
- Acts as contract tests for Rust-side migration description generation, ensuring ABI/metadata compatibility with QEMU migration runtime conventions.
- Guards Rust wrappers around legacy C VMSTATE behavior (especially flags and callback wiring) before integration into save/restore paths.

**Risks / brittleness**
- Hard-coded byte offsets (for example in `FooA`/`FooB`) are layout-sensitive and can fail if struct layout assumptions or target ABI change.
- Some tests are architecture-aware (`PTR_SIZE`), but others assume concrete offsets that may be 64-bit specific.
- Manual `from_raw_parts(..., N)` lengths must stay aligned with generated field count; mismatch would be unsafe.
- Comment/name mismatch exists (`test_vmstate_uint16` checks `int8` `elem` metadata), which can mislead future maintainers.
- Validation tests currently only check callback truthiness, not migration-side behavioral consequences.

**Study notes**
- Read this as a mapping table from C VMSTATE macro families to Rust macro forms.
- Focus on `flags` combinations (`VMS_STRUCT`, `VMS_POINTER`, `VMS_VARRAY_*`, `VMS_ARRAY_OF_POINTER`, `VMS_MUST_EXIST`) to understand serialization behavior.
- `field_exists` is the key hook for validation/gating, demonstrated both with free functions and methods.
- Wrapper types (`BqlCell`, `Opaque`) are explicitly tested to confirm macro support beyond plain fields.

