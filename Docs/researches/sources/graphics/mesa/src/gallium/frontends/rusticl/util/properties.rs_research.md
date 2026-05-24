# Research: sources/graphics/mesa/src/gallium/frontends/rusticl/util/properties.rs

Source group: `group-021208-20e76a4dbd8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/util/assert.rs`
- **Purpose:** Provides a crate-exported `static_assert!` macro for compile-time assertions.
- **Important symbols/config:** `#[macro_export] macro_rules! static_assert` expands to `const _: () = assert!(...)`, forcing assertion in const context.
- **Dependencies:** Rust built-in `assert!` and const evaluation behavior.
- **Integration role:** Shared utility macro for invariants that should fail at build time, not runtime.
- **Risks:** Depends on const-evaluable assertion expression; non-const expressions will fail to compile.
- **Study notes:** Pattern is minimal and idiomatic for static checks in no-extra-dependency code.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/util/bitset.rs`
- **Purpose:** Bit query helper for `u32`-backed bitsets.
- **Important symbols/config:** `test_bit(bitset: &[u32], bit: u32) -> bool` computes word index (`bit / 32`) and bit offset (`bit % 32`).
- **Dependencies:** Plain arithmetic/bit ops; unit test validates several positions.
- **Integration role:** Likely used where OpenCL/GPU capability masks or flags are represented compactly.
- **Risks:** No bounds check on `bitset[idx]`; caller must guarantee enough words.
- **Study notes:** Semantics are little-endian-within-word (`1 << test`), conventional for integer masks.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/util/conversion.rs`
- **Purpose:** Adds ergonomic conversion helpers that allow caller-provided error values.
- **Important symbols/config:** Traits `TryFromWithErr<T, E>` and `TryIntoWithErr<T, E>`; blanket impl maps any `TryFrom` failure to provided `error`.
- **Dependencies:** Standard `TryFrom`.
- **Integration role:** Normalizes conversion error handling across API layers (especially useful for fixed OpenCL error codes).
- **Risks:** Original conversion error detail is intentionally discarded (`map_err(|_| error)`).
- **Study notes:** Good for FFI/API boundaries where only canonical error enums should escape.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/util/feature.rs`
- **Purpose:** Macro to check optional feature presence and emit debug output when missing.
- **Important symbols/config:** `has_required_feature!(object, feature)` checks `object.feature.is_some()` and prints missing feature names.
- **Dependencies:** Assumes accessed field is an `Option<_>`; uses `println!`.
- **Integration role:** Lightweight guard around optional backend/device capability fields.
- **Risks:** Uses stdout printing (not structured logging), which may be noisy or unsuitable in library contexts.
- **Study notes:** Macro stringifies identifiers, so diagnostics are compile-time symbol names, not runtime labels.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/util/lib.rs`
- **Purpose:** Module index for the `util` package.
- **Important symbols/config:** Re-exports submodules: `assert`, `bitset`, `conversion`, `feature`, `math`, `properties`, `ptr`, `serialize`, `string`.
- **Dependencies:** Rust module system only.
- **Integration role:** Centralizes utility surface for Rusticl frontend code.
- **Risks:** None directly; acts as wiring layer.
- **Study notes:** Useful entry point to understand available cross-cutting helpers.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/util/math.rs`
- **Purpose:** Small math helpers: generic `gcd` and iterator over set bit indices.
- **Important symbols/config:**  
- `gcd<T>` uses Euclidean algorithm with trait bounds `Copy + Default + PartialEq + Rem`.
- `SetBitIndices<u32>` with `from_msb`, `Iterator::next` (yields highest set bit first), and `ExactSizeIterator::len` via `count_ones`.
- **Dependencies:** `std::ops::Rem`; `u32` bit intrinsics.
- **Integration role:** Utility for divisibility/alignment logic and mask traversal.
- **Risks:** `gcd` does `a % b` before guarding zero; `b == 0` will panic for integer types. `SetBitIndices` only implemented for `u32`.
- **Study notes:** Iteration order is MSB→LSB, not ascending index; callers must account for order semantics.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/util/properties.rs`
- **Purpose:** Parses and stores C-style zero-terminated property arrays, supporting single-value and multi-value keys.
- **Important symbols/config:**  
- `Properties<T>` stores flattened key/value pairs in `Vec<T>` with trailing sentinel.
- `unsafe fn new(*const T)` reads pointer stream via `BetterPointer::read_and_advance`, rejects duplicate keys, preserves raw form with terminator.
- `get`, `iter` (pair chunks), `len`, `raw_data`, `is_empty`.
- `MultiValProperties<T>` adds `keys_pos: Vec<(usize, usize)>` index ranges for variable-length value lists.
- `unsafe fn new(*const T, multi_val_keys: &[T])` handles per-key parsing mode.
- `get(key) -> Option<&[T]>`, `iter() -> (key, &[values])`, `as_raw_slice`.
- **Dependencies:** `crate::ptr::BetterPointer`; trait bounds `Copy + Default + PartialEq`.
- **Integration role:** Critical FFI bridge for OpenCL-like property list inputs from C callers.
- **Risks:** Unsafe pointer traversal relies on correct sentinel termination; malformed input can overread. Duplicate-key rejection may differ from external spec expectations. Linear lookups are O(n) (explicitly accepted for small lists).
- **Study notes:** Internal representation intentionally keeps original serialized shape plus terminator for round-tripping or raw forwarding.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/util/ptr.rs`
- **Purpose:** Pointer-safety and allocation-tracking utility layer for FFI-heavy code.
- **Important symbols/config:**  
- `ThreadSafeCPtr<T>(NonNull<T>)`: unsafe constructor asserts Send/Sync contract externally; custom `Hash`/`Eq` by address; unsafe `Send`/`Sync` impls.
- `BetterPointer<T>` for `*const T`: `read_and_advance`.
- `CheckedPtr<T>` for `*mut T`: null-checked wrappers around `copy_from` and `write`.
- `is_aligned_to`, `addr`: compatibility shims adapted from std internals.
- `AllocSize<P>` trait; `TrackedPointers<P, T>` backed by `BTreeMap` with range search (`find_alloc`) and exact lookup.
- **Dependencies:** `std` alloc/layout, collections, pointer primitives, arithmetic traits.
- **Integration role:** Foundation utilities for memory/object tracking and safer raw-pointer operations across Rusticl runtime.
- **Risks:** Core APIs are unsafe-contract driven; misuse can still cause UB. `find_alloc` assumes `base + size` arithmetic is well-behaved for `P`. Comments indicate reliance on external guarantees rather than enforceable checks.
- **Study notes:** `TrackedPointers` supports both interval containment and precise-base lookups, useful for mapping arbitrary interior pointers back to owning allocation.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/util/serialize.rs`
- **Purpose:** Zero-copy reinterpretation of typed slices as bytes.
- **Important symbols/config:** `unsafe fn as_byte_slice<T>(&[T]) -> &[u8]` computes byte length with `size_of_val`.
- **Dependencies:** core slice/raw-parts construction.
- **Integration role:** Serialization or hashing paths that need raw object bytes without allocation/copy.
- **Risks:** Caller must ensure no uninitialized padding in `T`; otherwise reading bytes is unsound.
- **Study notes:** Intended temporary substitute for external crates like `bytemuck`.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/util/string.rs`
- **Purpose:** C-string interop helpers.
- **Important symbols/config:**  
- `c_string_to_string(*const c_char) -> String`: null returns empty string; otherwise `CStr::from_ptr(...).to_str()`, `assert!(is_ok())`.
- `unsafe fn char_arr_to_cstr(&[c_char]) -> &CStr`: debug-asserts trailing NUL then uses `CStr::from_ptr`.
- **Dependencies:** `std::ffi::CStr`, `std::os::raw::c_char`.
- **Integration role:** Converts FFI char pointers/arrays into Rust string forms for API handling and diagnostics.
- **Risks:** `c_string_to_string` will panic on invalid UTF-8 due to `assert!`; not tolerant parsing. `char_arr_to_cstr` relies on caller for full `CStr::from_ptr` safety, with only debug-time terminator check.
- **Study notes:** Behavior is strict-UTF8, which may be deliberate for spec-conformant string fields but fragile for arbitrary C input.

