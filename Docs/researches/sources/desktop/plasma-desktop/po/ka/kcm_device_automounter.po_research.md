# Research: sources/desktop/plasma-desktop/po/ka/kcm_device_automounter.po

Source group: `group-012133-bf0dbfa88abe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ka/kaccess.po`
- **Purpose**: Georgian localization for the `kaccess` accessibility daemon/UI messaging (AccessX keyboard features, modifier state announcements, confirmation dialogs).
- **Important symbols/config**: Strings tied to `kaccess.cpp` and `main.cpp` (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`, toggle/activate/deactivate prompts, “Toggle Screen Reader On and Off”).
- **Dependencies (inferred)**: KDE i18n pipeline (`kde-format`), AccessX feature stack, notification/dialog systems.
- **Integration role**: Runtime user-facing text for accessibility state transitions and gesture-triggered configuration prompts.
- **Risks**: Older `PO-Revision-Date` (2022) vs newer POT date (2026) suggests possible untranslated/new strings or terminology drift.
- **Study notes**: Good map of AccessX interaction model and modifier/lock key feedback flows.

### `sources/desktop/plasma-desktop/po/ka/kcm_access.po`
- **Purpose**: Georgian translations for Accessibility KCM (System Settings module).
- **Important symbols/config**: Numerous `.kcfg` labels (keyboard, bell, screen reader, colorblindness, invert, zoom, shake pointer), QML pages (`ActivationShortcuts.qml`, `Bell.qml`, `KeyboardFilters.qml`, etc.), Orca integration errors.
- **Dependencies (inferred)**: KCM + QML UI, KWin effects toggles, Orca (`gsettings`, `orca --setup`), notifications KCM linkage.
- **Integration role**: Localized UX across the full accessibility settings surface.
- **Risks**: Very broad scope; inconsistent/awkward terms in some strings can degrade accessibility comprehension.
- **Study notes**: Central reference for how KDE partitions accessibility features into subpages and per-feature settings.

### `sources/desktop/plasma-desktop/po/ka/kcm_activities.po`
- **Purpose**: Georgian localization for Activities KCM/editor.
- **Important symbols/config**: `ActivityEditor.qml`, `main.qml` (create/edit/delete activity, tracking/privacy-like toggles, power behavior allowances, switch shortcut).
- **Dependencies (inferred)**: Activity Manager backend, QML KCM shell.
- **Integration role**: Text layer for activity lifecycle and per-activity behavior controls.
- **Risks**: Some legacy/obsolete translations remain in commented entries, which can confuse maintenance if reused.
- **Study notes**: Useful for understanding user-facing activity concepts and permissions per activity.

### `sources/desktop/plasma-desktop/po/ka/kcm_baloofile.po`
- **Purpose**: Georgian strings for file indexing/search KCM (Baloo-facing UI).
- **Important symbols/config**: Indexer pause/resume, delete index data warning, scope modes (`Nothing`, `File names only`, `File names and contents`), include/exclude locations.
- **Dependencies (inferred)**: Baloo indexer, KRunner/launcher search consumers.
- **Integration role**: Communicates indexing policy and operational state/progress.
- **Risks**: Misinterpretation of destructive action (“Delete Index Data”) could lead to unexpected reindex cost.
- **Study notes**: Captures the practical contract between indexing settings and search features.

### `sources/desktop/plasma-desktop/po/ka/kcm_desktoppaths.po`
- **Purpose**: Georgian localization for standard user directories paths KCM.
- **Important symbols/config**: Path fields for Desktop, Documents, Downloads, Videos, Pictures, Music, Public, Templates, Projects; `UrlRequester` action.
- **Dependencies (inferred)**: XDG user-dir semantics + KDE file dialogs/path APIs.
- **Integration role**: Localizes default-folder behavior explanations used across many apps.
- **Risks**: Terminology accuracy matters; mistranslation can cause users to set wrong storage locations.
- **Study notes**: Quick index of all user-facing “default directory” concepts in Plasma settings.

### `sources/desktop/plasma-desktop/po/ka/kcm_device_automounter.po`
- **Purpose**: Georgian translation for device automount KCM.
- **Important symbols/config**: `DeviceAutomounterKCM.ui` help texts, options for login/attach automount behavior, unknown-device policy, “Forget Device”.
- **Dependencies (inferred)**: Solid hardware device model (`DeviceModel.cpp`), removable media handling.
- **Integration role**: Explains automount policy logic and per-device overrides.
- **Risks**: Policy wording is nuanced; mistranslation can create incorrect trust/security expectations.
- **Study notes**: Good source for “remembered device” behavior and attach/login automount distinctions.

### `sources/desktop/plasma-desktop/po/ka/kcm_gamecontroller.po`
- **Purpose**: Georgian localization for game controller settings/test KCM.
- **Important symbols/config**: Device/controller type labels (`XBox`, `DualShock`, `DualSense`, Joy-Cons), button/axis status, “Allow using as pointer and keyboard”.
- **Dependencies (inferred)**: Controller input stack, UI models (`axesmodel`, `buttonmodel`, `devicemodel`).
- **Integration role**: User-facing diagnostics and behavior toggles for controller integration in Plasma/non-game apps.
- **Risks**: Hardware-specific labels need precision; wrong labels can mislead troubleshooting.
- **Study notes**: Useful taxonomy of controller classes and control elements exposed by the module.

### `sources/desktop/plasma-desktop/po/ka/kcm_kded.po`
- **Purpose**: Georgian strings for background services manager KCM (`kded6` services).
- **Important symbols/config**: Start/stop error messages, startup autoload toggles, running/not-running filters, status notices.
- **Dependencies (inferred)**: `kded6` service manager, service metadata model.
- **Integration role**: Localization for service lifecycle control UX and failure feedback.
- **Risks**: Error wording quality is critical for support/debuggability.
- **Study notes**: Reflects distinction between startup services and load-on-demand services in Plasma.

### `sources/desktop/plasma-desktop/po/ka/kcm_keyboard.po`
- **Purpose**: Georgian localization for keyboard model/layout/repeat/switching KCM.
- **Important symbols/config**: Layout switching actions (`bindings.cpp`), key repeat controls, layout list management, switching policy (`All windows`, `Application`, `Window`), legacy X11 shortcuts notes.
- **Dependencies (inferred)**: XKB models/options, global shortcut subsystem, QML pages (`Switching.qml`, dialogs).
- **Integration role**: Primary localized interface for keyboard behavior and multi-layout workflows.
- **Risks**: Complex terminology + Wayland/X11 distinctions can confuse users if translated loosely.
- **Study notes**: Strong reference for current keyboard UX architecture, including “spare layouts” concept.

### `sources/desktop/plasma-desktop/po/ka/kcm_keys.po`
- **Purpose**: Georgian translation for global shortcuts KCM.
- **Important symbols/config**: Category models (`Applications`, `Commands`, `System Services`, `Common Actions`), conflict resolution dialogs, import/export `.kksrc`, add command/script flow.
- **Dependencies (inferred)**: Global shortcuts daemon/service, command action models, file dialog import/export.
- **Integration role**: Localizes end-user management of shortcut schemes and conflict handling.
- **Risks**: Conflict prompt clarity is high impact; poor translation may cause unintended shortcut reassignment.
- **Study notes**: Canonical source for shortcut management workflows and terminology.

### `sources/desktop/plasma-desktop/po/ka/kcm_krunnersettings.po`
- **Purpose**: Georgian localization for KRunner behavior/settings page.
- **Important symbols/config**: Position (`Top`/`Center`), history mode (`Disabled`, suggestions, auto-complete), per-activity history clear options, plugin config entrypoint.
- **Dependencies (inferred)**: KRunner history + activity integration + plugin system.
- **Integration role**: Text for launcher interaction behavior and privacy/history controls.
- **Risks**: Ambiguity between suggestion vs auto-complete modes can affect user expectations.
- **Study notes**: Compact but useful map of configurable KRunner behavior axes.

### `sources/desktop/plasma-desktop/po/ka/kcm_landingpage.po`
- **Purpose**: Georgian localization for System Settings landing/home page KCM.
- **Important symbols/config**: `landingpage_kdeglobalssettings.kcfg` entries (color scheme, single click mode, auto look-and-feel switching, animation speed), theme quick switch UI.
- **Dependencies (inferred)**: KDE globals config, look-and-feel packages, appearance/behavior sub-KCM links.
- **Integration role**: First-touch settings UX for common appearance and interaction preferences.
- **Risks**: Small text shifts can change behavior understanding (single vs double click semantics).
- **Study notes**: Useful for identifying top-level “quick settings” prioritized by Plasma.

### `sources/desktop/plasma-desktop/po/ka/kcm_plasmasearch.po`
- **Purpose**: Georgian translations for Plasma Search plugins KCM + plugin installer messages.
- **Important symbols/config**: Favorite vs available plugins, configure KRunner, GHNS-like “Get New Plugins…”, installer/uninstaller risk confirmations, script/package backend failure messages.
- **Dependencies (inferred)**: KRunner plugins, plugin installer jobs (script/PackageKit/RPM paths), terminal execution.
- **Integration role**: Localized plugin enablement/prioritization and security-warning workflows.
- **Risks**: Security/risk dialogs must be precise; mistranslation can increase unsafe installs.
- **Study notes**: Strong source for plugin lifecycle UX and trust model language.

### `sources/desktop/plasma-desktop/po/ka/kcm_recentFiles.po`
- **Purpose**: Georgian localization for recent files/activity history retention KCM.
- **Important symbols/config**: History retention durations (“Forever”, month units), selective forgetting windows, allow/block application lists from `kactivitymanagerd` plugin settings.
- **Dependencies (inferred)**: Activity Manager scoring/resources plugin configuration.
- **Integration role**: Privacy/history retention interface across applications.
- **Risks**: Older revision date (2024) relative to repo timeframe may miss newer strings.
- **Study notes**: Good for understanding retention policy vocabulary and app scoping options.

### `sources/desktop/plasma-desktop/po/ka/kcm_smserver.po`
- **Purpose**: Georgian translations for session management KCM.
- **Important symbols/config**: `smserversettings.kcfg` (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), session restore modes, firmware/UEFI reboot-into-setup controls.
- **Dependencies (inferred)**: Session manager backend, shutdown/restart flow, firmware setup request mechanism.
- **Integration role**: User-facing controls for login restore behavior and logout confirmation.
- **Risks**: Wording around restore mode and ignored apps directly affects startup behavior predictability.
- **Study notes**: Shows modern split between session restore policy and firmware reboot option.

### `sources/desktop/plasma-desktop/po/ka/kcm_solid_actions.po`
- **Purpose**: Georgian localization for Solid device actions editor.
- **Important symbols/config**: Action editor fields (name/icon/command/conditions), predicate tree semantics (match/conjunction/disjunction/device interface), command placeholders (`%f`, `%d`, `%i`), add/edit/remove flows.
- **Dependencies (inferred)**: Solid `DeviceInterface` classes, desktop action metadata generation.
- **Integration role**: Localization for rule-based action automation on device events.
- **Risks**: Predicate/condition wording complexity can cause invalid rules or unsafe command assumptions.
- **Study notes**: Valuable for understanding Solid predicate language and command templating.

### `sources/desktop/plasma-desktop/po/ka/kcm_splashscreen.po`
- **Purpose**: Georgian strings for splash screen theme KCM.
- **Important symbols/config**: Current theme name, “None” mode (disable splash), preview/remove actions, cannot-remove constraints (active/system-installed themes).
- **Dependencies (inferred)**: Splash theme manager, preview runtime.
- **Integration role**: Localized selection and lifecycle management of startup splash themes.
- **Risks**: Delete constraints must be clear to avoid perceived bug (“cannot delete active/system theme”).
- **Study notes**: Minimal module; clean example of theme chooser UX text patterns.

### `sources/desktop/plasma-desktop/po/ka/kcm_tablet.po`
- **Purpose**: Georgian localization for drawing tablet KCM (display mapping, stylus, pad, calibration, tester).
- **Important symbols/config**: Mapping/orientation modes (`Stretch and Fill`, `Keep Aspect Ratio and Fit`, `Map to Portion`), stylus modes (`Pen` vs `Mouse`), pressure curve/range, button/ring/dial action assignment, calibration workflow and tester event logs.
- **Dependencies (inferred)**: Tablet input backend, multi-screen mapping logic, per-device capabilities, QML configuration dialogs.
- **Integration role**: Full UX text for tablet hardware configuration and diagnostics.
- **Risks**: Highly technical settings; translation precision affects usability and calibration correctness.
- **Study notes**: Rich reference for tablet feature model and per-control action abstraction.

