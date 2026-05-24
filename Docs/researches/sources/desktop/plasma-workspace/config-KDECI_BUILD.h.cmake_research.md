# Research: sources/desktop/plasma-workspace/config-KDECI_BUILD.h.cmake

Source group: `group-012404-676f68c7a9b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/plasma-workspace/.contextProperties.ini`
- **Purpose:** Static-analysis/context policy for QML/JS tooling (likely controlling name resolution and warnings).
- **Important symbols/config:**
  - `disableUnqualifiedAccess`: blocks implicit/global access for i18n helpers and `kcm`.
  - `warnOnUsage = "plasmoid"`: usage warning rather than hard block.
  - `disableHeuristic = false`: heuristic behavior remains enabled.
- **Dependencies:** Consumed by KDE/QML tooling that understands `.contextProperties.ini`.
- **Integration role:** Enforces safer/explicit API access patterns in workspace QML contexts.
- **Risks:** Heuristic mode can still allow ambiguous resolution; warning-only on `plasmoid` may miss stricter policy goals.
- **Study notes:** Trace where this file is read in CI/editor tooling to understand exact enforcement strength.

## File: `sources/desktop/plasma-workspace/.git`
- **Purpose:** Declares this directory as a Git submodule/worktree-style checkout.
- **Important symbols/config:** `gitdir: ../../../.git/modules/sources/desktop/plasma-workspace`.
- **Dependencies:** Parent repository’s `.git/modules/...` structure.
- **Integration role:** Enables independent VCS metadata for `plasma-workspace` inside monorepo layout.
- **Risks:** Moving repo paths or shallow copying directory can break Git operations.
- **Study notes:** Confirm submodule update/init workflow in parent repo scripts.

## File: `sources/desktop/plasma-workspace/.git-blame-ignore-revs`
- **Purpose:** Lists formatting-only commits to suppress in `git blame`.
- **Important symbols/config:** Commit hashes under `# clang-format`.
- **Dependencies:** Git tooling (`git blame --ignore-revs-file` or repo config).
- **Integration role:** Improves history readability by focusing blame on semantic changes.
- **Risks:** If non-formatting edits were mixed into listed commits, blame may hide meaningful authorship.
- **Study notes:** Spot-check listed SHAs for pure formatting intent.

## File: `sources/desktop/plasma-workspace/.gitignore`
- **Purpose:** Ignore build artifacts, editor temp files, and local IDE metadata.
- **Important symbols/config:** Ignores `build*/`, `cmake-build*`, `compile_commands.json`, swap files, caches, Python bytecode.
- **Dependencies:** Git ignore semantics.
- **Integration role:** Keeps workspace clean and reduces accidental commits of generated files.
- **Risks:** Broad patterns like `/build*/` can mask unexpectedly named tracked dirs if conventions drift.
- **Study notes:** Compare against KDE-wide ignore policy for consistency.

## File: `sources/desktop/plasma-workspace/.gitlab-ci.yml`
- **Purpose:** GitLab CI entrypoint using shared KDE templates plus one custom reduced-feature job.
- **Important symbols/config:**
  - Includes Qt6 Linux/FreeBSD and lint templates.
  - `suse_tumbleweed_qt611_reduced_featureset` extends base job.
  - Custom build args disable X11, KSysGuard, QALCULATE.
- **Dependencies:** `sysadmin/ci-utilities` template project and `ci-utilities/run-ci-build.py`.
- **Integration role:** Provides coverage for minimal/feature-reduced build matrix.
- **Risks:** Template changes upstream can alter pipeline behavior; reduced job may not reflect full runtime expectations.
- **Study notes:** Map this job against CMake required/optional deps to see what paths remain tested.

## File: `sources/desktop/plasma-workspace/.kde-ci.yml`
- **Purpose:** KDE CI dependency and policy manifest.
- **Important symbols/config:**
  - Large `Dependencies` set across KF6, Plasma, third-party packages.
  - OS-specific requirements (`networkmanager-qt`, `polkit-qt-1`, `packagekit-qt` on Linux).
  - `RuntimeDependencies` for integration tests/runtime behavior.
  - Options: ccache, required passing tests, `run-qmllint`, clang-format versions, gcovr merge mode.
- **Dependencies:** KDE CI infrastructure interprets this schema.
- **Integration role:** Canonical build/test dependency contract for CI environments.
- **Risks:** Version drift between `@same` components can cause cross-repo breakage; broad required set increases CI fragility.
- **Study notes:** Compare required deps here with `find_package` calls in `CMakeLists.txt` for mismatches.

## File: `sources/desktop/plasma-workspace/CMakeLists.txt`
- **Purpose:** Primary build orchestration for Plasma Workspace.
- **Important symbols/config:**
  - Versioning: `PROJECT_VERSION 6.7.80`, dep baseline `6.6.90`, `QT_MIN_VERSION 6.10.0`, `KF6_MIN_VERSION 6.24.0`.
  - Feature toggles: `WITH_X11_SESSION`, `WITH_X11`, `INSTALL_SDDM_WAYLAND_SESSION`, camera indicator toggle by PipeWire presence.
  - Extensive `find_package`/`pkg_check_modules` graph with required/optional/runtime semantics.
  - Linux locale strategy options: `UBUNTU_PACKAGEKIT`, `GLIBC_LOCALE_GEN`, `GLIBC_LOCALE_PREGENERATED`, conflict checks via `FATAL_ERROR`.
  - Generates config headers and wires many subdirectories.
- **Dependencies:** Qt6, KF6 modules, Plasma stack, X11/Wayland stacks, AppStream, UDev, ICU, and many optional integrations.
- **Integration role:** Central contract for compiling libraries, applets, KCMs, runners, tests, sessions, and install artifacts.
- **Risks:**
  - High configuration complexity and platform branching.
  - Potential typo in fatal message (`UBUNTU_PACKEGKIT`) suggests low-risk but present maintenance debt.
  - `WITH_X11_SESSION` forcing `WITH_X11` can surprise packagers expecting independent toggles.
  - Optional deps alter behavior surface; coverage gaps possible if CI matrix is narrow.
- **Study notes:** Build a dependency map by required/optional/runtime and per-OS gates; prioritize locale-path logic and X11/Wayland split during deeper review.

## File: `sources/desktop/plasma-workspace/ConfigureChecks.cmake`
- **Purpose:** Small configure-time probes and variable exports.
- **Important symbols/config:**
  - `KWIN_BIN` cache variable default `kwin_x11`.
  - Header checks: `sys/time.h`, `unistd.h`.
  - `HAVE_FONTCONFIG` mirrors `FONTCONFIG_FOUND`.
- **Dependencies:** CMake `check_include_files`; values consumed by generated config headers/submodules.
- **Integration role:** Supplies portable compile-time macros and configurable KWin binary naming.
- **Risks:** Default `kwin_x11` may become stale in Wayland-first environments if not overridden where needed.
- **Study notes:** Track where `KWIN_BIN` and `HAVE_*` macros are used to verify relevance.

## File: `sources/desktop/plasma-workspace/ExtraDesktop.sh`
- **Purpose:** Helper script to list non-`.desktop` files needing desktop-style translation handling.
- **Important symbols/config:** `find -name \*.kdevtemplate -print`.
- **Dependencies:** POSIX shell + `find`.
- **Integration role:** Likely used in localization/packaging tooling.
- **Risks:** Very narrow scope (`*.kdevtemplate` only); may miss other non-standard translatable desktop-like files.
- **Study notes:** Check integration in translation extraction scripts to see expected invocation context.

## File: `sources/desktop/plasma-workspace/HACKING`
- **Purpose:** Contributor orientation (docs, team channels, coding style).
- **Important symbols/config:** Links to KDE API docs and Frameworks coding style; contact points.
- **Dependencies:** None at build time.
- **Integration role:** Social/process guidance for maintainers and contributors.
- **Risks:** Communication channels can age (IRC/mailing list changes); style link may evolve.
- **Study notes:** Verify whether newer contributor docs supersede this file.

## File: `sources/desktop/plasma-workspace/README.md`
- **Purpose:** High-level project overview and key library summaries.
- **Important symbols/config:** Mentions TaskManager models, `libkworkspace`, and `libnotificationmanager`.
- **Dependencies:** Documentation only.
- **Integration role:** Entry documentation for architecture orientation.
- **Risks:** Descriptions may lag actual API surface; wording has minor grammar drift.
- **Study notes:** Cross-check listed classes/models against current headers in public source dirs.

## File: `sources/desktop/plasma-workspace/c_ptr.h`
- **Purpose:** RAII wrapper for C-allocated memory using `std::unique_ptr`.
- **Important symbols/config:**
  - `CDeleter` calling `free(ptr)` if non-null.
  - `UniqueCPointer<T>` alias with custom deleter.
- **Dependencies:** `<memory>` and C allocation contract (`malloc`/`free` compatible memory).
- **Integration role:** Prevents leaks for C APIs returning heap pointers.
- **Risks:** Undefined behavior if used on memory requiring non-`free` deallocator (`delete`, custom release funcs).
- **Study notes:** Audit call sites for allocator/deallocator pairing correctness.

## File: `sources/desktop/plasma-workspace/config-KDECI_BUILD.h.cmake`
- **Purpose:** Template for CI/testing compile-time flags.
- **Important symbols/config:** `#cmakedefine01 KDECI_BUILD`, `#cmakedefine01 BUILD_TESTING`.
- **Dependencies:** `configure_file` from top-level CMake.
- **Integration role:** Allows code to branch for CI-specific behavior and test builds.
- **Risks:** Overuse can cause CI-only behavior divergence from production.
- **Study notes:** Locate conditional compilation sites gated by these macros.

## File: `sources/desktop/plasma-workspace/config-X11.h.cmake`
- **Purpose:** Template header for X11 capability macros.
- **Important symbols/config:** `HAVE_XCURSOR`, `HAVE_XFIXES`, `HAVE_X11`.
- **Dependencies:** Set in CMake based on `WITH_X11` and found libs.
- **Integration role:** Compile-time guards for X11-specific code paths.
- **Risks:** Inconsistent macro assumptions across submodules could break no-X11 builds.
- **Study notes:** Verify `#ifdef` coverage aligns with optional `WITH_X11` subdirectories.

## File: `sources/desktop/plasma-workspace/config-appstream.h.cmake`
- **Purpose:** Template macro exposing AppStream availability.
- **Important symbols/config:** `HAVE_APPSTREAMQT`.
- **Dependencies:** `find_package(AppStreamQt ...)`.
- **Integration role:** Enables/guards metadata-driven software listing features.
- **Risks:** Feature silently absent if optional dep missing; UX differences across distros.
- **Study notes:** Identify fallback behavior where AppStream is unavailable.

## File: `sources/desktop/plasma-workspace/config-workspace.h.cmake`
- **Purpose:** Main generated config header template for workspace-wide macros/versioning.
- **Important symbols/config:**
  - Platform/features: `HAVE_FONTCONFIG`, `HAVE_SYS_TIME_H`, `HAVE_CRYPT_GENSALT`.
  - Install/version constants: `PLASMA_RELATIVE_DATA_INSTALL_DIR`, `WORKSPACE_VERSION_STRING`, major/minor/patch.
  - Locale mode macros: `UBUNTU_LOCALE`, `GLIBC_LOCALE_AUTO`, `GLIBC_LOCALE_GENERATED`, `GLIBC_LOCALE`.
- **Dependencies:** Values computed in CMake and configure checks.
- **Integration role:** Central compile-time feature map consumed across modules.
- **Risks:** Macro combinatorics can be hard to reason about; locale flags especially sensitive.
- **Study notes:** Build a truth table for locale-related macros from CMake option combinations.

## File: `sources/desktop/plasma-workspace/metainfo.yaml`
- **Purpose:** Project metadata for KDE ecosystem tooling/release/cataloging.
- **Important symbols/config:**
  - Maintainer/group/platform/release flags.
  - Declares public libraries/source dirs (`libkworkspace`, `libtaskmanager`, `libnotificationmanager`).
  - `group_info` describes Plasma scope and branding metadata.
- **Dependencies:** KDE metadata consumers (release tooling/site generation).
- **Integration role:** Communicates project identity, support platforms, and public API components.
- **Risks:** Metadata drift (maintainer/platform/public dirs) can mislead downstream tooling/docs.
- **Study notes:** Validate declared public source dirs against install/export targets in CMake.

