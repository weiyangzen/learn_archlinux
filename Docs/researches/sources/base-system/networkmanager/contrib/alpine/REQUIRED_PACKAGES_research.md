# Research: sources/base-system/networkmanager/contrib/alpine/REQUIRED_PACKAGES

Source group: `group-003886-e072695fc105`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/contrib/alpine/REQUIRED_PACKAGES`

### Purpose
Bootstrap script for Alpine Linux that installs the full build/test dependency set expected by NetworkManager’s Alpine contrib workflow.

### Important symbols / configuration
- `#!/bin/sh`: POSIX shell entrypoint.
- `set -ex`:
  - `-e` exits on first failing command.
  - `-x` prints commands for traceability in CI/logs.
- `apk update`: refreshes package index before install.
- `apk add \ ...`: bulk install list, grouped implicitly by need:
  - Toolchain/build system: `alpine-sdk`, `gcc`, `clang`, `meson`, `autoconf`, `linux-headers`, `musl-dev`
  - Core libs/dev headers: `dbus-dev`, `gnutls-dev`, `libnl3-dev`, `libbpf-dev`, `nss-dev`, `polkit-dev`, etc.
  - Networking/runtime tools: `iproute2`, `iptables`, `ppp`, `mobile-broadband-provider-info`
  - Language/bindings/testing/docs: `python3`, `py3-dbus`, `py3-gobject3`, `vala`, `gtk-doc`, `valgrind`
  - Source/build helpers: `git`, `bash`, `intltool`, `vim`

### Dependencies
Directly depends on Alpine package manager (`apk`) and repository availability.  
No in-repo function imports; this is environment provisioning.

### Integration role
Acts as a prerequisite installer for contributors/CI building NetworkManager on Alpine. It codifies a reproducible baseline of system packages expected by build scripts and optional feature detection.

### Risks
- Unpinned package versions can change behavior over time (build drift).
- `apk update` + latest repos may reduce reproducibility for long-term CI.
- Broad package surface increases install time and potential breakage from repo/package renames.
- Requires root privileges and network access.

### Study notes
- Treat this as an Alpine-specific dependency manifest, not a generic runtime installer.
- Map each `*-dev` package to corresponding NetworkManager feature toggles when auditing minimal builds.
- If reproducibility matters, consider pinning Alpine release/repositories and package versions externally (container tag/lock strategy).

