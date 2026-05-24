# Research: sources/desktop/plasma-desktop/po/sl/kcm_device_automounter.po

Source group: `group-012261-5095b398d791`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/sl/kaccess.po`
- **Purpose:** Slovenian localization for the `kaccess` accessibility helper (AccessX toggles, modifier/lock-key state messages, confirmation dialogs, screen reader toggle).
- **Important symbols/config:** References to `kaccess.cpp` and `main.cpp`; many `%1..%4` runtime placeholders in activation/deactivation prompts; plural rules set for Slovenian (`nplurals=4`).
- **Dependencies:** Loaded via KDE i18n (`kde-format`) by `kaccess` runtime UI/notifications.
- **Integration role:** Provides user-visible text for keyboard accessibility gestures and state-change feedback.
- **Risks/study notes:** Header `PO-Revision-Date` (2020) is older than POT date (2026), so translation drift risk is high; large obsolete (`#~`) history indicates major UI evolution.

## `sources/desktop/plasma-desktop/po/sl/kcm_access.po`
- **Purpose:** Slovenian strings for the Accessibility KCM UI (QML + kcfg-backed settings).
- **Important symbols/config:** Keys from multiple `*.kcfg` files (bell, keyboard filters, mouse keys, screen reader, zoom, invert, shake cursor, colorblindness); many shortcut labels and unit suffixes (`ms`, `px`, `min`).
- **Dependencies:** KCM backend (`kcmaccess.cpp`), KWin effects, Orca integration (`gsettings`, `orca --setup`), QML pages under `ui/`.
- **Integration role:** Central localization layer for accessibility control panels and effect toggles.
- **Risks/study notes:** Dense terminology surface across many subfeatures; must keep wording consistent with related modules (`kaccess.po`, `kcm_keyboard.po`). Contains large obsolete block; audit for terminology consistency.

## `sources/desktop/plasma-desktop/po/sl/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activities, permissions while activity is active).
- **Important symbols/config:** `ActivityEditor.qml` and `main.qml` strings for name/description/icon, tracking/privacy toggles, deletion confirmation.
- **Dependencies:** Activity manager backend (`activityconfig.cpp`) and QML UI.
- **Integration role:** User-facing text for lifecycle and behavior settings of Plasma Activities.
- **Risks/study notes:** Activity privacy semantics changed over time (visible in obsolete strings); verify current wording around tracking behavior.

## `sources/desktop/plasma-desktop/po/sl/kcm_baloofile.po`
- **Purpose:** Slovenian UI text for File Search / Baloo indexing KCM.
- **Important symbols/config:** Modes (“Nothing”, “File names only”, “File names and contents”), index pause/resume, include/exclude locations, hidden files toggle, index deletion warning with `%1` disk-space placeholder.
- **Dependencies:** Baloo indexer status/progress, QML `ui/main.qml`, integration with KRunner/launcher metadata use.
- **Integration role:** Explains indexing impact and controls indexed scope.
- **Risks/study notes:** Warnings are high-impact UX text; correctness of irreversible-action wording (delete index data) is critical.

## `sources/desktop/plasma-desktop/po/sl/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user-directory path settings (Desktop, Documents, Downloads, etc.).
- **Important symbols/config:** Path labels/tooltips in `ui/main.qml`; path picker action in `ui/UrlRequester.qml`.
- **Dependencies:** KCM managing XDG-style user folders and file chooser integration.
- **Integration role:** Provides explanatory copy for default save/open locations used system-wide.
- **Risks/study notes:** Clarity matters because path changes can imply file moves (seen in obsolete history).

## `sources/desktop/plasma-desktop/po/sl/kcm_device_automounter.po`
- **Purpose:** Slovenian translation for removable-device automount policy KCM.
- **Important symbols/config:** Device-level overrides (“On Login”, “On Attach”), remembered/unknown device behavior, “Forget Device”, UDI display.
- **Dependencies:** Device model (`DeviceModel.cpp`), UI form (`DeviceAutomounterKCM.ui`), Solid/device events.
- **Integration role:** Bridges global automount policy and per-device exceptions.
- **Risks/study notes:** Policy text is nuanced (remembered vs unknown devices); mistranslation can cause security/usability surprises.

## `sources/desktop/plasma-desktop/po/sl/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller KCM diagnostics/settings.
- **Important symbols/config:** Device/controller type enums, button/axis labels, connection type (`USB`, `Bluetooth`), pointer/keyboard emulation toggle.
- **Dependencies:** Backend models (`axesmodel`, `buttonmodel`, `device`, `devicemodel`) and QML UI.
- **Integration role:** User-visible labeling for live controller introspection and desktop-input behavior.
- **Risks/study notes:** Hardware taxonomy strings must stay aligned with backend enums to avoid confusing mismatches.

## `sources/desktop/plasma-desktop/po/sl/kcm_kded.po`
- **Purpose:** Slovenian text for KDE background services manager (kded6) KCM.
- **Important symbols/config:** Start/stop failures, startup auto-load toggles, running/not running filters, inline status about manager availability/restart effects.
- **Dependencies:** `kcmkded.cpp` backend error paths + QML service list/actions.
- **Integration role:** Enables service lifecycle control and startup policy management.
- **Risks/study notes:** Error strings are operationally important; typo in message source (“saved changed”) suggests upstream string quality issue to monitor.

## `sources/desktop/plasma-desktop/po/sl/kcm_keyboard.po`
- **Purpose:** Localization for keyboard KCM (layout models, repeat, switching policies, shortcuts, preview).
- **Important symbols/config:** Global layout-switch actions from `bindings.cpp`; XKB model/vendor formatting; QML dialogs for adding layouts and switching behavior.
- **Dependencies:** XKB options model, preview tool (`tastenbrett`), key-binding editor.
- **Integration role:** Core UI text for keyboard hardware/layout behavior across session.
- **Risks/study notes:** Many shortcut and accessibility labels; consistency with `kcm_keys` and `kcm_access` terminology is important.

## `sources/desktop/plasma-desktop/po/sl/kcm_keys.po`
- **Purpose:** Slovenian localization for global shortcuts KCM.
- **Important symbols/config:** Conflict-resolution prompts with rich placeholders, import/export of `.kksrc` schemes, custom command/script management, grouped categories (Applications/Commands/System Services/Common Actions).
- **Dependencies:** Global accelerator daemon/service communication (`globalaccelmodel`, `kcm_keys.cpp`) and QML editor delegates.
- **Integration role:** User-facing layer for assigning, auditing, and migrating shortcut schemes.
- **Risks/study notes:** Conflict dialogs are high-risk UX copy; placeholder order and clarity must be exact to avoid accidental reassignment.

## `sources/desktop/plasma-desktop/po/sl/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings (position, history mode, plugin configuration entrypoint).
- **Important symbols/config:** History modes (“Disabled”, “Enable suggestions”, “Enable auto-complete”), per-activity history clearing.
- **Dependencies:** QML settings page; integration with Activities and plugin management KCM.
- **Integration role:** Controls launcher UX behavior and history handling copy.
- **Risks/study notes:** “Activity” vs “activities” wording should stay consistent with Activities KCM to prevent ambiguity.

## `sources/desktop/plasma-desktop/po/sl/kcm_landingpage.po`
- **Purpose:** Slovenian text for System Settings landing/quick-settings page.
- **Important symbols/config:** kcfg keys for color scheme, single-click behavior, automatic day/night look-and-feel switching, animation speed.
- **Dependencies:** `landingpage_kdeglobalssettings.kcfg`, QML quick controls linking to other KCMs.
- **Integration role:** Aggregates high-frequency appearance/behavior toggles in one page.
- **Risks/study notes:** Contains cross-module terminology (“global theme”, single-click semantics); consistency with destination KCMs is important.

## `sources/desktop/plasma-desktop/po/sl/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management and KRunner plugin installer flows.
- **Important symbols/config:** Favorite/available plugin groups; install/uninstall confirmation and risk dialogs; PackageKit/script installer messages.
- **Dependencies:** `plasmasearch` UI + `plugininstaller` jobs/dialogs (`PackageKit`, scripts, zypper path).
- **Integration role:** Connects plugin enablement/prioritization with secure installation UX.
- **Risks/study notes:** Security warning text is critical; must preserve caution level and action labels (“Accept Risk And Continue”).

## `sources/desktop/plasma-desktop/po/sl/kcm_recentFiles.po`
- **Purpose:** Slovenian localization for recent files/activity history retention KCM.
- **Important symbols/config:** kcfg keys for history duration and app allow/block lists; forget intervals (hour/day/everything); keep-history pluralized month units.
- **Dependencies:** `kcm_recentFiles.cpp` logic and legacy `.ui` form.
- **Integration role:** Governs privacy/history retention policy across activity tracking.
- **Risks/study notes:** `PO-Revision-Date` (2024) vs POT (2025) suggests possible untranslated updates; privacy wording should be reviewed carefully.

## `sources/desktop/plasma-desktop/po/sl/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, restore strategy, firmware reboot target).
- **Important symbols/config:** `smserversettings.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`); UEFI/firmware restart messaging; ignored apps syntax guidance.
- **Dependencies:** Session manager backend + QML UI; system firmware reboot capability.
- **Integration role:** Defines session restore policy and shutdown-related UX copy.
- **Risks/study notes:** Firmware/UEFI messages are sensitive; must stay precise to avoid misleading restart expectations.

## `sources/desktop/plasma-desktop/po/sl/kcm_solid_actions.po`
- **Purpose:** Slovenian translation for Solid device action editor (rule-based actions on device events).
- **Important symbols/config:** Action editor fields (name/icon/command/predicate), predicate types (property match, conjunction/disjunction, interface match), command expansion tokens `%f/%d/%i`.
- **Dependencies:** Qt UI forms, Solid device interfaces, predicate parser, desktop file generator utility strings.
- **Integration role:** Enables user-defined automations for connected devices.
- **Risks/study notes:** Predicate terminology is technical; mistranslation can make rule logic hard to understand/debug.

## `sources/desktop/plasma-desktop/po/sl/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selector KCM.
- **Important symbols/config:** “None” mode, preview/remove actions, non-deletable active/system themes, theme key in `splashscreensettings.kcfg`.
- **Dependencies:** KNewStuff/theme metadata and preview execution path.
- **Integration role:** Provides startup visual-theme selection UX.
- **Risks/study notes:** Error string for preview failure should remain explicit; deletion constraints must be clear.

## `sources/desktop/plasma-desktop/po/sl/kcm_tablet.po`
- **Purpose:** Slovenian text for drawing tablet KCM (mapping, stylus/pad actions, calibration, testing).
- **Important symbols/config:** Orientation and mapping modes, pen/pad button action types (keyboard/mouse/pen/scroller/disabled), calibration workflow and timeout messaging, tester event log formats.
- **Dependencies:** Tablet backend (`kcmtablet.cpp`, `inputsequence.cpp`) and many QML tabs/dialogs.
- **Integration role:** Comprehensive configuration UX for pen tablets and pads.
- **Risks/study notes:** Highly technical and stateful strings (e.g., `%1 && %2`, V120 events); placeholder integrity is essential.

## `sources/desktop/plasma-desktop/po/sl/kcm_touchpad.po`
- **Purpose:** Localization for touchpad KCM across Wayland/X11 backends.
- **Important symbols/config:** Backend error paths, device enable/disable policies, click methods, scrolling modes/direction, tap/drag behavior, acceleration and speed controls.
- **Dependencies:** Backend implementations (`kwin_wayland`, `x11/xlib`), QML control panel.
- **Integration role:** User-facing configuration for pointer behavior and gesture semantics.
- **Risks/study notes:** Large and nuanced UX surface; tiny wording differences can invert behavior (natural scroll, left-handed swap, tap mappings).

## `sources/desktop/plasma-desktop/po/sl/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen KCM device/display mapping.
- **Important symbols/config:** Device enabled toggle, target display list, “Automatic” mapping option, geometry-formatted display labels.
- **Dependencies:** `kcmtouchscreen.cpp` + QML main page.
- **Integration role:** Minimal configuration layer for assigning touch input to displays.
- **Risks/study notes:** Small file but critical labels; mapping ambiguity can break multi-display usability.

