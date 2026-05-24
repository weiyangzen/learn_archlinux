# Research: sources/desktop/plasma-desktop/desktoppackage/contents/updates/digitalclock_migrate_showseconds_setting.js

Source group: `group-011789-b6b5e4f4c111`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `containmentactions_middlebutton.js`
- Purpose: migrate deprecated key text `MidButton` to `MiddleButton` in `ActionPlugins` config.
- Important symbols/config: `ConfigFile("plasma-org.kde.plasma.desktop-appletsrc", "ActionPlugins")`, `groupList`, `keyList`, `writeEntry`, `deleteEntry`.
- Dependencies: Plasma update-script JS runtime and config API.
- Integration role: compatibility migration for mouse-button action bindings after enum-string change.
- Risks: possible overwrite if both old/new keys already exist; broad `indexOf("MidButton")` may rename unexpected keys.
- Study notes: check idempotency and conflict behavior when `MiddleButton` key already has user-edited value.

### `digitalclock_migrate_font_settings.js`
- Purpose: preserve pre-5.26 custom font behavior when new `autoFontAndSize` setting defaults to auto mode.
- Important symbols/config: containment scan via `desktops().concat(panels())`; widget type `org.kde.plasma.digitalclock`; group `Appearance`; keys `fontFamily`, `boldText`, `italicText`, `autoFontAndSize`, `fontSize`, `fontWeight`, `fontStyleName`.
- Dependencies: Plasma containment/widget APIs; digital clock config schema changes.
- Integration role: one-time migration from 5.25-style font options to 5.26+ model.
- Risks: heuristic assumes defaults imply “old config”; users with intentional default-like values may be migrated unexpectedly.
- Study notes: verify behavior on tall panels (`fontSize=72` workaround is explicitly approximate).

### `digitalclock_migrate_showseconds_setting.js`
- Purpose: migrate `showSeconds` from boolean to enum-like value.
- Important symbols/config: `Appearance.showSeconds`; `true` becomes `2` (“always show seconds”).
- Dependencies: digital clock setting semantic change in Plasma 6.
- Integration role: preserve prior user intent after option expansion (including tooltip mode).
- Risks: only migrates exact boolean `true`; non-boolean legacy anomalies are untouched.
- Study notes: confirm enum mapping values in target widget implementation.

### `digitalclock_rename_timezonedisplay_key.js`
- Purpose: rename/translate timezone display preference for digital clock.
- Important symbols/config: from `Appearance.displayTimezoneAsCode=false` to `Appearance.displayTimezoneFormat="FullText"`.
- Dependencies: widget traversal via `widgetIds` and `widgetById`; lack of true key deletion API.
- Integration role: forward config compatibility for renamed option.
- Risks: old key is blanked, not deleted; downstream code must ignore empty string safely.
- Study notes: validate behavior when both keys already exist with conflicting values.

### `folderview_fix_recursive_screenmapping.js`
- Purpose: remove recursive/invalid `desktop:/...` paths from screen-mapping lists.
- Important symbols/config: `ScreenMapping.itemsOnDisabledScreens` and `ScreenMapping.screenMapping`; parsers `filterDisabled()` and `filterEnabled()` with state machines.
- Dependencies: raw comma-separated serialization format assumptions.
- Integration role: data sanitization for Folder View placement across screens/activities.
- Risks: parser is fragile if format is malformed; comma in entry values would break tokenization; typo-like variable names reduce maintainability.
- Study notes: test with empty keys, corrupted lists, and mixed non-`desktop:/` entries.

### `keyboardlayout_migrateiconsetting.js`
- Purpose: migrate keyboard layout icon setting from boolean to style enum.
- Important symbols/config: `General.showFlag=true` -> `General.displayStyle="Flag"`; recursion into system tray via `SystrayContainmentId`.
- Dependencies: containment graph traversal, including nested system tray containment.
- Integration role: preserve visual style after config schema change.
- Risks: `systemtrayId` is implicitly global (missing `var/let/const`); old key blanked rather than deleted.
- Study notes: confirm recursion handles absent/invalid tray containment IDs safely.

### `keyboardlayout_remove_shortcut.js`
- Purpose: clear legacy global shortcuts from keyboard layout applets.
- Important symbols/config: `widget.globalShortcut = ""`; logs removed shortcuts.
- Dependencies: same recursive traversal pattern through system tray containment.
- Integration role: removes conflicting/deprecated shortcut state after behavior change.
- Risks: implicit global `systemtrayId`; bulk removal may discard user-intended custom shortcut if migration timing is wrong.
- Study notes: audit when/why shortcut removal was needed to ensure no regression for restored functionality.

### `klipper_clear_config.js`
- Purpose: migrate inverted confirmation-dialog semantics for Klipper clear-history prompt.
- Important symbols/config: `plasmashellrc` group `Notification Messages`; old key `really_clear_history`; new key `klipperClearHistoryAskAgain`.
- Dependencies: ConfigFile API and string-valued legacy config (`"true"`).
- Integration role: preserves “don’t ask again” choice after logic inversion and key rename.
- Risks: only handles `"true"` explicitly; other legacy representations may collapse to default behavior.
- Study notes: verify whether undefined/false old states intentionally map to “ask again.”

### `maintain_existing_desktop_icon_sizes.js`
- Purpose: remap Folder View icon size indices after semantic change.
- Important symbols/config: desktop `General.iconSize`; mapping `1->0`, `2->1`, `3->2`, `4->3`; `0` and `5` unchanged.
- Dependencies: desktop containment configs and expected integer domain.
- Integration role: preserves visual scale for existing users after enum/value meaning shift.
- Risks: out-of-range values fall back to `3`; old key persists with new meaning after overwrite.
- Study notes: check if all historical values are covered and whether `parseInt` on malformed strings is acceptable.

### `mediaframe_migrate_useBackground_setting.js`
- Purpose: migrate Media Frame background toggle to new hint-based mechanism.
- Important symbols/config: desktop-only `org.kde.plasma.mediaframe`; `General.useBackground=false` leads to root `UserBackgroundHints="NoBackground"` and clearing `useBackground`.
- Dependencies: new `ConfigurableBackground`-related behavior in widget.
- Integration role: preserve user “no background” preference after option removal.
- Risks: only migrates explicit `false`; other custom states ignored.
- Study notes: confirm root-group write is the correct scope for `UserBackgroundHints`.

### `migrate_font_weights.js`
- Purpose: convert digital clock font weight values from Qt5 scale to Qt6 scale.
- Important symbols/config: `Appearance.fontWeight`; mapping function from `{0,12,25,50,57,63,75,81,87}` to `{100..900}`.
- Dependencies: Qt font-weight enum differences and Plasma widget config access.
- Integration role: visual consistency across Qt major upgrade.
- Risks: unknown/unsupported old values silently normalize to `400`.
- Study notes: verify defaults (`400`) align with actual legacy defaults for this widget/version.

### `move_desktop_layout_config.js`
- Purpose: move serialized desktop item geometries from grouped key to new root key.
- Important symbols/config: read `General.ItemsGeometries`; write root `ItemGeometriesHorizontal`; `reloadConfig()`.
- Dependencies: desktop containment config grouping conventions.
- Integration role: config key relocation for layout persistence.
- Risks: old key is not removed; null/empty source writes may propagate empty target.
- Study notes: check whether vertical layouts require a sibling key or separate migration.

### `no_middle_click_paste_on_panels.js`
- Purpose: remove stale panel middle-click paste action with no GUI toggle.
- Important symbols/config: `ActionPlugins` group; target key `MiddleButton;NoModifier` when value is `org.kde.paste`; panel heuristic based on missing `_sep1`.
- Dependencies: implicit structural marker (`_sep1`) to distinguish panel vs desktop containment.
- Integration role: behavioral cleanup to match newer defaults.
- Risks: panel detection heuristic may misclassify containments; only removes exact action string.
- Study notes: validate `_sep1` assumption across different layouts/plugins.

### `systemloadviewer_systemmonitor.js`
- Purpose: replace deprecated `org.kde.plasma.systemloadviewer` widget with three System Monitor widgets (CPU, memory, swap).
- Important symbols/config: geometry split into thirds; new widget types `systemmonitor.cpuusage`, `systemmonitor.memoryusage`, `systemmonitor`; swap widget config in `Appearance`, `Sensors`, `SensorColors`.
- Dependencies: add/remove widget APIs and System Monitor widget config schema.
- Integration role: functional migration from old monolithic widget to modern equivalents.
- Risks: possible typo `reloadconfiguration()` (case/spelling) may no-op; helper `swapWidget()` and `newType` are unused; integer division/layout rounding may distort geometry.
- Study notes: run migration in a test profile and confirm swap panel config keys are still valid.

### `taskmanager_configUpdate_wheelEnabled.js`
- Purpose: migrate Task Manager wheel setting from boolean to string mode.
- Important symbols/config: `General.wheelEnabled`; `true` -> `"AllTask"`; `reloadConfig()`.
- Dependencies: containment/widget iteration and updated Task Manager setting semantics.
- Integration role: preserves scroll-to-switch behavior after option type change.
- Risks: script applies to all widgets in containments (not type-filtered), though guarded by key/value check.
- Study notes: verify whether additional enum values exist and whether `"AllTask"` is still canonical.

### `unlock_widgets.js`
- Purpose: force-unlock widgets by setting global lock state off.
- Important symbols/config: `__AppInterface.locked = false`.
- Dependencies: exposed scripting global `__AppInterface`.
- Integration role: state-reset utility migration/update.
- Risks: unconditional unlock may override explicit user/admin preference.
- Study notes: confirm when this script runs and whether lock state is later restored by policy.

