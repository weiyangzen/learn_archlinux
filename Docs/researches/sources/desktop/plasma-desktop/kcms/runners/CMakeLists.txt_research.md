# Research: sources/desktop/plasma-desktop/kcms/runners/CMakeLists.txt

Source group: `group-011904-6a0db3495559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/kcms/runners/CMakeLists.txt`

**Purpose**
- Top-level build wiring for the `kcms/runners` area (KRunner/Plasma Search KCM-related components).

**Important symbols / configuration**
- `add_definitions(-DTRANSLATION_DOMAIN=\"kcm_plasmasearch\")`
  - Sets KI18N translation domain for compiled sources in this scope.
- `add_subdirectory(krunner)`, `add_subdirectory(plasmasearch)`, `add_subdirectory(plugininstaller)`
  - Splits implementation into three build units.
- `install(FILES krunner.knsrc DESTINATION ${KDE_INSTALL_KNSRCDIR})`
  - Installs the KNewStuff provider config file into KDE’s KNS config dir.

**Dependencies**
- CMake.
- KDE build/install variables (notably `KDE_INSTALL_KNSRCDIR`).
- Subdirectory-local CMake logic in `krunner/`, `plasmasearch/`, `plugininstaller/`.

**Integration role**
- Acts as the aggregation point connecting UI/config modules and plugin installation support.
- Ensures `krunner.knsrc` is deployed so runtime KNewStuff flows can discover provider metadata.

**Risks / caveats**
- Translation domain must stay aligned with extraction/output (`kcm_plasmasearch`) to avoid i18n drift.
- If any subdirectory is missing or renamed, build breaks at configure time.
- Installation depends on correct KDE install dir variable resolution.

**Study notes**
- Verify subdirectory targets expose expected plugins/binaries used by `krunner-plugininstaller`.
- Trace where `TRANSLATION_DOMAIN` is consumed in source strings to confirm coverage.

---

### FILE: `sources/desktop/plasma-desktop/kcms/runners/Messages.sh`

**Purpose**
- Translation extraction script for this module.

**Important symbols / configuration**
- Uses `$XGETTEXT` on files from `plasmasearch/` and `plugininstaller/`.
- Output POT: `$podir/kcm_plasmasearch.pot`.

**Dependencies**
- Shell environment providing `XGETTEXT` and `podir` (typically KDE translation tooling).
- `find` command and gettext tooling.

**Integration role**
- Feeds localization pipeline by generating message template matching the compile-time domain (`kcm_plasmasearch`).

**Risks / caveats**
- `krunner/` is not included in extraction here; if translatable strings exist there, they may be missed.
- `find ... -name ... -o ...` without grouping can be error-prone in maintenance; behavior depends on `find` expression precedence.
- Script assumes execution context where `$XGETTEXT` and `$podir` are already set.

**Study notes**
- Cross-check extracted POT contents against all subdirs in CMake to ensure no untranslated surface.
- Consider whether parentheses or explicit `\( ... \)` would improve robustness/readability.

---

### FILE: `sources/desktop/plasma-desktop/kcms/runners/krunner.knsrc`

**Purpose**
- KNewStuff3 provider definition for installing/removing KRunner runner packages.

**Important symbols / configuration**
- `[KNewStuff3]` group defines provider behavior.
- `Categories=App Runners,System Runners,Web Runners`
  - Declares discoverable categories.
- `ContentWarning=Executables`
  - Signals that downloadable content includes executables.
- `TargetDir=krunner-sources`
  - Install destination (relative to KNS-managed storage area).
- `Uncompress=subdir-archive`
  - Archive extraction policy.
- `InstallationCommand=krunner-plugininstaller install %f`
- `UninstallCommand=krunner-plugininstaller uninstall %f`
  - Delegates lifecycle actions to dedicated installer tool.

**Dependencies**
- KNewStuff3 runtime support.
- `krunner-plugininstaller` executable available in runtime `PATH`/resolved command context.
- Archive format/layout compatible with `subdir-archive` and installer expectations.

**Integration role**
- Connects KCM/KNS UI actions to concrete install/uninstall mechanics for runner plugins.
- Works with CMake install step that places this file into KDE KNS config directory.

**Risks / caveats**
- Command path/runtime availability of `krunner-plugininstaller` is critical; missing binary breaks install flow.
- Executable content warning indicates security/trust sensitivity.
- Package structure mismatch (archive layout) can fail installation even if download succeeds.

**Study notes**
- Trace `krunner-plugininstaller` argument handling for `%f` to validate expected package format.
- Confirm category names align with store metadata taxonomy to ensure discoverability.

