# Research: sources/arch-packaging/packages/linux/PKGBUILD

## Purpose
Primary Arch packaging build script for producing split kernel packages: runtime kernel, headers, and documentation.

## Important Symbols / Config
- Core identity: `pkgbase=linux`, `pkgver=7.0.9.arch1`, `pkgrel=1`.
- Split outputs via `pkgname=(linux linux-headers linux-docs)` and generated `package_*` functions.
- Source model:
  - Upstream kernel tarball/signature from kernel.org.
  - Arch patch/signature from GitHub releases (`$_srctag`).
  - Local architecture config (`config.x86_64`).
- Trust/integrity:
  - `validpgpkeys` includes Linus, Greg KH, Arch maintainer.
  - `sha256sums` and `b2sums` pinned; signatures marked `SKIP` for checksum because PGP-verified.
- Reproducibility metadata:
  - `KBUILD_BUILD_HOST`, `KBUILD_BUILD_USER`, timestamp derived from `SOURCE_DATE_EPOCH` when present.
- Build stages:
  - `prepare()`: set localversion files, apply patches, seed `.config`, run `olddefconfig`, capture kernel release.
  - `build()`: `make all`, generate BPF `vmlinux.h`, build HTML docs.
  - `_package()`: install kernel image/modules and module metadata.
  - `_package-headers()`: assemble full external-module build tree, arch pruning, strip binaries, symlink into `/usr/src`.
  - `_package-docs()`: install built docs and symlink under `/usr/share/doc`.

## Dependencies
- Toolchain/build deps: GCC/glibc, binutils, libelf, openssl, pahole, Rust toolchain, compression libs, plus doc generation stack.
- Runtime package deps:
  - `linux`: `coreutils`, `initramfs`, `kmod` plus optional firmware/scheduler/regdb.
  - `linux-headers`: build-userland deps for out-of-tree modules.
- Relies on Arch packaging conventions (`makepkg`, split package function naming, `pkgdir`).

## Integration Role
- Central integration artifact connecting upstream kernel source, Arch downstream patching, architecture config, and repository package outputs.
- Defines ABI/version paths (`/usr/lib/modules/<kernelrelease>`) that downstream tooling (`mkinitcpio`, module builders) depends on.
- Exposes virtual provides/replaces for compatibility with legacy module packages.

## Risks
- High maintenance sensitivity: any config, patch, or dependency drift can break compile/install stages.
- Conditional installs based on kernel config (`CONFIG_*`) can fail if expected build outputs are missing.
- Aggressive stripping/pruning in headers package can impact niche external module build workflows.
- External URL/signature/key rotation requires synchronized updates.

## Study Notes
- Script is intentionally comprehensive and optimized for Arch ecosystem expectations (systemd hibernation path, mkinitcpio naming, out-of-tree module ergonomics).
- Rust and BPF tooling are first-class in build outputs, reflecting modern kernel feature support requirements.
