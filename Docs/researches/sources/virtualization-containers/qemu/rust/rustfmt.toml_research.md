# Research: sources/virtualization-containers/qemu/rust/rustfmt.toml

Source group: `group-036576-1d875145968b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/rust/.gitignore`
- **Purpose:** Keeps Rust local build artifacts (`target/`) out of source control for this subtree.
- **Important symbols/configuration:** Single ignore rule: `target`.
- **Dependencies:** Assumes Cargo’s default output directory naming.
- **Integration role:** Aligns with QEMU’s Meson-first build flow; comment notes qemu-wide builds should emit artifacts in Meson build dirs instead.
- **Risks:** If developers rely on Cargo-only local workflows, missing per-crate custom target-dir ignores could still leak artifacts elsewhere.
- **Study notes:** Confirms this Rust tree is intended to coexist with QEMU’s non-Cargo top-level build orchestration.

## `sources/virtualization-containers/qemu/rust/Cargo.lock`
- **Purpose:** Pin exact crate graph for reproducible Rust dependency resolution.
- **Important symbols/configuration:** `version = 4`; mixed internal workspace crates (`common`, `qom`, `hwcore`, `pl011`, `hpet`, etc.) plus pinned external crates (`glib-sys 0.21.2`, `libc 0.2.162`, `anyhow 1.0.98`, proc-macro stack, `bilge` stack).
- **Dependencies:** Encodes full transitive dependencies, including build/proc-macro path (`proc-macro2`, `quote`, `syn`, `attrs`) and system binding path (`system-deps`, `pkg-config`, `toml`).
- **Integration role:** Serves Rust-side reproducibility while Meson subprojects also vendor/select Rust crates for QEMU build integration.
- **Risks:** Drift risk between lockfile pins and Meson subproject expectations; proc-macro and `glib-sys` version mismatches can break host/target builds.
- **Study notes:** Internal crate layering suggests architecture: low-level `*-sys` bindings -> mid-level wrappers (`util`, `qom`, `migration`) -> device crates (`pl011`, `hpet`) -> tests.

## `sources/virtualization-containers/qemu/rust/Cargo.toml`
- **Purpose:** Defines Rust workspace structure, shared metadata, dependency baselines, and lint policy.
- **Important symbols/configuration:**  
  **`[workspace]`** members: `hw/char/pl011`, `hw/timer/hpet`, `tests`; resolver `"2"`.  
  **`[workspace.package]`** sets edition `2021`, MSRV `1.83.0`, GPL licensing, QEMU metadata.  
  **`[workspace.dependencies]`** centralizes `anyhow`, `foreign`, `libc`, `glib-sys` with feature `v2_66`.  
  **Lints:** strict Rust/rustdoc/Clippy denies; allows selective exceptions (`unknown_lints`, some Clippy allowances).
- **Dependencies:** Depends on Rust 2021 ecosystem plus GLib C ABI bindings; lint config assumes CI paths that can toggle strictness.
- **Integration role:** Establishes consistency across all Rust crates in QEMU; acts as policy anchor for code quality and compiler compatibility.
- **Risks:** Aggressive deny-lints can cause churn on toolchain upgrades; MSRV and lint expectations must track `docs/devel/rust.rst` as comment warns.
- **Study notes:** `unexpected_cfgs` with `cfg(MESON)` indicates deliberate Meson/Cargo interoperability points.

## `sources/virtualization-containers/qemu/rust/Kconfig`
- **Purpose:** Hooks Rust subtree into QEMU Kconfig hierarchy.
- **Important symbols/configuration:** Single directive: `source hw/Kconfig`.
- **Dependencies:** Relies on existing `hw/Kconfig` tree for actual feature symbols.
- **Integration role:** Indicates Rust components are integrated as part of hardware/system emulator configuration surface, not a standalone config domain.
- **Risks:** Minimal here; risk mostly indirect if `hw/Kconfig` reorganizes and this include path becomes stale.
- **Study notes:** Very thin wrapper; real config semantics live outside this file.

## `sources/virtualization-containers/qemu/rust/meson.build`
- **Purpose:** Meson entrypoint for Rust in QEMU system builds: dependency vendoring, crate/subdir registration, tooling targets.
- **Important symbols/configuration:**  
  `if not have_system ... subdir_done()` gates Rust to system emulators.  
  Declares required Rust subprojects (`anyhow`, `bilge`, `foreign`, `glib-sys`, `libc`, `probe`, proc-macro stack).  
  Resolves dependencies into Meson vars (`*_rs`, `*_rs_native`).  
  Builds ordered subdirs (`qemu-macros`, `common`, `bindings`, ... `hw`).  
  Optional `rustfmt` run target via `cargo fmt` in Meson devenv, dependent on `genrs`.
- **Dependencies:** Meson subproject wrap ecosystem + `cargo` binary for formatting target; native dependencies for proc-macro compilation.
- **Integration role:** Core bridge between QEMU’s Meson build graph and Rust crate graph; controls when/how Rust code participates in full build.
- **Risks:** Host/native proc-macro dependency split is fragile across cross-compiles; missing `cargo` silently disables formatting target; subdir order mistakes can break generated-source consumers.
- **Study notes:** `genrs` accumulator implies generated Rust sources are tracked and intentionally excluded from rustfmt direct formatting.

## `sources/virtualization-containers/qemu/rust/rustfmt.toml`
- **Purpose:** Standardizes Rust formatting behavior across workspace.
- **Important symbols/configuration:** `edition = "2021"`, `format_generated_files = false`, doc-comment/string formatting enabled, import grouping/granularity set to crate-level conventions, comment wrapping enabled.
- **Dependencies:** Depends on `rustfmt` honoring these stable options; tied to workspace edition.
- **Integration role:** Enforces consistent style for manually maintained Rust sources while avoiding churn on generated files.
- **Risks:** If generated code is accidentally treated as manual source, formatting bypass can hide style issues; rustfmt version differences may still produce minor drift.
- **Study notes:** Config aligns with mixed handwritten/generated codebase reality and strict lint culture in `Cargo.toml`.

