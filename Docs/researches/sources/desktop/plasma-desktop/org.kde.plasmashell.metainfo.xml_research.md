# Research: sources/desktop/plasma-desktop/org.kde.plasmashell.metainfo.xml

Source group: `group-011727-98a73475b28f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/.contextProperties.ini`
- Purpose: QML context-property policy for static/runtime checks in this repo.
- Important symbols/configuration: `disableUnqualifiedAccess` whitelists i18n/kcm helpers; `warnOnUsage = "plasmoid"` flags legacy/implicit usage; `disableHeuristic = false` keeps heuristic checks enabled.
- Dependencies: Consumed by KDE/QML tooling and lint infrastructure.
- Integration role: Enforces safer QML API access patterns and translation helper availability.
- Risks: Over-whitelisting can hide bad unqualified access; warning-only policy may allow technical debt to accumulate.
- Study notes: Track where `plasmoid` warnings occur and whether they should be refactored to explicit bindings/imports.

### `sources/desktop/plasma-desktop/.git`
- Purpose: Declares this directory as a Git submodule worktree pointer.
- Important symbols/configuration: `gitdir: ../../../.git/modules/sources/desktop/plasma-desktop`.
- Dependencies: Parent superproject’s `.git/modules/...` metadata.
- Integration role: Keeps plasma-desktop history and index managed as a submodule.
- Risks: Broken relative path or missing module metadata will make Git operations fail here.
- Study notes: When debugging CI or local checkout issues, verify submodule init/sync state first.

### `sources/desktop/plasma-desktop/.git-blame-ignore-revs`
- Purpose: Lists commits ignored by `git blame` for readability.
- Important symbols/configuration: clang-format sweeps and `qAsConst`→`std::as_const` migration commits.
- Dependencies: Git blame tooling with `blame.ignoreRevsFile`.
- Integration role: Preserves meaningful authorship tracing after mass mechanical changes.
- Risks: Missing new mechanical commits will degrade blame quality.
- Study notes: Add future large refactors here to keep archaeology usable.

### `sources/desktop/plasma-desktop/.gitignore`
- Purpose: Excludes editor, build, generated, and transient files.
- Important symbols/configuration: ignores `build*/`, IDE files, swap files, `compile_commands.json`, `.qmlls.ini`.
- Dependencies: Git ignore engine only.
- Integration role: Prevents noisy commits and repo pollution from local tooling.
- Risks: Duplicate patterns (e.g., `/build*/` repeated) are harmless but can reduce maintainability.
- Study notes: Keep aligned with current dev tooling (new IDEs/linters may need entries).

### `sources/desktop/plasma-desktop/.gitlab-ci.yml`
- Purpose: GitLab CI entrypoint that imports shared KDE CI templates.
- Important symbols/configuration: includes Linux/FreeBSD Qt6, XML/YAML lint, QML lint, and `linux-qt6-next`.
- Dependencies: `sysadmin/ci-utilities` project templates.
- Integration role: Centralizes pipeline behavior via org-level reusable templates.
- Risks: Upstream template changes can alter behavior unexpectedly across branches.
- Study notes: For CI debugging, inspect resolved template content first, not only this file.

### `sources/desktop/plasma-desktop/.kde-ci.yml`
- Purpose: KDE CI dependency/runtime matrix and test/lint options.
- Important symbols/configuration: extensive `Dependencies`/`RuntimeDependencies`; `ctest --repeat until-pass:5`; `run-qmllint: true`; one XML validation ignore.
- Dependencies: KDE frameworks/plasma components, wayland stack, packagekit, kirigami addons, etc.
- Integration role: Defines reproducible CI environment and required pass criteria.
- Risks: Large dependency surface increases breakage from version drift; repeat-until-pass can mask flaky tests instead of fixing root causes.
- Study notes: Compare with `CMakeLists.txt` to catch dependency mismatches between build logic and CI provisioning.

### `sources/desktop/plasma-desktop/CMakeLists.txt`
- Purpose: Top-level build orchestration for plasma-desktop (CMake/KF6/Qt6).
- Important symbols/configuration: project version `6.7.80`; minimums (`Qt 6.10.0`, `KF6 6.24.0`); feature options for KCM backends; many `find_package`; generated config headers; subdirectory graph; install rules.
- Dependencies: Qt6 modules, KF6 modules, Plasma libs, X11/XCB, Wayland, PackageKit, optional Accounts/KAccounts, SDL2, GLib/IBus/SCIM, etc.
- Integration role: Central contract for feature gates, compile definitions, install layout, and component inclusion.
- Risks: High conditional complexity can cause platform-specific regressions; optional deps alter compiled feature set and runtime behavior; metainfo release/version may lag actual project version.
- Study notes: Map option flags to generated macros (`config-*.h`) and to specific subdirectories for precise feature impact analysis.

### `sources/desktop/plasma-desktop/CODEMAP.md`
- Purpose: Human-oriented module index for repo navigation.
- Important symbols/configuration: identifies major directories (`kcms`, `containments`, `runners`, `toolboxes`, etc.) and their responsibilities.
- Dependencies: None runtime; documentation only.
- Integration role: Onboarding aid to split desktop-specific code from broader Plasma ecosystem.
- Risks: Can become stale if directory roles shift.
- Study notes: Use as initial map, then verify with actual `add_subdirectory` and code references.

### `sources/desktop/plasma-desktop/COPYING.DOC`
- Purpose: Full GNU FDL 1.2 license text for documentation.
- Important symbols/configuration: terms for copying/modifying/distributing docs, invariant sections, cover texts.
- Dependencies: Legal/compliance processes.
- Integration role: Defines redistribution/modification rights for documentation artifacts.
- Risks: Compliance errors if downstream packaging omits required notices/terms.
- Study notes: Distinct from code license files; keep doc-license handling separate from GPL/LGPL code licensing.

### `sources/desktop/plasma-desktop/ConfigureChecks.cmake`
- Purpose: Build-time capability checks and required path validation.
- Important symbols/configuration: obtains `XKBDIR` from `xkeyboard-config`; hard-fails if missing (including cross-compile sysroot check); probes headers/functions; sets include/lib requirements.
- Dependencies: pkg-config, xkeyboard-config, X11/Xrandr headers/libs, CMake check modules.
- Integration role: Produces detected feature flags later emitted into configured headers.
- Risks: `set(HAVE_XCURSOR {X11_Xcursor_FOUND})` appears malformed (missing `$`), likely resulting in wrong macro value propagation.
- Study notes: Validate generated `config-X11.h` to confirm whether `HAVE_XCURSOR` is set correctly in practice.

### `sources/desktop/plasma-desktop/Mainpage.dox`
- Purpose: Doxygen mainpage metadata for legacy Plasma docs structure.
- Important symbols/configuration: links to `engines`, `applets`, `animators`; Doxygen config hints in comments.
- Dependencies: Doxygen/doc build pipeline.
- Integration role: Provides entry page and project naming in generated docs.
- Risks: References may be outdated versus current repo structure.
- Study notes: Check if doc targets still generate these sections or if file is mostly historical.

### `sources/desktop/plasma-desktop/README.md`
- Purpose: High-level project overview, scope boundaries, build/contribution pointers.
- Important symbols/configuration: explicitly positions repo as desktop-form-factor-specific; points to CODEMAP and related Plasma repos.
- Dependencies: External community/docs links.
- Integration role: Contributor onboarding and repo scoping.
- Risks: External links/processes can age; mismatch with current branching/release practices possible.
- Study notes: Good first-pass context before tracing component ownership across Plasma repos.

### `sources/desktop/plasma-desktop/config-X11.h.cmake`
- Purpose: Template for generated X11 capability macros.
- Important symbols/configuration: `HAVE_XCURSOR`, `HAVE_XORGLIBINPUT`, `HAVE_X11`.
- Dependencies: Values fed from CMake detection (`ConfigureChecks.cmake` and top-level checks).
- Integration role: Compile-time switches for X11-dependent code paths.
- Risks: Incorrect detection values can silently disable/enable wrong backend behavior.
- Study notes: Inspect generated header during problematic X11 builds.

### `sources/desktop/plasma-desktop/config-build-options.h.cmake`
- Purpose: Template exposing selected KCM backend build options as C macros.
- Important symbols/configuration: mouse/touchpad backends for KWin Wayland vs X11.
- Dependencies: CMake options from top-level `option(...)`.
- Integration role: Lets source code branch on configured backend support.
- Risks: Option combinations may compile but leave partial runtime UX.
- Study notes: Useful for reproducing CI/local discrepancies by comparing compiled macros.

### `sources/desktop/plasma-desktop/config-workspace.h.cmake`
- Purpose: Template for generated workspace-level config constants.
- Important symbols/configuration: `KDE_CONFDIR`, `XKBDIR`, `_FILE_OFFSET_BITS 64`, `HAVE_PACKAGEKIT`, `WORKSPACE_VERSION_STRING`.
- Dependencies: CMake install dirs, pkg-config xkb path, optional PackageKit detection.
- Integration role: Bridges build-time environment into runtime/compile constants.
- Risks: Wrong `XKBDIR` or absent PackageKit flags can break keyboard config/runtime features.
- Study notes: Critical for environment-sensitive behavior; verify in packaged builds.

### `sources/desktop/plasma-desktop/kde-mimeapps.list`
- Purpose: Default application association set for KDE Plasma desktop sessions.
- Important symbols/configuration: `[Default Applications]` mappings for schemes and many MIME types (browser, archive, image, media, editor, etc.).
- Dependencies: Presence of referenced `.desktop` apps (Falkon, Dolphin, Gwenview, Elisa, Haruna, Ark, Kate, etc.).
- Integration role: Seeds user-facing defaults and desktop integration behavior.
- Risks: If referenced apps are not installed, fallbacks vary by distro/session; opinionated defaults may conflict with downstream choices.
- Study notes: Distros often patch this; compare downstream packaging overrides when investigating default-app behavior.

### `sources/desktop/plasma-desktop/logo.png`
- Purpose: Binary logo/screenshot asset (PNG).
- Important symbols/configuration: PNG metadata indicates Inkscape source tooling.
- Dependencies: Used by docs/branding/install metadata consumers.
- Integration role: Visual identity asset for project/distribution surfaces.
- Risks: Binary diffs are opaque in review; accidental replacement/compression changes are hard to audit textually.
- Study notes: Treat as immutable asset unless intentional branding update is required.

### `sources/desktop/plasma-desktop/org.kde.plasmashell.metainfo.xml`
- Purpose: AppStream/metainfo descriptor for `org.kde.plasmashell`.
- Important symbols/configuration: component ID, licenses, multilingual names/summaries/captions, homepage/bugtracker/VCS URLs, provided binary `plasmashell`, screenshot URL, release history entries.
- Dependencies: AppStream tooling, distro software centers, translated metadata pipeline.
- Integration role: Controls how Plasma Desktop is presented in software catalogs and metadata consumers.
- Risks: Release list appears sparse/outdated relative to top-level project version; stale metadata can confuse users and stores.
- Study notes: Keep releases and summary text synchronized with actual shipped branches and tags.

