# Research: sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012157-2261524c1074`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/nds/kaccess.po`
- **Purpose:** Low Saxon localization for `kaccess` (keyboard accessibility daemon prompts/notifications).
- **Important symbols/config:** AccessX feature strings (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), lock-key state announcements, gesture confirmation text, shortcut category `Accessibility`, and `Toggle Screen Reader On and Off`.
- **Dependencies surfaced by strings:** `kaccess.cpp`, `main.cpp`, KDE notifications/dialog flows.
- **Integration role:** Provides runtime user-facing messaging when accessibility gestures or modifier/locking states change.
- **Risks:** Many entries are old/fuzzy/untranslated (e.g., newer shortcut/category strings), so mixed-language UI is likely.

### `sources/desktop/plasma-desktop/po/nds/kcm_access.po`
- **Purpose:** Localization for Accessibility KCM (System Settings module).
- **Important symbols/config:** Extensive `.kcfg` keys for bell/keyboard/mouse/screen reader/effects; QML pages like `ActivationShortcuts.qml`, `Bell.qml`, `ZoomMagnifier.qml`, `ScreenReader.qml`.
- **Dependencies surfaced by strings:** KWin effects, Orca (`orca --setup`), `gsettings`, notifications KCM, Wayland-specific zoom scroll gestures.
- **Integration role:** Translates accessibility controls across multiple subpages and effect toggles.
- **Risks:** Very high untranslated/fuzzy volume across new QML-era strings; likely inconsistent UX language coverage.

### `sources/desktop/plasma-desktop/po/nds/kcm_baloofile.po`
- **Purpose:** Localization for File Search/Baloo indexing settings.
- **Important symbols/config:** Indexer control actions (`Pause/Resume Indexer`, `Delete Index Data`), index scope radio options, include/exclude folder actions.
- **Dependencies surfaced by strings:** Baloo file indexer service and QML UI in `ui/main.qml`.
- **Integration role:** User-facing text for indexing behavior that affects KRunner/launcher metadata search.
- **Risks:** Core new UI strings are mostly untranslated, weakening discoverability of indexing behavior.

### `sources/desktop/plasma-desktop/po/nds/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user folders KCM (Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** Path labels and accessibility tooltips for XDG-style directories, plus “Choose new location”.
- **Dependencies surfaced by strings:** QML form (`ui/main.qml`, `ui/UrlRequester.qml`) and underlying paths settings backend.
- **Integration role:** Controls localized labels/help for filesystem default-location management.
- **Risks:** Newer labels/tooltips are largely untranslated/fuzzy; can confuse path reassignment dialogs.

### `sources/desktop/plasma-desktop/po/nds/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount settings.
- **Important symbols/config:** Per-device automount toggles (`On Login`, `On Attach`), unknown-device behavior, “Forget Device”, device grouping (`All Devices`, `Attached`, `Disconnected`).
- **Dependencies surfaced by strings:** `DeviceModel.cpp`, UI form `DeviceAutomounterKCM.ui`, Solid device identifiers (UDI).
- **Integration role:** Enables translated policy UX for storage auto-mount overrides.
- **Risks:** Some key policy strings are fuzzy/untranslated, raising ambiguity about “known vs unknown devices”.

### `sources/desktop/plasma-desktop/po/nds/kcm_kded.po`
- **Purpose:** Localization for background services manager KCM (`kded6`).
- **Important symbols/config:** Start/stop failure messages, list filters (`All Services`, `Running`, `Not Running`), startup auto-load toggles.
- **Dependencies surfaced by strings:** `kded6` daemon/service manager, QML service list UI.
- **Integration role:** Translates operational controls for Plasma background modules.
- **Risks:** Error string quality matters; mistranslation can hide actionable diagnostics.

### `sources/desktop/plasma-desktop/po/nds/kcm_keyboard.po`
- **Purpose:** Localization for keyboard model/layout/repeat/switching KCM.
- **Important symbols/config:** Layout switch actions (`Next`, `Last-Used`, `Switch to %1`), `Switching.qml` policies, `Key Bindings`, `NumLock on startup`, repeat delay/rate, spare layouts.
- **Dependencies surfaced by strings:** XKB models/options, layout preview app (`tastenbrett`), QML pages for desktop and phone layouts.
- **Integration role:** Central translation layer for keyboard behavior and layout workflow.
- **Risks:** Many modern accessibility/context strings are untranslated; shortcut semantics may be unclear.

### `sources/desktop/plasma-desktop/po/nds/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings KCM.
- **Important symbols/config:** Screen position (Top/Center), history modes (disabled/suggestions/autocomplete), scoped history clearing by activity, plugin config action.
- **Dependencies surfaced by strings:** KRunner, Activity system, plugin configuration entrypoint.
- **Integration role:** Translates the user controls for query UX and privacy/history handling.
- **Risks:** Sparse translation coverage on new strings can mislead privacy-related choices.

### `sources/desktop/plasma-desktop/po/nds/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma search plugin management and plugin installer flows.
- **Important symbols/config:** Favorites vs available plugins, “Configure KRunner…”, “Get New Plugins…”, installer confirmations/risk prompts, install/uninstall status/errors.
- **Dependencies surfaced by strings:** KRunner, plugin installer jobs, PackageKit backend, script execution path, zypper RPM helper.
- **Integration role:** Critical safety/consent text for third-party search plugin installation.
- **Risks:** Untranslated security prompts materially increase user risk during plugin install/uninstall decisions.

### `sources/desktop/plasma-desktop/po/nds/kcm_smserver.po`
- **Purpose:** Localization for session manager settings.
- **Important symbols/config:** logout confirmation, session-restore policy, ignored apps list syntax, firmware restart options (UEFI/setup screen), “Restart Now”.
- **Dependencies surfaced by strings:** session manager backend and firmware reboot request mechanism.
- **Integration role:** Governs translated behavior controls for restore/logout/restart flows.
- **Risks:** Ambiguous translation here can cause unexpected session restore or firmware boot behavior.

### `sources/desktop/plasma-desktop/po/nds/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (rule-based device-triggered commands).
- **Important symbols/config:** predicate editor concepts (`Property Match`, conjunction/disjunction, interface match), command placeholders (`%f`, `%d`, `%i`), add/edit/remove actions.
- **Dependencies surfaced by strings:** Qt Widgets UI (`ActionEditor.ui`, `SolidActions.ui`), Solid device interfaces/conditions.
- **Integration role:** Translates advanced automation-rule editing for device events.
- **Risks:** Terminology-heavy strings are easy to mistranslate; wrong meaning can break user-authored device rules.

### `sources/desktop/plasma-desktop/po/nds/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection KCM.
- **Important symbols/config:** `None` option semantics, preview failure, delete restrictions (active/system themes), “Get New…”.
- **Dependencies surfaced by strings:** splash theme manager backend and QML theme list UI.
- **Integration role:** User-facing text for startup visual theme management.
- **Risks:** Mostly simple, but delete restriction messages must be clear to prevent user confusion.

### `sources/desktop/plasma-desktop/po/nds/kcm_workspace.po`
- **Purpose:** Localization for general workspace behavior settings.
- **Important symbols/config:** tooltip/OSD toggles, scrollbar click mode, smooth scrolling, single vs double-click behavior, middle-click paste, drag-and-drop defaults, tablet mode policies.
- **Dependencies surfaced by strings:** KDE globals, KWin settings (tablet mode, primary selection), Plasma tooltip/OSD settings via `.kcfg`.
- **Integration role:** Cross-cutting UX behavior text used widely across desktop interactions.
- **Risks:** Mislocalized interaction semantics can cause broad usability regressions.

### `sources/desktop/plasma-desktop/po/nds/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM.
- **Important symbols/config:** automatic time setting toggle, date/time/timezone tabs, privilege-sensitive help text, NTP/timezone error strings.
- **Dependencies surfaced by strings:** date/time backend, timezone setter, NTP configuration path.
- **Integration role:** Translates critical system-time management UI and errors.
- **Risks:** Old translations with newer backend errors may reduce clarity during failed time sync/config operations.

### `sources/desktop/plasma-desktop/po/nds/kcmmouse.po`
- **Purpose:** Localization for mouse/pointer settings KCM.
- **Important symbols/config:** backend/device errors, device enablement, handedness swap, simultaneous L+R middle-click emulation, pointer/scroll speed, acceleration, invert scroll, middle-button drag scrolling, extra button bindings dialog.
- **Dependencies surfaced by strings:** Wayland backend (`kwin_wl_backend.cpp`), per-device runtime hotplug handling, QML binding UI.
- **Integration role:** User-facing text for pointer behavior and advanced button remapping.
- **Risks:** New error/help strings mostly untranslated; troubleshooting and advanced feature understanding degraded.

### `sources/desktop/plasma-desktop/po/nds/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (`knetattach`).
- **Important symbols/config:** protocol-specific setup instructions (WebDAV/SSH/FTP/SMB), server/port/path/user/encoding fields, encryption checkbox, save/connect actions.
- **Dependencies surfaced by strings:** Qt Wizard UI and KDE network URL/protocol integration.
- **Integration role:** Guides users through creating persistent remote-folder entries.
- **Risks:** Translator metadata placeholders empty; some terminology aging vs current UI wording.

### `sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for Desktop/Folder View containment applet and desktop icon behavior.
- **Important symbols/config:** config pages (`Location`, `Icons`, `Filter`), sorting/arrangement/view mode options, previews/tooltips/selection markers, context menu actions (`Refresh`, `Empty Trash`, `Show Target`, `Properties`).
- **Dependencies surfaced by strings:** folder model/view (`foldermodel.cpp`, `viewpropertiesmenu.cpp`), QML config panes, trash and file-manager integrations.
- **Integration role:** Core translation layer for desktop icons and folder-view interactions.
- **Risks:** High surface area; untranslated modern accessibility/context text can degrade desktop usability.

### `sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for the Application Menu applet (`kicker`).
- **Important symbols/config:** favorites actions, activity scoping, display style (name/description modes), category visibility (recent/often used), search expansion, dark-mode preference, “Edit Applications…”.
- **Dependencies surfaced by strings:** applet QML (`ConfigGeneral.qml`, `DashboardRepresentation.qml`, etc.), activity manager, search plugins.
- **Integration role:** Translates launcher navigation and personalization behavior.
- **Risks:** New “New!” badges and many config strings untranslated/fuzzy; inconsistent menu UX language.

### `sources/desktop/plasma-desktop/po/nds/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for the Kickoff launcher applet.
- **Important symbols/config:** icon/label customization, app display modes, compact list style, newly-installed highlighting, sidebar position, favorites/app view mode (grid/list), power/session button grouping.
- **Dependencies surfaced by strings:** kickoff QML pages (`ConfigGeneral.qml`, `LeaveButtons.qml`, `PlacesPage.qml`), search plugin config bridge, user settings entry.
- **Integration role:** Provides localized text for one of Plasma’s primary launchers.
- **Risks:** Many new accessibility/tooltips/status strings remain untranslated, especially around configuration discoverability and “new app” badges.

