# Research: sources/graphics/mesa/subprojects/packagefiles/rustix-1-rs/0003-rustix-enable-rustix-thread-futex-without-linux-raw-.patch

Source group: `group-021871-303a3b9c3901`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/subprojects/packagefiles/rustix-1-rs/0001-rustix-add-ioctl-wrappers.patch`

- **Purpose**: Adds two exported convenience macros to `rustix` for ioctl write and read/write pointer-style wrappers, aligning ergonomics with common `nix` patterns used by downstream users (example cited: `drm-rs`).
- **Important symbols/config**:
  - `ioctl_write_ptr!`: generates `unsafe fn name(BorrowedFd, &$ty) -> std::io::Result<()>`.
  - `ioctl_readwrite!`: generates `unsafe fn name(BorrowedFd, &mut $ty) -> std::io::Result<()>`.
  - Uses const opcode generation via `$crate::ioctl::opcode::{write, read_write}` and typed wrappers `Setter`/`Updater`.
  - `#[macro_export]` makes macros public API surface.
- **Dependencies**:
  - Rustix ioctl internals: `ioctl`, `Opcode`, `Setter`, `Updater`, opcode helpers.
  - Rust std fd/io types (`BorrowedFd`, `std::io::Result`).
- **Integration role**: Patch-level API extension that helps Mesa’s vendored rustix satisfy downstream crates needing ioctl macro helpers without carrying local wrapper code.
- **Risks**:
  - `unsafe` wrapper generation can be misused if caller passes invalid struct/layout for kernel ABI.
  - `ioctl_write_ptr!` takes `&$ty` but copies with `*data`; behavior assumes `Setter::new` semantics are correct for expected ioctl direction.
  - Exported macro names may collide in consumer crates.
- **Study notes**:
  - Verify generated function signatures vs `nix` equivalents in real callsites.
  - Check whether opcode casting `$ioty as u8`, `$nr as u8` can truncate unexpected values from downstream usage.

## `sources/graphics/mesa/subprojects/packagefiles/rustix-1-rs/0002-rustix-improve-for-musl-build-without-linux-raw-sys.patch`

- **Purpose**: Removes hard dependence on `linux-raw-sys` for musl/libc backend paths, mainly around `statx`, to support hermetic musl host builds (Android tooling context in commit message).
- **Important symbols/config**:
  - In libc fs syscall code, `STATX__RESERVED` on musl is replaced with literal `0x80000000` instead of `linux_raw_sys::general::STATX__RESERVED`.
  - In `src/fs/statx.rs`, `backend::c` import becomes conditional on `linux_raw_dep || !musl`.
  - New fallback `mod c` under `#[cfg(all(not(linux_raw_dep), target_env = "musl"))]` defines many `STATX_*` and `STATX_ATTR_*` constants.
- **Dependencies**:
  - Existing rustix cfg system: `linux_raw_dep`, `target_env = "musl"`.
  - libc backend instead of linux-raw-sys constants.
- **Integration role**: Keeps rustix usable in Mesa’s vendored environment where `linux-raw-sys` may be unavailable, while preserving `statx` flag validation/bitflag support.
- **Risks**:
  - Literal fallback constants can drift from kernel/libc evolution.
  - `STATX_ALL` note already acknowledges incomplete newer flags.
  - Duplication of constants increases maintenance burden until upstream libc exposes them.
- **Study notes**:
  - Confirm all fallback constants match current kernel UAPI headers used by target toolchains.
  - Track referenced upstream issue (`rustix#1589`) since this patch is intentionally transitional.

## `sources/graphics/mesa/subprojects/packagefiles/rustix-1-rs/0003-rustix-enable-rustix-thread-futex-without-linux-raw-.patch`

- **Purpose**: Enables more `thread::futex` functionality on libc backend when `linux-raw-sys` is absent, with Android-focused constant fallbacks and tighter cfg-gating for linux-raw-dependent thread features.
- **Important symbols/config**:
  - Adds Android fallback constants in `backend/libc/c.rs`: `CLONE_NEWTIME`, `FUTEX_WAITERS`, `FUTEX_OWNER_DIED`.
  - Replaces `linux_raw_sys::general::FUTEX2_*` usage in `thread/futex.rs` with local constants (`FUTEX2_SIZE_*`, `FUTEX2_NUMA`, `FUTEX2_PRIVATE`).
  - Exposes `WAITERS`/`OWNER_DIED` via `c::FUTEX_*`.
  - `thread/syscalls.rs` adds `linux_raw_dep` gating to `unshare`, `capget`, `capset`, and 32-bit futex helper path requiring linux-raw types.
  - For `not(linux_raw_dep)` on affected 32-bit non-aarch64/x86_64, returns `Err(io::Errno::NOSYS)` instead of attempting unavailable path.
  - `futex_waitv` clockid type switched from `linux_raw_sys::__kernel_clockid_t` to `crate::backend::c::clockid_t`.
  - `thread/mod.rs` gates `libcap`, `prctl`, `setns` modules/re-exports behind `all(linux_kernel, linux_raw_dep)`.
  - Adds `src/test_macro.rs` importing `ioctl_readwrite` (likely compile-sanity for macro visibility).
- **Dependencies**:
  - `bitflags` for futex flag types.
  - Rustix cfg matrix (`linux_kernel`, `linux_raw_dep`, target arch/pointer width).
  - libc backend `c` module as source of constants/types.
- **Integration role**: Broadens build viability for Mesa’s vendored rustix in linux-libc-only environments while explicitly downgrading unsupported syscall paths.
- **Risks**:
  - Feature availability becomes cfg-fragmented; consumers may see runtime `NOSYS` on some 32-bit configs.
  - Local constant definitions risk mismatch with libc/kernel headers.
  - Additional cfg complexity may hide regressions in less-tested target combinations.
- **Study notes**:
  - Validate target matrix: Android, musl, 32-bit variants, and whether Mesa actually needs gated modules (`prctl`, `setns`, capabilities).
  - Confirm `test_macro.rs` is wired into build/tests; if not, it may be dead scaffolding.

## `sources/graphics/mesa/subprojects/packagefiles/rustix-1-rs/meson.build`

- **Purpose**: Meson packaging recipe to build vendored `rustix` (`1.1.4`) as a static Rust library with platform-specific cfg flags and subproject dependencies.
- **Important symbols/config**:
  - Project metadata: Rust language, Meson `>=1.7.0`, dual/multi-license expression.
  - Core deps from Meson subprojects: `errno-0.3-rs`, `libc-0.2-rs`, `bitflags-2-rs`; plus `windows-sys-0.6-rs` on Windows.
  - `rustix_args` assembled by host OS:
    - Linux/Android: enables libc backend and many rustix features (`std`, `alloc`, `event`, `fs`, `mm`, `net`, `param`, `pipe`, `thread`) with `linux_like`/`linux_kernel`.
    - Darwin/macOS: `apple`, `bsd`, libc backend, subset of features.
    - Windows: minimal libc/use-libc cfg plus windows-sys dep.
  - `static_library('rustix', 'src/lib.rs', ...)` with Rust 2021 and `warning_level=0`.
  - Exported `dep_rustix` includes rustix + linked subproject libs.
- **Dependencies**:
  - Meson subproject graph for Rust crates.
  - Host detection via `host_machine.system()`.
  - Rust cfg-based conditional compilation inside rustix source.
- **Integration role**: This is the bridge from Mesa’s Meson build to a hermetic rustix build, controlling feature surface and backend choice per platform.
- **Risks**:
  - Manual cfg feature selection can diverge from upstream Cargo defaults/assumptions.
  - `warning_level=0` may suppress useful diagnostics when rebasing patches.
  - Windows branch appears minimal; feature mismatches may surface if consumers expect more APIs.
- **Study notes**:
  - Cross-check enabled cfg flags against the three local patches; these patches assume libc backend and non-`linux_raw_dep` scenarios.
  - Review whether any consumers require additional rustix features not enabled here.

