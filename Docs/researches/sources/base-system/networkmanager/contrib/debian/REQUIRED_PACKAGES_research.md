# Research: sources/base-system/networkmanager/contrib/debian/REQUIRED_PACKAGES

Source group: `group-003890-bef3443dbaf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/contrib/debian/REQUIRED_PACKAGES`

### Purpose
Bootstrap Debian/Ubuntu environments with a broad package set for building and developing NetworkManager. It is a convenience installer, not a strict minimal dependency lockfile.

### Important symbols / configuration
- `set -xe`: exits on unhandled errors and echoes commands.
- `SUDO` detection:
  - empty when run as root
  - `sudo` when non-root (`EUID` check)
- `install()`: installs packages via:
  - custom installer command from `NM_INSTALL` (if set), or
  - default `apt-get install -y`
- `install_ignore_missing()`: installs packages one-by-one and suppresses failures (`|| :`), used for optional/legacy packages.

### Dependency surface
- Assumes Debian-family tooling: `apt-get`, package naming conventions, optional `sudo`.
- Installs build/runtime/dev tooling across domains:
  - toolchain/build: `clang`, `meson`, `pkg-config`, `intltool`, `gtk-doc-tools`
  - core libs/dev headers: `libglib2.0-dev`, `libdbus-1-dev`, `libsystemd-dev`, `libudev-dev`, etc.
  - networking stack/tools: `iproute2`, `iptables`, `dnsmasq`, `ppp`, `bpftool`
  - Python bindings/tools: `python3-dbus`, `python3-gi`, `python3-pip`, `python3-setuptools`, `python3-pexpect`
  - optional/older compatibility packages (Python 2 era / older Ubuntu): `python-dbus`, `python-gi`, `libgcrypt11-dev`, etc.

### Integration role
Lives under `contrib/debian`, so it functions as contributor setup automation for Debian/Ubuntu dev machines/CI images, complementing (not replacing) formal build definitions.

### Risks / caveats
- Not reproducible: package availability/version varies by distro release.
- Broad package list may over-install beyond strict needs.
- Legacy package blocks indicate drift over time; stale names can fail.
- `install_ignore_missing()` can hide meaningful dependency gaps.
- Requires privileged installs (root/sudo).

### Study notes
- `NM_INSTALL` provides a useful extension point (e.g., wrappers/logging/containers).
- The script documents compatibility history inline (20.04 vs 22.04 vs 18.04 era packages).
- For reliability, pair this with version-specific package manifests per distro release if exact reproducibility is needed.

