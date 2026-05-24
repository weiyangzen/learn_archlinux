# Research: sources/virtualization-containers/qemu/rust/bql/src/prelude.rs

Source group: `group-036587-427c8cb9c0b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [cell.rs](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/rust/bql/src/cell.rs)

- **Purpose**
  - Implements QEMU-specific interior mutability types: `BqlCell<T>` and `BqlRefCell<T>`.
  - Mirrors `std::cell` behavior but adapts it to QEMU’s Big QEMU Lock (BQL), enabling safe shared access patterns used by device code and C interop.

- **Important symbols/configuration**
  - `BqlCell<T>`: `new`, `get` (`Copy`), `set`, `replace`, `take` (`Default`), `into_inner`, `as_ptr`.
  - `BqlRefCell<T>`: `new`, `borrow`, `borrow_mut`, `get_mut`, `as_ptr`.
  - Borrow tracking internals: `BorrowFlag = isize`, `UNUSED`, `is_reading`, `is_writing`, `BorrowRef`, `BorrowRefMut`.
  - Guard wrappers: `BqlRef<'_, T>`, `BqlRefMut<'_, T>` with `Deref`/`DerefMut`.
  - `#[cfg(feature = "debug_cell")]` adds borrow-location tracking (`borrowed_at`) and richer panic diagnostics.
  - `unsafe impl Send/Sync` for both cell types relies on BQL semantics.

- **Dependencies**
  - Internal crate APIs: `crate::is_locked()` and `crate::block_unlock(bool)`.
  - Rust std primitives: `UnsafeCell`, `NonNull`, `PhantomData`, `mem::replace`, traits (`Clone`, `Debug`, etc.).
  - No external crate calls directly here; synchronization assumptions are delegated to crate-level BQL functions.

- **Integration role**
  - Core mutability/synchronization primitive for Rust-in-QEMU objects, especially where pointers are exposed early to external/C-side systems.
  - Designed as drop-in “BQL-aware cell layer” for QEMU Rust modules rather than using `std::cell::*`.

- **Risks**
  - Safety depends on BQL discipline across Rust and C boundaries; misuse can cause data races despite Rust wrappers.
  - Runtime panics on illegal borrow patterns (`borrow` vs `borrow_mut`) and when lock expectations fail.
  - Borrow counter overflow/underflow is guarded, but pathological `mem::forget` patterns are still a conceptual hazard.
  - Raw pointer escape via `as_ptr` can bypass borrow checks if misused.

- **Study notes**
  - Key design choice: use `NonNull<T>` (not `&T`/`&mut T`) in borrow wrappers to avoid LLVM `noalias` miscompilations under dynamic borrow lifetimes.
  - `BqlRefCell` uses `repr(C)` with `value` first for layout/offset compatibility expectations.
  - Unlock suppression is reference-count-like (`block_unlock(true/false)` on borrow acquire/release), coupling borrow lifetime to lock behavior.

## FILE: [lib.rs](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/rust/bql/src/lib.rs)

- **Purpose**
  - Crate entrypoint for BQL helpers and exports.
  - Re-exports cell primitives and exposes minimal lock-state bridge functions.

- **Important symbols/configuration**
  - `mod cell; pub use cell::*;`
  - `pub mod prelude;`
  - `start_test()`: test/doctest helper that mocks lock-held state.
  - `is_locked()`: lock-state query.
  - `block_unlock(increase: bool)`: adjusts “unlock blocked” counter.

- **Dependencies**
  - `util_sys::{bql_block_unlock, bql_locked, rust_bql_mock_lock}` FFI bindings to QEMU-side lock state.

- **Integration role**
  - Thin safe wrapper layer over low-level lock-state functions used by `cell.rs`.
  - Centralizes lock checks/control used by all BQL-aware mutability types.

- **Risks**
  - Assumes correctness of `util_sys` FFI behavior and thread-local semantics.
  - `start_test()` is intentionally unsafe in spirit if used outside intended single-threaded testing conditions.

- **Study notes**
  - Minimal surface area by design: lock mechanics are delegated outward; policy/enforcement mostly lives in `cell.rs`.

## FILE: [prelude.rs](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/rust/bql/src/prelude.rs)

- **Purpose**
  - Provides a concise blanket-import module for common BQL mutability types.

- **Important symbols/configuration**
  - Re-exports: `BqlCell`, `BqlRefCell`.

- **Dependencies**
  - Internal crate module `crate::cell`.

- **Integration role**
  - Ergonomic import point (`use bql::prelude::*`) for downstream Rust QEMU code.

- **Risks**
  - Very low; mainly API-surface convenience.

- **Study notes**
  - Confirms intended public API focus of the crate: these two types are the primary consumer-facing primitives.

