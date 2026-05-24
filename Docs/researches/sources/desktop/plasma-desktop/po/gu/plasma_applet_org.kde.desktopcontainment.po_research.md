# Research: sources/desktop/plasma-desktop/po/gu/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012071-6b5c49f4f9ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/gu/kaccess.po`
- **Purpose:** Gujarati localization for `kaccess` (keyboard accessibility daemon/UI prompts: Sticky/Slow/Bounce/Mouse keys, modifier/locking-key state announcements, confirmation dialogs).
- **Important symbols/config:** PO header (`Language: gu`, plural rule `n!=1`), many `kaccess.cpp`-anchored strings, shortcut category/context strings, AccessX explanatory text.
- **Dependencies:** Runtime strings consumed by KDE i18n (`ki18n`) in `kaccess.cpp`/`main.cpp`; relies on placeholder-safe formatting (`%1..%4`).
- **Integration role:** User-facing accessibility safety/confirmation messaging; directly affects comprehension of potentially disruptive keyboard behavior toggles.
- **Risks:** Many `fuzzy`/empty translations (e.g., screen reader toggle) and legacy wording (“KDE Control Center” vs newer “System Settings”); mistranslation risk on critical confirm/deactivate prompts.
- **Study notes:** Prioritize auditing `%1`-based activation/deactivation sentences and all lock/modifier state strings for consistency and correctness.

### `sources/desktop/plasma-desktop/po/gu/kcm_access.po`
- **Purpose:** Gujarati localization for Accessibility KCM (QML-based modern module: bell, modifier/filter keys, mouse navigation, zoom/magnifier, screen reader, invert, shake pointer, color-blindness correction).
- **Important symbols/config:** Multiple `.kcfg` entry labels and many `ui/*.qml` strings with rich contexts (`@label`, `@option:check`, `@info`, plurals for `ms/min`).
- **Dependencies:** KCM UI + KConfigXT schemas + KWin effects and Orca integration strings (`gsettings`, `orca --setup` errors).
- **Integration role:** Central translation layer for the full accessibility settings surface in Plasma.
- **Risks:** Large untranslated surface (`msgstr ""`) and fuzzy carryovers from old UI; terminology drift likely across new features (Wayland-only zoom gestures, notifications config, etc.).
- **Study notes:** Triage by feature criticality: activation shortcuts, screen reader/orca errors, and units (`ms/min`) first; verify all contextual labels to avoid ambiguous Gujarati phrasing.

### `sources/desktop/plasma-desktop/po/gu/kcm_desktoppaths.po`
- **Purpose:** Gujarati strings for Desktop Paths KCM (user folders: Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects).
- **Important symbols/config:** Mostly `ui/main.qml` labels/tooltips; one reusable action string in `ui/UrlRequester.qml`.
- **Dependencies:** XDG user-dir configuration UI and folder picker controls.
- **Integration role:** Localized guidance for default save/open locations used system-wide by apps.
- **Risks:** Several fuzzy translations from older “path” wording to newer “folder” wording; tooltip precision matters for user data location decisions.
- **Study notes:** Check consistency of “folder” terminology and imperative style in chooser actions.

### `sources/desktop/plasma-desktop/po/gu/kcm_device_automounter.po`
- **Purpose:** Gujarati localization for removable-device automount settings.
- **Important symbols/config:** UI help text on remembered/unknown devices; model labels (`On Login`, `On Attach`, `All/Attached/Disconnected Devices`), per-device status tooltips.
- **Dependencies:** KCM UI + device model backend (`DeviceModel.cpp`) and UDI metadata.
- **Integration role:** Explains automount policy semantics and safety behavior at login/attach.
- **Risks:** Long explanatory paragraphs untranslated; policy misunderstanding can cause surprise mounts or missed mounts.
- **Study notes:** Validate subtle distinctions: “unknown vs remembered” and “login vs attach” toggles.

### `sources/desktop/plasma-desktop/po/gu/kcm_kded.po`
- **Purpose:** Gujarati translation for Background Services (`kded6`) management KCM.
- **Important symbols/config:** Service start/stop failure messages, kded notification errors, filter/status UI (`All Services`, `Running`, `Not Running`), startup autoload toggles.
- **Dependencies:** KCM talks to KDE service manager (`kded6`); QML inline status messaging.
- **Integration role:** Localizes operational service-control UI and warnings.
- **Risks:** Existing translated errors look fuzzy/legacy; one source typo (“saved changed”) appears in msgid and propagates unchanged semantics.
- **Study notes:** Focus on action clarity for start/stop/auto-load and warning text accuracy.

### `sources/desktop/plasma-desktop/po/gu/kcm_keyboard.po`
- **Purpose:** Gujarati localization for keyboard module (layouts, switching, key repeat, model selection, NumLock startup behavior, preview tool).
- **Important symbols/config:** `bindings.cpp` actions, `tastenbrett` preview app messages, extensive QML (`main`, `Switching`, `LayoutDialog`, `KeyBindings`) with accessibility contexts.
- **Dependencies:** XKB models/options, layout switch shortcuts, KCM QML frontend.
- **Integration role:** Defines how users understand and control multilingual input behavior in Plasma.
- **Risks:** Many new strings untranslated; high risk around shortcut/action labels and policy scope (“all windows/current desktop/application/window”).
- **Study notes:** Audit all shortcut labels and plural/unit strings (`ms`, `repeats/s`) for consistency.

### `sources/desktop/plasma-desktop/po/gu/kcm_smserver.po`
- **Purpose:** Gujarati localization for session management/restore and firmware-restart options.
- **Important symbols/config:** `smserversettings.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, exclude apps), QML groups (General, Session Restore, Firmware).
- **Dependencies:** Plasma session manager plus firmware restart request path.
- **Integration role:** Communicates login restore strategy and shutdown/restart confirmation behavior.
- **Risks:** Fuzzy old wording versus new UX phrasing; firmware setup messages are sensitive and mostly untranslated.
- **Study notes:** Verify session terminology so “session restore” vs “empty session” is unambiguous.

### `sources/desktop/plasma-desktop/po/gu/kcm_solid_actions.po`
- **Purpose:** Gujarati translation for Solid device-action editor KCM (custom actions triggered by hardware predicates).
- **Important symbols/config:** `ActionEditor` validation errors, predicate parameter types, command macro help (`%f`, `%d`, `%i`), add/edit/remove action UI.
- **Dependencies:** Solid device interfaces, predicate parser, desktop-file action generation tooling.
- **Integration role:** Localization for advanced rule-based device automation workflows.
- **Risks:** Technical strings partly untranslated; incorrect translation of predicate semantics can break user-defined rules.
- **Study notes:** Preserve exact meaning of matcher logic (“any/all”, equals/contains) and command placeholder docs.

### `sources/desktop/plasma-desktop/po/gu/kcmkclock.po`
- **Purpose:** Gujarati localization for date/time and timezone settings KCM.
- **Important symbols/config:** Date/time UI strings, root-privilege explanatory text, runtime errors for NTP/time/timezone setting.
- **Dependencies:** Time-setting backend, NTP configuration path, timezone selector.
- **Integration role:** User messaging around privileged time operations and failure states.
- **Risks:** Legacy translation age (2008) vs 2026 msgids; important new error strings remain untranslated.
- **Study notes:** Prioritize actionable failure messages (“Unable to set current time/timezone/NTP settings”).

### `sources/desktop/plasma-desktop/po/gu/kcmmouse.po`
- **Purpose:** Gujarati localization for mouse/pointer KCM (device selection, speed/acceleration/scrolling, extra button bindings).
- **Important symbols/config:** Backend error/status strings (`kcm.cpp`, Wayland backend), QML labels for device behavior and extra button mapping.
- **Dependencies:** Backend selection (e.g., KWin Wayland), connected pointer devices, keybinding capture UI.
- **Integration role:** Presents hardware state and controls per pointer device.
- **Risks:** Critical operational errors mostly untranslated; could block troubleshooting when device/backend issues occur.
- **Study notes:** Check terminology consistency for acceleration vs speed vs scrolling, and for simultaneous-button middle-click latency warning.

### `sources/desktop/plasma-desktop/po/gu/knetattach.po`
- **Purpose:** Gujarati translation for Network Folder Wizard (`knetattach`) supporting WebDAV/SSH/FTP/SMB mounts.
- **Important symbols/config:** Protocol-specific instruction text, connect/save actions, form labels (`Name/User/Server/Port/Protocol/Folder`), encryption toggle.
- **Dependencies:** KIO network protocols and wizard workflow.
- **Integration role:** Guides creation of persistent remote-location entries.
- **Risks:** Long guidance/connection-failure messages untranslated; setup errors become harder to diagnose.
- **Study notes:** Validate protocol naming consistency and wizard step instructions.

### `sources/desktop/plasma-desktop/po/gu/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Gujarati localization for desktop containment/folder view applet (desktop icons, location, filtering, sorting, previews, context menus).
- **Important symbols/config:** Config pages (`Location/Icons/Filter`), many QML UI labels, foldermodel actions (`Open`, `Move to Trash`, `Properties`, refresh), view properties menu.
- **Dependencies:** Plasma containment, folder model plugin, file operations, preview plugins.
- **Integration role:** Core desktop icon/folder interaction localization.
- **Risks:** Very broad surface with many fuzzy/legacy strings; menu/action mistranslations can cause destructive mistakes (trash/remove/move).
- **Study notes:** Audit all context-menu verbs and sort/arrangement options first; then filter and preview configuration terminology.

### `sources/desktop/plasma-desktop/po/gu/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Gujarati localization for virtual desktop/activity pager widget.
- **Important symbols/config:** Config options for layout, text display mode, wrap navigation, current desktop/activity selection behavior; tooltip/count strings.
- **Dependencies:** Plasma virtual desktop and activity systems.
- **Integration role:** Makes workspace navigation semantics understandable in pager UI.
- **Risks:** Mixed desktop/activity terminology with partial translation may confuse behavior in multi-activity setups.
- **Study notes:** Ensure parallel phrasing for activity vs desktop options and action menu entries.

### `sources/desktop/plasma-desktop/po/gu/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Gujarati localization for Task Manager applet (appearance, grouping/sorting, context menus, media controls, recent files/places, per-task audio).
- **Important symbols/config:** Extensive QML config labels and task/context-menu actions (pin/unpin, move to desktop/activity, window ops, volume/mute, grouping behavior).
- **Dependencies:** Task backend, window manager integration, activities/desktops, media controls, recent-docs/places providers.
- **Integration role:** High-traffic UX surface for window/task control and launcher behavior.
- **Risks:** Many untranslated strings in critical menus; wrong action translation can trigger unintended window management operations.
- **Study notes:** Prioritize context-menu action clarity and grouped-task behavior descriptions.

### `sources/desktop/plasma-desktop/po/gu/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Gujarati localization for Trash widget status and menu actions.
- **Important symbols/config:** States (`Emptying…`, `One item/%1 items`, `Empty`), actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** Trash data source and applet menu.
- **Integration role:** Small but safety-critical widget for destructive cleanup action.
- **Risks:** Status/action ambiguities can cause accidental emptying; some new strings still untranslated.
- **Study notes:** Confirm verb/state distinction in Gujarati for “Empty” (action vs status).

### `sources/desktop/plasma-desktop/po/gu/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Gujarati localization for Window List widget (open windows list, filtering, hover-open behavior, sorting).
- **Important symbols/config:** Config for display mode, hover delay (`ms`), filters (desktop/activity/screen/minimized), sort modes.
- **Dependencies:** Window model from Plasma/KWin; panel/desktop placement constraints.
- **Integration role:** Alternative window-switching UI localization.
- **Risks:** Most modern strings untranslated; accessibility/usability tips may be lost.
- **Study notes:** Focus on filter/sort descriptions and hover-delay labeling.

### `sources/desktop/plasma-desktop/po/gu/plasma_runner_plasma-desktop.po`
- **Purpose:** Gujarati localization for KRunner entries opening Plasma/KWin interactive consoles.
- **Important symbols/config:** Runner keywords (`desktop console`, `wm console`, query forms with `:q:`), action descriptions.
- **Dependencies:** KRunner plugin + Plasma/KWin scripting consoles.
- **Integration role:** Enables discoverable command phrases for developer/admin console actions.
- **Risks:** Keywords are effectively command triggers; translating them incorrectly can hurt discoverability (often should remain in expected input language).
- **Study notes:** Distinguish between translatable descriptions and likely non-translated trigger phrases/aliases.

