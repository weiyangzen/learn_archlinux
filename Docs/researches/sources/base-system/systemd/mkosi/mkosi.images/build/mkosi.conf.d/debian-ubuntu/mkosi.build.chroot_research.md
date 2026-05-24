# Research: sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.build.chroot

Source group: `group-008510-d44b712aadfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.build.chroot`

- **Purpose:** Orchestrates Debian/Ubuntu package build of `systemd` inside mkosi chroot, including Debian packaging overlay, build invocation, failure diagnosis, and artifact staging.
- **Important symbols/config:**
  - Early exit for `clangd` mode (`$1 == clangd`).
  - Requires `pkg/$PKG_SUBDIR/debian` to exist (packaging rules cloned beforehand).
  - Build tuning via `MKOSI_CFLAGS`, `MKOSI_LDFLAGS`, `MKOSI_MESON_OPTIONS`; reacts to `LLVM`, `SANITIZERS`, `WIPE`, `COVERAGE`, `WITH_TESTS`, `WITH_DOCS`, `WITH_DEBUG`, `MESON_VERBOSE`, `VCS_TAG`, `SOURCE_DATE_EPOCH`.
  - Uses `dpkg-architecture --query DEB_HOST_GNU_TYPE` to bind build dir to `obj-$DEB_HOST_GNU_TYPE`.
  - Rewrites `debian/changelog` with timestamped synthetic entry for build versioning.
  - `build()` sets compiler/linker env, Debian build options/profiles, Meson flags (`CONFFLAGS_UPSTREAM`), then runs `dpkg-buildpackage --build=binary`.
  - On build failure, computes installed-vs-packaged diff and retries by appending unpackaged files to `debian/systemd.install`.
  - Final artifact copy/cleanup moves `*.deb`/`*.ddeb` into `$PACKAGEDIR` and `$BUILDDIR`, removing `systemd-standalone-*`.
- **Dependencies:** `bash`, `mount/umount`, `realpath`, `clang` (when LLVM), `dpkg-buildpackage`, `dpkg-architecture`, `awk`, `grep`, `sed`, `xargs`, `find`, `comm`, `sort`, Debian packaging metadata (`debian/control`, `debian/*.install`, `debian/not-installed`).
- **Integration role:** Core Debian/Ubuntu build backend for mkosi image pipeline; bridges upstream source tree and Debian packaging layout, then emits installable packages for later image assembly/testing.
- **Risks:**
  - Heavy reliance on bind mounts and temp files under `/tmp`; cleanup correctness is critical.
  - Auto-appending unpackaged files can mask packaging discipline issues if used repeatedly.
  - Hardcoded `-Dtime-epoch=1744207869` and synthetic changelog may affect reproducibility expectations across workflows.
  - Conditional sanitizer/linker behavior can diverge between LLVM and GCC paths.
- **Study notes:** Focus on `build()` env contract and failure-retry path (`/tmp/installed-files` vs `/tmp/packaged-files`), since that is where packaging/debug behavior is most non-trivial.

---

### `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.conf`

- **Purpose:** mkosi config fragment that activates for Debian/Ubuntu and declares required packages in the build image.
- **Important symbols/config:**
  - `[Match]` limits applicability to `Distribution=|debian` and `Distribution=|ubuntu`.
  - `[Content] Packages=` includes build/runtime helpers: `apt`, `clangd`, `erofs-utils`, `git-core`, `liburing-dev`, `dpkg-dev`, `mount`, plus optional exact `libclang-rt-dev`.
- **Dependencies:** mkosi config parser and Debian/Ubuntu package repositories.
- **Integration role:** Ensures chroot image has tooling expected by `mkosi.prepare` and `mkosi.build.chroot` scripts.
- **Risks:**
  - Package naming/repo availability differences across distro releases could break setup.
  - `?exact-name(libclang-rt-dev)` is conditional; LLVM sanitizer path may behave differently if absent.
- **Study notes:** This file is minimal but critical for environment parity; compare package list with commands used in the build script to detect drift.

---

### `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/debian-ubuntu/mkosi.prepare`

- **Purpose:** Pre-build step to install Debian build dependencies for the upstream package source.
- **Important symbols/config:**
  - Exits when invoked for `"build"` phase or when `NO_BUILD` is set.
  - Validates `pkg/$PKG_SUBDIR/debian` exists before proceeding.
  - Runs `DEB_BUILD_PROFILES="pkg.systemd.upstream" apt-get build-dep .` inside `pkg/$PKG_SUBDIR`.
- **Dependencies:** `bash`, `apt-get`, Debian packaging metadata in source subtree (`debian/control` etc.).
- **Integration role:** Dependency bootstrap stage before chroot build; prepares package build prerequisites aligned with `pkg.systemd.upstream` profile.
- **Risks:**
  - Fails hard if packaging subtree is missing (expected but operationally common if clone/init step skipped).
  - `apt-get build-dep` depends on host/container apt sources being correctly configured.
- **Study notes:** Keep this aligned with build profiles used later in `mkosi.build.chroot`; mismatch could cause hidden dependency or feature skew.

