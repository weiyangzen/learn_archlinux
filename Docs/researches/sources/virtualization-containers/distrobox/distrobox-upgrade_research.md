# Research: sources/virtualization-containers/distrobox/distrobox-upgrade

Source group: `group-029488-5456e8db3d13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/distrobox/distrobox-init`

- **Purpose:** Container entrypoint/bootstrap script for Distrobox. It installs baseline packages, mounts host resources, configures users/sudo/PAM/profile, optionally wires NVIDIA, and either keeps a non-init container synced or launches an init system.
- **Important symbols/config:**
  - Flags/env: `--name/--user/--group/--home`, `--init`, `--upgrade`, `--nvidia`, `--pre-init-hooks`, `--additional-packages`, trailing `--` hook.
  - Mount sets: `HOST_MOUNTS`, `HOST_MOUNTS_RO`, `HOST_MOUNTS_RO_INIT`.
  - Core helpers: `mount_bind`, `get_locked_mount_flags`, `setup_*` package-manager functions, `check_missing_packages`.
  - State markers: `/.containersetupdone`, `/etc/passwd.done`, `/run/.distrobox.rootless`, `/run/.nopasswd`.
- **Dependencies:** Broad reliance on container runtime environment plus host bind at `/run/host`; package managers (`apk/apt/dnf/pacman/...`), user tools (`useradd/usermod/passwd/chpasswd`), mount tooling (`findmnt/mount/umount`), and many coreutils.
- **Integration role:** This is the main cross-distro compatibility layer. Other Distrobox commands assume this setup succeeded (user identity, mounts, `sudo`, exported host integration, init behavior).
- **Risks:**
  - Uses `eval` for `pre_init_hook` and `init_hook` (command-injection surface if inputs are untrusted).
  - Very privileged mount and filesystem mutation logic; failures can leave partial state.
  - `init_readlink()` parses `ls -l` output (fragile across variants/locales).
  - Fish heredoc contains suspicious quoting (`test -z "\$XDG_RUNTIME_DIR ...`) that looks syntactically broken.
  - Rootful/rootless detection is heuristic; false positives/negatives are acknowledged in comments.
- **Study notes:** Read in phases: arg/env validation → package bootstrap (`setup_*`) → mount integration → identity/sudo/profile → non-init keepalive vs init branch. The script is effectively Distrobox’s “distribution abstraction + host integration engine”.

---

## `sources/virtualization-containers/distrobox/distrobox-list`

- **Purpose:** Lists Distrobox-managed containers in a formatted table with optional color and rootful execution.
- **Important symbols/config:**
  - Env/config: `DBX_CONTAINER_MANAGER`, `DBX_VERBOSE`, `DBX_SUDO_PROGRAM`, config-file sourcing hierarchy.
  - Runtime knobs: `--root`, `--no-color`, `--verbose`.
  - Manager autodetect order: `podman` → `podman-launcher` → `docker` → `lilipod`.
- **Dependencies:** Container manager CLI, POSIX shell tools (`cut`, `printf`, `realpath`, etc.).
- **Integration role:** Upstream selector for bulk operations (`distrobox-rm --all`, `distrobox-stop --all`, `distrobox-upgrade --all`) which parse this command’s output.
- **Risks:**
  - Detects “is distrobox container” by substring `distrobox` in labels+mounts; heuristic can misclassify.
  - Output parsing is table-text based, so downstream scripts are tightly coupled to formatting.
- **Study notes:** Small but central utility; treat its output contract as semi-API for sibling scripts.

---

## `sources/virtualization-containers/distrobox/distrobox-rm`

- **Purpose:** Removes one/all Distrobox containers, optionally force-removing and optionally deleting custom container home directories.
- **Important symbols/config:**
  - Flags/env: `--all`, `--force`, `--rm-home`, `--yes`, `--root`, `DBX_CONTAINER_RM_CUSTOM_HOME`, `DBX_NON_INTERACTIVE`.
  - Key functions: `cleanup_exports` (removes exported binaries/desktop/icons), `delete_container`.
  - Integrates with `distrobox-list` and `distrobox-generate-entry --delete`.
- **Dependencies:** Container manager CLI, filesystem tools (`find`, `grep`, `xargs`, `rm`), Distrobox sibling scripts.
- **Integration role:** Lifecycle cleanup path; removes both container instance and host-side integration artifacts.
- **Risks:**
  - Default fallback target is `my-distrobox` when no names supplied (easy unintended target).
  - `rm -r "${container_home}"` can be destructive if parsed `HOME` is unexpected.
  - Interactive state (`response_rm_home`) is global and may carry across multi-container loops.
  - Output parsing from `distrobox-list` is formatting-sensitive.
- **Study notes:** Focus on deletion safety and host-artifact cleanup correctness; this script has the highest accidental-data-loss potential among these helpers.

---

## `sources/virtualization-containers/distrobox/distrobox-stop`

- **Purpose:** Stops one or all Distrobox containers, optionally non-interactive.
- **Important symbols/config:**
  - Flags/env: `--all`, `--yes`, `--root`, `DBX_CONTAINER_NAME`, `DBX_NON_INTERACTIVE`.
  - Uses `distrobox-list` for `--all`.
- **Dependencies:** Container manager CLI and basic shell tools.
- **Integration role:** Lightweight lifecycle control command, often used before rm/upgrade flows.
- **Risks:**
  - Same table-output parsing coupling to `distrobox-list`.
  - Defaults to `my-distrobox` if explicit list is empty, which may surprise users.
- **Study notes:** Logic is straightforward; most complexity is shared manager/root/config boilerplate reused across scripts.

---

## `sources/virtualization-containers/distrobox/distrobox-upgrade`

- **Purpose:** Triggers in-container upgrade by entering boxes and running entrypoint in `--upgrade` mode.
- **Important symbols/config:**
  - Flags: `--all`, `--running`, `--root`, `--verbose`.
  - Uses `distrobox-list` to derive target containers for bulk upgrades.
  - Delegates actual upgrade to `distrobox-enter ... /usr/bin/entrypoint --upgrade`.
- **Dependencies:** Container manager CLI, `distrobox-list`, `distrobox-enter`, and inside-container `su-exec`/`doas`/`sudo`.
- **Integration role:** Orchestrator for maintenance updates; relies on `distrobox-init` upgrade branch for distro-specific package upgrades.
- **Risks:**
  - Filtering running containers via grep on human-readable table output is brittle.
  - Inconsistent rootful default vs other commands (starts `rootful=0` explicitly).
  - Upgrade command chain may fail/hang depending on sudo/doas policy in the container.
- **Study notes:** This script is mostly dispatcher glue; real upgrade behavior lives in entrypoint logic (`distrobox-init`).

---

## `sources/virtualization-containers/distrobox/install`

- **Purpose:** Installs Distrobox scripts/manpages/completions/icons either from local tree or by downloading release tarball.
- **Important symbols/config:**
  - Flags: `--prefix`, `--next`, `--no-color`, `--verbose`.
  - Default prefix: `/usr/local` for root, `~/.local` otherwise.
  - Local install path when `distrobox-enter` exists; otherwise online bootstrap from GitHub tarball.
- **Dependencies:** `install`, `tar`, and `curl` or `wget` for online mode; write access to target prefix.
- **Integration role:** Primary distribution-agnostic installer path for source/tar usage.
- **Risks:**
  - No checksum/signature verification of downloaded tarball.
  - Uses glob `distrobox*` for executable install; scope depends on current directory contents.
  - PATH presence check is substring-based (`grep`) and not path-segment aware.
- **Study notes:** Dual-mode installer (local artifacts vs remote fetch). Good target for hardening around supply-chain verification.

---

## `sources/virtualization-containers/distrobox/uninstall`

- **Purpose:** Removes installed Distrobox scripts/manpages/completions/icons from a prefix.
- **Important symbols/config:**
  - Flags: `--prefix`, `--no-color`, `--verbose`; parser also accepts undocumented `--path/-p`.
  - Defaults mirror installer: `/usr/local` root, `~/.local` non-root.
- **Dependencies:** Write/delete permissions on install paths and basic shell utilities.
- **Integration role:** Complements `install`; intended rollback path.
- **Risks:**
  - Removes only bash completions path, while installer also installs zsh completions.
  - Icon removal paths do not match installer’s hicolor layout, so icons can be left behind.
  - `--path/-p` is effectively overwritten by later `dest_path` assignment, so likely ineffective.
- **Study notes:** Cleanup appears incomplete relative to install footprint; compare path symmetry with `install` when auditing.

