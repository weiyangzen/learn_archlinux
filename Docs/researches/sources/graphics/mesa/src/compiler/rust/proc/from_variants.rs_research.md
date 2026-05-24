# Research: sources/graphics/mesa/src/compiler/rust/proc/from_variants.rs

Source group: `group-020882-61bd21372b40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/rust/proc/as_slice.rs`

**Purpose**
- Implements a derive helper (`derive_as_slice`) that generates `impl compiler::as_slice::AsSlice<T>` for structs/enums in Mesa’s Rust compiler code.
- Converts contiguous fields of a chosen element type into slice views, and generates parallel static attribute metadata.

**Important symbols / configuration**
- `derive_as_slice(input, slice_type, attr_name, attr_type)`: main macro entry.
- `count_type(ty, slice_type)`: recursively counts how many `slice_type` elements a field contributes (supports nested arrays).
- `expr_as_usize(expr)`: requires array lengths to be integer literals.
- `get_attr(field, attr_name)`: parses field-level marker attributes for metadata.
- Enforced invariants:
  - Struct must be `#[repr(C)]`.
  - Target-type fields must be consecutive.
  - `attr_name` is only valid on target-type fields.
  - Struct fields must be named.

**Dependencies**
- `proc_macro`, `proc_macro2`, `syn`, `quote`.
- Generated code depends on `compiler::as_slice::AsSlice` trait and `attr_type::DEFAULT`.

**Integration role**
- Acts as low-level codegen glue for IR/container types that need flat slice access plus per-element static attributes.
- Enum support delegates to inner variant payloads’ `AsSlice` implementations, enabling compositional behavior across wrapper enums.

**Risks / edge cases**
- Uses `unsafe` `from_raw_parts(_mut)`; correctness relies on strict layout assumptions and true field contiguity in memory.
- `#[repr(C)]` check is string-based and only accepts exact `"C"` token form.
- Array length parsing panics unless literal integer.
- Enum branch assumes tuple-like single payload variants in match arms (`Variant(x)`); unit/named variants may produce invalid generated patterns depending on actual derive usage.

**Study notes**
- Review `compiler::as_slice::AsSlice` trait definition to verify contract for `attrs()` length matching `as_slice()` length.
- Confirm callers only use structs/enums matching macro assumptions (especially enum variant shapes).
- Good candidate for compile-fail tests around malformed attributes, non-consecutive fields, and non-literal array lengths.

## `sources/graphics/mesa/src/compiler/rust/proc/from_variants.rs`

**Purpose**
- Implements derive helper to auto-generate `From<InnerType> for Enum` for enum variants.

**Important symbols / configuration**
- `derive_from_variants(input)`: parses enum and emits one `From` impl per eligible variant.
- Variant handling:
  - Rejects named-field variants (`panic!`).
  - Skips unit variants.
  - Requires exactly one unnamed field for supported variants (`assert!(len == 1)`).

**Dependencies**
- `proc_macro`, `proc_macro2`, `syn`, `quote`.

**Integration role**
- Reduces boilerplate when building IR/AST enums from concrete node types.
- Enables ergonomic `.into()` conversions into wrapper enums.

**Risks / edge cases**
- Silent no-op for non-enum input (returns empty token stream), which may hide misuse unless checked elsewhere.
- Hard panics/asserts during macro expansion for unsupported variant forms.
- No conflict detection if multiple variants share the same inner type (would cause duplicate `From<T>` impl errors in downstream compile).

**Study notes**
- Check enum definitions using this derive for duplicate inner types.
- Consider whether non-enum input should emit explicit compile error instead of empty output for clearer diagnostics.

## `sources/graphics/mesa/src/compiler/rust/proc/lib.rs`

**Purpose**
- Proc-macro crate module root wiring.
- Exposes macro implementation modules: `as_slice` and `from_variants`.

**Important symbols / configuration**
- `extern crate` declarations for `proc_macro`, `proc_macro2`, `quote`, `syn`.
- `#[macro_use] extern crate quote;` enables `quote!` in submodules.
- Public modules: `pub mod as_slice;`, `pub mod from_variants;`.

**Dependencies**
- Standard Rust proc-macro stack (`syn` parsing + `quote` token generation).

**Integration role**
- Entry aggregation point for the crate; downstream macro entry functions likely re-exported/used via this module structure.

**Risks / edge cases**
- Minimal logic here; main risk is macro ecosystem version coupling (`syn`/`quote` API compatibility).

**Study notes**
- Verify crate-level `#[proc_macro_derive(...)]` declarations are defined elsewhere in this crate/package (not shown in snippet), since this file only declares modules.

