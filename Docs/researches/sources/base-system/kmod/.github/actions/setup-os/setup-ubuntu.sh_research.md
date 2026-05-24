# Research: sources/base-system/kmod/.github/actions/setup-os/setup-ubuntu.sh

Source group: `group-003476-20e6529cc11d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/kmod/.github/actions/setup-os/action.yml`

- **Purpose:** Composite GitHub Action that normalizes CI environment setup by dispatching to a distro-specific shell script.
- **Important symbols/configuration:**  
  - Reads `/etc/os-release` and uses `ID` as `DISTRO`.  
  - Persists `DISTRO` via `echo DISTRO="$DISTRO" >> $GITHUB_ENV`.  
  - Executes `${GITHUB_ACTION_PATH}/setup-${DISTRO}.sh`.
- **Dependencies:** GitHub Actions runtime, `/etc/os-release` presence, matching `setup-<id>.sh` script in action directory.
- **Integration role:** Single entrypoint for package/bootstrap logic across CI containers, avoiding duplication in workflow YAMLs.
- **Risks:** Unknown distro IDs fail at runtime (`setup-*.sh` missing); no explicit error handling or validation of `DISTRO`.
- **Study notes:** Key contract is naming convention (`setup-${ID}.sh`). Any new distro support must follow this exactly.

## `sources/base-system/kmod/.github/actions/setup-os/setup-alpine.sh`

- **Purpose:** Installs Alpine build/test toolchain and dev headers for kmod CI.
- **Important symbols/configuration:** `apk update` then `apk add` with compiler, meson, docs, compression, SSL, kernel dev headers.
- **Dependencies:** Alpine package repos; packages like `build-base`, `linux-stable-dev`, `zstd-dev`, `xz-dev`.
- **Integration role:** Provides Alpine-specific dependency resolution behind the shared action interface.
- **Risks:** No version pinning (reproducibility drift); `apk update` + install split can be flaky if repo state changes mid-run.
- **Study notes:** Alpine uses package names differing from Debian/Fedora; `linux-stable-dev` is the kernel-header anchor here.

## `sources/base-system/kmod/.github/actions/setup-os/setup-arch.sh`

- **Purpose:** Prepares Arch CI image, with explicit pacman keyring recovery before dependency install.
- **Important symbols/configuration:**  
  - Resets `/etc/pacman.d/gnupg`; runs `pacman-key --init/--populate`.  
  - Installs `archlinux-keyring`, then system upgrade/install via `pacman --noconfirm -Su`.
- **Dependencies:** Working pacman mirror/key servers; packages `clang`, `linux-headers`, `meson`, `scdoc`, etc.
- **Integration role:** Handles Arch’s signature/key-expiry instability in CI, then aligns toolchain with other distros.
- **Risks:** Full upgrade (`-Su`) increases nondeterminism; destructive keyring reset assumes ephemeral CI container.
- **Study notes:** Script intentionally trades reproducibility for robustness against transient keyring failures.

## `sources/base-system/kmod/.github/actions/setup-os/setup-debian.sh`

- **Purpose:** Installs Debian build/documentation dependencies non-interactively.
- **Important symbols/configuration:**  
  - `DEBIAN_FRONTEND=noninteractive`, `TZ=Etc/UTC`.  
  - `apt-get update` + `apt-get install --yes` with multilib, kernel headers, compression/crypto dev libs.
- **Dependencies:** Debian apt repos; packages including `build-essential`, `gcc-multilib`, `linux-headers-generic`, `gtk-doc-tools`.
- **Integration role:** Debian branch of shared setup action; establishes baseline compiler/docs/libs expected by CI.
- **Risks:** Unpinned apt packages; no cleanup (`apt-get clean`) so larger image layers in cached/containerized runs.
- **Study notes:** Debian/Ubuntu scripts are near-parallel; divergence should be reviewed together to avoid drift.

## `sources/base-system/kmod/.github/actions/setup-os/setup-fedora.sh`

- **Purpose:** Installs Fedora toolchain/sanitizer/kernel-devel stack and creates a compatibility `KDIR` symlink layout.
- **Important symbols/configuration:**  
  - `dnf update -y`, `dnf install -y` with sanitizer runtimes (`libasan`, `libubsan`, etc.) and `kernel-devel`.  
  - Creates `/usr/lib/modules/foo/build -> /usr/src/kernels/*`.
- **Dependencies:** Fedora dnf repos; kernel-devel tree in `/usr/src/kernels/`.
- **Integration role:** Supports CI scenarios expecting `/usr/lib/modules/<ver>/build`-style `KDIR`, even in containerized Fedora layout.
- **Risks:** `ln -s /usr/src/kernels/*` is fragile if zero/multiple kernel dirs; reruns may fail if symlink already exists.
- **Study notes:** The symlink hack is a distro-specific integration shim for kernel-module build path expectations.

## `sources/base-system/kmod/.github/actions/setup-os/setup-ubuntu.sh`

- **Purpose:** Installs Ubuntu CI dependencies, including coverage/network tooling in addition to build stack.
- **Important symbols/configuration:**  
  - Same noninteractive apt env as Debian.  
  - Includes `curl` and `gcovr` (not present in Debian script).
- **Dependencies:** Ubuntu apt repos; packages similar to Debian plus coverage tooling.
- **Integration role:** Ubuntu-specific dependency layer for shared setup action, likely supporting coverage/reporting jobs.
- **Risks:** Package drift across Ubuntu releases; unpinned versions can alter CI behavior over time.
- **Study notes:** Compare with Debian script when troubleshooting cross-distro CI differences; `gcovr` is a notable delta.

