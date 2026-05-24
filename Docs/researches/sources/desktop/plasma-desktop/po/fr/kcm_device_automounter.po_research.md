# Research: sources/desktop/plasma-desktop/po/fr/kcm_device_automounter.po

Source group: `group-012054-a88e0c93643d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/fr/kaccess.po`
- **Purpose:** French localization for `kaccess` runtime accessibility prompts (Sticky/Slow/Bounce/Mouse keys), modifier/lock-key state messages, and confirmation dialogs.
- **Important symbols/config:** References `kaccess.cpp` and `main.cpp`; many `%1..%4` placeholders in activation/deactivation questions; includes shortcut category strings (`Accessibility`, screen reader toggle).
- **Dependencies:** KDE i18n system (`kde-format`), `kaccess` executable logic, AccessX feature set, notification/dialog flows.
- **Integration role:** Supplies user-facing runtime text for gesture-triggered accessibility changes and confirmations in Plasma session.
- **Risks / study notes:** High placeholder sensitivity; terminology consistency matters (`AltGraph`, `Meta`, lock keys). Contains obsolete/fuzzy historical entries that should not leak into active UI.

### `sources/desktop/plasma-desktop/po/fr/kcm_access.po`
- **Purpose:** French localization for the Accessibility KCM UI (QML + KCFG labels + backend errors).
- **Important symbols/config:** KCFG entries for keyboard gestures, bell, sticky/slow/bounce keys, mouse keys, screen reader, invert/zoom/shake cursor/colorblindness plugins.
- **Dependencies:** `kcmaccess.cpp`, multiple `ui/*.qml`, KWin effects, Orca integration (`gsettings`, `orca --setup`), Wayland/X11 capability differences.
- **Integration role:** Covers nearly all accessibility settings pages in System Settings and ties labels/tooltips to backend options.
- **Risks / study notes:** Large surface area; plural/suffix correctness (`ms`, `min`, `%1`) is critical. Watch for terminology drift across pages (`touches non répétées` vs “bounce keys”).

### `sources/desktop/plasma-desktop/po/fr/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activity and per-activity behavior options).
- **Important symbols/config:** `ActivityEditor.qml`, `main.qml`; strings for tracking, power behavior, switching shortcut.
- **Dependencies:** Activity Manager backend (`activityconfig.cpp`) and QML dialogs.
- **Integration role:** User-facing text for activity lifecycle and policy toggles.
- **Risks / study notes:** Privacy/power wording must stay precise; deletion confirmation string uses `%1` activity name.

### `sources/desktop/plasma-desktop/po/fr/kcm_baloofile.po`
- **Purpose:** Localization for File Search/Baloo indexing settings.
- **Important symbols/config:** Indexing mode options (none, names only, names+content), hidden files toggle, include/exclude locations, pause/resume indexer, delete index data warning with `%1`.
- **Dependencies:** Baloo indexer state, KRunner/launcher integration text.
- **Integration role:** Explains indexer impact and controls in System Settings.
- **Risks / study notes:** Warning text is high-impact (data deletion/rebuild). Keep status terms consistent (`Indexed`/`Not indexed`).

### `sources/desktop/plasma-desktop/po/fr/kcm_desktoppaths.po`
- **Purpose:** Localization for Desktop Paths KCM (XDG user directories).
- **Important symbols/config:** Folder labels for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects; URL requester action.
- **Dependencies:** QML path editor and underlying user-dir configuration.
- **Integration role:** Text for managing default filesystem locations used by apps.
- **Risks / study notes:** Clear distinctions between “open/save by default” and “public sharing” semantics are important.

### `sources/desktop/plasma-desktop/po/fr/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount policy module.
- **Important symbols/config:** UI strings for global automount behavior, “forget device,” per-device overrides (`On Login`, `On Attach`), remembered/unknown device behavior.
- **Dependencies:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`, Solid device identification (`UDI`).
- **Integration role:** Controls automount UX and explanatory help for storage attach/login flows.
- **Risks / study notes:** Potential translation polarity confusion around “unknown devices” option text; verify semantics against checkbox behavior.

### `sources/desktop/plasma-desktop/po/fr/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller settings/testing KCM.
- **Important symbols/config:** Device/controller type enums, connection type (USB/Bluetooth), button/axis labels, “allow as pointer and keyboard” toggle.
- **Dependencies:** Device model classes (`device.cpp`, `buttonmodel.cpp`, `axesmodel.cpp`) and QML UI.
- **Integration role:** Provides readable hardware state and mapping labels for non-game use in Plasma.
- **Risks / study notes:** Hardware nomenclature should remain standardized; some translated Joy-Con strings read like imperative “Basculer…” and may merit review.

### `sources/desktop/plasma-desktop/po/fr/kcm_kded.po`
- **Purpose:** Localization for background services manager (`kded6`) KCM.
- **Important symbols/config:** Start/stop failure messages, autosave-notification error, filters (`All/Running/Not Running`), startup vs load-on-demand sections.
- **Dependencies:** `kcmkded.cpp`, `ui/main.qml`, kded daemon availability/state.
- **Integration role:** UI for toggling service autoload and runtime state with diagnostics.
- **Risks / study notes:** Error strings are operator-facing; typo-level quality matters for trust (some French phrasing appears rough).

### `sources/desktop/plasma-desktop/po/fr/kcm_keyboard.po`
- **Purpose:** Localization for keyboard hardware/layout/repeat/switching configuration and preview tooling.
- **Important symbols/config:** Keyboard model/layout management, NumLock startup policy, repeat delay/rate, layout switching scopes, OSD toggle, legacy X11 shortcuts, spare layouts.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `ui/*.qml`, `tastenbrett` preview app.
- **Integration role:** Core international keyboard UX in Plasma settings.
- **Risks / study notes:** Dense settings with many accessibility labels and units; maintain consistency for “layout/variant/model” terms and shortcut wording.

### `sources/desktop/plasma-desktop/po/fr/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (applications, commands, services, common actions).
- **Important symbols/config:** Conflict resolution dialogs, import/export scheme workflow (`*.kksrc`), custom command editor, default vs custom shortcuts.
- **Dependencies:** `globalaccel` daemon/service, model classes (`basemodel`, `globalaccelmodel`, `standardshortcutsmodel`), QML delegates.
- **Integration role:** Central text layer for editing and distributing shortcut schemes.
- **Risks / study notes:** Conflict prompts include multiple placeholders and markup tags (`<shortcut>`, `<application>`); formatting integrity is critical.

### `sources/desktop/plasma-desktop/po/fr/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior/settings (position, history mode, plugin config handoff).
- **Important symbols/config:** Position (`Top`/`Center`), history policies (disabled/suggestions/auto-complete), per-activity history clearing.
- **Dependencies:** KRunner UI module and activity-aware history backend.
- **Integration role:** Quick-launch/search behavior tuning entry point.
- **Risks / study notes:** Minimal but user-visible; ensure history mode labels clearly distinguish suggestion vs completion behavior.

### `sources/desktop/plasma-desktop/po/fr/kcm_landingpage.po`
- **Purpose:** Localization for quick-settings “landing page” KCM.
- **Important symbols/config:** KCFG keys for color scheme, single-click behavior, automatic light/dark look-and-feel switching, animation speed.
- **Dependencies:** Global theme/look-and-feel system, KDE globals settings, related KCM launch buttons.
- **Integration role:** Aggregates high-frequency appearance/behavior toggles in one entry screen.
- **Risks / study notes:** “Automatic” day/night description must remain clear and non-ambiguous; slider endpoints (“Slow”/“Instant”) are UX-critical.

### `sources/desktop/plasma-desktop/po/fr/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management and KRunner plugin installer flows.
- **Important symbols/config:** Favorite/available plugin groups, enable/disable/favorite ordering guidance, install/uninstall confirmation/security dialogs.
- **Dependencies:** KRunner, launcher, overview effect; plugin installer backends (script, PackageKit, zypper/rpm), file operations.
- **Integration role:** Bridges search plugin UX and potentially privileged install/uninstall operations.
- **Risks / study notes:** Security-warning strings are high-stakes; preserve caution tone and technical correctness for script/package actions.

### `sources/desktop/plasma-desktop/po/fr/kcm_recentFiles.po`
- **Purpose:** Localization for recent files/activity history retention controls.
- **Important symbols/config:** KCFG entries (`keepHistoryFor`, `whatToRemember`, allow/block app lists), clear-history presets (last hour/day/everything).
- **Dependencies:** Activity Manager resources scoring plugin and Qt UI form (`RecentFiles.ui`).
- **Integration role:** Controls privacy/history retention policy across applications.
- **Risks / study notes:** Old PO revision (2024) relative to other files; verify against current source for drift.

### `sources/desktop/plasma-desktop/po/fr/kcm_smserver.po`
- **Purpose:** Localization for session management (logout confirmation, restore mode, ignored apps, firmware-restart option).
- **Important symbols/config:** KCFG keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), session restore choices, firmware/UEFI restart toggle.
- **Dependencies:** Session manager backend, launcher integration for “Save Session,” firmware restart capability.
- **Integration role:** Defines user messaging for login/logout/session restoration behavior.
- **Risks / study notes:** Mixed firmware terminology (UEFI vs generic firmware) must stay aligned with platform capability.

### `sources/desktop/plasma-desktop/po/fr/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (legacy QWidget-based module).
- **Important symbols/config:** Predicate editor concepts (property match, conjunction/disjunction, interface match), command expansions `%f/%d/%i`, add/edit/remove actions.
- **Dependencies:** Solid device interfaces, desktop-file generator, predicate parser/model.
- **Integration role:** Configures contextual actions triggered by hardware device properties.
- **Risks / study notes:** PO appears old (2021 revision) versus 2026 POT; higher risk of untranslated/new strings and outdated terminology.

### `sources/desktop/plasma-desktop/po/fr/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection KCM.
- **Important symbols/config:** “None” option, preview/remove actions, deletion constraints (active/system-installed themes), KCFG current theme key.
- **Dependencies:** Splash theme manager, preview execution path.
- **Integration role:** Startup visual customization and theme lifecycle messaging.
- **Risks / study notes:** Deletion guard messages are important to prevent destructive misunderstandings.

### `sources/desktop/plasma-desktop/po/fr/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet configuration/testing (display mapping, stylus, pad buttons/rings/dials, calibration).
- **Important symbols/config:** Orientation/mapping modes, per-input action types (keyboard/mouse/pen/scroll/disabled), pressure curve/range, left-handed mode, tester event logs.
- **Dependencies:** Tablet device backend (`kcmtablet.cpp`, `inputsequence.cpp`), multiple QML tabs/dialogs (`DisplayTab`, `StylusTab`, `PadTab`, `Calibration`, `Tester`).
- **Integration role:** Full-feature tablet UX surface in Plasma settings.
- **Risks / study notes:** Technically dense strings with placeholders/units (`%`, `px`, `%1 && %2`); calibration instructions and action labels must be unambiguous.

