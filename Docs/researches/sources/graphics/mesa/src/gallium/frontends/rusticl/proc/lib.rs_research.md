# Research: sources/graphics/mesa/src/gallium/frontends/rusticl/proc/lib.rs

Source group: `group-021206-3da434e50a92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/frontends/rusticl/proc/lib.rs`

### Purpose
Defines two Rust procedural attribute macros that auto-generate OpenCL C ABI entrypoint stubs from Rust-side implementations, then append the original item:
- `#[cl_entrypoint]` for regular OpenCL functions returning `CLResult<T>`.
- `#[cl_info_entrypoint]` for CLInfo-style query functions.

### Important symbols / behavior
- `cl_entrypoint(attr, item) -> TokenStream`
  - Parses the annotated function tokens to extract:
    - function name after `fn`
    - first parenthesized arg list
    - inner type of `CLResult<...>`
  - Extracts argument variable names by collecting identifiers before `:` and filtering out `"mut"`.
  - Generates `pub unsafe extern "C" fn {attr}(...)`.
  - Return-path split:
    - `CLResult<()>`: returns `cl_int` (`CL_SUCCESS` or error code).
    - `CLResult<PtrType>`: returns pointer/object type and writes status into trailing `errcode_ret: *mut cl_int`.
- `cl_info_entrypoint(attr, item) -> TokenStream`
  - Parses trait-impl-like tokens to extract:
    - target type after `for`
    - generic args inside `<...>` (first is `param_name` type; remaining become extra `argN`)
  - Chooses method name dynamically:
    - one generic arg: `get_info`
    - multiple: `get_info_obj`
  - Generates `pub unsafe extern "C" fn {attr}(input: {name}, ... ) -> cl_int` that forwards to trait method and maps `Ok`/`Err` to OpenCL status.

### Dependencies
- `proc_macro` APIs: `TokenStream`, `TokenTree::{Group, Ident, Punct}`, `Delimiter`.
- Generated code assumes availability of:
  - OpenCL symbols/types: `cl_int`, `CL_SUCCESS`
  - Rust-side result/type conventions: `CLResult`, `get_info`, `get_info_obj`
  - `std::ptr::null_mut`, `std::ffi::c_void`

### Integration role
- Central codegen layer for Rusticl frontend FFI exposure.
- Reduces repetitive handwritten `extern "C"` wrappers and standardizes OpenCL-style error handling and `errcode_ret` semantics.
- Keeps Rust internal logic in idiomatic `Result`-based functions while emitting C ABI-compatible entrypoints.

### Risks / fragility
- Token parsing is ad-hoc and syntax-sensitive:
  - relies on literal token patterns (`fn`, `CLResult`, `<...>`, `for`).
  - may break with more complex signatures, type aliases, or unusual formatting/tokenization.
- Uses `unwrap()`/`expect()` during macro expansion, causing hard compile-time failures on unexpected forms.
- `cl_entrypoint` assumes object-returning APIs place `errcode_ret` last and uses null pointer on error; mismatches could cause ABI/semantic bugs.
- Arg-name extraction treats identifiers structurally and strips `"mut"` by string comparison; edge cases in patterns/destructuring are likely unsupported.

### Study notes
- This file is pure compile-time metaprogramming: runtime behavior is in generated wrappers, not here directly.
- To understand actual ABI surface, inspect macro call sites and expanded code (`cargo expand`) in Rusticl frontend sources.
- Any refactor of result types (`CLResult`) or trait signatures (`CLInfo*`) must be validated against these parsing assumptions.

