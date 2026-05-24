# Research: sources/desktop/plasma-desktop/po/en_GB/kcm_device_automounter.po

Source group: `group-012017-0964097465db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/en_GB/kaccess.po`
- **Purpose:** en_GB translations for the `kaccess` accessibility helper (AccessX gestures, modifier/lock key state notifications, confirmation dialogs).
- **Important symbols/config:** Strings tied to `kaccess.cpp`/`main.cpp`; key feature labels (`Slow keys`, `Sticky keys`, `Mouse keys`), activation/deactivation prompts, and screen-reader toggle action.
- **Dependencies:** KDE i18n runtime (`kde-format`), source message IDs from `kaccess` C++ code, PO metadata (plural rules, translator fields).
- **Integration role:** Provides user-facing text for runtime accessibility gesture handling and related dialogs in Plasma.
- **Risks / study notes:** Contains many obsolete (`#~`) legacy entries and old `PO-Revision-Date` (2020) vs newer POT date (2026), so drift risk is high; check for wording consistency and any removed/renamed features.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_access.po`
- **Purpose:** en_GB translations for Accessibility KCM (keyboard/mouse accessibility, bell, screen reader, zoom/magnifier, shake pointer, colorblind correction, invert).
- **Important symbols/config:** Multiple `.kcfg` key labels, rich QML UI contexts (`@label`, `@option`, `@action`), and shortcut/action strings in `kcmaccess.cpp`.
- **Dependencies:** KConfigXT schemas (`kcmaccessibility*.kcfg`), QML pages under `ui/`, Orca/gsettings error strings from backend C++.
- **Integration role:** Localizes a broad accessibility settings surface spanning KWin effects, input behavior, and assistive features.
- **Risks / study notes:** Many `#, fuzzy` and several empty `msgstr ""` indicate incomplete/uncertain translations; verify plural suffix bugs (some `%1 ms` plural forms currently suspicious in historical strings).

### `sources/desktop/plasma-desktop/po/en_GB/kcm_activities.po`
- **Purpose:** en_GB translations for Activities KCM (create/edit/delete activity, per-activity permissions, switching shortcut).
- **Important symbols/config:** `ActivityEditor.qml` and `main.qml` labels for activity metadata and policy toggles.
- **Dependencies:** Activity manager backend names (`activityconfig.cpp`), QML UI.
- **Integration role:** Localizes activity lifecycle UX and per-activity behavior controls.
- **Risks / study notes:** Some fuzzy entries; older privacy/history strings are now obsolete (`#~`), so verify current terminology versus old model.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_baloofile.po`
- **Purpose:** en_GB translations for File Search / Baloo indexing KCM.
- **Important symbols/config:** Indexing mode options (“Nothing”, “File names only”, “File names and contents”), include/exclude location actions, indexing status strings.
- **Dependencies:** Baloo indexer runtime status surfaced in QML (`ui/main.qml`), KRunner/launcher behavior messaging.
- **Integration role:** User-facing language for controlling search indexing scope and data retention.
- **Risks / study notes:** Multiple fuzzy flags and potentially impactful warning text; translation accuracy affects user understanding of destructive actions (delete index data).

### `sources/desktop/plasma-desktop/po/en_GB/kcm_desktoppaths.po`
- **Purpose:** en_GB translations for standard user folder paths KCM (Desktop/Documents/Downloads/etc., now includes Projects).
- **Important symbols/config:** Field labels and accessibility tooltips in `ui/main.qml`; folder chooser action.
- **Dependencies:** XDG user directory settings backend, QML requester component.
- **Integration role:** Localizes folder mapping UI used by apps as default save/open locations.
- **Risks / study notes:** New “Projects folder” entries are fuzzy; legacy Konqueror-era strings remain obsolete and should not be mistaken as active scope.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_device_automounter.po`
- **Purpose:** en_GB translations for removable device automount policy KCM.
- **Important symbols/config:** UI text for remembered/unknown device automount behavior; `DeviceModel.cpp` columns/status tooltips (`On Login`, `On Attach`).
- **Dependencies:** Solid hardware device model and automounter settings.
- **Integration role:** Localizes per-device override table and global automount semantics.
- **Risks / study notes:** Revision date is old (2021) with newer POT (2026), raising untranslated/new-string drift risk.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_gamecontroller.po`
- **Purpose:** en_GB translations for game controller settings KCM (device info, button/axis test states, desktop input mode).
- **Important symbols/config:** Device/controller type enums in `device.cpp`, button labels, connection type strings, QML labels for axes/buttons.
- **Dependencies:** Gamecontroller device abstraction/model classes and QML UI.
- **Integration role:** Provides terminology for identifying controller hardware and mapping behavior in Plasma.
- **Risks / study notes:** Many `msgstr` are empty/fuzzy for newer strings; high chance of fallback to source English and inconsistent locale polish.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_kded.po`
- **Purpose:** en_GB translations for background services (`kded6`) management KCM.
- **Important symbols/config:** Start/stop failure diagnostics, list filters (“Running”, “Not Running”), startup toggle accessibility text.
- **Dependencies:** kded service manager IPC and QML service list UI.
- **Integration role:** Localizes service lifecycle control and status/error messaging.
- **Risks / study notes:** Includes typo-like source string (“saved changed”); translation mirrors source, so upstream source cleanup may be needed.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_keyboard.po`
- **Purpose:** en_GB translations for keyboard hardware/layout/repeat/switching settings KCM.
- **Important symbols/config:** Layout management UI, switching policy/options, key repeat controls, preview app (`tastenbrett`) messages, shortcut labels.
- **Dependencies:** XKB model/layout data, KGlobalAccel bindings, QML forms (`main.qml`, `Switching.qml`, etc.).
- **Integration role:** Localizes core keyboard behavior and multi-layout workflow across desktop/session.
- **Risks / study notes:** Large file with mixed desktop/phone QML and legacy obsolete text; fuzzy entries around newer labels (“Configure Key Bindings…”, phone UI) deserve QA.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_keys.po`
- **Purpose:** en_GB translations for global shortcuts KCM (applications/commands/system/common actions).
- **Important symbols/config:** Conflict resolution prompts, import/export scheme dialogs (`*.kksrc`), custom command editor, shortcut delegate states.
- **Dependencies:** Global shortcuts daemon/service, `globalaccelmodel.cpp`, QML shortcut editing UI.
- **Integration role:** Localizes high-impact shortcut editing and conflict handling interactions.
- **Risks / study notes:** Some category names have empty translations; fuzzy accessibility/action labels may reduce clarity in assistive contexts.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_krunnersettings.po`
- **Purpose:** en_GB translations for KRunner behavior settings (position, history mode, clear history, plugin entry point).
- **Important symbols/config:** Radio groups for position/history and action to configure enabled search plugins.
- **Dependencies:** KRunner settings backend and plugin KCM linkage.
- **Integration role:** Localized front-end for launcher/query behavior tuning.
- **Risks / study notes:** Several fuzzy tags; one string reads “Enabled auto-complete” (source wording may be awkward).

### `sources/desktop/plasma-desktop/po/en_GB/kcm_landingpage.po`
- **Purpose:** en_GB translations for System Settings landing/quick settings page (theme, animation speed, click behavior).
- **Important symbols/config:** KCFG entries for look-and-feel switching (`automaticLookAndFeel`, light/dark package keys), QML quick toggles.
- **Dependencies:** `kdeglobals` settings, look-and-feel packages, quick-link buttons to other KCMs.
- **Integration role:** Localizes high-visibility onboarding/entry settings.
- **Risks / study notes:** Multiple new strings still untranslated (`msgstr ""`), especially around automatic light/dark theme and global theme actions.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_plasmasearch.po`
- **Purpose:** en_GB translations for Plasma Search plugin management KCM and plugin installer flows.
- **Important symbols/config:** Favorites vs available plugin sections, toolbar actions, installer security confirmations and script/package warnings.
- **Dependencies:** KRunner/launcher/overview plugin framework; PackageKit/script-based installer backends.
- **Integration role:** Localizes both plugin enablement UX and security-critical install/uninstall prompts.
- **Risks / study notes:** Security dialogs are dense; wording precision is important to avoid unsafe user decisions.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_recentFiles.po`
- **Purpose:** en_GB translations for recent files/activity history retention KCM.
- **Important symbols/config:** KCFG keys (`keepHistoryFor`, `whatToRemember`, app allow/block lists), predefined forget windows, UI options for app filtering.
- **Dependencies:** `kactivitymanagerd` scoring/resources plugin settings and Qt Designer UI (`RecentFiles.ui`).
- **Integration role:** Localizes privacy/history retention controls used by activity manager.
- **Risks / study notes:** POT is 2025 while revision is 2024; smaller drift risk than others but still worth checking for newly added keys.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_smserver.po`
- **Purpose:** en_GB translations for session management KCM (logout confirmation, session restore mode, ignored apps, firmware reboot option).
- **Important symbols/config:** `smserversettings.kcfg` entries, QML radio modes for restoration behavior, firmware setup reboot messaging.
- **Dependencies:** Session manager, launcher “Save Session” integration, firmware restart request path.
- **Integration role:** Localizes login/logout lifecycle behavior and recovery messaging.
- **Risks / study notes:** Contains both UEFI-specific and generic firmware strings; ensure target platform wording remains coherent.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_solid_actions.po`
- **Purpose:** en_GB translations for Solid device actions editor (rules/predicates + command execution).
- **Important symbols/config:** Predicate editing vocabulary (`Property Match`, conjunction/disjunction, device interface match), command expansion placeholders `%f/%d/%i`.
- **Dependencies:** Solid device interfaces, desktop action generator tooling, Qt Widgets `.ui` dialogs.
- **Integration role:** Localizes advanced hardware-triggered action authoring workflow.
- **Risks / study notes:** Old revision (2021) and technical terminology-heavy strings; translation mistakes can break user-authored action logic comprehension.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_splashscreen.po`
- **Purpose:** en_GB translations for splash screen theme KCM.
- **Important symbols/config:** “None” engine option, preview/remove actions, protection text preventing deletion of active/system themes.
- **Dependencies:** Splash theme model/settings (`splashscreensettings.kcfg`), QML list/preview UI.
- **Integration role:** Localizes startup branding/theme selection UX.
- **Risks / study notes:** Older revision (2022) with newer POT (2026); likely untranslated incremental strings and fuzzy accessibility tooltips.

### `sources/desktop/plasma-desktop/po/en_GB/kcm_tablet.po`
- **Purpose:** en_GB translations for drawing tablet KCM (display mapping, stylus pressure/calibration, pad buttons/dials/rings, test console).
- **Important symbols/config:** Action mapping modes in `ActionDialog.qml`, display mapping modes, calibration workflow text, tester event format strings, orientation/screen mapping enums.
- **Dependencies:** Tablet input backend classes (`kcmtablet.cpp`, `inputsequence.cpp`), QML tabs (`Display`, `Pen`, `Pad`, tester/calibration).
- **Integration role:** Localizes complex hardware configuration and diagnostics for pen tablets.
- **Risks / study notes:** Many new strings are fuzzy/empty (notably dial/ring and new UX copy); calibration and input-action text should be QA’d carefully due to high user impact.

