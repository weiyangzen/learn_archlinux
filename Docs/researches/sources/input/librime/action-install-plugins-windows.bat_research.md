# Research: sources/input/librime/action-install-plugins-windows.bat

Source group: `group-022686-1d142b346175`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/librime/.clang-format`
- **Purpose:** Defines C/C++ formatting baseline for contributors.
- **Important symbols/config:** `BasedOnStyle: Chromium`, `SortIncludes: false`.
- **Dependencies:** Used by `clang-format` tooling and `make clang-format-*` targets.
- **Integration role:** Keeps style consistent without auto-sorting include order (important if include order is intentional).
- **Risks / study notes:** Disabling include sorting can preserve fragile include dependencies but may hide ordering-related technical debt.

## `sources/input/librime/.dockerignore`
- **Purpose:** Shrinks Docker build context.
- **Important symbols/config:** Excludes only `build`.
- **Dependencies:** Docker build context behavior.
- **Integration role:** Prevents local build artifacts from being copied into image.
- **Risks / study notes:** Minimal ignore list; other large dirs (e.g., `.git`, `dist`) may still bloat context.

## `sources/input/librime/.git`
- **Purpose:** Marks this tree as a git submodule working tree.
- **Important symbols/config:** `gitdir: ../../../.git/modules/sources/input/librime`.
- **Dependencies:** Parent repository’s submodule metadata layout.
- **Integration role:** Connects working tree to parent repo’s submodule gitdir.
- **Risks / study notes:** Moving/copying this directory without parent repo structure breaks git operations.

## `sources/input/librime/.git-blame-ignore-revs`
- **Purpose:** Improves blame signal by excluding mass-format commits.
- **Important symbols/config:** Two commit hashes for clang-format sweeps.
- **Dependencies:** `git blame --ignore-revs-file`.
- **Integration role:** Keeps authorship/history readable after mechanical refactors.
- **Risks / study notes:** Needs IDE/git config adoption to take effect.

## `sources/input/librime/.gitignore`
- **Purpose:** Excludes generated artifacts and local/editor noise.
- **Important symbols/config:** Ignores build outputs, installed prefixes (`data/*`, `include/*`, `lib/*`, `bin/*`), plugin build dirs, swap/cache files.
- **Dependencies:** Build scripts that emit into repo-local directories.
- **Integration role:** Supports in-tree dependency builds (`make deps`) without polluting git status.
- **Risks / study notes:** Broad globs (`data/*`, `include/*`) can hide accidentally generated-but-important files.

## `sources/input/librime/.gitmodules`
- **Purpose:** Pins third-party dependency sources as submodules.
- **Important symbols/config:** `glog`, `leveldb`, `yaml-cpp`, `googletest`, `marisa-trie`, `opencc` under `deps/*`.
- **Dependencies:** Git submodule workflow (`--recursive`, `submodule update`).
- **Integration role:** Enables reproducible source-based dependency builds, especially on Windows/macOS flows.
- **Risks / study notes:** No commit refs shown here; exact versions depend on superproject commits.

## `sources/input/librime/CHANGELOG.md`
- **Purpose:** Release history and compatibility/change tracking.
- **Important symbols/config:** Current version `1.16.1` (2026-01-20); includes bugfix/feature/perf/breaking sections across long history.
- **Dependencies:** Release tooling (`git-cliff` + `cliff.toml`) and manual curation.
- **Integration role:** Source of truth for downstream packagers/frontends tracking API or behavior changes.
- **Risks / study notes:** Some links reference other repos (e.g., Squirrel compare URL in latest section); verify cross-repo release mapping when packaging.

## `sources/input/librime/CMakeLists.txt`
- **Purpose:** Primary cross-platform build definition.
- **Important symbols/config:** Version `rime_version 1.16.1`; options for shared/static, tests, logging, threading, timestamps, plugin strategy.
- **Dependencies:** Boost, Glog/Gflags, Threads, GTest, yaml-cpp, leveldb, marisa, OpenCC, optional X11 keysym.
- **Integration role:** Orchestrates core library, plugins, tools, tests, install layout, pkg-config generation, CMake package config install.
- **Risks / study notes:** Large option matrix (`BUILD_SHARED_LIBS`, `BUILD_SEPARATE_LIBS`, `BUILD_MERGED_PLUGINS`, `ENABLE_EXTERNAL_PLUGINS`) can create under-tested combinations; ASAN path is Unix-only and may conflict with distro toolchains.

## `sources/input/librime/Dockerfile`
- **Purpose:** CI-like reproducible Debian build/test environment.
- **Important symbols/config:** Debian 12.1; installs dev packages; installs multiple plugins; builds with Ninja; runs `ctest`.
- **Dependencies:** Apt packages for all major C++ deps and Lua plugin support; network access to plugin repos.
- **Integration role:** Fast path for validating build + plugin compatibility in a clean Linux container.
- **Risks / study notes:** `COPY / /librime` copies full context; with sparse `.dockerignore`, image context may be large and non-reproducible across local states.

## `sources/input/librime/LICENSE`
- **Purpose:** Legal terms for redistribution/use.
- **Important symbols/config:** BSD 3-Clause license text.
- **Dependencies:** Downstream compliance in binaries/source redistributions.
- **Integration role:** Allows broad commercial/open-source reuse with attribution and non-endorsement conditions.
- **Risks / study notes:** Plugin ecosystem may include different licenses; combining artifacts requires per-component compliance review.

## `sources/input/librime/Makefile`
- **Purpose:** Developer-friendly wrapper around CMake builds.
- **Important symbols/config:** Targets for `release`, `debug`, `test`, `deps`, `merged-plugins`, install/uninstall; OS-specific prefix logic; auto-parallelism.
- **Dependencies:** `cmake`, `ctest`, optional `nproc/getconf`, `clang-format`.
- **Integration role:** Standard local build entrypoint (especially Linux/macOS) and formatting workflow.
- **Risks / study notes:** Default `release` sets `BUILD_MERGED_PLUGINS=OFF` and `ENABLE_EXTERNAL_PLUGINS=ON`; behavior differs from top-level CMake defaults.

## `sources/input/librime/README-mac.md`
- **Purpose:** macOS build/install guidance.
- **Important symbols/config:** Homebrew path, Boost install options, `make deps`, debug/test usage.
- **Dependencies:** Xcode CLI tools, CMake, Git, Boost/ICU nuances.
- **Integration role:** Documents source-based dev build path and portability tradeoffs.
- **Risks / study notes:** Some advice is version-sensitive (Boost/ICU behavior); verify against current Homebrew formulas.

## `sources/input/librime/README-windows.md`
- **Purpose:** Windows build instructions.
- **Important symbols/config:** VS/LLVM + Boost + CMake prerequisites, `env.bat` setup, `build.bat` flows.
- **Dependencies:** Visual Studio developer prompt, Python for OpenCC dictionaries, Boost availability.
- **Integration role:** Canonical onboarding for native Windows contributors/packagers.
- **Risks / study notes:** Mentions Python `>=2.7` which is historically rooted and likely stale for modern toolchains.

## `sources/input/librime/README.md`
- **Purpose:** Project overview, dependencies, install pointers, ecosystem links.
- **Important symbols/config:** C++17, core deps, official/community frontends, plugin list.
- **Dependencies:** External docs/repos for platform-specific instructions and plugins.
- **Integration role:** Public-facing entrypoint for users, integrators, and contributors.
- **Risks / study notes:** References `master` branch links and broad ecosystem lists; link rot/version drift should be expected over time.

## `sources/input/librime/action-install-clang-format.sh`
- **Purpose:** CI helper to install a specific clang-format version on Ubuntu.
- **Important symbols/config:** Downloads `llvm.sh`, installs version from `$1`, registers via `update-alternatives`.
- **Dependencies:** `sudo`, `apt`, network to `apt.llvm.org`.
- **Integration role:** Normalizes formatter version in automation.
- **Risks / study notes:** Executes remote script directly; pinned checksum/signature verification is absent.

## `sources/input/librime/action-install-linux.sh`
- **Purpose:** Linux CI dependency bootstrap.
- **Important symbols/config:** Apt package array for all major libs; includes workaround comment for Ubuntu 22.04 glog issue.
- **Dependencies:** `sudo apt`, `ninja-build`, `libunwind-dev`.
- **Integration role:** Prepares build agents before CMake configure/build.
- **Risks / study notes:** Debian/Ubuntu package names assumed; portability to non-Debian distros is not intended.

## `sources/input/librime/action-install-plugins-macos.sh`
- **Purpose:** macOS CI plugin installer + version manifest generator.
- **Important symbols/config:** `RIME_PLUGINS` env var, `version-info.txt`, `action_install_plugin` callback.
- **Dependencies:** `install-plugins.sh`, `git`, optional per-plugin `action-install.sh`.
- **Integration role:** Installs plugins and records exact plugin revisions for build traceability.
- **Risks / study notes:** Relies on space-separated plugin list parsing; plugin names with spaces are unsupported by design.

## `sources/input/librime/action-install-plugins-windows.bat`
- **Purpose:** Windows CI plugin installer with PR-ref capable clone behavior.
- **Important symbols/config:** `clone_options` includes PR refspec, branch parsing from `slug@branch`, writes `version-info.txt`.
- **Dependencies:** `git`, batch label flow, optional plugin `action-install.bat`.
- **Integration role:** Mirrors Unix plugin-install workflow on Windows.
- **Risks / study notes:** Uses delayed-less variable expansion patterns; edge cases in `%` handling or unusual plugin strings can be brittle.

## `sources/input/librime/build.bat`
- **Purpose:** Main Windows build orchestrator for deps + librime.
- **Important symbols/config:** Command parsing (`deps`, `librime`, `test`, `debug`, `nologging`, etc.), CMake flag assembly, install/test flow.
- **Dependencies:** `env.bat`, CMake generator toolchain, Boost at `BOOST_ROOT`, git submodule deps.
- **Integration role:** Encapsulates Windows-specific dependency build and final install/test steps.
- **Risks / study notes:** Complex flag concatenation in batch is fragile; defaults to static deps + configurable shared librime, so ABI/runtime assumptions must be explicit.

## `sources/input/librime/bump-version.sh`
- **Purpose:** Automates release version bump + changelog + tag creation.
- **Important symbols/config:** `git-cliff --bumped-version`, `sed` on `CMakeLists.txt`, commit/tag message template.
- **Dependencies:** `git-cliff`, `sed`, git, `$VISUAL/$EDITOR`.
- **Integration role:** Standardizes release workflow and reduces manual drift between version files and changelog.
- **Risks / study notes:** Script commits and tags directly; no preflight checks for clean tree or CI status.

## `sources/input/librime/cliff.toml`
- **Purpose:** `git-cliff` changelog generation config.
- **Important symbols/config:** Bilingual section grouping via commit parser regexes; tag pattern `[0-9]+[.].*`; changelog template body.
- **Dependencies:** Conventional-ish commit messages for accurate grouping.
- **Integration role:** Shapes release notes format and category semantics.
- **Risks / study notes:** Compare URL currently points to `rime/squirrel`; if intentional cross-repo coupling is wrong, generated links may mislead.

## `sources/input/librime/deps.mk`
- **Purpose:** Minimal source build of third-party libs for static linkage.
- **Important symbols/config:** Targets for six deps, install prefix defaults to repo root, `clean-dist` removes untracked install artifacts.
- **Dependencies:** Submodule sources in `deps/`, CMake toolchain.
- **Integration role:** Powers `make deps` workflow and local vendored dependency installation.
- **Risks / study notes:** `clean-dist` deletion logic depends on git tracking heuristics; caution when prefix points outside isolated workspace.

## `sources/input/librime/env.bat.template`
- **Purpose:** Template for Windows local build environment config.
- **Important symbols/config:** `BOOST_ROOT`, `ARCH`, `BJAM_TOOLSET`, `CMAKE_GENERATOR`, `PLATFORM_TOOLSET`, optional `DEVTOOLS_PATH`.
- **Dependencies:** Consumed by `build.bat`.
- **Integration role:** User-customized bootstrap for repeatable local Windows builds.
- **Risks / study notes:** Defaults to VS2019 toolset; mismatch with installed VS can silently break configuration.

## `sources/input/librime/env.vs2019.bat`
- **Purpose:** Predefined environment for VS2019 builds.
- **Important symbols/config:** `BJAM_TOOLSET=msvc-14.2`, generator `Visual Studio 16 2019`, toolset `v142`.
- **Dependencies:** VS2019 installation.
- **Integration role:** Ready-made alternative to manual template edits.
- **Risks / study notes:** Hardcoded `ARCH=Win32`; x64 users must override.

## `sources/input/librime/env.vs2022.bat`
- **Purpose:** Predefined environment for VS2022 builds.
- **Important symbols/config:** `BJAM_TOOLSET=msvc-14.3`, generator `Visual Studio 17 2022`, toolset `v143`.
- **Dependencies:** VS2022 installation.
- **Integration role:** Modern Windows toolchain preset.
- **Risks / study notes:** Also defaults to `ARCH=Win32`; not ideal for typical 64-bit packaging unless adjusted.

## `sources/input/librime/install-boost.bat`
- **Purpose:** Downloads/extracts/bootstrap Boost source on Windows.
- **Important symbols/config:** Defaults `boost_version=1.89.0`, downloads `.7z` via `aria2c`, runs `bootstrap.bat` and `b2 headers`.
- **Dependencies:** `aria2c`, `7z`, network, Windows shell tools.
- **Integration role:** Populates expected `deps/boost-*` path used by build scripts.
- **Risks / study notes:** No checksum verification; assumes required download/extract tools are preinstalled.

## `sources/input/librime/install-boost.sh`
- **Purpose:** Downloads/verifies/bootstrap Boost source on Unix, optional macOS library build.
- **Important symbols/config:** SHA-256 verification for tarball, default version `1.89.0`, optional `boost_libs` + universal `arm64/x86_64` macOS build.
- **Dependencies:** `curl`, `shasum`, `tar`, `b2`, `lipo` (macOS path).
- **Integration role:** Safer Unix-side Boost provisioning with optional binary staging.
- **Risks / study notes:** Optional build path depends on externally provided `boost_libs`; absent value means headers-only prep.

## `sources/input/librime/install-plugins.sh`
- **Purpose:** Installs/updates plugin repos from GitHub slugs.
- **Important symbols/config:** Supports `slug@branch`, shallow clone + all branches, optional `run=<callback>` hook.
- **Dependencies:** `git`, network access, writable `plugins/`.
- **Integration role:** Central plugin acquisition primitive reused by CI and Docker workflows.
- **Risks / study notes:** `git pull` on existing plugin dirs can introduce non-reproducibility unless plugin refs are pinned.

## `sources/input/librime/rime-new-plugin.sh`
- **Purpose:** Scaffolds a new plugin skeleton.
- **Important symbols/config:** Normalizes plugin/module names, generates plugin `CMakeLists.txt` and sample processor module source/header.
- **Dependencies:** Bash, writable `plugins/` tree, librime headers/interfaces.
- **Integration role:** Speeds creation of out-of-tree style plugin modules matching project conventions.
- **Risks / study notes:** Generated code uses `using namespace rime;` and minimal no-op processor; production plugins need stricter API/error/lifecycle handling.

## `sources/input/librime/rime.pc.in`
- **Purpose:** Template for pkg-config metadata generation.
- **Important symbols/config:** Substituted vars (`prefix`, `libdir`, `includedir`, `pkgdatadir`, `pluginsdir`), `Libs: -lrime`.
- **Dependencies:** CMake `configure_file` during install/package config generation.
- **Integration role:** Enables downstream C/C++ consumers to discover include/lib flags via `pkg-config`.
- **Risks / study notes:** Exposes only core `-lrime`; plugin-linked consumers may need extra flags not captured here.

