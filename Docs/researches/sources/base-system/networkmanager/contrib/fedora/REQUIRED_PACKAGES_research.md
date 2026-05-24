# Research: sources/base-system/networkmanager/contrib/fedora/REQUIRED_PACKAGES

Source group: `group-003892-c6634afc48ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/contrib/fedora/REQUIRED_PACKAGES`

### Purpose
Fedora/RHEL helper script to install a broad set of build/development dependencies for NetworkManager, with optional “extra” developer convenience packages and graceful handling of distro/version package mismatches.

### Important symbols and configuration
- `set -xe`: exits on errors and prints executed commands.
- `DNF=...`: chooses `dnf` if available, otherwise `yum`.
- `SUDO`: empty when running as root; otherwise `sudo`.
- `install()`: install wrapper:
  - If `NM_INSTALL` is set, calls that command instead of package manager.
  - Else runs `$SUDO $DNF install -y ...`.
- `install_ignore_missing()`: installs package-by-package and ignores failures (`|| :`).
- `NM_NO_EXTRA`:
  - `!= 1`: includes convenience packages (`bash-completion`, `cscope`).
  - `== 1`: skips extras (useful for lean CI setups).

### Dependencies and package scope
- Core build/toolchain: `gcc-c++`, `clang`, `meson`, `gettext-devel`, `rpm-build`, `vala`, etc.
- NM-related libs/dev headers: `dbus-devel`, `glib`/GI docs/tools, `gnutls-devel`, `nss-devel`, `polkit-devel`, `systemd-devel`, `libndp-devel`, `libbpf-devel`, `libnvme-devel`, etc.
- Runtime/test/dev helpers: `jq`, `valgrind`, `python3-dbus`, `python3-gobject`, `python3-pexpect`, `ppp`, `iptables`, `ethtool`.
- Missing-tolerant install list includes packages known to vary by distro/release (`dhclient`, `teamd-devel`, `qt-devel`, `libasan`, `libubsan`, etc.).

### Integration role
Acts as contributor/bootstrap infra under `contrib/fedora`, likely used by developers or local CI-like setup to prepare a Fedora/RHEL environment for building and testing NetworkManager without requiring exact package parity across releases.

### Risks / caveats
- Broad package list may pull in more than strictly required (larger footprint).
- `set -e` makes the main bulk install fail hard on a single missing/conflicting package; only the second phase is tolerant.
- Uses command names/paths as install targets (`/usr/bin/clang-format`, `/usr/bin/xargs`), relying on package manager path-provides behavior.
- `NM_INSTALL` override is powerful but can hide failures or alter behavior if misconfigured.

### Study notes
- Two-phase strategy is key: strict install for expected deps, tolerant install for distro-variant deps.
- Environment toggles to remember:
  - `NM_INSTALL` for custom installer hook.
  - `NM_NO_EXTRA=1` for minimal/non-convenience setup.
- Script is distro-specific operational glue, not a canonical dependency manifest for all environments.

