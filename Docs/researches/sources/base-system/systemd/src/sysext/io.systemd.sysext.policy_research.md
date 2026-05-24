# Research: sources/base-system/systemd/src/sysext/io.systemd.sysext.policy

Source group: `group-008839-11c14cd5fe3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/sysext/io.systemd.sysext.policy`
- **Purpose**: Polkit policy definitions for `systemd-sysext`/`systemd-confext` authorization.
- **Important symbols/config**:
  - Actions: `io.systemd.sysext.manage`, `io.systemd.sysext.read`, `io.systemd.confext.manage`, `io.systemd.confext.read`.
  - Defaults:
    - `manage`: `auth_admin` (`auth_admin_keep` for active sessions).
    - `read`: unconditional `yes`.
- **Dependencies**: PolicyKit policy loader; referenced by runtime varlink authorization checks.
- **Integration role**: Security contract used by service-side checks before merge/unmerge/refresh/list operations.
- **Risks**:
  - If action IDs drift from code-side constants, authorization breaks.
  - `read` being always allowed may expose inventory metadata to unprivileged callers by design.
- **Study notes**:
  - Cross-check action IDs against `image_class_info[].polkit_*_action_id` in `sysext.c`.

---

### `sources/base-system/systemd/src/sysext/meson.build`
- **Purpose**: Build/install wiring for sysext tooling.
- **Important symbols/config**:
  - Builds public executable `systemd-sysext` from `sysext.c` when `ENABLE_SYSEXT`.
  - Adds compile deps: `libblkid`, `libcryptsetup`, `libmount` cflags.
  - When enabled:
    - Installs symlink `systemd-confext -> systemd-sysext`.
    - Installs `io.systemd.sysext.policy` to `polkitpolicydir`.
- **Dependencies**: Meson feature flag `ENABLE_SYSEXT`; polkit install path; external libs.
- **Integration role**: Single binary serves both sysext/confext behavior via invocation name; policy is deployed with it.
- **Risks**:
  - Disabled feature means no binary, no symlink, no policy.
  - Runtime dlopen paths in code still rely on matching library availability.
- **Study notes**:
  - Confirm packaging includes varlink interface files and manpages elsewhere (not shown here).

---

### `sources/base-system/systemd/src/sysext/sysext.c`
- **Purpose**: Core implementation of system/conf extension lifecycle: discover, validate, mount overlay, status/list, unmerge, refresh, plus varlink API.
- **Important symbols/config**:
  - `ImageClass` split through `image_class_info[]` for sysext vs confext: identifiers, env vars, polkit actions, defaults.
  - Mutability model: `MutableMode` (`no`, `yes`, `auto`, `import`, `ephemeral`, `ephemeral-import`).
  - Key globals: `arg_*` options (root, policy, mutable mode, noexec, reload behavior, JSON/pager output, varlink mode).
  - Config/env ingestion:
    - Env: class-specific `SYSTEMD_*_HIERARCHIES`, mutable mode env, overlayfs options env.
    - Config parse: `systemd/sysext.conf` or `systemd/confext.conf` sections `SysExt`/`ConfExt` (`Mutable`, `ImagePolicy`).
  - Operational verbs/methods: `merge`, `unmerge`, `refresh`, `list`, `status`; varlink methods mirror these.
  - Reload gating: `need_reload()` scans merged metadata and `EXTENSION_RELOAD_MANAGER`.
  - Metadata contract in merged tree dot-dir (`.systemd-sysext`/`.systemd-confext`): `extensions` list, `origin` JSON, `dev`, `backing`, optional `work_dir`.
  - Return/exit protocol: internal merge statuses with subprocess exit markers `123`/`124`.
- **Dependencies**:
  - Heavy systemd-internal stack: image discovery/dissection, policy parsing, varlink/polkit/bus helpers, SELinux labeling, mount helpers.
  - Kernel/userland interfaces: mount/umount, overlayfs, loop devices, dm-verity, namespace forks.
  - Dynamic library loading paths: `libcryptsetup`, `libblkid`, `libmount`.
- **Integration role**:
  - CLI and varlink front door for extension management.
  - Uses separate mount namespace subprocesses to stage and atomically bind results onto target hierarchies.
  - Dual-use binary behavior selected by invocation name (`systemd-sysext` vs `systemd-confext`).
- **Risks**:
  - High-impact privileged operations (`CAP_SYS_ADMIN`, mount namespace changes) can disrupt host hierarchies if invariants fail.
  - `--force` bypasses compatibility checks; mutable/overlay options can weaken safety if misconfigured.
  - Complex path/workdir logic across `--root`, ephemeral/import modes, and submount migration is failure-prone.
  - Correctness depends on metadata integrity (`dev`/`origin`) for safe unmerge/refresh decisions.
- **Study notes**:
  - Trace end-to-end path: `verb_refresh` -> `refresh()` -> `merge()` -> subprocess `merge_subprocess()`.
  - Review varlink-polkit flow in `vl_method_*` and policy ID linkage.
  - Deep-dive `origin` JSON generation/equality for refresh-skip semantics.
  - Validate mutable mode behavior against docs/tests, especially `ephemeral-import` and workdir persistence rules.

