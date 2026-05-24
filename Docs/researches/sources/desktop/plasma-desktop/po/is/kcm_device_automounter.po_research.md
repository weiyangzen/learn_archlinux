# Research: sources/desktop/plasma-desktop/po/is/kcm_device_automounter.po

Source group: `group-012106-7f442eef1129`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/is/kaccess.po`
- **Purpose:** Icelandic translations for the `kaccess` accessibility helper daemon/UI prompts.
- **Important symbols/config:** Modifier-state announcements (Shift/Ctrl/Alt/Meta/etc.), AccessX gesture confirmations, activation/deactivation dialogs, `Plural-Forms: nplurals=2; plural=n != 1`.
- **Dependencies:** `kaccess.cpp`, `main.cpp`, KDE i18n (`kde-format`), notification/dialog text with `%1..%4` placeholders.
- **Integration role:** Localizes runtime accessibility feedback and confirmation flows for keyboard accessibility toggles.
- **Risks:** Placeholder/order errors in multi-item dialogs; inconsistent key-name terminology; stale/fuzzy legacy strings at file end.
- **Study notes:** Validate terminology consistency across “Sticky/Slow/Bounce/Mouse keys” and lock-key status notifications.

### `sources/desktop/plasma-desktop/po/is/kcm_access.po`
- **Purpose:** Icelandic localization for Accessibility KCM (System Settings module).
- **Important symbols/config:** Large set of `.kcfg` option labels, QML page text (Bell, Keyboard Filters, Screen Reader, Zoom, Invert, Shake Pointer, Colorblindness), pluralized `ms/min/px`.
- **Dependencies:** `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, many `ui/*.qml` files, Orca/gsettings error strings.
- **Integration role:** Drives all user-facing labels/tooltips/messages in the accessibility settings UI.
- **Risks:** High placeholder/tag complexity (`<shortcut>`, `%1`, plural pairs); accelerator and punctuation drift; possible semantic mismatch for screen-reader setup errors.
- **Study notes:** Prioritize checks on accessibility-context strings (`@info`, `@option:check`) and X11/Wayland capability wording.

### `sources/desktop/plasma-desktop/po/is/kcm_activities.po`
- **Purpose:** Icelandic strings for Activities KCM.
- **Important symbols/config:** Activity create/edit/delete UI, per-activity privacy/power behavior toggles, shortcut assignment label.
- **Dependencies:** `activityconfig.cpp`, `ui/ActivityEditor.qml`, `ui/main.qml`.
- **Integration role:** Localizes activity management workflow dialogs and controls.
- **Risks:** `%1` interpolation in titles/delete confirmation; nuance of privacy-tracking phrasing.
- **Study notes:** Verify consistent translation of “Activity” across this file and related KRunner/history modules.

### `sources/desktop/plasma-desktop/po/is/kcm_baloofile.po`
- **Purpose:** Icelandic localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** Indexer pause/resume, destructive reindex warning with `%1` freed space, indexing scope radios, include/exclude folder actions.
- **Dependencies:** `ui/main.qml`, Baloo indexer state strings.
- **Integration role:** User-facing control surface for indexing behavior and status.
- **Risks:** Clarity of destructive warning; status labels (“Indexed/Not indexed”) must remain unambiguous.
- **Study notes:** Check consistency between “index/indexing” terms and Baloo-specific UX expectations.

### `sources/desktop/plasma-desktop/po/is/kcm_desktoppaths.po`
- **Purpose:** Icelandic translations for standard user directory paths KCM.
- **Important symbols/config:** Labels/tooltips for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects and “Choose new location”.
- **Dependencies:** `ui/main.qml`, `ui/UrlRequester.qml`.
- **Integration role:** Localizes path-setting UI for XDG-like user folders.
- **Risks:** Terminology drift in folder names; tooltip phrasing may imply behavior beyond label if mistranslated.
- **Study notes:** Keep wording aligned with existing Icelandic KDE folder naming conventions.

### `sources/desktop/plasma-desktop/po/is/kcm_device_automounter.po`
- **Purpose:** Icelandic localization for removable-device automount settings.
- **Important symbols/config:** Automount-on-login/attach, “remembered devices” behavior, device model columns, UDI display.
- **Dependencies:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`.
- **Integration role:** Localizes policy configuration for Solid/UDisks-backed automount behavior.
- **Risks:** Long explanatory texts are logic-dense; mistranslation can invert policy meaning (“unknown” vs remembered devices).
- **Study notes:** Re-check conditionals around global automount toggles vs per-device overrides.

### `sources/desktop/plasma-desktop/po/is/kcm_gamecontroller.po`
- **Purpose:** Icelandic strings for game controller KCM diagnostics/mapping display.
- **Important symbols/config:** Controller/device type enums, button names, connection type, live state labels (“PRESSED”), safety hint about sleep/lock.
- **Dependencies:** `device.cpp`, `buttonmodel.cpp`, `axesmodel.cpp`, `hatmodel.cpp`, `ui/main.qml`.
- **Integration role:** Localizes device metadata and test/status UI for controller support.
- **Risks:** Brand/model terms should stay recognizable; some translated strings look action-like where noun labels are expected.
- **Study notes:** Validate consistency between “controller type” taxonomy and upstream SDL/gamepad naming.

### `sources/desktop/plasma-desktop/po/is/kcm_kded.po`
- **Purpose:** Icelandic localization for Background Services (`kded6`) manager KCM.
- **Important symbols/config:** Start/stop failure errors, service filter states, startup toggle actions, informational warnings.
- **Dependencies:** `kcmkded.cpp`, `ui/main.qml`.
- **Integration role:** Localizes service management UX for KDE daemon modules.
- **Risks:** Error message precision matters for troubleshooting; one string references “saved changed” source typo context.
- **Study notes:** Ensure start/stop verb consistency and clear distinction between runtime state vs startup setting.

### `sources/desktop/plasma-desktop/po/is/kcm_keyboard.po`
- **Purpose:** Icelandic localization for keyboard settings KCM (layouts, repeat, switching, options).
- **Important symbols/config:** Layout switch actions, model labels, repeat timing/rate units, spare layouts concept, legacy X11 shortcut notes.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `ui/*.qml`, `tastenbrett/main.cpp`.
- **Integration role:** Core localization for keyboard hardware/layout behavior and shortcut switching.
- **Risks:** Heavy shortcut/context text; `%1` placeholders in accessibility labels; nuanced X11/Wayland behavior descriptions.
- **Study notes:** Verify layout/switching terminology against other keyboard-related modules (`kcm_keys`, workspace options).

### `sources/desktop/plasma-desktop/po/is/kcm_keys.po`
- **Purpose:** Icelandic localization for global shortcuts KCM.
- **Important symbols/config:** Component group names, conflict-resolution dialogs with rich tags, import/export scheme workflow, custom command dialogs.
- **Dependencies:** `kcm_keys.cpp`, `globalaccelmodel.cpp`, `basemodel.cpp`, `ui/main.qml`, `ui/ShortcutActionDelegate.qml`.
- **Integration role:** Localizes editing/import/export/conflict UX for global accelerator infrastructure.
- **Risks:** High-risk placeholder/tag combinations (`<shortcut>`, `<application>`, `%1..%5`); wrong phrasing can confuse reassignment decisions.
- **Study notes:** Confirm consistency of “shortcut scheme” terminology and accessibility labels.

### `sources/desktop/plasma-desktop/po/is/kcm_krunnersettings.po`
- **Purpose:** Icelandic strings for KRunner behavior settings KCM.
- **Important symbols/config:** Screen position, history modes (disabled/suggestions/autocomplete), per-activity history clearing, plugin config launcher.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Localizes top-level KRunner UX options.
- **Risks:** Ambiguity between “suggestions” vs “auto-complete”; activity-scoped clear actions must stay explicit.
- **Study notes:** Cross-check wording with `kcm_plasmasearch` and activity/history modules.

### `sources/desktop/plasma-desktop/po/is/kcm_landingpage.po`
- **Purpose:** Icelandic localization for Settings landing page quick controls (theme/behavior).
- **Important symbols/config:** kcfg entries for color scheme, single-click, automatic light/dark LNF switching, animation factor; quick actions in `ui/main.qml`.
- **Dependencies:** `landingpage_kdeglobalssettings.kcfg`, `ui/main.qml`, `ui/LookAndFeelBox.qml`.
- **Integration role:** First-entry settings page text, linking into deeper appearance/behavior KCMs.
- **Risks:** Compact UI labels must remain clear; day/night theme tooltip interpolates `%1/%2`.
- **Study notes:** Keep terminology aligned with `kcm_workspace` (clicking behavior, animation speed concepts).

### `sources/desktop/plasma-desktop/po/is/kcm_plasmasearch.po`
- **Purpose:** Icelandic localization for Plasma search plugin management and plugin installer flows.
- **Important symbols/config:** Favorite/available plugins labels, “Configure KRunner/Get New Plugins”, installer confirmation/risk dialogs, install/uninstall job results.
- **Dependencies:** `plasmasearch/ui/main.qml`, `plugininstaller/*.cpp/*.h`, `plasmasearch/kcm.h`.
- **Integration role:** Localizes plugin enable/prioritize UX and security-sensitive install prompts.
- **Risks:** Security warnings must stay strong and accurate; script/package install paths include technical instructions and rich-text tags.
- **Study notes:** Audit translated risk language and command/script-view actions for clarity.

### `sources/desktop/plasma-desktop/po/is/kcm_recentFiles.po`
- **Purpose:** Icelandic strings for recent files/activity history retention KCM.
- **Important symbols/config:** Retention period labels (including “Forever”), forgetting time ranges, per-app memory policy options.
- **Dependencies:** `kcm_recentFiles.cpp`, `kactivitymanagerd_plugins_settings.kcfg`, `ui/RecentFiles.ui`.
- **Integration role:** Localizes activity history governance (retention + clearing).
- **Risks:** Time/granularity wording; singular/plural month unit handling.
- **Study notes:** Check policy phrasing around “exclude applications not on the list” to avoid inversion.

### `sources/desktop/plasma-desktop/po/is/kcm_smserver.po`
- **Purpose:** Icelandic localization for session management/logout behavior KCM.
- **Important symbols/config:** Logout confirmation, session restore mode radios, ignored apps list, firmware/UEFI reboot request messages.
- **Dependencies:** `smserversettings.kcfg`, `ui/main.qml`.
- **Integration role:** Localizes session restore and shutdown/firmware-entry behavior controls.
- **Risks:** Firmware messages are platform-sensitive; ignored-app syntax help text is technical and easy to misread.
- **Study notes:** Validate “On last logout” vs “manually saved session” semantics carefully.

### `sources/desktop/plasma-desktop/po/is/kcm_solid_actions.po`
- **Purpose:** Icelandic localization for Solid device action editor KCM.
- **Important symbols/config:** Action validation errors, predicate/parameter editor labels, command expansion tokens `%f/%d/%i`, predicate descriptions.
- **Dependencies:** `ActionEditor.*`, `SolidActions.*`, `PredicateItem.cpp`, related `.ui` files.
- **Integration role:** Localizes advanced rule-based device action editing for Solid hardware events.
- **Risks:** Technical terms (conjunction/disjunction/interface match) and token docs must remain exact; mistranslation can break user-authored rules.
- **Study notes:** Re-check command token help and predicate logic wording.

### `sources/desktop/plasma-desktop/po/is/kcm_splashscreen.po`
- **Purpose:** Icelandic localization for splash screen theme selection KCM.
- **Important symbols/config:** “None” theme, preview/remove actions, deletion constraints, theme kcfg labels.
- **Dependencies:** `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- **Integration role:** Localizes startup splash theme management UX.
- **Risks:** Deletion-state tooltips must clearly distinguish active vs system-installed themes.
- **Study notes:** Keep concise wording because actions are icon/tooltip driven.

### `sources/desktop/plasma-desktop/po/is/kcm_tablet.po`
- **Purpose:** Icelandic localization for graphics tablet KCM (display mapping, stylus, pad, calibration, tester).
- **Important symbols/config:** Action type labels (keyboard/mouse/pen/scroll/disabled), orientation/mapping modes, calibration flow text, tester event logs with `%1...%5`.
- **Dependencies:** `kcmtablet.cpp`, `inputsequence.cpp`, extensive `ui/*.qml`.
- **Integration role:** Localizes complex tablet configuration and diagnostics pipeline.
- **Risks:** High complexity + many placeholders/technical units/percentages; mistranslation can misconfigure buttons or calibration behavior.
- **Study notes:** Prioritize validation of calibration warnings, ring/dial up/down mappings, and pen pressure terminology.

### `sources/desktop/plasma-desktop/po/is/kcm_touchpad.po`
- **Purpose:** Icelandic localization for touchpad KCM and backend error reporting.
- **Important symbols/config:** Backend errors (X11/Wayland), enable/disable policies, click/tap/scroll behaviors, acceleration, gesture options.
- **Dependencies:** `kcm.cpp`, `backends/kwin_wayland/*`, `backends/x11/*`, `ui/main.qml`.
- **Integration role:** Localizes input-device behavior controls and runtime device-state messages.
- **Risks:** Dense behavior matrix (right/middle-click emulation, natural scroll, tap-drag); subtle mistranslations can invert behavior.
- **Study notes:** Verify distinctions between “press”, “tap”, “click”, and “scroll direction” across options.

### `sources/desktop/plasma-desktop/po/is/kcm_touchscreen.po`
- **Purpose:** Icelandic strings for touchscreen KCM.
- **Important symbols/config:** Device selection, enable state, target display mapping, automatic mode label.
- **Dependencies:** `kcmtouchscreen.cpp`, `ui/main.qml`.
- **Integration role:** Localizes minimal touchscreen routing UI.
- **Risks:** Low complexity; ensure “Automatic” and target display wording remains clear.
- **Study notes:** Cross-check mapping wording with tablet display mapping module for consistency.

### `sources/desktop/plasma-desktop/po/is/kcm_workspace.po`
- **Purpose:** Icelandic localization for general workspace behavior KCM.
- **Important symbols/config:** Plasma tooltip/OSD toggles, scrollbar click behavior, smooth scrolling, single vs double click, middle-click paste, drag-and-drop policy, tablet mode policy, restart notice.
- **Dependencies:** `ui/main.qml`, `workspaceoptions_*settings.kcfg` (kdeglobals/kwin/plasma).
- **Integration role:** Central localization for global interaction defaults and workspace ergonomics.
- **Risks:** Behavior-setting text is decision-critical; mismatched guidance could cause user confusion on click/drag semantics.
- **Study notes:** Align click/selection wording with landing page and file manager conventions; ensure restart requirement for middle-click paste is explicit.

