# Research: sources/base-system/util-linux/libmount/Makemodule.am

Source group: `group-009259-b80e4092f7b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/libmount/COPYING`
**Purpose**
- Declares `libmount` licensing terms: LGPL `2.1-or-later`.
- Points to canonical full license text at `../Documentation/licenses/COPYING.LGPL-2.1-or-later`.

**Important symbols/config**
- No build/runtime symbols.
- Legal identifier is effectively “LGPL-2.1-or-later”.

**Dependencies**
- Depends on presence of the referenced top-level license file for complete distribution compliance.

**Integration role**
- Included in distribution metadata (also referenced by build scripts) to satisfy open-source licensing obligations.

**Risks**
- If the referenced license file is missing in packaged artifacts, compliance/documentation may be incomplete.
- License interpretation mismatch if downstream expects a different SPDX tag format.

**Study notes**
- Cross-check with packaging manifests to ensure this file and the referenced full LGPL text are both shipped.

---

## `sources/base-system/util-linux/libmount/Makemodule.am`
**Purpose**
- Automake module wiring for `libmount` when `BUILD_LIBMOUNT` is enabled.

**Important symbols/config**
- Conditional gates: `BUILD_LIBMOUNT`, `ENABLE_GTK_DOC`.
- Includes submodule make fragments:
  - `libmount/src/Makemodule.am`
  - `libmount/python/Makemodule.am`
  - `libmount/samples/Makemodule.am`
- Adds docs subdir only under `ENABLE_GTK_DOC`.
- Installs pkg-config file via `pkgconfig_DATA += libmount/mount.pc`.
- Distributes legal file via `EXTRA_DIST += libmount/COPYING`.

**Dependencies**
- Relies on Automake variables/macros and included sub-Makefiles.
- Depends on generated/available `libmount/mount.pc`.

**Integration role**
- Legacy/Autotools build entrypoint for assembling libmount sources, Python bindings, samples, docs, and pkg-config metadata.

**Risks**
- Feature skew versus Meson build if conditions/files diverge.
- Silent omission of docs or pkg-config metadata if flags/variables are mis-set.

**Study notes**
- Compare this file’s inclusion set with `meson.build` to detect build-system drift.

---

## `sources/base-system/util-linux/libmount/meson.build`
**Purpose**
- Primary Meson build definition for `libmount`: header generation, source selection, static/shared libs, dependency wiring, tests, pkg-config, and Python subdir.

**Important symbols/config**
- Early disable path: `if not build_libmount ... subdir_done()`.
- Generated config header: `configure_file(... src/libmount.h.in -> libmount.h)` with `LIBMOUNT_{VERSION,MAJOR,MINOR,PATCH}`.
- Core source list in `lib_mount_sources`; Linux-only additions gated by `if LINUX`; Btrfs source gated by `enable_btrfs`.
- Hard requirement check: error if both `dirfd` and `ddfd` unavailable when building libmount.
- Internal static object aggregation: `lib__mount = static_library('_mount', ...)`.
- Public static artifact/dependency: `mount_static_dep`.
- Shared library `lib_mount = library('mount', ...)` with optional linker version script `src/libmount.sym` if supported.
- Dependency shaping:
  - Required baseline: `blkid`, `lib_common`, realtime libs.
  - Optional/conditional: SELinux, cryptsetup vs `dlopen` path, systemd via `USE_LIBMOUNT_UDEV_SUPPORT`.
- `pkgconfig.generate(...)` and `meson.override_dependency('mount', mount_dep)` for modern Meson consumers.
- Test executables under `program_tests`, with `-DTEST_PROGRAM`, plus symlink helper setup in build root.
- Includes `subdir('python')`.

**Dependencies**
- Internal: `lib_common`, generated/common vars (`pc_version`, `dir_include`, `conf`, etc.) from parent Meson context.
- External: `blkid`, optional `selinux`, `cryptsetup`/`dl`, `systemd`, realtime libs.
- Toolchain capability checks via compiler linker-arg probing.

**Integration role**
- Central integration point connecting platform features, optional subsystems, ABI control, tests, and downstream consumption (`pkg-config` and Meson dependency override).

**Risks**
- Conditional complexity may produce platform-specific build gaps (Linux vs non-Linux paths).
- ABI/export instability risk if version-script support is unavailable on a toolchain.
- Runtime capability differences based on `cryptsetup_dlopen` and udev/systemd options.
- Test harness symlink step (`ln -srf`) assumes environment/tool behavior compatible with Meson run commands.

**Study notes**
- Map each feature flag (`build_libmount`, `LINUX`, `enable_btrfs`, `USE_LIBMOUNT_UDEV_SUPPORT`, `cryptsetup_dlopen`) to expected compiled objects and linked libs.
- Verify parity with Autotools (`Makemodule.am`) to avoid missing sources/features across build systems.
- Inspect `src/libmount.sym` for exported ABI surface and versioning intent.

---

## `sources/base-system/util-linux/libmount/mount.pc.in`
**Purpose**
- Template for generating `mount.pc` (pkg-config metadata) for downstream build integration.

**Important symbols/config**
- Variable placeholders: `@prefix@`, `@exec_prefix@`, `@usrlib_execdir@`, `@includedir@`, `@LIBMOUNT_VERSION@`.
- Package identity:
  - `Name: mount`
  - `Description: mount library`
  - `Version: @LIBMOUNT_VERSION@`
- Dependency exposure:
  - `Requires.private: blkid @LIBSELINUX@ @LIBCRYPTSETUP@`
  - `Libs.private: @LIBDL@`
- Consumer flags:
  - `Cflags: -I${includedir}/libmount`
  - `Libs: -L${libdir} -lmount`

**Dependencies**
- Generated by configure/meson substitution pipeline.
- Correctness depends on substituted optional dependency tokens (`@LIBSELINUX@`, `@LIBCRYPTSETUP@`, `@LIBDL@`).

**Integration role**
- Standard interface for third-party projects to discover include paths, linker flags, and transitive private deps for libmount.

**Risks**
- Incorrect placeholder substitution can leak empty/broken dependency entries.
- `Requires.private` choices affect static linking reliability in downstream consumers.
- Mis-set `libdir`/`includedir` can break cross-compilation or multi-lib installs.

**Study notes**
- Validate generated `mount.pc` in build artifacts across feature combinations (with/without SELinux/cryptsetup/dlopen).
- Compare runtime linkage expectations with `meson.build` dependency branches to ensure pkg-config metadata stays accurate.

