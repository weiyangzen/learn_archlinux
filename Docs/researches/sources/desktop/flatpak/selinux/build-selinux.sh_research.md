# Research: sources/desktop/flatpak/selinux/build-selinux.sh

Source group: `group-009708-7dfb85debe42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/selinux/build-selinux.sh`

- **Purpose**: Builds a SELinux policy package (`flatpak.pp.bz2`) from policy source files in an isolated temp directory.
- **Important symbols/config**:
  - `set -eu`: fail on unset vars/errors.
  - `TMP=$(mktemp -d selinux-build-XXXXXX)`: per-run workspace.
  - `make -f /usr/share/selinux/devel/Makefile flatpak.pp`: uses SELinux devel toolchain target.
  - `bzip2 -9`: max compression.
- **Dependencies**: `mktemp`, `cp`, `make`, `bzip2`, SELinux devel Makefile at `/usr/share/selinux/devel/Makefile`.
- **Integration role**: Called by Meson custom target to convert `.te`/`.fc` inputs into installable policy package.
- **Risks**:
  - Hard dependency on SELinux devel path; build breaks if missing/relocated.
  - Temp dir cleanup is manual (`rm -fr`), so abnormal termination can leave leftovers.
- **Study notes**:
  - Inputs are copied before build, reducing side effects on source tree.
  - Script expects output path as `$1`; remaining args are policy source inputs.

---

### `sources/desktop/flatpak/selinux/flatpak.fc`

- **Purpose**: SELinux file-context mappings for Flatpak-related paths.
- **Important symbols/config**:
  - `/usr/libexec/flatpak-system-helper` → `flatpak_helper_exec_t`.
  - `HOME_DIR/\.local/share/flatpak(/.*)?` → `flatpak_home_t`.
- **Dependencies**: SELinux file-context syntax and policy types defined in `flatpak.te`.
- **Integration role**: Labels executable and user Flatpak home content so runtime domain transitions/type-based access control work.
- **Risks**:
  - Path specificity: distro/layout differences (e.g., helper path variations) can prevent expected labeling.
  - User data path assumes `~/.local/share/flatpak`.
- **Study notes**:
  - `gen_context(system_u:object_r:...,s0)` sets SELinux user/role/type/MLS level explicitly.
  - Recursive regex captures all descendants under Flatpak home dir.

---

### `sources/desktop/flatpak/selinux/flatpak.if`

- **Purpose**: Exposes a reusable SELinux interface macro for Flatpak home-content file transitions.
- **Important symbols/config**:
  - Interface: `flatpak_named_filetrans_home_content(domain)`.
  - Requires type `flatpak_home_t`.
  - Optional call: `gnome_data_filetrans($1, flatpak_home_t, dir, "flatpak")`.
- **Dependencies**: SELinux interface language, `gnome_data_filetrans` availability in optional policy modules.
- **Integration role**: Lets other policy modules grant controlled transitions for creating/accessing named `flatpak` dir content in home areas.
- **Risks**:
  - Wrapped in `optional_policy`, so behavior depends on presence of GNOME policy interfaces.
  - Empty top-level `<summary>` suggests limited inline documentation quality.
- **Study notes**:
  - Macro-based interface improves reuse and reduces direct `allow` duplication.
  - Transition is directory-name-aware (`"flatpak"`).

---

### `sources/desktop/flatpak/selinux/flatpak.te`

- **Purpose**: Defines the Flatpak SELinux policy module, including helper domain/type setup and required permissions.
- **Important symbols/config**:
  - `policy_module(flatpak, 0.0.1)`.
  - Types: `flatpak_helper_t`, `flatpak_helper_exec_t`, `flatpak_home_t`.
  - Domain setup: `init_daemon_domain(flatpak_helper_t, flatpak_helper_exec_t)`.
  - Home content type: `userdom_user_home_content(flatpak_home_t)`.
  - Access macros for passwd and `/var/lib` reads.
  - Optional integrations: D-Bus, polkit, systemd userdbd, unconfined domain.
  - Explicit allow: `system_dbusd_t` ↔ `flatpak_helper_t` unix stream socket perms (fd passing case).
- **Dependencies**: Base SELinux policy macros/modules (`init_daemon_domain`, `auth_*`, `files_*`, `dbus_*`, `policykit_*`, `systemd_*`, `unconfined_domain`).
- **Integration role**: Core security policy for `flatpak-system-helper`; aligns labeling (`.fc`) and interface exposure (`.if`) with operational needs.
- **Risks**:
  - `unconfined_domain(flatpak_helper_t)` (even optional) weakens confinement goals.
  - Comments indicate prior confinement attempts failed; current model prioritizes functionality over strict least privilege.
  - Optional policy blocks can cause behavior differences across environments.
- **Study notes**:
  - Design intent is pragmatic: fix D-Bus/socket passing issue by isolating helper in a custom domain with broad allowances.
  - `ifdef(corecmd_watch_bin_dirs, ...)` indicates compatibility with varying base policy feature sets.

---

### `sources/desktop/flatpak/selinux/meson.build`

- **Purpose**: Meson build/install wiring for SELinux policy artifacts.
- **Important symbols/config**:
  - `custom_target('flatpak.pp.bz2', input: ['flatpak.te', 'flatpak.fc'], command: [build-selinux.sh, @OUTPUT0@, @INPUT@])`.
  - `build_by_default : true`.
  - Installs package to `${datadir}/selinux/packages`.
  - Installs `flatpak.if` to `${datadir}/selinux/devel/include/distributed`.
- **Dependencies**: Meson, shell build script, SELinux devel toolchain at build time.
- **Integration role**: Connects source policy files to produced/installed binary policy package and developer interface file.
- **Risks**:
  - `flatpak.if` is installed separately and not part of custom target outputs; packaging assumptions must include both artifacts.
  - Build depends on host SELinux build tooling presence.
- **Study notes**:
  - Only `.te` and `.fc` are build inputs for `.pp.bz2`; `.if` is for policy development/consumers, not compiled into this package.


