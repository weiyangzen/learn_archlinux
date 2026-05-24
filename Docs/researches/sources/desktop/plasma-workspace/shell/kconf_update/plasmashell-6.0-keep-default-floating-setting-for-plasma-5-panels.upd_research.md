# Research: sources/desktop/plasma-workspace/shell/kconf_update/plasmashell-6.0-keep-default-floating-setting-for-plasma-5-panels.upd

Source group: `group-013141-8da25cd8e5f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/shell/kconf_update/CMakeLists.txt`
- **Purpose**: Builds and installs kconf_update helper executables plus their `.upd` descriptors for Plasma 6 migrations.
- **Important symbols/config**:
  - `add_executable(...)` for 4 migration tools.
  - `install(FILES *.upd DESTINATION ${KDE_INSTALL_KCONFUPDATEDIR})`.
  - `install(TARGETS ... DESTINATION ${KDE_INSTALL_LIBDIR}/kconf_update_bin/)`.
  - Links to `KF6::ConfigCore` and/or `KF6::GlobalAccel`.
- **Dependencies**: KDE Frameworks 6 CMake targets (`ConfigCore`, `GlobalAccel`) and KDE install dir variables.
- **Integration role**: Registers migration binaries and descriptors so KDE’s `kconf_update` can discover and execute them during config upgrades.
- **Risks**:
  - Inconsistent `target_link_libraries` style (`PRIVATE` used on some targets but not others) may unintentionally expose link interface.
  - Adding new migration scripts requires synchronized changes in both build/install and `.upd` metadata.
- **Study notes**: This file is the central wiring layer; behavior is defined in corresponding `.cpp` and `.upd` pairs.

---

### FILE: `sources/desktop/plasma-workspace/shell/kconf_update/plasma6.0-remove-old-shortcuts.cpp`
- **Purpose**: Removes legacy plasmashell global shortcuts carried over from Plasma 5, keeping only an allowlisted set.
- **Important symbols/config**:
  - Opens `kglobalshortcutsrc`, group `plasmashell`.
  - `allowedActionNames` (`QSet<QString>`) defines preserved action IDs.
  - Filters `keyList()` with `remove_if`, excluding known safe/expected entries.
  - For each remaining key: constructs `QAction`, sets `componentName=plasmashell`, clears/removes shortcuts via `KGlobalAccel`.
- **Dependencies**: `QGuiApplication`, `KSharedConfig/KConfigGroup`, `KGlobalAccel`, Qt containers/strings.
- **Integration role**: One-time migration cleanup to prevent stale or duplicated global action bindings after Plasma 6 shortcut model changes.
- **Risks**:
  - Filtering is name-pattern-based; unexpected naming could remove a valid custom shortcut.
  - `qWarning()` logs every removed action name (noise but useful for diagnostics).
- **Study notes**: The migration intentionally uses runtime shortcut API (`KGlobalAccel`) instead of direct config deletion, likely to keep daemon/internal state consistent.

---

### FILE: `sources/desktop/plasma-workspace/shell/kconf_update/plasma6.0-remove-old-shortcuts.upd`
- **Purpose**: Declares kconf_update entry for the Plasma 6 old-shortcut removal script.
- **Important symbols/config**:
  - `Version=6`
  - `Id=plasma6.0-remove-old-shortcuts`
  - `Script=plasma6.0-remove-old-shortcuts`
- **Dependencies**: `kconf_update` parser/runner and installed binary name match.
- **Integration role**: Trigger metadata connecting migration framework to executable.
- **Risks**: Any mismatch between `Script` and installed target name breaks execution.
- **Study notes**: Minimal descriptor; no file/key rewrite rules because logic is fully in executable.

---

### FILE: `sources/desktop/plasma-workspace/shell/kconf_update/plasmashell-6.0-keep-custom-position-of-panels.cpp`
- **Purpose**: Preserves custom panel geometry semantics by forcing custom length mode when old config implies custom sizing.
- **Important symbols/config**:
  - Opens `plasmashellrc`, group `PlasmaViews`.
  - Iterates groups prefixed `Panel `.
  - If `Defaults` exists and panel lacks `panelLengthMode` but has `maxLength`/`minLength`, writes `panelLengthMode = 2`.
  - `configPtr->sync()` decides exit success/failure.
- **Dependencies**: `KSharedConfig/KConfigGroup`, Qt string literals, std i/o for no-op message.
- **Integration role**: Upgrade bridge so Plasma 5 panel placement/size behavior survives Plasma 6 defaults.
- **Risks**:
  - Magic value `2` is implicit enum meaning “Custom”; coupling to external semantic contract.
  - Only panels with `Defaults` subgroup are migrated.
- **Study notes**: Migration is conservative: only writes when no explicit `panelLengthMode` exists.

---

### FILE: `sources/desktop/plasma-workspace/shell/kconf_update/plasmashell-6.0-keep-custom-position-of-panels.upd`
- **Purpose**: Registers the custom-panel-position migration script.
- **Important symbols/config**:
  - `Version=6`
  - `Id=plasmashell-6.0-keep-custom-position-of-panels`
  - `Script=plasmashell-6.0-keep-custom-position-of-panels`
- **Dependencies**: kconf_update + installed executable.
- **Integration role**: Declarative hook for running this migration during update.
- **Risks**: Script/target naming drift would silently skip migration.
- **Study notes**: Standard executable-backed `.upd` pattern.

---

### FILE: `sources/desktop/plasma-workspace/shell/kconf_update/plasmashell-6.0-keep-default-floating-setting-for-plasma-5-panels.cpp`
- **Purpose**: Preserves Plasma 5 non-floating panel default by explicitly writing `floating=0` for existing panels without manual setting.
- **Important symbols/config**:
  - Reads `plasmashellrc` → `PlasmaViews`.
  - Loops `Panel *` groups.
  - Skips panels with explicit `floating` key.
  - Writes `floating = 0` otherwise.
  - Uses `sync()` return for exit status.
- **Dependencies**: `KSharedConfig/KConfigGroup`, Qt string literal helpers, std i/o.
- **Integration role**: Avoids visual/behavioral regressions from changed floating defaults in Plasma 6.
- **Risks**:
  - Applies blanket default for legacy panels; users expecting new default behavior won’t get it unless manually changed later.
- **Study notes**: Explicitly linked to upstream issue in comment; migration prioritizes backward compatibility over adopting new defaults.

---

### FILE: `sources/desktop/plasma-workspace/shell/kconf_update/plasmashell-6.0-keep-default-floating-setting-for-plasma-5-panels.upd`
- **Purpose**: Declares migration execution for preserving Plasma 5 floating defaults.
- **Important symbols/config**:
  - `Version=6`
  - `Id=plasmashell-6.0-keep-default-floating-setting-for-plasma-5-panels`
  - `Script=plasmashell-6.0-keep-default-floating-setting-for-plasma-5-panels`
- **Dependencies**: kconf_update + installed script binary.
- **Integration role**: Enables automated run in upgrade pipeline.
- **Risks**: Identifier/script naming mismatch risk as with other `.upd` files.
- **Study notes**: Same structure as neighboring migration descriptors.

---

### FILE: `sources/desktop/plasma-workspace/shell/kconf_update/plasmashell-6.5-remove-stop-activity-shortcut.cpp`
- **Purpose**: Removes the `stop current activity` global shortcut for plasmashell (targeted cleanup for 6.5).
- **Important symbols/config**:
  - Constructs `QGuiApplication`.
  - Creates transient `QAction` with `objectName="stop current activity"`.
  - Sets component properties (`componentName`/`componentDisplayName`).
  - Clears/removes shortcut using `KGlobalAccel`.
- **Dependencies**: `KGlobalAccel`, `QAction`, `QGuiApplication` (and `QKeySequence` transitively).
- **Integration role**: Focused post-6.0 migration for one specific shortcut key.
- **Risks**:
  - Hardcoded action name must match stored identifier exactly.
  - Includes `QStandardPaths` but does not use it (minor maintenance smell).
  - Uses `return 0` without sync/verification of effect.
- **Study notes**: This is a narrower, single-action variant of the broader 6.0 shortcut cleanup approach.

---

### FILE: `sources/desktop/plasma-workspace/shell/kconf_update/plasmashell-6.5-remove-stop-activity-shortcut.upd`
- **Purpose**: Registers the Plasma 6.5 shortcut-removal migration script.
- **Important symbols/config**:
  - `Version=6`
  - `Id=plasmashell-6.5-remove-stop-activity-shortcut`
  - `Script=plasmashell-6.5-remove-stop-activity-shortcut`
- **Dependencies**: kconf_update runtime and installed executable.
- **Integration role**: Ensures this cleanup runs as part of config update processing.
- **Risks**: Standard metadata drift risk (script name vs installed target).
- **Study notes**: Completes the migration chain by isolating a later-version cleanup into its own idempotent step.

