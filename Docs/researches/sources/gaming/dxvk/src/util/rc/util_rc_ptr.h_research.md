# Research: sources/gaming/dxvk/src/util/rc/util_rc_ptr.h

Source group: `group-017827-a26cc084c3d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk/src/util/rc/util_rc.h`

### Purpose
Defines `dxvk::RcObject`, a minimal atomic reference-count base class exposing `incRef()` / `decRef()` for intrusive reference management.

### Important symbols / configuration
- `class RcObject`
- `std::atomic<uint32_t> m_refCount = {0u}`
- `force_inline uint32_t incRef()`
- `force_inline uint32_t decRef()`
- Includes `../util_likely.h` (for `force_inline` macro/attribute usage).

### Dependencies
- C++ `<atomic>` for thread-safe refcount updates.
- Project-local `util_likely.h` for inlining macro definition.

### Integration role
Acts as the canonical “intrusive refcount contract” provider for objects managed by `Rc<T>` (in `util_rc_ptr.h`) or compatible wrappers. Any object inheriting/replicating this API can participate in DXVK-style intrusive ownership.

### Risks / caveats
- `decRef()` only decrements and returns count; no self-delete here. Lifetime policy is external (or implemented in derived types), so misuse can leak or double-free.
- Uses plain pre-increment/decrement on atomic; memory order is default `seq_cst` (safe, potentially conservative cost).
- `uint32_t` can theoretically overflow with pathological ref misuse.

### Study notes
- This file is intentionally tiny; ownership semantics are mostly in `Rc<T>`.
- Key design split: object tracks count; pointer wrapper decides what to do when count reaches zero.

---

## FILE: `sources/gaming/dxvk/src/util/rc/util_rc_ptr.h`

### Purpose
Implements `dxvk::Rc<T>`, an intrusive smart pointer for objects exposing `incRef()`/`decRef()`, with copy/move ownership semantics and compatibility helpers (comparisons, hash, stream output).

### Important symbols / configuration
- `template<typename T> class Rc`
- Constructors:
  - `Rc(T* object)` acquires ref (`incRef`)
  - Copy constructors acquire ref
  - Move constructors transfer pointer only
- Assignment operators:
  - Copy assignment: `other.incRef()` before `this->decRef()` (good self-assignment safety pattern)
  - Move assignment: release old, steal new
- Unsafe APIs:
  - `unsafeInsert(T*)`
  - `unsafeExtract()`
  - `static unsafeCreate(T*)`
- Internal release path:
  - If `decRef()` return type is `void`: call only.
  - Else (deprecated path): delete when returned count reaches zero.
- Utilities:
  - `RcHash` hashes pointer value (`reinterpret_cast<uintptr_t>(ptr)/sizeof(T)`)
  - free `operator==/!=` for raw pointer lhs
  - stream `operator<<` prints raw pointer.

### Dependencies
- Standard headers: `<cstddef>`, `<cstdint>`, `<functional>`, `<ostream>`, `<utility>`.
- Implicit reliance on `force_inline` macro (not defined in this file), so correctness depends on include chain/build setup.
- Type requirement: `T` must provide `incRef()` and `decRef()`.

### Integration role
Core intrusive ownership primitive used across DXVK subsystems for lightweight shared ownership without external control blocks (`shared_ptr`-style). Bridges legacy and newer object lifetime conventions via the `decRef()` return-type branch.

### Risks / caveats
- Unsafe APIs can violate ref invariants if caller does not truly hold/transfers refs correctly.
- Deprecated non-void `decRef()` branch still allows wrapper-driven `delete`; mixed old/new object semantics can be fragile during migrations.
- `RcHash` depends on pointer identity and divides by `sizeof(T)`; fine for hash dispersion but semantically tied to raw address stability.
- No explicit thread-safety in `Rc<T>` itself beyond object-level ref operations.
- Typo in comment (“refernece”) indicates minor doc quality issue, not functional.

### Study notes
- This is intrusive RC, not `shared_ptr`: object API is part of the contract.
- Important migration clue: “objects should manage themselves now” comment in `decRef()` branch.
- Reviewers should inspect object `decRef()` implementations to confirm whether they self-delete or expect wrapper deletion.

