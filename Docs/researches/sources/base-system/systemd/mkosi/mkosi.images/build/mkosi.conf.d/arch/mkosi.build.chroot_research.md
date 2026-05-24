# Research: sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/arch/mkosi.build.chroot

Source group: `group-008506-2e0080df4f3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/arch/mkosi.build.chroot`

- **Purpose:** Arch-specific mkosi build-stage driver that repackages systemd using Arch `makepkg`, with developer/sanitizer/coverage-oriented build defaults.
- **Important symbols/config:**
  - Inputs/guards: `$1=="clangd"` early exit; requires `pkg/$PKG_SUBDIR/PKGBUILD`.
  - Build knobs: `LLVM`, `SANITIZERS`, `COVERAGE`, `WIPE`, `WITH_DEBUG`, `WITH_TESTS`, `NO_BUILD`-adjacent envs.
  - Toolchain flags: `MKOSI_CFLAGS`, `MKOSI_LDFLAGS`, Meson options via `MESON_EXTRA_CONFIGURE_OPTIONS`.
  - Repro/versioning: `pkgver` from `meson.version`; `pkgrel` from `SOURCE_DATE_EPOCH` (or current time).
- **Dependencies:** `bash`, `makepkg`, `sed`, `tee`, `mount`, `realpath`, `date`, optional `clang` runtime dir, Arch packaging repo layout (`PKGBUILD`, patches/config files).
- **Integration role:** Bridges upstream source/build dirs into Arch packaging expectations using symlink + `--noextract` strategy; emits `.pkg.tar` artifacts into `$PACKAGEDIR` for mkosi pipeline consumption.
- **Risks/fragility:**
  - `sed` rewrites assume stable `PKGBUILD` line formats (`pkgver=`, `pkgrel=`, specific Meson args).
  - Appending `/etc/makepkg.conf` each run can accumulate settings (mitigated if mkosi rootfs overlay is ephemeral).
  - Root check bypass via `EUID=123` and lint disabling are pragmatic hacks; may break if `makepkg` behavior changes.
  - Timestamp-based `pkgrel` harms reproducibility unless `SOURCE_DATE_EPOCH` is pinned.
  - Temporary sanitizer workaround (`-fno-sanitize=function`) is intentionally technical debt.
- **Study notes:** The symlink indirection (`systemd`, `build`, `src`) is key to understanding why Arch package assets and upstream tree both appear under `src/` when using `--noextract`.

### FILE: `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/arch/mkosi.conf`

- **Purpose:** Minimal mkosi config fragment that activates only for Arch and seeds base packages required for build images.
- **Important symbols/config:** `[Match] Distribution=arch`; `[Content] Packages=` includes `base`, `base-devel`, `diffutils`, `erofs-utils`, `git`, `liburing`.
- **Dependencies:** mkosi config parser + Arch package repositories providing listed packages.
- **Integration role:** Establishes the baseline Arch build root so `mkosi.prepare`/`mkosi.build.chroot` can run tooling and package workflows.
- **Risks:** Package list is intentionally small; missing tools must come from later dependency resolution (`makedepends` install in prepare step).

### FILE: `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/arch/mkosi.prepare`

- **Purpose:** Pre-build hook that installs Arch `makedepends` from the packaging `PKGBUILD`, unless running in `build` mode or `NO_BUILD` is set.
- **Important symbols/config:**
  - Early exits: `"$1" == "build"` or `((NO_BUILD))`.
  - Validates `pkg/$PKG_SUBDIR/PKGBUILD` presence.
  - Sources PKGBUILD with `_systemd_UPSTREAM=1` and calls `mkosi-install "${makedepends[@]}"`.
- **Dependencies:** `bash`; mkosi helper `mkosi-install`; PKGBUILD structure providing `makedepends` array.
- **Integration role:** Ensures the chroot has all package build prerequisites before the main `makepkg` execution in `mkosi.build.chroot`.
- **Risks:** Sourcing `PKGBUILD` executes shell code from packaging repo; behavior depends on PKGBUILD side effects and correctness of `makedepends` content.

