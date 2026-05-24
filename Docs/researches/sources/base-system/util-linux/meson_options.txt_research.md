# Research: sources/base-system/util-linux/meson_options.txt

Source group: `group-009220-df4f22202ab6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/meson.build`

**Purpose**
- Top-level Meson build orchestration for util-linux: configures feature detection, dependency resolution, compile flags, subdirectories, binaries, tests, manpages, and bash completions.
- Generates `config.h` and injects it globally (`-include .../config.h`) so capability probes control C preprocessor paths across the tree.

**Important symbols/configuration**
- Core versioning/ABI markers: `libblkid_version`, `libuuid_version`, `libmount_version`, etc. (soname-style constants) plus project version from `tools/git-version-gen`.
- Platform and path macros in `conf` (e.g., `_PATH_SYSCONFDIR`, `FS_SEARCH_PATH`, `USE_VENDORDIR`, `USE_HWCLOCK_CMOS`, `HAVE_*` probes).
- Build toggles derive from Meson feature options using `.allowed()` / `.require(...)` chains (e.g., `build_libmount` requires `build-libblkid` + `sys/vfs.h`).
- Extensive compile/link capability probes (`has_header`, `has_function`, `has_type`, `has_member`) gate optional code and binaries.

**Dependencies**
- System/libs: `sqlite3`, `ncursesw|curses|slang`, `zlib`, `readline`, `intl`, `systemd/libsystemd/libudev`, `pam`, `libcryptsetup`, `libselinux`, `libeconf`, `audit`, `threads`, `rt`, etc.
- Tools: `bison`, `flex`, `sed`, `python`, `asciidoctor`, shell helper scripts under `tools/`.
- Kernel/header sensitivity is high (many Linux API checks: mountfd/statmount/listmount/statx/pidfd/landlock/etc.).

**Integration role**
- Central contract between `meson_options.txt` and all submodules (`subdir('lib*')`, `subdir('*-utils')`, docs/i18n/test runners).
- Produces final packaging artifacts: installed executables, symlinks, setuid/setgid modes, manpages, completions, and `check` target behavior.

**Risks**
- High complexity and state coupling: reused mutable vars (`opt`, `have`, etc.) increase accidental gating risk.
- Example likely footgun: `setpgid`/`setsid` registration uses `if opt ...` after `opt` was last assigned in another block, so bookkeeping may depend on unrelated prior option state.
- Many auto-detected features can cause non-reproducible binary sets across environments if options are left at `auto`.

**Study notes**
- Read in passes: (1) global probes/macros, (2) library build gates, (3) per-program blocks, (4) docs/tests/install scripts.
- For packaging/debugging, track three layers together: Meson option value -> probe result (`HAVE_*`) -> executable `opt` gate.

---

## `sources/base-system/util-linux/meson_options.txt`

**Purpose**
- Defines the full configuration surface exposed to Meson users/packagers: dependency features, per-program build toggles, static build list, and behavioral defaults.

**Important symbols/configuration**
- Feature options (`type: 'feature'`) for deps and components (`systemd`, `selinux`, `audit`, `build-*` programs, etc.).
- Boolean behavior knobs (`program-tests`, `use-tls`, `colors-default`, `tty-setgid`, `allow-32bit-time`, login/chsh policies).
- String/array knobs: `fs-search-path`, `fs-search-path-extra`, `vendordir`, `ntfs-mounttype`, `pamlibdir`, `static-programs`.

**Dependencies/integration**
- Consumed directly by `meson.build` via `get_option(...)`, often chained with `.require(...)` to enforce capability constraints.
- Drives both build outputs and runtime defaults encoded into `config.h` macros.

**Risks**
- Large option matrix can produce hard-to-predict combinations; some options are interdependent but declared independently.
- `feature=auto` behavior can vary by host, impacting reproducibility unless packagers pin explicit values.
- Security/behavior defaults (`tty-setgid`, login-related knobs) should be reviewed per distro policy.

**Study notes**
- Group options mentally by domain: deps, core libs, utilities, static builds, runtime policy.
- When investigating a missing binary, start from its `build-*` option here, then follow its gate in `meson.build`.

---

## `sources/base-system/util-linux/util-linux.doap`

**Purpose**
- DOAP (Description of a Project) metadata file describing util-linux for ecosystem tooling and cataloging.

**Important symbols/configuration**
- Declares homepage/download/bug tracker/mailing list/repository/maintainer and language (`C`).
- Includes historical note about former project name `util-linux-ng` (2006–2010).

**Dependencies/integration**
- Not part of compile/link flow; consumed by metadata-aware services, package infrastructure, or project indexers.

**Risks**
- Metadata can drift from current hosting/workflows (e.g., legacy protocol/link forms), so consumers should not assume freshness without verification.
- Operationally low risk to build, but stale contact/repo links can hurt contributor onboarding.

**Study notes**
- Treat as governance/discovery metadata, not build config.
- Useful for provenance and maintainer/contact mapping during source research.

