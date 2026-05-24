# Research: sources/virtualization-containers/qemu/rust/common/src/assertions.rs

Source group: `group-036591-4a06bd1efb6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/rust/common/src/assertions.rs`
- **Purpose:** Compile-time and test-time assertion macros for Rust/C interop correctness (type equality, struct field type, pattern matching, const assertions).
- **Important symbols/config:** `EqType` trait trick, `assert_same_type!`, `assert_field_type!`, `assert_match!`, `static_assert!`; `#![doc(hidden)]` to keep macro-only internals out of public docs.
- **Dependencies:** Only std/core language features plus `$crate` macro paths; no external crate dependency in this file.
- **Integration role:** Safety net for FFI-facing code where Rust types must exactly match C expectations; also reused in unit tests across modules (`assert_match!` in `errno.rs` tests).
- **Risks:** Assertions relying on `debug_assert!`-style checks are compile-time macros here, but misuse can produce opaque compile errors; `assert_match!` evaluates `$a` multiple times (`match` + formatting), so side-effectful expressions are risky.
- **Study notes:** Good example of zero-runtime-overhead invariants via `const _: () = { ... }`; review macro hygiene and evaluation behavior when using in unsafe/FFI-heavy code.

## `sources/virtualization-containers/qemu/rust/common/src/bitops.rs`
- **Purpose:** Unified bit manipulation extensions on integer primitives (`bit`, `mask`, `deposit`, `extract`).
- **Important symbols/config:** `IntegerExt` trait with associated consts (`BITS/MAX/MIN/ONE/ZERO`), default methods, `impl_num_ext!` for `u8/u16/u32/u64`, unit tests.
- **Dependencies:** Heavy trait bounds from `std::ops`; generic conversion in `deposit` via `Self: From<U>`.
- **Integration role:** Reusable low-level bitfield helpers likely used by device models/register code where QEMU bit packing/unpacking is frequent.
- **Risks:** Preconditions are `debug_assert!` only; invalid `start/length` can panic or misbehave in release if assumptions are violated upstream. `deposit` truncation/masking behavior depends on caller-supplied `length`.
- **Study notes:** `mask` formulation `(MAX >> (BITS - length)) << start` is canonical for contiguous masks; tests cover representative cases but not boundary extremes (`length == BITS`, zero-length rejection).

## `sources/virtualization-containers/qemu/rust/common/src/callbacks.rs`
- **Purpose:** Abstraction (`FnCall`) to invoke zero-sized callable types without storing runtime function state, primarily for C callback wrapper generation.
- **Important symbols/config:** `unsafe trait FnCall<Args, R>`, `IS_SOME`, `is_none/is_some`, `call`; special `FnCall` impl for `()` as “null callback”; `impl_call!` macro generating arity 0..5 impls; `NonNull::dangling()` + size-zero assertion.
- **Dependencies:** `std::mem`, `std::ptr::NonNull`, `Fn` trait machinery; `Sync + 'static + Sized` bounds.
- **Integration role:** Enables monomorphized Rust trampolines for C APIs with single opaque pointer, freeing that pointer for user data rather than closure storage.
- **Risks:** Safety contract is strict: implementers must be ZST and invariant-free; violating that can cause UB. Calling `FnCall` on `()` panics at runtime. Arity is capped to 5 by current macro instantiations.
- **Study notes:** Key pattern is type-level function selection through generics; the “unused `_f` parameter” idiom appears throughout and is essential for inference.

## `sources/virtualization-containers/qemu/rust/common/src/errno.rs`
- **Purpose:** Portable conversion between QEMU’s negative-`errno` integer convention and Rust `io::Result`/`io::Error`.
- **Important symbols/config:** `Errno(u16)` newtype; `From<Errno> for ErrorKind`, reverse mapping `From<ErrorKind> for Errno`; Unix/Windows split in `From<Errno> for io::Error`; internal traits `GetErrno`/`MergeErrno`; public `into_io_result` and `into_neg_errno`.
- **Dependencies:** `std::io`, `std::convert`, `libc` errno constants; trait-based specialization via macro-generated impls for selected integer types.
- **Integration role:** Core glue for Rust wrappers over C/QEMU APIs that return `>=0` success and `<0` errno failure.
- **Risks:** `Errno` uses `u16`, so conversions panic if out of range (`try_from(...).unwrap()` on Unix raw OS errors). Unknown `ErrorKind` maps to `EIO`, losing specificity. `into_io_result` panics for negative values outside expected errno window.
- **Study notes:** Good example of preserving platform behavior: Unix prefers raw OS errno; Windows synthesizes from `ErrorKind`. Tests document expected mappings and panic boundaries.

## `sources/virtualization-containers/qemu/rust/common/src/lib.rs`
- **Purpose:** Crate root assembling exports and module surface for `common`.
- **Important symbols/config:** Re-exports `qemu_macros::{TryInto, Wrapper}`; modules: `assertions`, `bitops`, `callbacks`, `errno`, `opaque`, `prelude`, `uninit`, `zeroable`; selected public re-exports (`FnCall`, `Errno`, `Opaque`, `Wrapper`, `MaybeUninitField`, `Zeroable`); `#[rustfmt::skip]` for prelude readability.
- **Dependencies:** Internal modules plus external `qemu_macros`.
- **Integration role:** Defines the stable import surface for downstream Rust-in-QEMU crates.
- **Risks:** Dual `Wrapper` re-export source (`qemu_macros` and `opaque`) may be confusing without context; API clarity depends on docs.
- **Study notes:** This file is the map of intended public API; start here when tracing how consumers should import utilities.

## `sources/virtualization-containers/qemu/rust/common/src/opaque.rs`
- **Purpose:** `Opaque<T>` wrapper to deliberately relax Rust aliasing/initialization assumptions at FFI boundaries with C-managed memory.
- **Important symbols/config:** `#[repr(transparent)] struct Opaque<T> { UnsafeCell<MaybeUninit<T>>, PhantomPinned }`; constructors `uninit/zeroed/new`; pointer accessors `as_mut_ptr/as_ptr/as_void_ptr/raw_get`; `from_raw`; `Debug` impl; unsafe `Wrapper` trait + impl for `Opaque<T>`.
- **Dependencies:** `UnsafeCell`, `MaybeUninit`, `PhantomPinned`, `NonNull`, formatting traits.
- **Integration role:** Foundational interop primitive for bindgen structs and wrapper types that need C-style mutation/lazy init while retaining Rust-side type structure.
- **Risks:** Many APIs are `unsafe`; caller must ensure initialization, pinning, validity, and lifetime correctness. Documentation references lock discipline (BQL) but enforcement is intentionally out-of-scope here.
- **Study notes:** Central design choice is explicit unsafe raw-pointer access rather than safe references; treat as boundary type, not general-purpose container.

## `sources/virtualization-containers/qemu/rust/common/src/prelude.rs`
- **Purpose:** Curated blanket-import module for frequently used traits/macros/types.
- **Important symbols/config:** Re-exports `IntegerExt`, `MaybeUninitField`, macros `static_assert`, `uninit_field_mut`, and `qemu_macros::TryInto`.
- **Dependencies:** Internal modules + `qemu_macros`.
- **Integration role:** Reduces repetitive imports in downstream modules, especially for low-level initialization/bit manipulation helpers.
- **Risks:** Prelude growth can hide dependencies and increase namespace collisions if overused.
- **Study notes:** Keep this minimal and opinionated; it signals the “common default toolkit” for this crate ecosystem.

## `sources/virtualization-containers/qemu/rust/common/src/uninit.rs`
- **Purpose:** Safe-ish ergonomic access to fields inside `MaybeUninit<T>` without initializing full parent upfront.
- **Important symbols/config:** `MaybeUninitField<'a, T, U>` storing parent and raw child pointer; `new`, `parent`, `parent_mut`; `Deref/DerefMut<Target=MaybeUninit<U>>`; macro `uninit_field_mut!` to project field pointer.
- **Dependencies:** `MaybeUninit`, `Deref/DerefMut`, raw pointer operations (`addr_of_mut!`).
- **Integration role:** Supports staged initialization patterns common in FFI and large struct setup, while retaining parent pointer for APIs that initialize subfields.
- **Risks:** Macro relies on caller discipline: final safety depends on correct eventual `assume_init()` usage and field initialization completeness.
- **Study notes:** The macro’s strategy avoids creating intermediate references to uninitialized data; this is the key correctness property.

## `sources/virtualization-containers/qemu/rust/common/src/zeroable.rs`
- **Purpose:** Marker trait for types valid under all-zero byte initialization.
- **Important symbols/config:** `unsafe trait Zeroable: Default` with default associated const `ZERO` via `MaybeUninit::zeroed().assume_init()`.
- **Dependencies:** Core memory primitives only.
- **Integration role:** Shared contract for APIs needing cheap zero-init of FFI-compatible types.
- **Risks:** Incorrect impl is immediate UB source; docs explicitly warn about invalid zero values (e.g., references, `NonNull<T>`).
- **Study notes:** Treat `Zeroable` impls as high-scrutiny unsafe code review points; it encodes representation invariants, not behavior.

