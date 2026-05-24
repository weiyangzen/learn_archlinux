# Research: sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.plasma.keyboardlayout.po

Source group: `group-012131-7eb209a757cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ja/kaccess.po`
- **Purpose:** Japanese localization for the `kaccess` accessibility helper (AccessX notifications, gesture confirmations, modifier/lock key state prompts).
- **Important symbols/config:** Strings tied to `kaccess.cpp` and `main.cpp`; many `%1..%4` placeholder confirmation templates and key-state announcements.
- **Dependencies:** KDE i18n runtime, `kaccess` backend logic, notification/dialog subsystems.
- **Integration role:** User-facing text for enabling/disabling Slow/Bounce/Sticky/Mouse keys and screen reader shortcut category.
- **Risks:** Placeholder-heavy sentences are error-prone; quote punctuation and list formatting must stay consistent across 1–4 item variants.
- **Study notes:** Mostly complete and recent; good reference for AccessX message flow and branching prompts.

### `sources/desktop/plasma-desktop/po/ja/kcm_access.po`
- **Purpose:** Localization for Accessibility KCM (keyboard filters, bell, screen reader, zoom/magnifier, invert, shake pointer, colorblindness correction).
- **Important symbols/config:** Multiple `.kcfg` domains (`keyboard`, `bell`, `plugins`, `screenreader`) and many QML pages under `ui/`.
- **Dependencies:** KWin effects, Orca (`gsettings`, `orca --setup`), notifications KCM, Wayland-specific zoom gesture support.
- **Integration role:** Defines all labels/help text for accessibility configuration UX.
- **Risks:** Several `#, fuzzy` markers indicate potentially stale/inexact translations; terminology drift (`Shake Cursor` vs `Shake Pointer`).
- **Study notes:** Strong map of feature surface area; use as index to related backend modules and capabilities by page name.

### `sources/desktop/plasma-desktop/po/ja/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activities and per-activity behavior flags).
- **Important symbols/config:** `ActivityEditor.qml`, `main.qml`, `activityconfig.cpp`; includes activity privacy/power behavior toggles.
- **Dependencies:** Activity Manager service and activity switching shortcuts.
- **Integration role:** Text for activity lifecycle dialogs and editor fields.
- **Risks:** `Activity Manager` in `activityconfig.cpp` has empty `msgstr` (untranslated).
- **Study notes:** Compact module; easy starting point for activity-related UX and policy options.

### `sources/desktop/plasma-desktop/po/ja/kcm_baloofile.po`
- **Purpose:** Localization for file indexing KCM (Baloo) controls.
- **Important symbols/config:** Index mode radios, include/exclude locations, pause/resume/delete index data actions, progress/status text.
- **Dependencies:** Baloo indexer service, KRunner/launcher search integration.
- **Integration role:** Explains index tradeoffs and destructive reset flow.
- **Risks:** Critical warnings must remain semantically precise (disable search impacts, reindex cost).
- **Study notes:** Good source to understand indexing UX decisions (scope, hidden files, location table).

### `sources/desktop/plasma-desktop/po/ja/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user folders KCM (Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** Path fields and per-folder tooltip explanations; reusable `UrlRequester.qml`.
- **Dependencies:** XDG user dirs conventions and file dialogs.
- **Integration role:** Names/descriptions for default file operation destinations across Plasma apps.
- **Risks:** Mislabeling folder semantics can cause user confusion and misplaced files.
- **Study notes:** Straightforward string set; useful glossary for folder naming consistency.

### `sources/desktop/plasma-desktop/po/ja/kcm_device_automounter.po`
- **Purpose:** Localization for removable device automount policy KCM.
- **Important symbols/config:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp` states (`On Login`, `On Attach`, known/unknown/attached/disconnected).
- **Dependencies:** Solid hardware stack and automount daemon behavior.
- **Integration role:** Explains remembered-device logic and per-device overrides.
- **Risks:** File is older (2022 revision) with `fuzzy` text; may lag recent behavior wording.
- **Study notes:** Useful for understanding “known device” policy semantics and forget-device workflow.

### `sources/desktop/plasma-desktop/po/ja/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller KCM (device info, live button/axis status, pointer/keyboard emulation toggle).
- **Important symbols/config:** `device.cpp` enums for controller/device/connection/button labels; `ui/main.qml` diagnostics.
- **Dependencies:** Input stack exposing controller metadata/events.
- **Integration role:** User-readable decoding of controller capabilities and test telemetry.
- **Risks:** At least one mistranslation appears (`Left shoulder button` rendered as right stick text).
- **Study notes:** Good enumeration inventory for controller abstraction model.

### `sources/desktop/plasma-desktop/po/ja/kcm_kded.po`
- **Purpose:** Localization for background service manager KCM (`kded6` service toggles/start-stop).
- **Important symbols/config:** Error handling in `kcmkded.cpp`, status/info messages in `ui/main.qml`.
- **Dependencies:** KDE Service Manager (`kded6`) and service metadata.
- **Integration role:** Communicates runtime state and startup/load-on-demand policy.
- **Risks:** Some entries remain untranslated (bug-report prompt, start/stop action labels); several `fuzzy` flags.
- **Study notes:** Good place to trace service control UX and failure paths.

### `sources/desktop/plasma-desktop/po/ja/kcm_keyboard.po`
- **Purpose:** Localization for keyboard KCM (layouts, repeat, shortcuts, switching behavior, preview).
- **Important symbols/config:** `bindings.cpp`, `xkboptionsmodel.cpp`, `ui/main.qml`, `ui/Switching.qml`, phone variant UI.
- **Dependencies:** XKB data/model support, global shortcuts infrastructure, preview tool (`tastenbrett`).
- **Integration role:** Central UI text for layout management and key behavior tuning.
- **Risks:** Multiple untranslated new strings (`Reset`, accessibility descriptions) and `fuzzy` entries.
- **Study notes:** Rich reference for layout-switching scope semantics and legacy X11 shortcut messaging.

### `sources/desktop/plasma-desktop/po/ja/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (apps/commands/services/common actions, import/export schemes).
- **Important symbols/config:** Conflict-resolution dialog templates, export/import flow strings, shortcut delegate labels.
- **Dependencies:** Global shortcuts daemon/service, KGlobalAccel model, command/script file picker.
- **Integration role:** User-facing layer for assigning and resolving shortcut mappings.
- **Risks:** Translator identity placeholders are empty; some phrasing awkward (“Export %1” mixed language).
- **Study notes:** Strong map of data model sections and conflict UX; useful for shortcut migration tooling.

### `sources/desktop/plasma-desktop/po/ja/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior KCM (screen position, history mode, clear history scope).
- **Important symbols/config:** History mode radios (`Disabled`/`suggestions`/`auto-complete`), per-activity clear actions.
- **Dependencies:** KRunner and activity context.
- **Integration role:** Controls launcher interaction model and privacy behavior.
- **Risks:** Limited scope but behavior-sensitive labels; accidental nuance loss affects discoverability.
- **Study notes:** Small, clean module; pairs with `kcm_plasmasearch.po`.

### `sources/desktop/plasma-desktop/po/ja/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing page quick controls (theme, animation speed, click behavior).
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` entries for look-and-feel, single-click, animation factor.
- **Dependencies:** Global theme packages and KDE globals.
- **Integration role:** First-touch UX for common appearance/behavior toggles and links to deeper KCMs.
- **Risks:** Some strings still untranslated (`automaticLookAndFeel`, “Change global theme”, “Global theme”).
- **Study notes:** Useful for understanding simplified entry-point settings vs advanced modules.

### `sources/desktop/plasma-desktop/po/ja/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management (favorites/available plugins and plugin installation UX).
- **Important symbols/config:** Plugin installer job messages (`PackageKit`, script confirmation, RPM/Zypper paths).
- **Dependencies:** KRunner plugin system, PackageKit or script-based installers, filesystem operations.
- **Integration role:** Governs enabling/prioritizing search providers and safe install/uninstall prompts.
- **Risks:** Security-critical warning text must remain exact; mistranslation can reduce user caution.
- **Study notes:** Excellent source for trust model and installation path branching.

### `sources/desktop/plasma-desktop/po/ja/kcm_recentFiles.po`
- **Purpose:** Localization for activity/recent files retention settings and quick history-forget actions.
- **Important symbols/config:** `kactivitymanagerd_plugins_settings.kcfg`, retention units/month formatting, clear-history options.
- **Dependencies:** Activity Manager scoring/history plugin.
- **Integration role:** Privacy and personalization retention policy UI.
- **Risks:** Time-range wording must be unambiguous; localization spacing around “For ” is unusual but intentional in assembly.
- **Study notes:** Useful for retention-policy terminology and UI action granularity.

### `sources/desktop/plasma-desktop/po/ja/kcm_smserver.po`
- **Purpose:** Localization for session management/logout behavior and firmware reboot option.
- **Important symbols/config:** `smserversettings.kcfg` (`confirmLogout`, `loginMode`, `excludeApps`) and QML session restore options.
- **Dependencies:** Session manager, launcher integration (“Save Session”), firmware reboot support.
- **Integration role:** Controls startup restore strategy and shutdown/firmware UX.
- **Risks:** Field `Ignored applications` expects precise format guidance; malformed examples could break filtering.
- **Study notes:** Good overview of session persistence modes and user education text.

### `sources/desktop/plasma-desktop/po/ja/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (predicate-based action rules).
- **Important symbols/config:** `ActionEditor`/`PredicateItem`/`SolidActions` strings for condition grammar and command placeholders (`%f`, `%d`, `%i`).
- **Dependencies:** Solid device interfaces and desktop action metadata.
- **Integration role:** Enables user-defined actions bound to hardware/property predicates.
- **Risks:** Very old translation (2010) with `fuzzy` entries; high risk of stale vocabulary versus modern UI.
- **Study notes:** Key file for understanding rule expression model and validation errors.

### `sources/desktop/plasma-desktop/po/ja/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection KCM.
- **Important symbols/config:** `splashscreensettings.kcfg` (`theme`), preview/remove/get-new actions.
- **Dependencies:** KSplash theme discovery and installer flow.
- **Integration role:** Startup branding/theme UX strings.
- **Risks:** One English source string remains untranslated (“For future use”); minor but visible.
- **Study notes:** Small module; clear mapping of removable vs system/active theme constraints.

### `sources/desktop/plasma-desktop/po/ja/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet KCM (mapping, stylus/pad buttons, calibration, tester).
- **Important symbols/config:** `kcmtablet.cpp` orientation/mapping enums, `inputsequence.cpp` action labels, extensive QML tabs/dialogs.
- **Dependencies:** Tablet input backend, display mapping, calibration pipeline, app-specific forwarding behavior.
- **Integration role:** Full device configuration UX from low-level action mapping to diagnostics.
- **Risks:** Many new strings still empty/untranslated (`Scroll wheel`, mode/tooltips, calibration guidance); several `fuzzy` entries.
- **Study notes:** High-complexity domain; useful for event semantics (`V120`, pressure/tilt) and action taxonomy.

### `sources/desktop/plasma-desktop/po/ja/kcm_touchpad.po`
- **Purpose:** Localization for touchpad KCM (enablement, acceleration, scrolling, tapping, click methods).
- **Important symbols/config:** Wayland/X11 backend error messages, rich QML options for gestures/click mapping.
- **Dependencies:** KWin Wayland backend or Xlib backend, pointer device discovery.
- **Integration role:** Device behavior tuning and troubleshooting surface.
- **Risks:** Some strings changed from “touchpad” to generic “pointer device”; consistency issues can confuse users.
- **Study notes:** Strong reference for modern click/gesture policy combinations and explanatory tooltips.

### `sources/desktop/plasma-desktop/po/ja/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen KCM (device enablement and target display mapping).
- **Important symbols/config:** `kcmtouchscreen.cpp` automatic target display label and model geometry format.
- **Dependencies:** Touchscreen device enumeration and multi-display mapping.
- **Integration role:** Minimal control plane for touchscreen routing.
- **Risks:** Contains `fuzzy` entries; older revision may miss later UX conventions.
- **Study notes:** Lightweight but useful for display-target terminology consistency.

### `sources/desktop/plasma-desktop/po/ja/kcm_workspace.po`
- **Purpose:** Localization for workspace-wide behavior options (tooltips/OSD, scrolling, click mode, drag/drop, tablet mode).
- **Important symbols/config:** Multiple `.kcfg` files (`kdeglobals`, `kwinsettings`, `plasmasettings`) and restart requirement message for middle-click paste.
- **Dependencies:** Plasma shell, KWin settings, app-level adherence to global hints.
- **Integration role:** Cross-cutting behavior defaults affecting many components.
- **Risks:** Must keep nuanced behavioral contrasts clear (select vs open, drag policy, tablet auto/always/never).
- **Study notes:** Good master file for global interaction policy language.

### `sources/desktop/plasma-desktop/po/ja/kcmkclock.po`
- **Purpose:** Localization for date/time KCM (manual time/date, timezone, automatic/NTP setup messages).
- **Important symbols/config:** `dateandtime.ui`, `dtime.cpp`, `main.cpp` error states for NTP/timezone set.
- **Dependencies:** System privilege elevation and time services.
- **Integration role:** System-level clock/timezone user messaging.
- **Risks:** Old translation (2022) with modern POT date; potential mismatch with current privilege/NTP flows.
- **Study notes:** Includes long explanatory/help strings valuable for permission model understanding.

### `sources/desktop/plasma-desktop/po/ja/kcmmouse.po`
- **Purpose:** Localization for mouse KCM (device enablement, buttons, acceleration, scroll behavior, extra button bindings).
- **Important symbols/config:** Backend/device error strings, `bindings.qml` keybinding workflow, main pointer settings.
- **Dependencies:** Pointer backend integration, extra button mapping service.
- **Integration role:** Primary UI text for non-touchpad pointer devices.
- **Risks:** Must align with touchpad terminology where shared; mistranslating acceleration semantics can invert meaning.
- **Study notes:** Complements `kcm_touchpad.po`; helpful for shared pointer option phrasing consistency.

### `sources/desktop/plasma-desktop/po/ja/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced QtQuick rendering backend settings used by Plasma.
- **Important symbols/config:** `SceneGraphBackend`, `RenderLoop`, `ForceGlCoreProfile` and warning banner text.
- **Dependencies:** Qt Quick scene graph backend capabilities (`Automatic/OpenGL/Software/Vulkan`).
- **Integration role:** Expert-only rendering override UI.
- **Risks:** Nearly all strings untranslated; warning is critical because settings can destabilize desktop.
- **Study notes:** High-value technical module despite small size; merits translation refresh first.

### `sources/desktop/plasma-desktop/po/ja/knetattach.po`
- **Purpose:** Localization for network folder wizard (WebDAV/SSH/FTP/SMB shortcut creation/connect).
- **Important symbols/config:** Wizard pages in `knetattach.ui`, protocol-specific helper text, save/connect actions.
- **Dependencies:** KIO protocol handlers and network auth/connectivity.
- **Integration role:** Guided creation of remote location bookmarks/connections.
- **Risks:** Very old translation (2006); high chance of outdated UI tone and missing modern terminology.
- **Study notes:** Good protocol-UX map; verify current protocol labels and security wording.

### `sources/desktop/plasma-desktop/po/ja/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector applet/application.
- **Important symbols/config:** Search/history actions, skin tone menu/variant dialog, copy actions, category names.
- **Dependencies:** Emoji dataset/categorization and clipboard integration.
- **Integration role:** Emoji browsing, filtering, and insertion UX text.
- **Risks:** Many untranslated new strings (skin tones, category names, copy actions); visible incompleteness.
- **Study notes:** Strong candidate for translation QA due to rapid upstream emoji/category evolution.

### `sources/desktop/plasma-desktop/po/ja/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme UI.
- **Important symbols/config:** Login placeholders/buttons, power actions, session/keyboard layout selectors, status messages.
- **Dependencies:** SDDM greeter and session/power backends.
- **Integration role:** Authentication and session selection user-facing text at login screen.
- **Risks:** Login-critical text should be short and unambiguous; currently mostly complete.
- **Study notes:** Useful for consistent terminology across lock/login surfaces.

### `sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for Desktop containment/folder view applet configuration and context menus.
- **Important symbols/config:** Config pages (`Location/Icons/Filter`), folder model actions, sort/view options, desktop warnings.
- **Dependencies:** Folder model, KIO file operations, preview plugins, desktop containment shell.
- **Integration role:** Core desktop icon/folder behavior and menu text.
- **Risks:** Large and behavior-rich; some new warnings/notifications may be hard to localize precisely (link target not found).
- **Study notes:** Excellent reference for desktop file-management UX and menu taxonomy.

### `sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel containment editing overlay.
- **Important symbols/config:** Remove/configure/alternatives actions, spacer width/flexible size labels, add widgets entry.
- **Dependencies:** Plasma panel edit mode and widget explorer.
- **Integration role:** Inline panel customization affordances.
- **Risks:** Small file but high-frequency interactions; labels must stay concise.
- **Study notes:** Minimal surface area; easy maintenance target.

### `sources/desktop/plasma-desktop/po/ja/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout applet configuration.
- **Important symbols/config:** Display style selection, layout configuration button linking to `kcm_keyboard`.
- **Dependencies:** Keyboard layout indicator applet + keyboard KCM integration.
- **Integration role:** Applet-level presentation/settings bridge.
- **Risks:** Some entries remain untranslated (`No flag available`) and marked `fuzzy`.
- **Study notes:** Small but important for tray accessibility and discoverability of layout config.

