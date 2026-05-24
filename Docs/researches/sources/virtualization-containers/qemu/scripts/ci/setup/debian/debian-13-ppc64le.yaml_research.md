# Research: sources/virtualization-containers/qemu/scripts/ci/setup/debian/debian-13-ppc64le.yaml

Source group: `group-036622-2978d58ca08c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/scripts/ci/setup/debian/debian-13-ppc64le.yaml`

### Purpose
Auto-generated CI dependency manifest for building/testing QEMU on **Debian 13** targeting **`ppc64le`**.  
Header shows provenance from `lcitool variables --host-arch ppc64le debian-13 qemu` (libvirt CI tooling), so this file is generated infrastructure input rather than hand-maintained logic.

### Important Symbols / Configuration
- Top-level key: `packages:`
- Value: flat list of Debian package names to install in CI image/environment.
- Config dimensions encoded in filename + generator command:
  - distro/version: `debian-13`
  - host arch: `ppc64le`
  - project profile: `qemu`

### Dependencies (what this manifest enables)
- Toolchain/build system: `gcc`, `clang`, `llvm`, `make`, `ninja-build`, `pkgconf`, `ccache`, `bison`, `flex`, `rustc`, `bindgen`.
- Core libs for QEMU feature matrix: graphics/UI (`libgtk-3-dev`, `libsdl2-dev`, `libvirglrenderer-dev`), storage/network (`libiscsi-dev`, `librbd-dev`, `libnfs-dev`, `libslirp-dev`), security/system (`libseccomp-dev`, `libselinux1-dev`, `libcap-ng-dev`, `libsystemd-dev`), device/virt infra (`libfdt-dev`, `liburing-dev`, `libbpf-dev`, `libxdp-dev`).
- Testing/docs/helpers: `gcovr`, `python3-*` docs/testing packages, `swtpm`, `socat`, `sparse`, `tesseract-ocr`, `vulkan-tools`.

### Integration Role
This file is part of CI environment bootstrap under `scripts/ci/setup/debian/`; likely consumed by setup automation that installs listed packages before configure/build/test. It standardizes reproducible dependency resolution for one distro+arch lane.

### Risks
- **Manual edits may be lost**: explicit auto-generated header indicates regeneration pipeline ownership.
- **Arch/repo availability risk**: some packages may lag or be missing on `ppc64le` mirrors, causing CI breakage.
- **Large dependency surface**: broad package set increases setup time and exposure to transient apt failures.
- **Feature coupling**: package removals can silently disable or fail specific QEMU subsystems/tests.

### Study Notes
- Treat as generated artifact; inspect generator inputs/profiles (lcitool/libvirt-ci) for authoritative changes.
- Useful follow-up: diff against other arch manifests to identify arch-specific enablement and expected CI coverage differences.
- Map notable `*-dev` packages to QEMU configure options to understand which features this lane is intended to validate.

