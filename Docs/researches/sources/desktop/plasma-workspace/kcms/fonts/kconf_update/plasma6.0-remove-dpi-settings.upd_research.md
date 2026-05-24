# Research: sources/desktop/plasma-workspace/kcms/fonts/kconf_update/plasma6.0-remove-dpi-settings.upd

Source group: `group-012565-65969fcd6456`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/fonts/kconf_update/CMakeLists.txt`

**Purpose**
Builds and installs a `kconf_update` migration helper for Plasma 6 font DPI cleanup.

**Important symbols/configuration**
- `add_executable(plasma6.0-remove-dpi-settings)`: defines migration binary.
- `target_sources(... plasma6.0-remove-dpi-settings.cpp)`: single-source tool.
- `target_link_libraries(... KF6::ConfigCore)`: links KDE config API used by the tool.
- Installs `.upd` descriptor to `${KDE_INSTALL_KCONFUPDATEDIR}`.
- Installs binary to `${KDE_INSTALL_LIBDIR}/kconf_update_bin/`.

**Dependencies**
- KDE Frameworks 6 `ConfigCore`.
- KDE install dir variables from build system/toolchain.

**Integration role**
Connects build artifacts to KDE’s `kconf_update` infrastructure: the `.upd` file advertises the update, and the installed binary is the executable script target referenced by that update.

**Risks**
- If install destinations are misconfigured, update won’t run at upgrade time.
- Binary/update ID naming must remain aligned with `.upd` contents.

**Study notes**
- This is migration wiring only; behavior is in the `.cpp`.
- Check packaging/runtime scripts for when `kconf_update` is triggered during Plasma upgrades.

---

## `sources/desktop/plasma-workspace/kcms/fonts/kconf_update/plasma6.0-remove-dpi-settings.cpp`

**Purpose**
One-shot config migration tool that removes obsolete font DPI forcing for Plasma 6.

**Important symbols/configuration**
- `KSharedConfig::openConfig("kcmfonts", KConfig::FullConfig)`: opens full `kcmfonts` config.
- `KConfigGroup(..., "General")`: targets `[General]` group.
- `cg.deleteEntry("forceFontDPIWayland")`: removes deprecated setting.
- `cg.sync()`: flushes change to disk.
- Uses `QCoreApplication` main entry (no GUI/event work needed).

**Dependencies**
- KDE config classes: `KSharedConfig`, `KConfigGroup`.
- Qt Core (`QCoreApplication`).
- C stdlib `EXIT_SUCCESS`.

**Integration role**
Implements the executable referenced by the `.upd` rule; runs during config migration to prevent stale DPI behavior under new scaling model.

**Risks**
- Only removes `forceFontDPIWayland`; other legacy DPI keys (if any) are untouched.
- If config file/group differs in older/user-modified setups, migration may be partial/no-op.
- No explicit error handling/logging for failed writes.

**Study notes**
- Comment states Plasma 6 global scaling supersedes per-font DPI control.
- Migration is intentionally minimal and idempotent (deleting missing key is safe).

---

## `sources/desktop/plasma-workspace/kcms/fonts/kconf_update/plasma6.0-remove-dpi-settings.upd`

**Purpose**
Declares a `kconf_update` migration entry that invokes the DPI-removal script.

**Important symbols/configuration**
- `Version=6`: update format/version marker for kconf_update metadata.
- `Id=plasma6.0-remove-dpi-settings`: unique migration identifier.
- `Script=plasma6.0-remove-dpi-settings`: executable name to run.

**Dependencies**
- KDE `kconf_update` runtime parser/executor.
- Matching installed binary name from CMake target.

**Integration role**
Acts as the registration manifest that makes Plasma’s migration framework execute the compiled helper during update processing.

**Risks**
- ID/script mismatch with installed binary breaks migration.
- Ordering/trigger semantics depend on wider `kconf_update` orchestration not shown here.

**Study notes**
- Very small manifest; all logic delegated to the script binary.
- Verify final package includes both `.upd` and binary in expected install dirs.

