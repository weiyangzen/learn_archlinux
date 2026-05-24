# Research: sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/opensuse/mkosi.build.chroot

Source group: `group-008513-d1ae5e44867b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/opensuse/mkosi.build.chroot`

- **Purpose**: Main openSUSE chroot build driver for `systemd` RPMs inside mkosi; patches upstream/openSUSE spec quirks, runs `rpmbuild`, retries on unpackaged files, then emits RPMs and sysext content.
- **Important symbols/config**:
  - `PKG_SUBDIR`, `GIT_SUBDIR`, `BUILDDIR`, `PACKAGEDIR`, `WITH_*`, `LLVM`, `SANITIZERS`, `MESON_OPTIONS`, `SOURCE_DATE_EPOCH` come from environment / `mkosi.functions`.
  - `TS`, `VERSION`, `RELEASE` control RPM version/release override and timestamp behavior.
  - `MKOSI_CFLAGS`, `MKOSI_LDFLAGS`, `MKOSI_MESON_OPTIONS` assemble compiler/linker/meson policy.
  - Runtime spec/filelist patching via `sed` + `mount --bind` avoids directly editing source files.
- **Dependencies**: `bash`, `find`, `sed`, `mount`, `rpm/rpmbuild/rpmspec macros`, `clang` (when LLVM), `realpath`, `grep`, `tee`, `cp`, plus helper `make_sysext_unsigned`.
- **Integration role**:
  - Consumes spec from `pkg/.../systemd.spec`.
  - Produces RPMs in `$BUILDDIR`, copies to `$PACKAGEDIR`.
  - Uses `/tmp/unpackaged-files` feedback loop to append missing entries to `files.systemd` and rebuild.
- **Risks / sharp edges**:
  - Appends to `/usr/lib/rpm/suse/macros`; repeated runs may accumulate overrides.
  - Bind-mount file substitutions and `/tmp` scratch usage can be fragile under concurrent builds.
  - `grep -v ".debug"` auto-appending to `files.systemd` can mask packaging issues.
  - Hardcoded meson `-Dtime-epoch=1744207869` may diverge from intended reproducibility policy.
- **Study notes**:
  - The script is a compatibility shim around openSUSE packaging lag (`TODO` markers indicate temporary hacks).
  - Retry logic is specifically designed to recover from `%files` mismatches without re-running prep.

---

### `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/opensuse/mkosi.conf`

- **Purpose**: mkosi preset for openSUSE build image package set.
- **Important symbols/config**:
  - `[Match] Distribution=opensuse` gates this config to openSUSE images.
  - `[Content] Packages=` lists base toolchain and packaging utilities (`clang`, `gcc-c++`, `rpm-build`, `git-core`, `sed`, `grep`, `xz`, etc.).
- **Dependencies**: openSUSE package naming and availability (not abstracted).
- **Integration role**: provides the baseline environment expected by `mkosi.prepare` and `mkosi.build.chroot`.
- **Risks / sharp edges**:
  - Distro/version package rename risk.
  - Optional build modes (sanitizers/coverage/etc.) may need extra packages beyond this static list.
- **Study notes**: this file is intentionally minimal; dynamic build requirements are handled later by `mkosi.prepare`.

---

### `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/opensuse/mkosi.prepare`

- **Purpose**: Pre-build dependency resolver for openSUSE chroot; installs static and dynamic RPM BuildRequires before actual package build.
- **Important symbols/config**:
  - Early exit on `"$1" == "build"` or `NO_BUILD`.
  - Uses `rpmspec --buildrequires --with upstream` for static requirements.
  - Filters out `systemd`, `/bin/sh`, `rpmlib(`, `udev` before install.
  - Loop runs `rpmbuild -bd`; on exit code `11`, reads generated `*.buildreqs.nosrc.rpm` to discover dynamic BuildRequires, installs delta, retries.
- **Dependencies**: `mkosi-chroot`, `rpmspec`, `rpmbuild`, `rpm`, `mkosi-install`, `grep`, `sort`, `uniq`, `xargs`, `/tmp` files.
- **Integration role**: prepares the chroot so `mkosi.build.chroot` can run with full dependency closure.
- **Risks / sharp edges**:
  - Broad filter regex (`udev`, `systemd`) may drop legitimate dependency names.
  - Assumes rpmbuild exit code `11` semantics for dynamic buildreq flow.
  - `/tmp/buildrequires` state and newline `xargs` behavior can be brittle in edge cases.
- **Study notes**:
  - This script is dependency orchestration only (`-bd`), not binary build.
  - The static+dynamic merge pattern is key to supporting spec-level conditional BuildRequires.

