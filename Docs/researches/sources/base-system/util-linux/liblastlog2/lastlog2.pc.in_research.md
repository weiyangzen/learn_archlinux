# Research: sources/base-system/util-linux/liblastlog2/lastlog2.pc.in

Source group: `group-009255-2ef4e123fe7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/liblastlog2/COPYING`
- **Purpose**: Defines licensing for `liblastlog2` as BSD 2-Clause (copyright 2023, Thorsten Kukuk).
- **Important symbols/configuration**: Standard BSD-2 conditions for source/binary redistribution and warranty/liability disclaimer.
- **Dependencies**: None (legal text only).
- **Integration role**: Included in distribution metadata (referenced by build files) to satisfy license obligations.
- **Risks**: Packaging/compliance risk if omitted from binary/source redistributions.
- **Study notes**: Confirms permissive licensing; compatible with broad distro reuse.

## FILE: `sources/base-system/util-linux/liblastlog2/Makemodule.am`
- **Purpose**: Automake module wiring for building/installing `liblastlog2` components when enabled.
- **Important symbols/configuration**:
  - `if BUILD_LIBLASTLOG2` gate controls inclusion.
  - Includes `man/Makemodule.am` and `src/Makemodule.am`.
  - Installs `lastlog2.pc` via `pkgconfig_DATA`.
  - Tracks `lastlog2.pc` in `PATHFILES`.
  - Ships `COPYING` via `EXTRA_DIST`.
- **Dependencies**: Relies on automake variables and subordinate module files.
- **Integration role**: Connects docs, source build rules, pkg-config metadata, and license file into util-linux build/distribution flow.
- **Risks**: If `BUILD_LIBLASTLOG2` is off, no library/man/pkg-config artifacts are produced; downstream features depending on it may be absent.
- **Study notes**: Mirrors Meson gating behavior conceptually (`build_liblastlog2`).

## FILE: `sources/base-system/util-linux/liblastlog2/README.md`
- **Purpose**: Design rationale and operational overview for `lastlog2` (Y2038-safe replacement for legacy `lastlog`).
- **Important symbols/configuration**:
  - Core problem: legacy `/var/log/lastlog` uses 32-bit `time_t` in some glibc bi-arch scenarios.
  - `lastlog2` approach:
    - SQLite3 backend.
    - Data collection via PAM module.
    - Compatibility-oriented output.
    - Import path from old `/var/log/lastlog`.
    - Storage scales with user count, not max UID sparsity.
  - Critical requirement: build with **64-bit `time_t`** on 32-bit arch to actually be Y2038-safe.
  - Default DB path: `/var/lib/lastlog/lastlog2.db`.
  - Component map across repo: `liblastlog2.so.0`, `pam_lastlog2.so`, `lastlog2` CLI, import service, tmpfiles config.
- **Dependencies**: PAM flow and SQLite3; integration with misc-utils and service/tmpfiles config.
- **Integration role**: Serves as architectural contract tying library, PAM, tools, and migration/import behavior.
- **Risks**:
  - False sense of safety if built without 64-bit `time_t` on 32-bit systems.
  - Data correctness depends on PAM coverage (non-PAM login paths may be missed).
- **Study notes**: Key doc for understanding why this subsystem exists and what “safe” deployment requires.

## FILE: `sources/base-system/util-linux/liblastlog2/lastlog2.pc.in`
- **Purpose**: Template for pkg-config metadata consumed by downstream builds.
- **Important symbols/configuration**:
  - Substituted vars: `@prefix@`, `@exec_prefix@`, `@usrlib_execdir@`, `@includedir@`, `@LIBLASTLOG2_VERSION@`.
  - `Requires.private: sqlite3` (not exposed as hard public requirement for dynamic consumers).
  - `Cflags: -I${includedir}/liblastlog2`
  - `Libs: -L${libdir} -llastlog2`
- **Dependencies**: sqlite3 (private requirement), pkg-config generation pipeline.
- **Integration role**: Standard discovery mechanism for external projects linking against `liblastlog2`.
- **Risks**:
  - Incorrect substituted paths/version break downstream detection/linking.
  - Static-link consumers depend on correct `Requires.private` resolution.
- **Study notes**: Confirms include directory convention (`liblastlog2/`) and link name (`-llastlog2`).

## FILE: `sources/base-system/util-linux/liblastlog2/meson.build`
- **Purpose**: Meson build definition for generating headers, building `liblastlog2`, publishing pkg-config info, and defining tests.
- **Important symbols/configuration**:
  - Compiler/pkg modules: `cc`, `pkg`.
  - Include dirs: `dir_liblastlog2 = include_directories('.', 'src')`.
  - Generated config/header values:
    - `LIBLASTLOG2_VERSION`, `MAJOR`, `MINOR`, `PATCH` from `pc_version`.
    - `configure_file()` emits `lastlog2.h` from `src/lastlog2.h.in`.
  - Library sources: `src/lastlog2P.h`, `src/lastlog2.c`.
  - Symbol versioning:
    - `liblastlog2_sym = 'src/liblastlog2.sym'`
    - linker arg `-Wl,--version-script=...`
  - Build gate: `if build_liblastlog2`.
  - Library deps: `lib_sqlite3`; tests also use `libdl`.
  - Meson dependency export:
    - `declare_dependency(...)`
    - `meson.override_dependency('lastlog2', lastlog2_dep)`
    - `pkg.generate(...)`
  - Tests list includes Y2038-specific checks (`y2038_ll2_read_all`, `y2038_sqlite3_time`) and behavior tests.
  - Test setup creates symlinks in top-level build dir via `ln -srf`.
- **Dependencies**:
  - Internal: `dir_include`, `lib_common`, `pc_version`, `liblastlog2_version` (from parent build context).
  - External: SQLite3, `dl`, linker support for version scripts.
- **Integration role**: Main Meson integration point connecting API header generation, shared library ABI/versioning, dependency export, and regression tests.
- **Risks**:
  - Assumes `pc_version` has three dot-separated components.
  - `--version-script` and `ln -srf` are toolchain/platform-sensitive.
  - Missing parent-provided vars/deps (`dir_include`, `lib_sqlite3`, etc.) would fail configuration.
- **Study notes**:
  - Strong ABI hygiene via symbol map.
  - Explicit Y2038 tests indicate this is a first-class compatibility concern, not just documentation.

