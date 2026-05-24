# Research: sources/virtualization-containers/qemu/rust/hw/timer/hpet/meson.build

Source group: `group-036600-9f9dffc6ea8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/rust/hw/timer/hpet/Cargo.toml`

**Purpose**
- Defines the Rust crate metadata and dependency graph for QEMU’s HPET (High Precision Event Timer) emulation module.

**Important symbols / configuration**
- `name = "hpet"`: crate identity used by Rust build/link flow.
- `description`: explicitly scopes crate to IA-PC HPET emulation.
- Workspace-inherited fields (`edition`, `homepage`, `license`, `repository`, `rust-version`) centralize policy/versioning at repo level.
- `[lints] workspace = true`: adopts repository-wide lint policy.

**Dependencies**
- Internal path deps only: `common`, `util`, `migration`, `bql`, `qom`, `system`, `hwcore`, `trace`.
- No external crates listed here; this crate is tightly coupled to QEMU’s in-repo Rust subsystem crates.

**Integration role**
- Serves as the Rust crate manifest for the HPET device implementation, expected to be consumed by the Meson-driven QEMU build.

**Risks**
- Dual build metadata surfaces (`Cargo.toml` + Meson config) can drift (edition/std, dependency linkage, feature exposure).
- Heavy internal coupling means upstream API changes in core crates can break HPET build quickly.

**Study notes**
- Next source to inspect: `src/lib.rs` to map which listed crates are actually used and how HPET hooks into QOM/system/migration.


### FILE: `sources/virtualization-containers/qemu/rust/hw/timer/hpet/meson.build`

**Purpose**
- Integrates the HPET Rust crate into QEMU’s Meson build as a static Rust library and conditionally wires it into device builds.

**Important symbols / configuration**
- `static_library('hpet', files('src/lib.rs'), ...)` builds `_libhpet_rs`.
- `override_options: ['rust_std=2021', 'build.rust_std=2021']`: forces Rust 2021 in Meson context.
- `rust_abi: 'rust'`: Rust ABI linkage mode.
- `link_with`: explicit linkage to Rust static libs (`_util_rs`, `_migration_rs`, `_bql_rs`, `_qom_rs`, `_system_rs`, `_hwcore_rs`, `_trace_rs`).
- `dependencies: [common_rs]`: Meson dependency object for `common`.
- Conditional registration:
  - `rust_devices_ss.add(when: 'CONFIG_X_HPET_RUST', if_true: [declare_dependency(...)])`
  - exposes variable `crate: 'hpet'`.

**Dependencies**
- Depends on previously-defined Meson Rust targets and `common_rs`.
- Activation gated by `CONFIG_X_HPET_RUST`.

**Integration role**
- Bridge layer between Rust crate source and QEMU’s global device subsystem (`rust_devices_ss`), enabling HPET inclusion only when configured.

**Risks**
- Possible inconsistency with Cargo manifest dependency list (Meson `link_with` must stay aligned).
- Build enablement depends on `CONFIG_X_HPET_RUST`; misconfiguration can silently omit HPET Rust device.
- Explicit `rust_std=2021` here must remain compatible with workspace Rust settings.

**Study notes**
- Verify where `CONFIG_X_HPET_RUST` is defined and how it is toggled in target configs.
- Check whether `common` being in `dependencies` (not `link_with`) is intentional and consistent across sibling Rust device modules.

