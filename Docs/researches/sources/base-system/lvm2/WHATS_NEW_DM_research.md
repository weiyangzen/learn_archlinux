# Research: sources/base-system/lvm2/WHATS_NEW_DM

Source group: `group-003771-26e7fcb41677`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/.git`
- **Purpose:** Git submodule metadata pointer; not source code.
- **Important symbols/config:** `gitdir: ../../../.git/modules/sources/base-system/lvm2` redirects this working tree to the parent repo’s submodule gitdir.
- **Dependencies:** Depends on superproject `.git/modules/...` layout being intact.
- **Integration role:** Confirms `lvm2` is tracked as a submodule, so revision is pinned by parent repo.
- **Risks:** Broken/missing parent `.git/modules/...` makes this checkout detached/unusable for normal git operations.
- **Study notes:** Treat history/state as submodule-managed, not standalone repo metadata.

## `sources/base-system/lvm2/.gitignore`
- **Purpose:** Excludes build outputs, generated docs, coverage artifacts, test binaries, and temporary files.
- **Important symbols/config:** Broad patterns for objects/libs (`*.o`, `*.so*`, `*.a`), autotools outputs (`/build`, `config.*`, `autom4te.cache`), coverage (`*.gcda`, `lcov` dirs), and many `test/lib/*` generated helpers.
- **Dependencies:** Mirrors build system behavior (autotools + make + testsuite layout).
- **Integration role:** Keeps repository clean during local builds/CI and avoids committing generated artifacts.
- **Risks:** Very broad ignores can hide accidentally generated-but-important files during debugging.
- **Study notes:** The long `test/lib/*` ignore list implies tests generate many command wrappers/binaries in place.

## `sources/base-system/lvm2/.gitlab-ci.yml`
- **Purpose:** Defines full GitLab CI pipeline for build/test/package/docs and runner reboot flow.
- **Important symbols/config:** Stages `approve -> pre -> test1 -> test -> post`; jobs `approve1`, `make-rpm`, `make-all`, `test-single`, matrix `test-all`, `reboot`, and `pages`.
- **Dependencies:** Relies on `ci/dry-run.sh`, autotools `./configure`, `make`, shell tests (`make check`), GitLab runner tags (`builder`, `rhel8`, `f42`, etc.), root-capable runners (`mount -o remount,dev /dev/shm`).
- **Integration role:** Enforces gatekeeping (manual approvals for untrusted paths), validates across distro matrix, preserves failed test artifacts, and publishes docs on `main`.
- **Risks:** Tests intentionally tolerate harness failure (`make check || true`) then post-filter; false pass/fail is possible if result parsing is incomplete. Runner reboot step is operationally risky if queue/tag handling is wrong.
- **Study notes:** Known-failure grep exceptions are hardcoded (`dbustest`, some `lvconvert-*`), so stability analysis should include that allowlist.

## `sources/base-system/lvm2/COPYING`
- **Purpose:** GNU GPL v2 license text for GPL-covered parts.
- **Important symbols/config:** Standard GPLv2 terms on redistribution, modification, source availability, and no warranty.
- **Dependencies:** Legal dependency for redistribution/compliance, not runtime.
- **Integration role:** Governs executable/tool components that are GPL-licensed.
- **Risks:** Downstream packaging/distribution must satisfy GPLv2 obligations; noncompliance is legal risk.
- **Study notes:** Pairs with `COPYING.LIB` to indicate mixed licensing across tree.

## `sources/base-system/lvm2/COPYING.BSD`
- **Purpose:** BSD 2-Clause license text for specific components.
- **Important symbols/config:** Minimal conditions: preserve notice/disclaimer in source and binary redistributions.
- **Dependencies:** Legal compliance only.
- **Integration role:** Supports permissively licensed portions within broader GPL/LGPL project.
- **Risks:** Mislabeling component license boundaries can create redistribution confusion.
- **Study notes:** Keep file-level headers in source modules as source of truth for which license applies.

## `sources/base-system/lvm2/COPYING.LIB`
- **Purpose:** GNU LGPL v2.1 license text for library portions.
- **Important symbols/config:** Allows linking under conditions; requires relinkability/source obligations for distributed binaries.
- **Dependencies:** Legal/distribution dependency.
- **Integration role:** Typically applies to reusable library pieces (e.g., libdevmapper interfaces) distinct from GPL-only executables.
- **Risks:** Static linking/distribution obligations can be mishandled by packagers.
- **Study notes:** The project explicitly separates executable vs library licensing; verify per-component notices before reuse.

## `sources/base-system/lvm2/INSTALL`
- **Purpose:** High-level build/install instructions.
- **Important symbols/config:** Key configure options: `--enable-udev_sync`, `--enable-dmeventd`, `--enable-dbus-service`, `--enable-lvmpolld`, `--enable-lvmlockd-*`; targets `make`, `make install`, `make device-mapper`.
- **Dependencies:** Autotools configure script and GNU make workflow.
- **Integration role:** Onboarding doc for building full LVM2 or device-mapper subset.
- **Risks:** Option combinations imply feature matrix; missing dependencies lead to partial builds.
- **Study notes:** Mentions optional config file creation (`conf/example.conf`) after install.

## `sources/base-system/lvm2/Makefile.in`
- **Purpose:** Top-level make orchestration template (autoconf-substituted).
- **Important symbols/config:** `SUBDIRS` graph (`libdm`, `lib`, `tools`, `daemons`, etc.), conditional `udev/po`, targets `device-mapper`, `rpm`, `dist`, test targets, coverage (`lcov*`), tags/cscope generation.
- **Dependencies:** Requires generated `make.tmpl`, autotools substitutions (`@INTL@`, `@UDEV_RULES@`), git for `dist`/`rpm` versioning, rpmbuild toolchain.
- **Integration role:** Central dependency ordering and packaging bridge across all subcomponents.
- **Risks:** Target coupling is nontrivial (`tools`/`daemons`/`lib`); misordered changes can break partial targets. `dist` depends on git tree state (`git ls-tree HEAD`), so uncommitted changes are excluded.
- **Study notes:** `rpm` dynamically derives `DM_VER` and `GIT_VER`; release metadata is generated at build time, not hardcoded.

## `sources/base-system/lvm2/README`
- **Purpose:** Project overview, source origins, communication channels, and bug-report endpoints.
- **Important symbols/config:** Canonical upstreams (GitLab, GitHub mirror, Sourceware mirror), mailing lists (`linux-lvm`, `lvm-devel`, `dm-devel`), bug trackers.
- **Dependencies:** Social/process dependencies for contribution workflow.
- **Integration role:** Entry point for contributor operations and upstream/downstream sync awareness.
- **Risks:** Multiple mirrors can diverge operationally; authoritative source should be verified before patch submission.
- **Study notes:** States warranty/license references and points to `WHATS_NEW` + `INSTALL` as primary technical docs.

## `sources/base-system/lvm2/TESTING`
- **Purpose:** Operational guidance for running LVM2 testsuite safely.
- **Important symbols/config:** Must run as `root`; recommends disabling LVM daemons; config hints `global/event_activation=0`, `activation/monitoring=0`; test invocations `make check`, `T=`, `S=`.
- **Dependencies:** Root privileges, controlled host environment, optional D-Bus session for dbus tests.
- **Integration role:** Prevents test interference with host LVM state and clarifies harness controls.
- **Risks:** Running on active LVM host can disrupt system storage; daemon/mode misconfiguration can invalidate results.
- **Study notes:** Supports installed-tests mode via `make -C test install` and `lvm2-testsuite`.

## `sources/base-system/lvm2/VERSION`
- **Purpose:** Current LVM2 version stamp.
- **Important symbols/config:** `2.03.42(2)-git (2026-05-15)`.
- **Dependencies:** Consumed by build/packaging scripts for versioning.
- **Integration role:** Source of truth for release identity in artifacts and metadata.
- **Risks:** If not updated in lockstep with changelogs/spec files, package/version drift occurs.
- **Study notes:** `-git` indicates development snapshot rather than finalized release tag.

## `sources/base-system/lvm2/VERSION_DM`
- **Purpose:** Device-mapper library/tool version stamp within same tree.
- **Important symbols/config:** `1.02.216-git (2026-05-15)`.
- **Dependencies:** Used by packaging and likely ABI/version substitution flows.
- **Integration role:** Separates dm stack versioning from top-level LVM2 version.
- **Risks:** LVM2 and DM version mismatch handling is critical in spec/build scripts.
- **Study notes:** `Makefile.in` `rpm` target explicitly reads this file to fill `device_mapper_version`.

## `sources/base-system/lvm2/WHATS_NEW_DM`
- **Purpose:** Long-form change history for device-mapper (`libdm`, `dmsetup`, `dmeventd`, rules, reporting APIs).
- **Important symbols/config:** Recent entries show robustness fixes (regex/parser, null checks, task validation), new commands (`vdostats`), API additions (`dm_device_list_equal`, target helpers), and ongoing report/JSON behavior improvements.
- **Dependencies:** Reflects kernel DM interfaces, udev/systemd behavior, dmeventd threading, and CLI/reporting consumers.
- **Integration role:** Primary source for regression triage, compatibility expectations, and feature provenance across DM versions.
- **Risks:** Large historical surface implies ABI/behavioral subtleties; downstream tools relying on report formats or symbols may break across bumps.
- **Study notes:** For current cycle, focus on versions `1.02.214`–`1.02.216` and symbol/restoration notes (e.g., earlier missing-symbol fixes) when debugging compatibility issues.

## `sources/base-system/lvm2/acinclude.m4`
- **Purpose:** Project custom autoconf macro definitions.
- **Important symbols/config:** `AC_CC_VERSION`, `AC_TRY_CCFLAG`, `AC_TRY_LDFLAGS`, `AC_IF_YES`, `PKG_CHECK_VAR`, `AX_GCC_BUILTIN`.
- **Dependencies:** Autoconf/m4, compiler/linker feature probing, pkg-config macro stack.
- **Integration role:** Enables configure-time capability detection and conditional compilation flags.
- **Risks:** Macro caching variable naming and probe logic can produce stale/incorrect configure decisions if misused.
- **Study notes:** `AX_GCC_BUILTIN` is comprehensive and maps builtin names to test signatures; unsupported builtin path warns but still probes.

## `sources/base-system/lvm2/aclocal.m4`
- **Purpose:** Generated macro bundle used by autoconf (`acinclude.m4` + imported macro libraries).
- **Important symbols/config:** Includes `AX_PYTHON_MODULE`, pkg-config macros (`PKG_PROG_PKG_CONFIG`, `PKG_CHECK_MODULES`, etc.), automake python path/version macros (`AM_PATH_PYTHON`), and `m4_include([acinclude.m4])`.
- **Dependencies:** Generated by `aclocal 1.18.1`; depends on autotools macro ecosystem versions.
- **Integration role:** Feeds `autoconf` to build `configure` with all required third-party and project macros.
- **Risks:** As generated artifact, manual edits are fragile and may be overwritten; macro version skew across build hosts can change configure behavior.
- **Study notes:** Presence of modern Python detection and pkg-config logic indicates broad portability targets with configurable module checks.

