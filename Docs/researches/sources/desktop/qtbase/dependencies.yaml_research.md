# Research: sources/desktop/qtbase/dependencies.yaml

Source group: `group-013335-dd2fdf292cd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/.cmake.conf`
- Purpose: Central qtbase CMake metadata (module versioning, policy windows, min supported tool versions, Apple platform support matrix).
- Important symbols/configuration: `QT_REPO_MODULE_VERSION=6.12.0`, prerelease `alpha1`, `QT_EXTRA_INTERNAL_TARGET_DEFINES` (`QT_LEAN_HEADERS`, `QT_NO_SINGLE_ARGUMENT_QHASH_OVERLOAD`), min CMake for building/using (`3.25`), policy min/max (`3.16`/`3.21`), Apple SDK/Xcode/OS min-max versions.
- Dependencies: Consumed by top-level `CMakeLists.txt` and Qt build internals; comments note duplication with `QtBuildInternalsConfig.cmake`.
- Integration role: Defines repo-wide compatibility and policy defaults that propagate into generated package config files.
- Risks: Drift between this file and hard-coded policy values elsewhere; conditional define logic differs between standalone qtbase and superbuild use.
- Study notes: Track when version bumps require synchronized updates in policy and Apple constraint ranges.

### `sources/desktop/qtbase/.git`
- Purpose: Git submodule indirection pointer (`gitdir`).
- Important symbols/configuration: `gitdir: ../../../.git/modules/sources/desktop/qtbase`.
- Dependencies: Git plumbing only.
- Integration role: Makes qtbase a nested submodule in the umbrella repo.
- Risks: Broken path if repo layout changes.
- Study notes: Operational metadata, not build logic.

### `sources/desktop/qtbase/.gitattributes`
- Purpose: Archive/export behavior and EOL normalization.
- Important symbols/configuration: `.tag export-subst`, ignore selected dotfiles in exports, force CRLF for `*.bat`/`*.bat.in`.
- Dependencies: Git attribute processing.
- Integration role: Ensures release tarballs and Windows batch files are packaged consistently.
- Risks: Incorrect EOL policy can break Windows scripts.
- Study notes: Relevant when packaging/releasing source archives.

### `sources/desktop/qtbase/.gitignore`
- Purpose: Extensive ignore list for generated build/test/tool artifacts across Qt workflows.
- Important symbols/configuration: Ignores configure outputs, CMake/qmake outputs, binaries, test executables, IDE metadata, platform-specific artifacts, temporary objects.
- Dependencies: Build systems (CMake/qmake), test harnesses, IDEs.
- Integration role: Keeps working tree clean in large multi-platform builds.
- Risks: Overbroad patterns can hide accidental source files; underbroad patterns create noisy status.
- Study notes: Very informative for understanding generated artifact locations and naming conventions.

### `sources/desktop/qtbase/.gitreview`
- Purpose: Gerrit review configuration.
- Important symbols/configuration: Host `codereview.qt-project.org`, project `qt/qtbase`, default branch `dev`.
- Dependencies: `git-review` tooling / Gerrit workflow.
- Integration role: Enforces upstream contribution path outside GitHub PR flow.
- Risks: Wrong branch/project values misroute reviews.
- Study notes: Matches `CONTRIBUTING.md` process guidance.

### `sources/desktop/qtbase/.tag`
- Purpose: Export-substitution placeholder for commit hash.
- Important symbols/configuration: `$Format:%H$`.
- Dependencies: Git `export-subst`.
- Integration role: Embeds revision identity in exported snapshots.
- Risks: None significant beyond missing substitution in non-export contexts.
- Study notes: Release provenance utility.

### `sources/desktop/qtbase/CMakeLists.txt`
- Purpose: Top-level qtbase CMake entrypoint.
- Important symbols/configuration: `cmake_minimum_required(3.16)`, includes `.cmake.conf` and `QtBaseHelpers.cmake`, symlink-path check, autodetection before `project()`, project version from `QT_REPO_MODULE_VERSION`, optional `ASM` on Unix non-Android, `qt_internal_qtbase_build_repo()`.
- Dependencies: Qt internal CMake helper modules and config conventions.
- Integration role: Bootstraps configure/build lifecycle for qtbase as standalone or within superbuild.
- Risks: Ordering-sensitive initialization (autodetect before `project`), policy/version mismatches with other Qt repos.
- Study notes: Entry file to trace build orchestration flow.

### `sources/desktop/qtbase/CONTRIBUTING.md`
- Purpose: Contribution process pointer.
- Important symbols/configuration: Explicitly says no GitHub PRs; use Gerrit.
- Dependencies: External docs and Gerrit infra.
- Integration role: Governance and developer workflow.
- Risks: Minimal; stale links/process changes possible.
- Study notes: Non-technical but operationally critical.

### `sources/desktop/qtbase/REUSE.toml`
- Purpose: REUSE/SPDX annotation map assigning licenses by path patterns and precedence.
- Important symbols/configuration: Multiple `[[annotations]]` blocks for build system, tools, tests, docs, examples/snippets, special exceptions (e.g., `CC0-1.0`, `Unicode-3.0`, mixed-license paths).
- Dependencies: REUSE tooling and license compliance checks.
- Integration role: Canonical machine-readable licensing metadata for repository files.
- Risks: Pattern precedence conflicts; exceptions can silently override broad defaults.
- Study notes: Compare with `licenseRule.json`; both encode licensing rules but with different structures/tools.

### `sources/desktop/qtbase/config_help.txt`
- Purpose: User-facing help text for `configure` wrapper options.
- Important symbols/configuration: Documents installation dirs, feature toggles, toolchain/platform flags, sanitizer/coverage options, module selection, bundled-vs-system libs, backend choices.
- Dependencies: Must stay aligned with `qt_cmdline.cmake` and feature logic in `configure.cmake`.
- Integration role: Primary CLI contract for configure users.
- Risks: Drift from actual supported options causes user confusion and misconfiguration.
- Study notes: Useful index of expected feature surface and defaults by platform.

### `sources/desktop/qtbase/configure`
- Purpose: POSIX shell wrapper translating legacy-style configure usage into CMake script invocation.
- Important symbols/configuration: Handles `-top-level`, `-redo`, help output, records args in `config.opt`/`config.redo.last`, executes `QtWriteArgsFile.cmake` then `QtProcessConfigureArgs.cmake`.
- Dependencies: Shell environment, CMake, helper scripts under `cmake/`.
- Integration role: Compatibility bridge preserving Qt configure UX on Unix-like systems.
- Risks: Quoting/IFS edge cases, argument persistence behavior, top-level guard prevents invalid qtbase-only config in superbuild trees.
- Study notes: Good place to inspect redo semantics and command-line normalization.

### `sources/desktop/qtbase/configure.bat`
- Purpose: Windows batch equivalent of `configure`.
- Important symbols/configuration: Parses `-top-level`, help aliases, `-redo`; writes `config.opt(.in)`/`config.redo.*`; runs `QtWriteArgsFile.cmake` and `QtProcessConfigureArgs.cmake`.
- Dependencies: `cmd.exe` semantics, CMake, same helper scripts.
- Integration role: Windows-native configure entry preserving same behavior as shell script.
- Risks: Batch quoting/redirection fragility; argument handling differences vs POSIX version.
- Study notes: Comments capture subtle `echo`/redirection pitfalls that affect correctness.

### `sources/desktop/qtbase/configure.cmake`
- Purpose: Core configure engine defining dependency discovery, compile/link tests, feature graph, summaries, and validation/report rules for qtbase.
- Important symbols/configuration: `qt_find_package(...)`, `qt_config_compile_test(...)`, `qt_feature(...)`, `qt_feature_definition(...)`, `qt_feature_config(...)`, extensive platform/compiler/security/perf feature toggles (OpenSSL, zlib/zstd, linker selection, SIMD, sanitizers, hardening, modules), summary/report generation.
- Dependencies: Qt internal CMake macros, toolchain/compiler/linker capabilities, external libs (OpenSSL, zlib, DBus, etc.), platform variables.
- Integration role: Decides effective build configuration and exports config signals into qmake/CMake-facing metadata.
- Risks: High complexity and platform-conditional branching; feature interaction conflicts (`force-system-libs` vs `force-bundled-libs`, static+rpath, compiler-specific limits) can produce hard-to-debug failures.
- Study notes: Read in phases: dependency discovery, tests, feature declarations, summary/reporting. Track `TEST_*`, `INPUT_*`, and `QT_FEATURE_*` flow.

### `sources/desktop/qtbase/dependencies.yaml`
- Purpose: Declares module dependencies for repo tooling.
- Important symbols/configuration: `dependencies: {}` (empty map).
- Dependencies: Qt repo dependency tooling/parsers.
- Integration role: Indicates no explicit extra dependency declarations at this level.
- Risks: If expected dependencies are omitted, automation may miss constraints.
- Study notes: Placeholder-like in this snapshot.

### `sources/desktop/qtbase/licenseRule.json`
- Purpose: Rule engine for validating allowed SPDX expressions by file patterns/locations.
- Important symbols/configuration: Ordered rule groups by file endings and regex locations; explicit exceptions for tests/examples/3rd-party/generated/build-system files; fallback catch-all at end.
- Dependencies: Internal license-check tooling and repo path taxonomy.
- Integration role: Enforcement counterpart to `REUSE.toml`, used for CI/license compliance gates.
- Risks: Rule ordering is critical; duplicate/overlapping regexes can create ambiguous outcomes.
- Study notes: Treat as policy code; changes need careful regression checks against license scanner outputs.

### `sources/desktop/qtbase/qt_cmdline.cmake`
- Purpose: Maps `configure` CLI options to CMake variables/features and defines custom parsers for compound options.
- Important symbols/configuration: `qt_commandline_option(...)` for paths/features/platform flags; `qt_commandline_subconfig(...)` for module-level options; custom handlers `qt_commandline_cxxstd` and `qt_commandline_sanitize`.
- Dependencies: Qt command-line parsing framework (`qtConf*` functions) and downstream feature names used in `configure.cmake`.
- Integration role: Front-door schema translating user flags into `INPUT_*` / feature enable-disable state.
- Risks: Desynchronization with help text or feature names; invalid mappings can silently misconfigure builds.
- Study notes: Cross-reference with `config_help.txt` and `configure.cmake` to verify end-to-end option behavior.

