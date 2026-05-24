# Research: sources/virtualization-containers/qemu/rust/util/src/prelude.rs

Source group: `group-036615-82d51190c72b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/rust/util/src/error.rs`
- **Purpose:** Core Rust↔C error bridge for QEMU Rust utilities; defines crate `Result<T>` and conversion/propagation patterns between Rust `Result` and C `Error**`.
- **Important symbols/configuration:** `Error { cause, file, line }`, `Result<T>`, `Error::new/msg/format/with_error`, `bool_or_propagate/ptr_or_propagate/ok_or_propagate`, `propagate`, `with_errp`, `ResultExt::unwrap_fatal`, `ensure!` macro, foreign-trait impls `FreeForeign/CloneToForeign/FromForeign`.
- **Dependencies:** `anyhow`, `foreign` (`OwnedPointer`, conversion traits), libc `malloc`, QEMU C bindings (`error_propagate`, `error_free`, `error_fatal`, error struct fields), panic caller location tracking.
- **Integration role:** Boundary utility used by Rust modules called from C and vice versa; standardizes how Rust failures become QEMU `Error*` and how C error outputs become Rust `Err`.
- **Risks:** `propagate` asserts `*errp == NULL` and can panic if caller violates convention; multiple `unsafe` pointer conversions; `FromForeign` uses `file.unwrap()` (non-UTF8 source path panics); manual heap allocation for C error object requires strict ownership discipline.
- **Study notes:** `ensure!` is the ergonomic fast path for guard-style checks; `with_errp` is key when wrapping C APIs that return via `Error**`; location metadata (`file`, `line`) is preserved in converted C errors.

### `sources/virtualization-containers/qemu/rust/util/src/lib.rs`
- **Purpose:** Crate surface wiring for `util`; exports bindings and submodules.
- **Important symbols/configuration:** `pub use util_sys as bindings;`, modules `error/log/module/prelude/timer`, re-exports `Error`, `Result`, `ResultExt`.
- **Dependencies:** `util_sys` generated/linked binding crate.
- **Integration role:** Single import point for downstream Rust QEMU code; stabilizes public API and keeps call sites on `util::Result` / `util::Error`.
- **Risks:** Minimal logic; main risk is API coupling to `util_sys` layout/ABI.
- **Study notes:** `prelude` is intentionally curated for blanket imports; consumers can avoid deep module paths.

### `sources/virtualization-containers/qemu/rust/util/src/log.rs`
- **Purpose:** Rust wrapper around QEMU logging with lock-guarded writes and a convenience macro.
- **Important symbols/configuration:** `Log` enum (`GuestError`, `Unimp` masks), `LogGuard` RAII lock (`qemu_log_trylock`/`qemu_log_unlock`), `Write` impl using `rust_fwrite`, `log_mask_ln!` macro checks `qemu_loglevel`.
- **Dependencies:** QEMU log bindings and global log level, `common::errno` conversion, `std::io::Write`, `NonNull`.
- **Integration role:** Thread-safe-ish message emission from Rust code into QEMU’s existing C log pipeline, compatible with C mask semantics.
- **Risks:** `log_mask_ln!` intentionally ignores I/O errors; global `qemu_loglevel` read is `unsafe`; partial/manual logging should use `LogGuard` correctly to avoid interleaving.
- **Study notes:** `LogGuard::new()` returning `Option` is deliberate (logging can be unavailable); macro enforces `Log` type at compile time via dummy binding.

### `sources/virtualization-containers/qemu/rust/util/src/module.rs`
- **Purpose:** Macro-based startup registration hook for Rust code executed during QEMU module init.
- **Important symbols/configuration:** `module_init!` macro, platform-specific `link_section` attributes (`.init_array`, `__DATA,__mod_init_func`, `.CRT$XCU`), call to `register_module_init(..., module_init_type::$type)`.
- **Dependencies:** QEMU binding `register_module_init` and `module_init_type` enum, linker/section semantics per target OS/vendor.
- **Integration role:** Lets Rust code participate in QEMU’s constructor-time module registration without manual C glue.
- **Risks:** Constructor ordering/linker-section behavior is platform-sensitive; macro can hide unsafe startup-time side effects; misuse of init type may register at wrong lifecycle stage.
- **Study notes:** Second macro arm (`=> unsafe { ... }`) is ergonomics-only and forwards to main arm.

### `sources/virtualization-containers/qemu/rust/util/src/prelude.rs`
- **Purpose:** Convenience re-export module for common util traits/types/macros.
- **Important symbols/configuration:** Re-exports `ResultExt`, `Log`, `Timer`, `CLOCK_VIRTUAL`, `NANOSECONDS_PER_SECOND`, macros `ensure`, `log_mask_ln`.
- **Dependencies:** Internal crate modules only.
- **Integration role:** Reduces repetitive imports for Rust device/module code.
- **Risks:** Prelude growth can increase namespace collisions or hide origin of APIs.
- **Study notes:** Good indicator of intended “day-to-day” API surface for util consumers.

### `sources/virtualization-containers/qemu/rust/util/src/timer.rs`
- **Purpose:** Safe-ish wrapper around QEMU timer APIs with pinned object/callback integration.
- **Important symbols/configuration:** `Timer` and `TimerListGroup` transparent wrappers over opaque C types, `Timer::new` (unsafe uninitialized), `init_full` (callback registration), timer operations `expire_time_ns/modify_ns/modify/delete`, `Drop` deletes timer, `ClockType` and `CLOCK_VIRTUAL`, `NANOSECONDS_PER_SECOND`.
- **Dependencies:** QEMU timer bindings (`timer_init_full`, `timer_mod*`, `timer_del`, `qemu_clock_get_ns`), `common::Opaque`, `common::callbacks::FnCall`, `Pin`.
- **Integration role:** Bridges Rust-owned objects and QEMU timer callbacks by storing `opaque` pointer and invoking typed Rust callback `FnCall`.
- **Risks:** Lifetime/pinning correctness is critical (`opaque` must outlive timer); `modify_ns` uses `try_into().unwrap()` and can panic on overflow conversion edge cases; `Drop` always calls `delete`, so misuse of uninitialized timer state could be dangerous if invariants are broken.
- **Study notes:** `init_full` takes a field accessor to embed timer inside larger pinned structs; this is key to keeping callback context stable in memory.

