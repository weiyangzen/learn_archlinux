# Research: sources/desktop/plasma-desktop/po/ca@valencia/plasma_applet_org.kde.plasma.keyboardlayout.po

Source group: `group-011983-4f57d1e0629d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ca@valencia/kaccess.po`
- **Purpose:** Catalan (Valencian) translations for the `kaccess` accessibility daemon UI/messages (AccessX state changes, confirmations, keyboard gesture prompts).
- **Important symbols/config:** References to `kaccess.cpp` and `main.cpp`; includes modifier/lock key status messages, activation/deactivation confirmation templates (`%1..%4`), and shortcut category naming.
- **Dependencies:** KDE i18n pipeline (`kde-format`), runtime strings emitted by kaccess daemon and its shortcut registration.
- **Integration role:** User-facing localization for accessibility feedback/notifications and gesture-triggered dialogs.
- **Risks:** Placeholder/order mismatches in multi-argument strings can break meaning; inconsistent terminology across “Sticky/Slow/Bounce/Mouse keys” harms accessibility clarity.
- **Study notes:** Good file to map AccessX behavioral surface before reading `kaccess.cpp` logic.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_access.po`
- **Purpose:** Localization for the Accessibility KCM (System Settings module) and related QML pages.
- **Important symbols/config:** Covers multiple `.kcfg` schemas (`keyboard`, `bell`, `screen reader`, `zoom`, `invert`, `shakecursor`), plus `kcmaccess.cpp` errors (Orca/gsettings).
- **Dependencies:** KCM backend (`kcmaccess.cpp`), QML UI files, KWin effects, Orca integration.
- **Integration role:** Defines all visible labels/tooltips/options for accessibility configuration UX.
- **Risks:** Very broad surface; stale or inconsistent wording can mislead users about safety/assistive behaviors (e.g., shortcuts, screen reader toggles).
- **Study notes:** Central glossary source for accessibility terms; useful for consistency checks across other KCM files.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_activities.po`
- **Purpose:** Translations for Activities KCM (activity creation, editing, deletion).
- **Important symbols/config:** `activityconfig.cpp` + `ui/ActivityEditor.qml` and `ui/main.qml`; settings for tracking, power behavior, shortcuts.
- **Dependencies:** Activity Manager service and QML-based KCM UI.
- **Integration role:** Localized management of activity metadata and policy toggles.
- **Risks:** Mis-translation of destructive actions (“Delete Activity”) or privacy toggles (“Tracking file and app use”) can cause user mistakes.
- **Study notes:** Small, high-impact file for privacy/power semantics in activity workflows.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_baloofile.po`
- **Purpose:** Localization for File Search (Baloo indexer) KCM.
- **Important symbols/config:** `ui/main.qml` strings for indexing scope, hidden files, include/exclude locations, pause/resume, delete index data warning.
- **Dependencies:** Baloo indexer status/progress, KRunner/launcher integration context.
- **Integration role:** Communicates indexing trade-offs and operational controls.
- **Risks:** Warning text accuracy is critical (data deletion, rebuild time); wrong phrasing can cause accidental expensive reindexing.
- **Study notes:** Contains clear product-level explanation of Baloo consequences, useful for UX audits.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_desktoppaths.po`
- **Purpose:** Translations for Desktop Paths KCM (XDG user directories).
- **Important symbols/config:** `ui/main.qml` for Desktop/Documents/Downloads/etc. and `ui/UrlRequester.qml`.
- **Dependencies:** KDE path settings backend and file picker requester.
- **Integration role:** Localized default-folder semantics used system-wide.
- **Risks:** Terminology drift between similar folders (Public/Templates/Projects) can confuse default save/open behavior.
- **Study notes:** Straightforward mapping file; useful for validating folder naming conventions.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_device_automounter.po`
- **Purpose:** Localization for removable media automount KCM.
- **Important symbols/config:** Qt Designer UI (`DeviceAutomounterKCM.ui`) help text, `DeviceModel.cpp` state labels, UDI details.
- **Dependencies:** Solid device stack, automounter policy backend, model/view UI.
- **Integration role:** Presents per-device and global automount policy controls.
- **Risks:** Policy wording is subtle (“remembered devices”, login vs attach); mistranslation can produce security/privacy surprises.
- **Study notes:** Rich explanatory strings reveal intended automount policy model.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_gamecontroller.po`
- **Purpose:** Translations for game controller KCM (device inspection and pointer/keyboard emulation option).
- **Important symbols/config:** Device type/controller type enums in `device.cpp`, button/axis labels, `ui/main.qml` diagnostics.
- **Dependencies:** Input backend exposing controller metadata/events; QML UI.
- **Integration role:** Localized hardware introspection and behavior toggles for non-game desktop use.
- **Risks:** Brand/type naming consistency (e.g., Dualsense string appears inconsistent) can reduce trust/clarity.
- **Study notes:** Good source to enumerate supported controller classes and button taxonomy.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_kded.po`
- **Purpose:** Localization for background services (`kded6`) manager KCM.
- **Important symbols/config:** `kcmkded.cpp` start/stop/save error messages; `ui/main.qml` service filters and status notes.
- **Dependencies:** kded DBus/service manager interactions.
- **Integration role:** User-visible operational controls for startup/load-on-demand services.
- **Risks:** Error strings include `%1`; formatting mistakes can hide failure reason and hinder troubleshooting.
- **Study notes:** Useful for understanding expected failure/restart flows around kded-managed services.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_keyboard.po`
- **Purpose:** Translations for Keyboard KCM (layouts, repeat, switching, XKB options).
- **Important symbols/config:** `bindings.cpp`, `xkboptionsmodel.cpp`, `tastenbrett` preview app strings, extensive QML (`Switching.qml`, dialogs).
- **Dependencies:** XKB data/model support, shortcut infrastructure, preview geometry loader.
- **Integration role:** Localized control plane for layout behavior and keyboard ergonomics.
- **Risks:** High shortcut/option density; ambiguous wording can cause incorrect layout switching scope.
- **Study notes:** Key file for X11/Wayland layout behavior messaging and legacy shortcut references.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM.
- **Important symbols/config:** Conflict-resolution prompts in `kcm_keys.cpp`, model categories, import/export scheme dialogs, command/script management UI.
- **Dependencies:** Global accelerator daemon/service, component/action models.
- **Integration role:** Translates core shortcut editing and conflict handling UX.
- **Risks:** Conflict dialog wording must be precise; wrong text could lead to accidental reassignment.
- **Study notes:** Good anchor for studying KDE shortcut data model and custom command lifecycle.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_krunnersettings.po`
- **Purpose:** Translations for KRunner behavior settings KCM.
- **Important symbols/config:** Position, history mode, activity-scoped history clearing, plugin config link in `ui/main.qml`.
- **Dependencies:** KRunner history subsystem, activities context.
- **Integration role:** Localized controls for launcher/query UX behavior.
- **Risks:** History options can be privacy-sensitive; unclear wording may cause unexpected retention.
- **Study notes:** Small file with direct privacy/usability implications.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing/quick setup page.
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` entries (theme, single-click, animation), quick-switch UI strings.
- **Dependencies:** Global theme/look-and-feel packages, KDE globals.
- **Integration role:** First-contact UX text for high-level appearance/behavior toggles.
- **Risks:** If stale, can diverge from actual capability names and confuse onboarding.
- **Study notes:** Good summary of “headline” settings exposed to users.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_plasmasearch.po`
- **Purpose:** Translations for Plasma Search plugin management and plugin installer flows.
- **Important symbols/config:** Favorite/available plugin labels, installer confirmation/security messages, install/uninstall job errors.
- **Dependencies:** KRunner plugin infrastructure, PackageKit/script installers, archive handling.
- **Integration role:** Localized trust/security prompts around third-party plugin install.
- **Risks:** Security warning clarity is critical; weak translation raises supply-chain risk.
- **Study notes:** Contains explicit threat-model messaging worth reviewing for consistency.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_recentFiles.po`
- **Purpose:** Localization for recent files/activity history retention KCM.
- **Important symbols/config:** `kactivitymanagerd` plugin settings labels; retention presets and “forget” actions in `kcm_recentFiles.cpp`; Qt UI form labels.
- **Dependencies:** Activity Manager scoring/history plugin.
- **Integration role:** User controls for history duration and app inclusion/exclusion.
- **Risks:** Privacy-critical semantics (“Do not remember”, exclusion mode) must be unambiguous.
- **Study notes:** Useful for understanding retention policy vocabulary and purge scopes.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_smserver.po`
- **Purpose:** Translations for session management/login restore KCM.
- **Important symbols/config:** `smserversettings.kcfg` (logout confirm, login mode, excluded apps); firmware reboot-to-setup messages in QML.
- **Dependencies:** Session manager, launcher integration for “Save Session”, firmware reboot request mechanism.
- **Integration role:** Localized controls for restore behavior and firmware-entry scheduling.
- **Risks:** Distinguishing restore modes is subtle; mistranslation can cause unexpected app autostart.
- **Study notes:** Interesting crossover of session UX and low-level firmware restart options.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor and predicate builder.
- **Important symbols/config:** `ActionEditor`, predicate types (“Property Match”, conjunction/disjunction), command placeholder expansions (`%f`, `%d`, `%i`), parse errors.
- **Dependencies:** Solid hardware abstraction, desktop action generation, rule parser.
- **Integration role:** Human-readable layer for defining device-triggered custom actions.
- **Risks:** Mislabeling predicate logic can invert matching behavior; command-placeholder confusion can break actions.
- **Study notes:** Rich source for reverse-engineering Solid action rule grammar.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_splashscreen.po`
- **Purpose:** Translations for splash screen theme selection KCM.
- **Important symbols/config:** `kcm.cpp` “None” option semantics, deletion restrictions, `splashscreensettings.kcfg` keys.
- **Dependencies:** Splash theme manager and preview subsystem.
- **Integration role:** Localized theme management and safety constraints (cannot delete active/system themes).
- **Risks:** Deletion/previews failures should stay clear to avoid theme-management confusion.
- **Study notes:** Compact module; good for theme lifecycle terminology.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet KCM (display mapping, stylus/pad actions, calibration, tester).
- **Important symbols/config:** `kcmtablet.cpp` orientation/mapping enums, `inputsequence.cpp` action labels, extensive QML dialogs/tabs (`ActionDialog`, `Calibration`, `Tester`).
- **Dependencies:** Tablet input backend (stylus/pad events), display topology, calibration logic.
- **Integration role:** Exposes complex hardware mapping and action binding UX.
- **Risks:** High complexity and many action modes; unclear wording can produce unusable bindings/calibration mistakes.
- **Study notes:** One of the densest KCM translation surfaces; ideal for terminology normalization.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_touchpad.po`
- **Purpose:** Translations for touchpad KCM across Wayland/X11 backends.
- **Important symbols/config:** Backend error messages (`kwin_wayland`, `xlib`), gesture/tap/click/scroll options in `ui/main.qml`.
- **Dependencies:** Input backend selection, libinput/X11 integration, device hotplug.
- **Integration role:** Localized device tuning and runtime error reporting.
- **Risks:** Gesture/button semantics are nuanced; mistranslation can invert behavior expectations.
- **Study notes:** Good file to compare parity/wording with `kcmmouse.po`.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_touchscreen.po`
- **Purpose:** Translations for touchscreen mapping KCM.
- **Important symbols/config:** `kcmtouchscreen.cpp` “Automatic” and display mapping labels; `ui/main.qml` enable/target display controls.
- **Dependencies:** Touchscreen device enumeration and display map backend.
- **Integration role:** Simple localization for assigning touchscreen to display(s).
- **Risks:** Minimal, but device/target labels must remain clear in multi-monitor setups.
- **Study notes:** Small companion module to tablet display mapping.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcm_workspace.po`
- **Purpose:** Translations for workspace behavior KCM (tooltips/OSD/scrolling/click/drag/tablet mode).
- **Important symbols/config:** `workspaceoptions_*.kcfg` for KDE/KWin/Plasma settings; broad `ui/main.qml` behavior explanations.
- **Dependencies:** Plasma shell, KWin settings, global interaction defaults.
- **Integration role:** Central text for desktop interaction policy toggles.
- **Risks:** Behavior descriptions must be precise; ambiguous text affects core UX expectations.
- **Study notes:** Important cross-cutting file for system-wide interaction defaults.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcmkclock.po`
- **Purpose:** Translations for Date & Time KCM.
- **Important symbols/config:** `dateandtime.ui`, `dtime.cpp` help text, `main.cpp` NTP/timezone error strings.
- **Dependencies:** Privileged time-setting backend, NTP control, timezone service.
- **Integration role:** Localized date/time setup and permission-related guidance.
- **Risks:** Admin-rights explanation and failure messages must remain explicit to avoid support friction.
- **Study notes:** Includes classic long-form help text, useful for historical UX style.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcmmouse.po`
- **Purpose:** Translations for mouse KCM (device settings + extra button bindings).
- **Important symbols/config:** Backend errors, `ui/main.qml` pointer/scroll options, `ui/bindings.qml` mouse-button-to-key mapping flow.
- **Dependencies:** Pointer device backend (Wayland/X11), hotplug events, keybinding infrastructure.
- **Integration role:** Localized fine-tuning for mouse hardware and advanced button mapping.
- **Risks:** Extra-button binding prompts need precise sequencing; confusion can produce accidental mappings.
- **Study notes:** Parallel to touchpad module; good for shared terminology audits.

### `sources/desktop/plasma-desktop/po/ca@valencia/kcmqtquicksettings.po`
- **Purpose:** Translations for QtQuick rendering backend tuning KCM.
- **Important symbols/config:** UI options for `SceneGraphBackend`, render loop, GL core profile force.
- **Dependencies:** QtQuick runtime renderer configuration consumed by Plasma.
- **Integration role:** Advanced/unsafe tuning interface with explicit warning.
- **Risks:** Warning text is safety-critical; incorrect localization may understate desktop breakage risk.
- **Study notes:** Niche power-user module, low string count but high impact.

### `sources/desktop/plasma-desktop/po/ca@valencia/knetattach.po`
- **Purpose:** Translations for Network Folder Wizard (`knetattach`).
- **Important symbols/config:** Protocol-specific wizard guidance (WebDAV/SSH/FTP/SMB), connection failure messages, UI form labels.
- **Dependencies:** KIO network protocols, bookmark/remote-folder integration.
- **Integration role:** Localized guided setup for persistent remote locations.
- **Risks:** Protocol/field instructions must be exact; errors here directly block connectivity.
- **Study notes:** Good source for protocol naming consistency across KDE networking UI.

### `sources/desktop/plasma-desktop/po/ca@valencia/org.kde.plasma.emojier.po`
- **Purpose:** Translations for Emoji Selector app/applet.
- **Important symbols/config:** Category names, skin tone options, copy actions, recent/history controls, app metadata.
- **Dependencies:** Emoji data model, clipboard integration, QML category pages.
- **Integration role:** Localized emoji browsing/search/copy experience.
- **Risks:** Category naming consistency matters for discoverability; tone labels should remain clear and short.
- **Study notes:** Includes both UI controls and taxonomy labels, helpful for i18n of emoji tooling.

### `sources/desktop/plasma-desktop/po/ca@valencia/plasma-desktop-sddm-theme.po`
- **Purpose:** Translations for Plasma SDDM login theme.
- **Important symbols/config:** Login form placeholders/actions, power actions, session/keyboard layout buttons, status texts.
- **Dependencies:** SDDM QML theme runtime and authentication states.
- **Integration role:** Localized pre-session authentication and power-management UI.
- **Risks:** Login failure/status wording must be unmistakable; accessibility labels are important at lock/login boundary.
- **Study notes:** Security-adjacent UI strings; concise clarity is key.

### `sources/desktop/plasma-desktop/po/ca@valencia/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Translations for desktop containment/folder view applet configuration and context menus.
- **Important symbols/config:** Config pages (`Location/Icons/Filter`), folder model actions (trash, sort, arrange, previews), notifications.
- **Dependencies:** Folder model plugin, desktop containment QML, file operations/trash integration.
- **Integration role:** Core desktop icon/folder UX localization.
- **Risks:** Many file-operation verbs; mistranslation can cause destructive mistakes (trash/remove/restore/show target).
- **Study notes:** Large, behavior-rich file; central for desktop icon view semantics.

### `sources/desktop/plasma-desktop/po/ca@valencia/plasma_applet_org.kde.panel.po`
- **Purpose:** Translations for panel containment editing overlay.
- **Important symbols/config:** Widget context actions (`Remove`, `Configure`, `Show Alternatives`), spacer width/flexible size, add-widgets entry.
- **Dependencies:** Plasma panel edit mode and widget management UI.
- **Integration role:** Localized in-place panel customization controls.
- **Risks:** Small scope; action labels still impact accidental widget removal risk.
- **Study notes:** Compact file; mostly edit-mode affordance strings.

### `sources/desktop/plasma-desktop/po/ca@valencia/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Translations for keyboard layout indicator applet configuration.
- **Important symbols/config:** Display style options, fallback “No flag available,” link to keyboard KCM.
- **Dependencies:** Keyboard layout service and applet config UI.
- **Integration role:** Localized tray/panel layout indicator preferences.
- **Risks:** Minimal; short labels should stay compact due to tight UI space.
- **Study notes:** Good example of applet-to-KCM handoff text.

### `sources/desktop/plasma-desktop/po/ca@valencia/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Translations for Kicker application launcher applet.
- **Important symbols/config:** Favorites/activity actions (`tools.js`), config options (sorting, categories, search, dark mode), “New!” badges, menu representation states.
- **Dependencies:** App launcher models, activity system, search backends, menu editing tool.
- **Integration role:** Localized primary app-launch/navigation UX.
- **Risks:** Very visible module; wording affects discoverability and onboarding behavior.
- **Study notes:** Combines config, runtime interaction, and badge/status text; high UX impact.



