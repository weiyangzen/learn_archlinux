# Research: sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/centos-fedora/mkosi.build.chroot

Source group: `group-008508-dba83699c9cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/centos-fedora/mkosi.build.chroot`

- **Purpose**
  - CentOS/Fedora-specific mkosi build-stage script that runs `rpmbuild -bb` in-place for `systemd.spec`, produces binary RPMs, and then generates an unsigned sysext payload.
- **Important symbols/config**
  - `PKG_SUBDIR`, `BUILDDIR`, `PACKAGEDIR`, `LLVM`, `WITH_DEBUG`, `WITH_TESTS`, `WITH_DOCS`, `SANITIZERS`, `COVERAGE`, `WIPE`, `MESON_VERBOSE`, `MESON_OPTIONS`, `CFLAGS`, `LDFLAGS` (mostly sourced via `mkosi/mkosi.functions` and environment).
  - `TS` from `SOURCE_DATE_EPOCH` fallback `date +%s`; `VERSION` from `meson.version`; `RELEASE` formatted from `TS`.
  - `COMMON_MACRO_OVERRIDES`: toolchain select (`clang`/`gcc`), disables `_fortify_level`, undefines `_lto_cflags`, and hardening cfg overrides for clang.
  - `MKOSI_CFLAGS`, `MKOSI_LDFLAGS`, `MKOSI_MESON_OPTIONS`: assembled dynamically based on debug/sanitizer/coverage/wipe settings.
  - For older RPM (`< 4.19.91`), appends a macro workaround into `/usr/lib/rpm/redhat/macros` to restore debuginfo behavior with `--build-in-place`.
- **Dependencies**
  - Commands: `rpm`, `rpmbuild`, `clang`, `meson` (via macros), `tee`, `realpath`, `cp`, shell tooling.
  - Local helper: `. mkosi/mkosi.functions`, and function `make_sysext_unsigned`.
- **Integration role**
  - Core builder for this distro family under mkosi image build flow; consumes prepared spec/build deps and emits RPM artifacts into `$PACKAGEDIR`.
- **Risks**
  - Mutates `/usr/lib/rpm/redhat/macros` in chroot; behavior depends on chroot lifecycle isolation.
  - Disables multiple BRP checks/transformations (`strip`, `rpath` check, shebang mangling, etc.), which is pragmatic for dev builds but can hide packaging/runtime issues.
  - Relies on many env toggles; mis-set flags can silently alter hardening/sanitizer/debug outcomes.
  - `cp "$BUILDDIR"/*.rpm` and `/var/tmp/BUILD/*/BUILDROOT` glob assumptions may fail if layout differs.
- **Study notes**
  - Read `mkosi/mkosi.functions` first to resolve variable semantics.
  - Cross-check TODO anchors (RPM issue 3042, Meson PR 12835, systemd issue 29972) to understand when compatibility code can be removed.

---

### `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/centos-fedora/mkosi.conf`

- **Purpose**
  - mkosi profile fragment that applies only to `centos`/`fedora` and injects build packages required by this pipeline.
- **Important symbols/config**
  - `[Match] Distribution=|centos` and `Distribution=|fedora`.
  - `[Content] Packages=` list includes toolchain/debug/runtime pieces: `clang-devel`, `compiler-rt`, `gdb`, `git-core`, `libasan`, `liburing-devel`, `libubsan`, `rpm-build`, `which`.
- **Dependencies**
  - Consumed by mkosi config merger/resolver for distro-targeted image composition.
- **Integration role**
  - Ensures base image has required RPM and compiler tooling before `prepare`/`build` scripts run.
- **Risks**
  - Package naming/version availability can drift across Fedora/CentOS releases.
  - Missing package here causes failures later in `mkosi.prepare`/`mkosi.build.chroot`.
- **Study notes**
  - Compare with sibling distro config fragments to identify minimal shared vs distro-specific package sets.

---

### `sources/base-system/systemd/mkosi/mkosi.images/build/mkosi.conf.d/centos-fedora/mkosi.prepare`

- **Purpose**
  - Pre-build dependency resolver for CentOS/Fedora: installs static `BuildRequires`, then iteratively resolves dynamic build requirements via `rpmbuild -br`.
- **Important symbols/config**
  - Early skip when invoked for `"build"` or when `NO_BUILD` is set.
  - Validates existence of `pkg/$PKG_SUBDIR/systemd.spec`.
  - Static deps path:
    - `mkosi-chroot rpmspec --buildrequires ...`  
    - Filters out selected entries (`systemd`, `/bin/sh`, `rpmlib(`, `udev`, `grubby`, `sdubby`)
    - Installs via `mkosi-install`.
  - Compatibility workaround:
    - Removes `Source0` into `/tmp/systemd.spec`, bind-mounts onto original spec path before `rpmbuild -br`.
  - Dynamic deps loop:
    - Runs `rpmbuild -br --build-in-place`.
    - On exit code `11`, queries generated `*.buildreqs.nosrc.rpm`, computes newly missing deps, installs, and retries.
- **Dependencies**
  - `mkosi-chroot`, `mkosi-install`, `rpmspec`, `rpmbuild`, `rpm`, `grep`, `sort`, `uniq`, `xargs`, `sed`, `mount`.
- **Integration role**
  - Feeds fully satisfied build environment into `mkosi.build.chroot`; this is the dependency convergence stage.
- **Risks**
  - Bind mount of modified spec is not explicitly unmounted in-script; cleanup relies on outer environment/lifecycle.
  - Text filtering can accidentally exclude needed deps if naming assumptions change.
  - Retry loop may stall if repos are broken or unresolved dynamic deps persist.
- **Study notes**
  - The `-br` + `Source0` workaround is explicitly transitional for CentOS Stream 9; track TODO to switch to `-bd`.
  - Useful to compare with non-RPM distro prepare scripts to separate generic mkosi flow from RPM-specific logic.

