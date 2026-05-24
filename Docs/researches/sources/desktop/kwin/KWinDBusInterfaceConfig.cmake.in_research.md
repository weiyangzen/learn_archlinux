# Research: sources/desktop/kwin/KWinDBusInterfaceConfig.cmake.in

Source group: `group-010881-6a4b6ebfb932`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/.clang-format`
- Purpose: Canonical formatting policy for KWin source, mainly C++ (with JavaScript explicitly `DisableFormat: true`).
- Important symbols/config: `BasedOnStyle: WebKit`, `Standard: c++20`, `TabWidth: 4`, `ColumnLimit: 0`, custom brace wrapping, `InsertBraces: true`, `EnumTrailingComma: Insert`, namespace empty-line wrapping, include sorting.
- Dependencies: Requires a sufficiently new `clang-format` supporting newer keys (`EnumTrailingComma`, `WrapNamespaceBodyWithEmptyLines`, `InsertBraces`, etc.).
- Integration role: Enforced via CMake (`kde_clang_format`) and pre-commit hook setup.
- Risks: Formatting drift if contributors use mismatched clang-format versions; some aggressive rules (auto-insert braces/trailing commas) can create noisy diffs.
- Study notes: Useful to map style-driven diff churn and understand why code shape changes without logic changes.

### `sources/desktop/kwin/.git`
- Purpose: Declares this directory as a Git submodule/worktree link.
- Important symbols/config: `gitdir: ../../../.git/modules/sources/desktop/kwin`.
- Dependencies: Parent repo’s `.git/modules/...` layout must exist.
- Integration role: Connects `sources/desktop/kwin` to submodule metadata.
- Risks: Broken/missing submodule metadata causes git operations in this path to fail.
- Study notes: Treat KWin as vendored/upstream-managed content in the larger repo.

### `sources/desktop/kwin/.git-blame-ignore-revs`
- Purpose: Lists commits to ignore in `git blame` (usually mass reformat/refactor commits).
- Important symbols/config: Four SHA-1 commit IDs.
- Dependencies: Git tooling that supports `blame.ignoreRevsFile`.
- Integration role: Preserves meaningful blame history despite mechanical commits.
- Risks: If under-maintained, future mass changes may still pollute blame.
- Study notes: Cross-check these SHAs when investigating historical ownership.

### `sources/desktop/kwin/.gitignore`
- Purpose: Ignores build artifacts, editor files, generated metadata.
- Important symbols/config: `/build*/`, `/cmake-build*`, `compile_commands.json`, IDE dirs (`.idea`, `.vscode`), swap files, moc artifacts.
- Dependencies: Standard git ignore semantics.
- Integration role: Keeps KWin tree clean during local CMake/IDE workflows.
- Risks: Duplicate patterns and broad globs can hide accidentally important local files; tracked files with same names still remain tracked.
- Study notes: Useful when reproducing clean builds or debugging “why file not showing in git status”.

### `sources/desktop/kwin/.gitlab-ci.yml`
- Purpose: GitLab CI entrypoint; mostly imports shared KDE CI templates plus one custom reduced-feature build job.
- Important symbols/config: Includes linux/freebsd/linters/cppcheck templates; custom job `suse_tumbleweed_qt611_reduced_featureset` with many `-DKWIN_BUILD_* =OFF`.
- Dependencies: `sysadmin/ci-utilities` project templates and `run-ci-build.py`.
- Integration role: Ensures baseline, next-Qt, lint, and reduced-feature compatibility coverage.
- Risks: Heavy dependence on external template project; reduced-feature matrix may lag real feature interactions.
- Study notes: Custom reduced build is a good signal for optional-feature modularity health.

### `sources/desktop/kwin/.kde-ci.yml`
- Purpose: KDE CI dependency and test policy declaration.
- Important symbols/config: Large `Dependencies` and `RuntimeDependencies` sets, `ctest --repeat until-pass:3`, per-test timeout 90s, required passing on `Linux/Qt6`, parallel tests, ccache, cppcheck args, qmllint enabled.
- Dependencies: KDE CI infra, listed frameworks/plasma/libraries.
- Integration role: Defines what must be present for build/test/static-analysis in KDE pipelines.
- Risks: `until-pass:3` can mask flakiness; broad dependency surface increases CI fragility when upstream packages change.
- Study notes: This file is the quickest map of KWin’s ecosystem coupling.

### `sources/desktop/kwin/CMakeLists.txt`
- Purpose: Top-level build orchestration for KWin 6.x (C++23 project settings, dependency discovery, feature gates, install/export setup).
- Important symbols/config:
  - Versioning: `PROJECT_VERSION 6.7.80`, `QT_MIN_VERSION 6.10.0`, `KF6_MIN_VERSION 6.24.0`.
  - Feature options: `KWIN_BUILD_*` flags (decorations, KCMs, X11, screenlocker, notifications, runners, activities, EIS, accessibility client, game controller).
  - Hard requirements: Qt6 core modules, KF6 core components, EGL/epoxy/Vulkan/Wayland/xkbcommon/libinput/udev/libdrm/gbm/libdisplay-info, etc.
  - Conditional X11 stack under `KWIN_BUILD_X11`.
  - Compile checks: ranges support, `memfd_create` sealing path, compiler flag probes.
  - Build hygiene: strict Qt macros (`QT_NO_FOREACH`, `QT_NO_CONTEXTLESS_CONNECT`, etc.), clang-format targets, pre-commit hook.
- Dependencies: Very broad KDE + graphics/input stack, plus runtime packages (Kirigami/Plasma/Breeze/Aurorae/Xwayland/etc.).
- Integration role: Central contract between code, platform capabilities, CI toggles, and installable CMake packages (`KWinConfig.cmake`, DBus interface config, exported targets).
- Risks:
  - Large optional/conditional matrix can hide edge-case build breakage.
  - Toolchain/version drift (Qt/KF/libdrm/libinput/clang) can break configuration paths.
  - Duplicate/conditional find logic (e.g., private Qt modules for tests) increases maintenance overhead.
- Study notes: Start here when tracing any build, feature-flag behavior, or packaging issue.

### `sources/desktop/kwin/CONTRIBUTING.md`
- Purpose: Contributor onboarding, workflow, code map, run/debug/test guidance.
- Important symbols/config: Paths (`src`, `src/kcms`, `src/plugins`, `src/scripting`), commit message convention, nested session run command (`dbus-run-session ./kwin_wayland --xwayland konsole`), links to testing docs.
- Dependencies: KDE GitLab workflow, matrix/IRC community channels, CMake build flow.
- Integration role: Human-process documentation that aligns contributor behavior with repo layout and CI/testing expectations.
- Risks: Operational instructions can stale as build/runtime scripts evolve.
- Study notes: Good orientation doc for locating subsystems before deep code reading.

### `sources/desktop/kwin/KWinConfig.cmake.in`
- Purpose: Installed CMake package config for downstream projects consuming KWin targets.
- Important symbols/config: `find_dependency(...)` on ECM/Qt6/KF6/Wayland/epoxy/Libdrm/Vulkan; includes `KWinTargets.cmake`.
- Dependencies: Generated version vars (`@KF6_MIN_VERSION@`, `@QT_MIN_VERSION@`) and exported target file.
- Integration role: External integration boundary for CMake consumers.
- Risks: Dependency mismatch between build-time and installed package expectations can break downstream `find_package(KWin)`.
- Study notes: Key file for packagers and plugin developers linking against KWin.

### `sources/desktop/kwin/KWinDBusInterfaceConfig.cmake.in`
- Purpose: Publishes install-time paths to KWin DBus interface XML files and wayland binary.
- Important symbols/config: Variables like `KWIN_INTERFACE`, `KWIN_EFFECTS_INTERFACE`, `KWIN_WAYLAND_BIN_PATH`.
- Dependencies: Correct DBus interface install dir substitution and bindir substitution.
- Integration role: Lets tooling/clients discover KWin DBus contracts without hardcoded paths.
- Risks: Path contract breaks if install layout changes without synchronized template updates.
- Study notes: Useful for automation/scripts generating DBus bindings.

### `sources/desktop/kwin/README.md`
- Purpose: High-level project mission, non-goals, support/reporting policy, feature-acceptance constraints.
- Important symbols/config: “KWin is not…” scope boundaries; feature admission criteria emphasizing stability, maintainability, multi-screen support, complexity control.
- Dependencies: References CONTRIBUTING and KDE bug tracker.
- Integration role: Product-level guardrails that influence architecture and review decisions.
- Risks: Policy text can lag practical engineering tradeoffs; strict criteria require consistent enforcement.
- Study notes: Use as intent baseline when evaluating whether code direction matches project philosophy.

### `sources/desktop/kwin/cppcheck-suppressions.xml`
- Purpose: Central suppressions for cppcheck false positives/noise.
- Important symbols/config: Suppresses `returnByReference`, `useStlAlgorithm`.
- Dependencies: cppcheck integration in CI (`.kde-ci.yml` / `.gitlab-ci.yml` templates).
- Integration role: Reduces static-analysis noise to keep signal actionable.
- Risks: Over-broad suppressions may hide legitimate issues in future code.
- Study notes: Review periodically against current code style and modernized C++ usage.

### `sources/desktop/kwin/kwin-cppcheck.xml`
- Purpose: Custom cppcheck macro definitions so analyzer can parse KWin-specific macros.
- Important symbols/config: Defines `KWIN_EFFECT_FACTORY_*` and `KWIN_SINGLETON(...)`.
- Dependencies: cppcheck’s `--library` mechanism (wired in `.kde-ci.yml`).
- Integration role: Prevents parser confusion and false alarms around macro-heavy constructs.
- Risks: Macro definition drift if real macro signatures change without updating this file.
- Study notes: Critical when triaging cppcheck findings in effects/singleton-heavy code.

### `sources/desktop/kwin/logo.png`
- Purpose: Binary PNG logo/branding asset for the project.
- Important symbols/config: Raster image data (Inkscape metadata appears embedded).
- Dependencies: None at build-logic level unless referenced by docs/UI assets elsewhere.
- Integration role: Repository identity/branding artifact.
- Risks: Binary assets are hard to diff/review; accidental large-file churn possible.
- Study notes: If provenance/licensing is needed, inspect commit history and associated attribution files.

### `sources/desktop/kwin/plasma-kwin_wayland.service.in`
- Purpose: Systemd user service template for launching KWin Wayland compositor in Plasma session.
- Important symbols/config: `ExecStart=@CMAKE_INSTALL_FULL_BINDIR@/kwin_wayland_wrapper --xwayland`, `BusName=org.kde.KWinWrapper`, `PartOf=graphical-session.target`, `Slice=session.slice`.
- Dependencies: CMake variable substitution at install time, systemd user session, `kwin_wayland_wrapper`.
- Integration role: Runtime session entrypoint tying compositor lifecycle to graphical session target.
- Risks: Wrapper path or DBus bus name mismatch can prevent compositor startup under systemd.
- Study notes: First file to inspect for login/startup failures in Plasma Wayland sessions.

