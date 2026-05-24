# Research: sources/desktop/plasma-desktop/po/ta/kcm_device_automounter.po

Source group: `group-012325-f26dfc0debd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ta/kaccess.po`
- **Purpose:** Tamil localization for `kaccess` (KDE accessibility daemon/tool), especially AccessX state changes, gesture-triggered confirmations, and modifier/lock key notifications.
- **Important symbols/config:** `kaccess.cpp` message set for Shift/Ctrl/Alt/Win/Meta/Super/Hyper/AltGraph states, AccessX feature names (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), and multi-placeholder confirmation prompts (`%1`…`%4`).
- **Dependencies:** Tied to `kaccess.cpp` and `main.cpp`; reflects interactions with keyboard accessibility gestures, notifications, and shortcut categories.
- **Integration role:** Provides user-facing runtime text for accessibility toggles and warning dialogs in Plasma sessions.
- **Risks:** Multiple `fuzzy` entries, several untranslated `msgstr ""` (notably Slow/Bounce/Sticky/Mouse enable/disable explanations), and one long AccessX explanatory paragraph still in English in `msgstr`.
- **Study notes:** Header is old (`PO-Revision-Date: 2021`) vs 2026 template date, so this file likely lags and should be prioritized for l10n refresh.

## `sources/desktop/plasma-desktop/po/ta/kcm_access.po`
- **Purpose:** Tamil localization for the Accessibility KCM UI and related actions (keyboard access features, bell, zoom/magnifier, screen reader, color-blindness correction, invert, shake pointer).
- **Important symbols/config:** Large `.kcfg` surface (`kcmaccessibility*.kcfg`) for AccessX/bell/mouse/screen-reader/effects options; QML sections map directly to settings pages.
- **Dependencies:** Mentions `KWin` effects, Orca integration (`gsettings`, `orca --setup`), and Wayland-specific zoom gesture behavior.
- **Integration role:** Main translation layer for accessibility settings workflows in System Settings.
- **Risks:** Some untranslated output remains (e.g., `%1 px` plural strings and `px` unit), plus terminology variance across similar concepts (e.g., Bounce/Slow naming style).
- **Study notes:** Generally up to date (`PO-Revision-Date: 2026-05-02`) with broad UI coverage and accessibility metadata contexts.

## `sources/desktop/plasma-desktop/po/ta/kcm_activities.po`
- **Purpose:** Tamil localization for Activities KCM (create/edit/delete activity, per-activity behavior options).
- **Important symbols/config:** Activity editor fields (`Icon`, `Name`, `Description`), behavior toggles (tracking use, screen-off allowance, suspend/shutdown allowance), switching shortcut label.
- **Dependencies:** `activityconfig.cpp` and `ui/*.qml` in the activities KCM stack.
- **Integration role:** User-facing language for activity lifecycle and per-activity policy controls.
- **Risks:** Active set looks complete; main risk is drift from older removed strings as feature scope evolves.
- **Study notes:** Obsolete block shows previous privacy/history-heavy UI that was removed/refactored.

## `sources/desktop/plasma-desktop/po/ta/kcm_baloofile.po`
- **Purpose:** Tamil localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** Indexer control actions (`Pause/Resume`, `Delete Index Data`), index scope modes (none, names-only, names+contents), hidden files toggle, include/exclude locations.
- **Dependencies:** Baloo indexer status and KRunner/launcher integration are explicitly referenced in user messaging.
- **Integration role:** Explains indexing impact and controls what data enters desktop search metadata.
- **Risks:** Destructive action messaging is present; translation correctness here is high-impact because users may remove index data and trigger full reindex.
- **Study notes:** Good operational strings for progress/status (`%1, %2% complete`, current file indexing indicator).

## `sources/desktop/plasma-desktop/po/ta/kcm_desktoppaths.po`
- **Purpose:** Tamil localization for Desktop Paths KCM (XDG user directories).
- **Important symbols/config:** Path labels for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects plus “Choose new location”.
- **Dependencies:** QML frontend (`ui/main.qml`, `ui/UrlRequester.qml`), likely backed by XDG user-dir settings.
- **Integration role:** Defines wording for default save/open location configuration across KDE apps.
- **Risks:** Semantics must stay precise because strings describe default path behavior; mistranslation can cause wrong user expectations about move/save behavior.
- **Study notes:** Modern UI strings are concise; large legacy Konqueror-related block is obsolete and non-runtime.

## `sources/desktop/plasma-desktop/po/ta/kcm_device_automounter.po`
- **Purpose:** Tamil localization for removable-device automount KCM.
- **Important symbols/config:** Per-device automount columns (`On Login`, `On Attach`), unknown-device policy (`kcfg_AutomountUnknownDevices`), “Forget Device”, device groups (all/attached/disconnected), `UDI: %1`.
- **Dependencies:** `DeviceAutomounterKCM.ui` and `DeviceModel.cpp`; behavior tied to storage device detection and mount subsystem.
- **Integration role:** Communicates global and per-device automount policy, including remembered-vs-unknown device logic.
- **Risks:** Option text involves multi-step logic and negation; wording ambiguity could cause unintended automount policy choices.
- **Study notes:** Active set appears complete; legacy metadata/about strings are removed.

## `sources/desktop/plasma-desktop/po/ta/kcm_gamecontroller.po`
- **Purpose:** Tamil localization for game controller settings/testing KCM.
- **Important symbols/config:** Device/controller/connection type labels, button/axis state models (`PRESSED`, `Value`, `State`), “Allow using as pointer and keyboard”.
- **Dependencies:** `device.cpp`, `axesmodel.cpp`, `buttonmodel.cpp`, `hatmodel.cpp`, QML device inspector UI.
- **Integration role:** Supports controller diagnostics and optional non-game desktop input behavior.
- **Risks:** Many active strings are still untranslated (`msgstr ""`) for controller categories/types and several button names; users will see mixed-language UI.
- **Study notes:** Includes useful safety/behavior hint about sleep/lock while controller is active.

## `sources/desktop/plasma-desktop/po/ta/kcm_kded.po`
- **Purpose:** Tamil localization for background services manager (kded6) KCM.
- **Important symbols/config:** Start/stop failure errors, running-state filters, startup vs load-on-demand grouping, auto-load toggle actions.
- **Dependencies:** `kcmkded.cpp` backend interaction with `kded6`; QML list/filter/controls.
- **Integration role:** User control plane for service lifecycle and startup behavior in Plasma.
- **Risks:** Error wording must remain exact for troubleshooting; also source string has typo-like text (“saved changed”), which may propagate confusion.
- **Study notes:** Strong inline guidance warns users to report bugs when disabling services as workaround.

## `sources/desktop/plasma-desktop/po/ta/kcm_keyboard.po`
- **Purpose:** Tamil localization for keyboard hardware/layout/repeat/switching KCM and preview tool.
- **Important symbols/config:** Layout switching actions, model selection, NumLock startup policy, key repeat delay/rate, per-window/app/desktop switching behavior, spare layouts, legacy X11 shortcuts.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `tastenbrett` preview app, multiple QML pages.
- **Integration role:** Core language layer for keyboard configuration in Plasma System Settings.
- **Risks:** At least one critical untranslated runtime warning (`tastenbrett/main.cpp:139` geometry/load failure text), plus complexity around switching-scope semantics that needs precise translation.
- **Study notes:** Modern UI is extensive and mostly localized; large deprecated block remains as historical `#~` entries.

## `sources/desktop/plasma-desktop/po/ta/kcm_keys.po`
- **Purpose:** Tamil localization for global shortcuts KCM (applications, commands/scripts, system services, common actions).
- **Important symbols/config:** Conflict resolution dialog text, import/export shortcut schemes (`*.kksrc`), custom command editor, undo deletion flow, default vs custom shortcut columns.
- **Dependencies:** `globalaccelmodel.cpp`, `kcm_keys.cpp`, `basemodel.cpp`, `standardshortcutsmodel.cpp`, QML editor delegates.
- **Integration role:** Frontend wording for shortcut assignment lifecycle and conflict handling against global accelerator daemon.
- **Risks:** Conflict/reassign dialogs are high-impact; placeholder order and entity labeling (`%1..%5`) must stay exact to avoid wrong reassignment decisions.
- **Study notes:** Includes robust accessibility context labels and status messages; translation appears actively maintained.

## `sources/desktop/plasma-desktop/po/ta/kcm_krunnersettings.po`
- **Purpose:** Tamil localization for KRunner behavior settings.
- **Important symbols/config:** Runner position (`Top`/`Center`), history mode (`Disabled`/suggestions/autocomplete), scoped history clearing (all activities or one activity), plugin configuration entry.
- **Dependencies:** QML-only surface here; functionally tied to KRunner history and plugin subsystem.
- **Integration role:** Controls launcher interaction style and history privacy behavior.
- **Risks:** History mode wording must clearly distinguish suggestion history vs auto-complete behavior to prevent user misconfiguration.
- **Study notes:** Compact, focused file; many older plugin-installation strings are obsolete and no longer active.

## `sources/desktop/plasma-desktop/po/ta/kcm_landingpage.po`
- **Purpose:** Tamil localization for System Settings landing/quick-settings page.
- **Important symbols/config:** `.kcfg` keys for color scheme, single-click behavior, automatic day/night look-and-feel switching, animation speed factor; QML quick toggles and links to commonly used pages.
- **Dependencies:** `landingpage_kdeglobalssettings.kcfg`, `ui/main.qml`, `ui/LookAndFeelBox.qml`; integrates with global theme and behavior settings.
- **Integration role:** Provides concise top-level UX text for cross-module appearance/behavior shortcuts.
- **Risks:** Theme/behavior quick-toggle wording affects first-run comprehension; must remain unambiguous about single-click select/open modes.
- **Study notes:** Active strings are modern; fuzzy `Wallpaper`/`Colors & Themes` items shown are obsolete (`#~`) and non-runtime.

