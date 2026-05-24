# Research: sources/desktop/plasma-desktop/po/hi/kcm_device_automounter.po

Source group: `group-012074-98079d017132`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/hi/kaccess.po`
- Purpose: Hindi localization for the `kaccess` accessibility helper (AccessX notifications, gesture confirmations, and feature toggles).
- Important symbols/config: Modifier/locking key state messages; AccessX features (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`); gesture-confirmation options; “Toggle Screen Reader On and Off”.
- Dependencies: Strings map to `kaccess.cpp` and `main.cpp` runtime dialogs/notifications.
- Integration role: User-facing text layer for keyboard accessibility behavior in Plasma.
- Risks: Old revision date; some phrasing quality issues; stale/fuzzy obsolete entries may hide drift from current UI.
- Study notes: Verify placeholder ordering (`%1..%4`) in multi-feature activation/deactivation prompts.

## `sources/desktop/plasma-desktop/po/hi/kcm_access.po`
- Purpose: Hindi localization for the Accessibility KCM (keyboard, bell, mouse keys, screen reader, zoom/magnifier, invert, shake pointer, color-blindness correction).
- Important symbols/config: Large `.kcfg` surface (gesture activation, bell settings, sticky/slow/bounce keys, mouse navigation, plugin effects); KWin shortcut actions; Orca error strings.
- Dependencies: `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, and many `ui/*.qml`.
- Integration role: Main accessibility control plane in System Settings.
- Risks: Many `msgstr` empty (untranslated) and many fuzzy entries; high UX impact because settings are assistive-critical.
- Study notes: Cross-check each UI tab against matching `.kcfg` group names and backend keys.

## `sources/desktop/plasma-desktop/po/hi/kcm_activities.po`
- Purpose: Localization for Activities management UI.
- Important symbols/config: Activity create/edit window, name/description/icon fields, per-activity permissions (tracking, screen-off, sleep), switch shortcut, delete confirmation.
- Dependencies: `activityconfig.cpp`, `ui/ActivityEditor.qml`, `ui/main.qml`.
- Integration role: Controls activity metadata and behavior constraints.
- Risks: Mostly untranslated.
- Study notes: Privacy-related toggles need precise translation tone.

## `sources/desktop/plasma-desktop/po/hi/kcm_baloofile.po`
- Purpose: Localization for File Search / Baloo indexing settings.
- Important symbols/config: Pause/resume indexer, indexing scope (none/names/names+contents), hidden file indexing, include/exclude locations, delete index data warning.
- Dependencies: `ui/main.qml` plus Baloo indexer service behavior.
- Integration role: Governs search quality/performance/storage tradeoffs across Plasma.
- Risks: Largely untranslated; destructive warning text is important.
- Study notes: Confirm status labels (“Indexed/Not indexed”) align with model state transitions.

## `sources/desktop/plasma-desktop/po/hi/kcm_desktoppaths.po`
- Purpose: Localization for user-folder path configuration (XDG-style folders).
- Important symbols/config: Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects folder labels and tooltips.
- Dependencies: `ui/main.qml`, `ui/UrlRequester.qml`.
- Integration role: Defines default paths used by applications and file dialogs.
- Risks: Old PO revision; many fuzzy entries and mixed old/new wording.
- Study notes: This file reflects terminology migration from “path” to “folder”.

## `sources/desktop/plasma-desktop/po/hi/kcm_device_automounter.po`
- Purpose: Localization for removable-media automount policy KCM.
- Important symbols/config: Per-device automount flags (`On Login`, `On Attach`), remembered vs unknown media policy, “Forget Device”.
- Dependencies: `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`.
- Integration role: Frontend to Solid/automount behavior for external storage.
- Risks: Very old translation baseline; many explanatory strings untranslated.
- Study notes: “Remembered device” semantics are central and should be validated carefully.

## `sources/desktop/plasma-desktop/po/hi/kcm_gamecontroller.po`
- Purpose: Localization for game controller settings/diagnostics.
- Important symbols/config: Device/controller type enums, button/axis labels, connection type, “allow as pointer and keyboard”.
- Dependencies: `device.cpp`, `devicemodel.cpp`, button/axis/hat models, `ui/main.qml`.
- Integration role: Exposes controller detection and interaction mode within Plasma.
- Risks: Almost fully untranslated.
- Study notes: Enum labels should remain consistent with backend/controller database naming.

## `sources/desktop/plasma-desktop/po/hi/kcm_kded.po`
- Purpose: Localization for KDED background services manager.
- Important symbols/config: Start/stop failures, autoload toggle text, service filter (`All`, `Running`, `Not Running`), startup vs load-on-demand sections.
- Dependencies: `kcmkded.cpp`, `ui/main.qml`, `kded6`.
- Integration role: Controls service lifecycle and startup behavior.
- Risks: Old/fuzzy translations; operational error text quality matters for troubleshooting.
- Study notes: There is a source string typo-like phrase (“saved changed”) worth tracking upstream.

## `sources/desktop/plasma-desktop/po/hi/kcm_keyboard.po`
- Purpose: Localization for keyboard model/layout/switching and repeat settings KCM.
- Important symbols/config: Layout switching shortcuts, layout dialog/add/remove/move, per-window switching policy, spare layouts, XKB options, preview tool.
- Dependencies: `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `tastenbrett/main.cpp`, multiple QML pages.
- Integration role: Core keyboard configuration UI for Plasma.
- Risks: Large untranslated surface and fuzzy legacy carryover.
- Study notes: Validate shortcut-related strings across modern and “Legacy Shortcuts” sections.

## `sources/desktop/plasma-desktop/po/hi/kcm_keys.po`
- Purpose: Localization for global shortcuts manager.
- Important symbols/config: Conflict resolution dialogs, import/export `.kksrc` schemes, custom command shortcuts, per-action default/custom shortcut UI.
- Dependencies: `globalaccelmodel.cpp`, `kcm_keys.cpp`, `standardshortcutsmodel.cpp`, `ui/main.qml`, `ui/ShortcutActionDelegate.qml`.
- Integration role: Centralized shortcut editing for apps/services/common actions.
- Risks: Many untranslated strings including critical conflict prompts.
- Study notes: Reassignment messaging with placeholders must preserve action/app names correctly.

## `sources/desktop/plasma-desktop/po/hi/kcm_krunnersettings.po`
- Purpose: Localization for KRunner behavior settings.
- Important symbols/config: Screen position (top/center), history behavior modes, per-activity history clearing, plugin configuration entry.
- Dependencies: `ui/main.qml`.
- Integration role: Controls KRunner interaction behavior (separate from plugin list KCM).
- Risks: Mostly untranslated.
- Study notes: Coordinate semantics with `kcm_plasmasearch` to avoid overlap confusion.

## `sources/desktop/plasma-desktop/po/hi/kcm_landingpage.po`
- Purpose: Localization for quick “landing page” settings in System Settings.
- Important symbols/config: Theme/light-dark automation, animation speed, click behavior, quick links to appearance/behavior pages.
- Dependencies: `landingpage_kdeglobalssettings.kcfg`, `ui/LookAndFeelBox.qml`, `ui/main.qml`.
- Integration role: Entry-level hub for common appearance/behavior toggles.
- Risks: Partially translated, several newer strings empty.
- Study notes: Shares settings concepts with `kcm_workspace`; consistency check recommended.

## `sources/desktop/plasma-desktop/po/hi/kcm_plasmasearch.po`
- Purpose: Localization for search plugin management and plugin installer flows.
- Important symbols/config: Favorite vs available plugins, “Configure KRunner”, “Get New Plugins”, installer/uninstaller security confirmations.
- Dependencies: `plasmasearch/kcm.h`, `plasmasearch/ui/main.qml`, `plugininstaller/*`.
- Integration role: Manages search plugin enablement/priority and third-party plugin installation UX.
- Risks: Security-relevant warnings are largely untranslated.
- Study notes: Script/binary package confirmation paths should be reviewed first for translation completeness.

## `sources/desktop/plasma-desktop/po/hi/kcm_recentFiles.po`
- Purpose: Localization for activity/recent-history retention controls.
- Important symbols/config: Keep history duration (`Forever`, months), clear-history scopes (hour/day/all), include/exclude app lists.
- Dependencies: `kactivitymanagerd_plugins_settings.kcfg`, `kcm_recentFiles.cpp`, `ui/RecentFiles.ui`.
- Integration role: Privacy/retention policy layer for activity history.
- Risks: Many empty translations; policy text ambiguity risk.
- Study notes: “blockedByDefault” behavior text should be checked for clarity in Hindi.

## `sources/desktop/plasma-desktop/po/hi/kcm_smserver.po`
- Purpose: Localization for session management and logout/restore behavior.
- Important symbols/config: Confirm logout, default leave option, restore modes, ignored apps list syntax, firmware/UEFI restart flags.
- Dependencies: `smserversettings.kcfg`, `ui/main.qml`.
- Integration role: Defines startup/session restoration behavior and optional firmware-reboot intent.
- Risks: Mostly untranslated modern strings.
- Study notes: Ignored-app identifiers accept desktop IDs (and X11 executable names); delimiters matter.

## `sources/desktop/plasma-desktop/po/hi/kcm_solid_actions.po`
- Purpose: Localization for Solid device action rule editor.
- Important symbols/config: Action editor validation, predicate parameter types, property match operations (`Equals`, `Contains`), command placeholder docs (`%f`, `%d`, `%i`).
- Dependencies: `ActionEditor.*`, `PredicateItem.cpp`, `SolidActions.*`, desktop-file generator tool text.
- Integration role: Enables custom actions triggered by device conditions.
- Risks: Old translation base and many untranslated editing hints.
- Study notes: Placeholder semantics and predicate grammar are high-priority translation correctness points.

## `sources/desktop/plasma-desktop/po/hi/kcm_splashscreen.po`
- Purpose: Localization for splash screen theme selection.
- Important symbols/config: “None” mode, preview/remove actions, protection against deleting active/system-installed themes.
- Dependencies: `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- Integration role: Startup visual theme customization.
- Risks: Partial translations; actionable tooltips need coverage.
- Study notes: Distinguish “remove” (theme package) from disabling splash behavior.

## `sources/desktop/plasma-desktop/po/hi/kcm_tablet.po`
- Purpose: Localization for drawing tablet configuration and testing.
- Important symbols/config: Screen mapping/orientation/mapped area modes, pen/pad/ring/dial action assignment, calibration flow, pressure curve/range, tester event log.
- Dependencies: `kcmtablet.cpp`, `inputsequence.cpp`, extensive `ui/*.qml` tabs/dialogs.
- Integration role: Full tablet input mapping and ergonomics control.
- Risks: Very large untranslated surface; misconfiguration risk is high.
- Study notes: Calibration timeout/revert messaging and user-space driver warning are critical strings.

## `sources/desktop/plasma-desktop/po/hi/kcm_touchpad.po`
- Purpose: Localization for touchpad device settings.
- Important symbols/config: Backend/device errors, enable/disable policies, click and tap modes, scroll mode/direction/speed, pointer speed/acceleration.
- Dependencies: Wayland/X11 backends, `kcm.cpp`, `ui/main.qml`.
- Integration role: Per-touchpad behavior tuning in Plasma.
- Risks: Many untranslated operational and explanatory strings.
- Study notes: Options with latency/game interference warnings require accurate localization.

## `sources/desktop/plasma-desktop/po/hi/kcm_touchscreen.po`
- Purpose: Localization for touchscreen enablement and display targeting.
- Important symbols/config: Device selector, enabled toggle, automatic/explicit target display.
- Dependencies: `kcmtouchscreen.cpp`, `ui/main.qml`.
- Integration role: Maps touchscreen input to display in multi-monitor setups.
- Risks: Mostly untranslated, though UI scope is small.
- Study notes: Geometry-formatted display labels should keep punctuation/× format intact.

## `sources/desktop/plasma-desktop/po/hi/kcm_workspace.po`
- Purpose: Localization for workspace behavior preferences.
- Important symbols/config: Plasma tooltips/OSD toggles, scrollbar click behavior, smooth scrolling, single/double click semantics, middle-click paste, drag-and-drop policy, tablet mode policy.
- Dependencies: `ui/main.qml`, `workspaceoptions_*settings.kcfg`.
- Integration role: Cross-component behavior policy (Plasma + KWin + general desktop UX).
- Risks: Large untranslated set with behavioral consequences.
- Study notes: Restart requirement for middle-click paste should be explicit and clear in translation.

## `sources/desktop/plasma-desktop/po/hi/kcmkclock.po`
- Purpose: Localization for date/time and timezone settings module.
- Important symbols/config: Automatic date/time toggle, time-zone tab, error messages for NTP/time/timezone setting failures.
- Dependencies: `dateandtime.ui`, `dtime.cpp`, `main.cpp`.
- Integration role: System clock/timezone configuration UX.
- Risks: Older translation baseline; many obsolete legacy strings indicate historical churn.
- Study notes: Active strings are fewer than archived comments; focus maintenance on non-obsolete entries.

## `sources/desktop/plasma-desktop/po/hi/kcmmouse.po`
- Purpose: Localization for mouse settings and extra-button bindings.
- Important symbols/config: Backend/device state errors, enable/swap buttons, middle-click emulation, pointer speed/acceleration, scroll speed/direction, extra button keybinding capture flow.
- Dependencies: `kcm.cpp`, Wayland backend, `ui/main.qml`, `ui/bindings.qml`.
- Integration role: Per-pointer-device mouse behavior and button remapping.
- Risks: Many untranslated modern strings, especially dialogs/tooltips.
- Study notes: Extra-button binding UX has multi-step prompts that need consistent wording.

## `sources/desktop/plasma-desktop/po/hi/kcmqtquicksettings.po`
- Purpose: Localization for advanced Plasma QtQuick rendering settings.
- Important symbols/config: Scene graph backend (`Automatic/OpenGL/Software/Vulkan`), render loop (`Automatic/Basic/Threaded`), force GL core profile.
- Dependencies: `kcmqtquicksettingswidget.ui` and related config keys.
- Integration role: Low-level rendering tuning/troubleshooting interface.
- Risks: Expert-only setting; mistranslation can increase misconfiguration risk.
- Study notes: Warning text already emphasizes desktop breakage risk; keep this prominent.

## `sources/desktop/plasma-desktop/po/hi/knetattach.po`
- Purpose: Localization for Network Folder Wizard.
- Important symbols/config: Protocol-specific onboarding (WebDAV/SSH/FTP/SMB), server/user/port/folder/protocol fields, save/connect actions, create-icon and encryption toggles.
- Dependencies: `knetattach.cpp`, `knetattach.ui`, `main.cpp`.
- Integration role: Guided creation of remote folder connections in KDE file management workflows.
- Risks: Older translation and some dated phrasing.
- Study notes: Protocol-specific instructional text differs by required fields; placeholders should remain protocol-accurate.

