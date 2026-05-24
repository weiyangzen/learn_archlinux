# Research: sources/desktop/plasma-workspace/kcms/lookandfeel/tool/CMakeLists.txt

Source group: `group-012583-8f6737d984e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/lookandfeel/tool/CMakeLists.txt`

**Purpose**
Builds and installs the `plasma-apply-lookandfeel` CLI tool, wires generated settings code, and adds a compatibility symlink-style wrapper (`lookandfeeltool`).

**Important symbols / configuration**
- `add_executable(plasma-apply-lookandfeel lnftool.cpp)`: defines the tool target.
- `kconfig_target_kcfg_file(...)`:
  - Input: `../lookandfeelsettings.kcfg`
  - Generated class: `LookAndFeelSettings`
  - Enables `MUTATORS` and `NOTIFIERS` on generated settings API.
- `target_link_libraries(... PRIVATE ...)`:
  - `Qt::Widgets`
  - `KF6::ConfigGui`
  - `KF6::I18n`
  - `PW::KLookAndFeel`
- `ADD_CUSTOM_TARGET(plasma-apply-lookandfeel_link ALL ...)` creates a symlink in build dir to installed binary path.
- Installs:
  - symlink file `lookandfeeltool` into `${KDE_INSTALL_FULL_BINDIR}`
  - actual target via `${KDE_INSTALL_TARGETS_DEFAULT_ARGS}`.

**Dependencies**
- Qt Widgets app stack.
- KDE Frameworks config/i18n modules.
- Plasma Workspace Look-and-Feel library (`PW::KLookAndFeel`).
- KConfig codegen machinery for `.kcfg`.

**Integration role**
Provides the build-system bridge between runtime CLI behavior and generated Look & Feel settings class; also preserves legacy invocation name/path behavior through `lookandfeeltool`.

**Risks**
- Custom symlink target points to `${KDE_INSTALL_FULL_BINDIR}/plasma-apply-lookandfeel`; in non-standard packaging/staging layouts this can become fragile if install prefix differs at runtime.
- Coupling to relative `../lookandfeelsettings.kcfg` path means tree refactors can silently break codegen.

**Study notes**
- Trace where `lookandfeelsettings.kcfg` lives and how generated headers are exported.
- Verify whether `lookandfeeltool` is legacy compatibility and still consumed by scripts.


### `sources/desktop/plasma-workspace/kcms/lookandfeel/tool/lnftool.cpp`

**Purpose**
Implements the `plasma-apply-lookandfeel` command-line utility to:
- list available Plasma global themes, or
- apply a selected theme (by package id or directory path), optionally resetting desktop layout.

**Important symbols / behavior**
- CLI options:
  - `--list` / `-l`: print available `Plasma/LookAndFeel` package IDs.
  - `--apply` / `-a <packagename>`: apply package by ID or absolute installed path.
  - `--keep-auto` / `-k`: avoid disabling automatic look-and-feel mode.
  - `--resetLayout`: include layout reset when applying.
- Uses `KAboutData` + `KLocalizedString` for metadata/i18n and command-line integration.
- Package resolution flow:
  - `KPackage::PackageLoader::loadPackage("Plasma/LookAndFeel")`
  - `p.setPath(requestedTheme)`
  - Manual validation via `p.metadata().pluginId()` (explicitly avoids `package.isValid()` fallback behavior).
  - Special handling for directory path input (adds trailing `/`).
- Apply flow:
  - `LookAndFeelSettings`:
    - optionally `setAutomaticLookAndFeel(false)` unless `--keep-auto`.
    - `setLookAndFeelPackage(requestedTheme)` then `save()`.
  - `KLookAndFeelManager::save(p, selection)` where selection is:
    - default `AppearanceSettings`
    - plus `LayoutSettings` if `--resetLayout`.

**Dependencies**
- Qt: `QApplication`, `QCommandLineParser`, `QFileInfo`, `QFile`.
- KDE Frameworks: `KAboutData`, `KLocalizedString`, `KPackage`.
- Plasma workspace: `KLookAndFeelManager`, generated `LookAndFeelSettings`.

**Integration role**
Acts as the non-GUI entrypoint for system/user scripts and tooling to switch Plasma global theme and synchronize persisted settings with applied look-and-feel content.

**Risks**
- Path-vs-ID validation is heuristic; edge cases around existing files/dirs and fallback metadata could misclassify invalid inputs.
- `QApplication` (not `QCoreApplication`) introduces GUI-stack dependency for a CLI tool.
- Output/error handling is plain `std::cout` with minimal diagnostics and no structured exit codes beyond generic failure.
- Applying theme updates settings then manager save; partial-failure scenarios may leave config/state mismatch.

**Study notes**
- Inspect `KLookAndFeelManager::save()` semantics for transactional guarantees and failure reporting.
- Check whether `LookAndFeelSettings::save()` and manager application should be reordered or guarded for rollback-like behavior.
- Validate how absolute path support behaves for symlinked or non-installed theme directories.

