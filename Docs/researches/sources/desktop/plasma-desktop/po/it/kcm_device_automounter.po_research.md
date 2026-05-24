# Research: sources/desktop/plasma-desktop/po/it/kcm_device_automounter.po

Source group: `group-012108-99f19d081594`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/it/kaccess.po`
- **Purpose:** Italian translations for the `kaccess` accessibility helper (AccessX toggles, modifier/locking key state notifications, confirmation dialogs).
- **Important symbols/config:** `kaccess.cpp` strings for Sticky/Slow/Bounce/Mouse keys; activation gesture prompts; shortcut category “Accessibility”; `main.cpp` metadata.
- **Dependencies/integration:** Loaded via KDE i18n (`kde-format`) by `kaccess` runtime UI/notifications.
- **Risks/study notes:** `PO-Revision-Date` is 2020 while POT is 2026, so likely translation drift; many `#~` obsolete strings indicate significant UI evolution.

### `sources/desktop/plasma-desktop/po/it/kcm_access.po`
- **Purpose:** Italian localization for the Accessibility KCM (QML UI + backend messages).
- **Important symbols/config:** Large coverage of `.kcfg` keys (bell, keyboard filters, mouse keys, screen reader, zoom/invert/shake/colorblindness); Orca setup errors in `kcmaccess.cpp`; many `@label/@option` contexts in QML.
- **Dependencies/integration:** KCM bridges KWin effects, keyboard accessibility stack, Orca/gsettings, notifications KCM, Wayland-specific zoom gestures.
- **Risks/study notes:** High placeholder/context density (`%1`, plurals, accessibility contexts) increases regression risk; ensure consistency between “KRunner/Plasma” wording and legacy obsolete entries.

### `sources/desktop/plasma-desktop/po/it/kcm_activities.po`
- **Purpose:** Translations for Activities management KCM (create/edit/delete activity and behavior flags).
- **Important symbols/config:** `activityconfig.cpp` title; `ActivityEditor.qml` fields (icon/name/description, tracking, power behavior, shortcut); delete confirmation in `ui/main.qml`.
- **Dependencies/integration:** Integrates with Activity Manager daemon and activity-aware UX flows.
- **Risks/study notes:** Delete confirmation Italian text appears awkward (“Sei sicuro di volerlo eliminare...”); verify terminology consistency (“attività”, “tracciamento”).

### `sources/desktop/plasma-desktop/po/it/kcm_baloofile.po`
- **Purpose:** Italian strings for File Search/Baloo indexing KCM.
- **Important symbols/config:** Pause/resume indexer, full disable path, delete index data warning, scope selection (names vs contents), include/exclude locations, status/progress labels.
- **Dependencies/integration:** Controls Baloo indexer behavior and impacts KRunner/launcher metadata features.
- **Risks/study notes:** Critical warning text must remain precise (data deletion + reindex cost); check percent/status phrasing for readability.

### `sources/desktop/plasma-desktop/po/it/kcm_desktoppaths.po`
- **Purpose:** Localization for Standard Paths KCM (Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** `ui/main.qml` labels/tooltips for XDG user dirs; “Choose new location” action in `UrlRequester.qml`.
- **Dependencies/integration:** Feeds default folder paths used across KDE apps/dialogs.
- **Risks/study notes:** Minor typo quality risk (“salvare imodelli” missing space); paths terminology should match other KDE modules.

### `sources/desktop/plasma-desktop/po/it/kcm_device_automounter.po`
- **Purpose:** Italian translations for removable-media automount policy KCM.
- **Important symbols/config:** Qt Designer UI hints for device list and “Forget Device”; `DeviceModel.cpp` columns (`On Login`, `On Attach`) and grouping/status texts.
- **Dependencies/integration:** Works with Solid/UDisks-style device metadata and automount policy logic.
- **Risks/study notes:** Behavior is policy-sensitive (known vs unknown devices); wording must clearly distinguish global policy vs per-device overrides.

### `sources/desktop/plasma-desktop/po/it/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller KCM (device inspection + input status).
- **Important symbols/config:** Device/controller type enums in `device.cpp`; button/axis labels; QML option to allow controller as pointer/keyboard.
- **Dependencies/integration:** Depends on gamepad input backend and Plasma input mediation for non-game apps.
- **Risks/study notes:** Vendor/type taxonomy is broad; keep naming stable for recognition; warning text about sleep/lock behavior is user-impactful and should be clarity-checked.

### `sources/desktop/plasma-desktop/po/it/kcm_kded.po`
- **Purpose:** Translations for background services (`kded6`) management KCM.
- **Important symbols/config:** Service start/stop failure strings in `kcmkded.cpp`; QML filters (All/Running/Not Running), startup toggle actions, in-line warnings.
- **Dependencies/integration:** Talks to KDE Service Manager daemon and service metadata.
- **Risks/study notes:** One error string says “saved changed” (likely source typo); operator-facing failure messages must remain unambiguous.

### `sources/desktop/plasma-desktop/po/it/kcm_keyboard.po`
- **Purpose:** Italian localization for keyboard KCM (layouts, model, repeat, switching, shortcuts).
- **Important symbols/config:** `bindings.cpp` layout switch actions; `keyboardmodel.cpp` vendor/model format; `tastenbrett` preview app messages; extensive QML for layout management and switching policy.
- **Dependencies/integration:** XKB model/layout pipeline, global shortcuts, OSD, per-window/application switching behavior.
- **Risks/study notes:** High complexity around shortcut modes (modern vs legacy X11); many placeholders and accessibility labels need strict consistency.

### `sources/desktop/plasma-desktop/po/it/kcm_keys.po`
- **Purpose:** Translations for global shortcuts KCM.
- **Important symbols/config:** Category labels (`Applications`, `System Services`, `Common Actions`), import/export schemes (`*.kksrc`), conflict-resolution dialogs, custom command editor.
- **Dependencies/integration:** Depends on global shortcuts daemon/service and per-component action models.
- **Risks/study notes:** Conflict prompts are high-stakes UX; `%1..%5` substitution correctness is essential to avoid mis-reassignment.

### `sources/desktop/plasma-desktop/po/it/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings KCM.
- **Important symbols/config:** Position (Top/Center), history modes (Disabled/Suggestions/Auto-complete), clear-history scope by activity, plugin configuration button.
- **Dependencies/integration:** Activity-aware history and plugin subsystem.
- **Risks/study notes:** Semantics of history modes should stay distinct in translation; avoid overlap with older removed options visible in obsolete entries.

### `sources/desktop/plasma-desktop/po/it/kcm_landingpage.po`
- **Purpose:** Italian strings for the System Settings landing page (quick appearance/behavior controls).
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` entries (color scheme, single-click, automatic LNF switching, animation factor); QML controls for light/dark/automatic theme and click behavior.
- **Dependencies/integration:** Reads/writes KDE globals and links to other KCM pages.
- **Risks/study notes:** “Automatic day/night theme” tooltip uses two theme placeholders; verify names remain intelligible and quoted correctly.

### `sources/desktop/plasma-desktop/po/it/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management and KRunner plugin install flow.
- **Important symbols/config:** Favorite vs available plugins; toolbar actions (`Configure KRunner`, `Get New Plugins`); plugin installer warnings/errors (scripts, PackageKit, RPM/zypper path).
- **Dependencies/integration:** KRunner/Application Launcher/Overview plugin stack + installation backend.
- **Risks/study notes:** Security-confirmation texts are critical and long; translation must preserve risk warnings and action polarity.

### `sources/desktop/plasma-desktop/po/it/kcm_recentFiles.po`
- **Purpose:** Italian strings for recent-files/activity-history retention KCM.
- **Important symbols/config:** `kactivitymanagerd_plugins_settings.kcfg` keys (retention months, what to remember, allow/block app lists); clear-history scopes (`last hour`, `day`, `everything`).
- **Dependencies/integration:** Activity Manager resource scoring/history backend.
- **Risks/study notes:** This file is older (`PO-Revision-Date` 2024 vs POT 2025), so re-sync review is warranted.

### `sources/desktop/plasma-desktop/po/it/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, session restore, firmware restart target).
- **Important symbols/config:** `smserversettings.kcfg` (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`); QML strings for restore modes and firmware setup entry.
- **Dependencies/integration:** Plasma session manager + platform firmware reboot interface.
- **Risks/study notes:** Firmware-related strings are platform-sensitive (UEFI vs generic firmware); keep distinction clear for users.

### `sources/desktop/plasma-desktop/po/it/kcm_solid_actions.po`
- **Purpose:** Translations for Solid device action editor (legacy QtWidgets-style KCM).
- **Important symbols/config:** `ActionEditor` parameter types (property/content conjunction/disjunction/interface match), command expansion placeholders (`%f`, `%d`, `%i`), predicate validation messages.
- **Dependencies/integration:** Solid device interfaces, desktop-action generation, predicate parsing.
- **Risks/study notes:** Command placeholder documentation must be exact; mistranslation can cause unsafe/incorrect user actions.

### `sources/desktop/plasma-desktop/po/it/kcm_splashscreen.po`
- **Purpose:** Italian localization for splash screen theme selection KCM.
- **Important symbols/config:** “None” pseudo-theme, preview/remove actions, non-removable constraints (active/system-installed themes), `splashscreensettings.kcfg`.
- **Dependencies/integration:** KSplash theme metadata and preview launcher.
- **Risks/study notes:** Removal constraints are important guardrails; translation should clearly explain why deletion is blocked.

### `sources/desktop/plasma-desktop/po/it/kcm_tablet.po`
- **Purpose:** Translations for drawing tablet KCM (display mapping, stylus/pad actions, calibration, tester).
- **Important symbols/config:** Orientation/mapping modes, input sequence action types (keyboard/mouse/pen/scroll/disabled), calibration workflow, tester event logs (`X/Y/P/TX/TY`).
- **Dependencies/integration:** Tablet input stack, per-device profiles, screen topology awareness, optional third-party userspace drivers.
- **Risks/study notes:** Technically dense UI (percent ranges, dual keybinds, calibration timers); placeholder accuracy is crucial, and terminology must stay consistent between pen/pad/ring/dial.

