# Research: sources/virtualization-containers/qemu/rust/system/meson.build

Source group: `group-036608-c0e7487b587a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/rust/system/Cargo.toml`

**Purpose**
Defines the Rust crate metadata and dependency surface for the `system` crate, which appears to provide Rust bindings/wrappers around QEMU “system” functionality.

**Important symbols / configuration**
- `name = "system"`, `version = "0.1.0"`, `publish = false`: internal crate, not intended for crates.io.
- `resolver = "2"`: modern Cargo feature resolution, important for workspace dependency behavior.
- Workspace-inherited metadata: `authors`, `edition`, `homepage`, `license`, `repository`, `rust-version`.
- `[lints] workspace = true`: lint policy is centrally enforced across the workspace.

**Dependencies**
- Local path crates: `common`, `system-sys`, `bql`, `hwcore`, `migration`, `qom`, `util`.
- Workspace crate: `glib-sys`.
- `system-sys` likely provides low-level/FFI bindings; this crate likely layers safer/structured Rust APIs on top.

**Integration role**
Acts as a composition point across multiple Rust submodules of QEMU (`hwcore`, `migration`, `qom`, etc.), suggesting it is a higher-level crate in the internal dependency graph.

**Risks**
- Heavy coupling to sibling path crates increases breakage risk when APIs shift.
- FFI boundary (`system-sys`, `glib-sys`) can introduce ABI/unsafe correctness risks.
- Workspace-wide lints may cause broad CI failures if lint baselines change.

**Study notes**
- Next files to inspect for actual API boundary: `src/lib.rs` in this crate and public exports of `system-sys`.
- Verify whether this crate re-exports modules or defines additional safe abstractions.
- Check feature flags (none shown here) in parent workspace if behavior is conditionally compiled elsewhere.

---

### FILE: `sources/virtualization-containers/qemu/rust/system/meson.build`

**Purpose**
Build-system bridge for compiling the Rust `system` crate as a Meson-managed static library and exposing it as a dependency to other Meson targets.

**Important symbols / configuration**
- `_system_rs = static_library('system', 'src/lib.rs', ...)`: compiles Rust source into a static lib.
- `link_with: [_bql_rs, _hwcore_rs, _migration_rs, _qom_rs, _util_rs]`: explicit static link composition with related Rust libs.
- `dependencies: [glib_sys_rs, common_rs, qemu_macros, system_sys_rs]`: build-time/link-time dependency injection.
- `system_rs = declare_dependency(...)`: exports a Meson dependency object for downstream consumers.

**Dependencies**
- Internal Rust libs from adjacent subsystems (`bql`, `hwcore`, `migration`, `qom`, `util`).
- FFI/build helpers (`glib_sys_rs`, `system_sys_rs`) and macro crate (`qemu_macros`).
- Declared downstream dependency includes `hwcore`, indicating consumers of `system_rs` inherit that requirement.

**Integration role**
Connects Rust crate compilation into QEMU’s Meson pipeline, enabling mixed-language integration and controlled transitive dependency exposure.

**Risks**
- Potential mismatch between Cargo dependency graph and Meson `link_with`/`dependencies` lists can cause subtle link or symbol issues.
- Static linking order/duplication issues may appear if the same libs are pulled both directly and transitively.
- Downstream Meson targets may rely on `system_rs` for transitive deps, creating fragile coupling if `declare_dependency` contents change.

**Study notes**
- Compare this file against sibling Rust `meson.build` files to confirm consistent linking conventions.
- Validate whether all Cargo deps that need native linking are represented in Meson (and vice versa).
- Inspect top-level Meson wiring to see who consumes `system_rs` and how transitive dependencies are expected to flow.

