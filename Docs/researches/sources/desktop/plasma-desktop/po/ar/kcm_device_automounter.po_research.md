# Research: sources/desktop/plasma-desktop/po/ar/kcm_device_automounter.po

Source group: `group-011940-411b7c1d058e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ar/kaccess.po`
- **Purpose:** Arabic localization for the `kaccess` accessibility helper (AccessX state changes, confirmation dialogs, modifier/lock-key announcements).
- **Important symbols/config:** Header metadata (`POT-Creation-Date`, `PO-Revision-Date`, Arabic `Plural-Forms` with 6 forms); many `%1..%4` placeholders in activation/deactivation prompts.
- **Dependencies:** Source refs indicate coupling to `kaccess.cpp` and `main.cpp`; uses KDE i18n contexts (`msgctxt`, `kde-format`).
- **Integration role:** Supplies user-visible text for runtime notifications, shortcut category naming, and accessibility warning dialogs.
- **Risks:** Some translations appear semantically inconsistent (example: English “Num Lock inactive” mapped to Arabic text saying active); many obsolete/fuzzy entries suggest drift risk if reused accidentally.
- **Study notes:** Validate placeholder order and logic polarity (“active/inactive”, “activate/deactivate”) during QA; this file is high-impact for accessibility trust.

### `sources/desktop/plasma-desktop/po/ar/kcm_access.po`
- **Purpose:** Arabic localization for the Accessibility KCM UI (keyboard filters, bells, zoom/magnifier, screen reader, color correction, shake pointer, invert).
- **Important symbols/config:** Extensive `.kcfg` labels for settings keys (e.g., `StickyKeys`, `SlowKeysDelay`, `Enabled` for screen reader); pluralized units (`ms`, `min`, `px`).
- **Dependencies:** References `kcmaccess.cpp`, multiple `ui/*.qml`, and several `kcmaccessibility*.kcfg` schemas; includes Orca/gsettings error strings.
- **Integration role:** Text layer for the consolidated Plasma accessibility settings module.
- **Risks:** Very broad surface area; mistranslations can misconfigure accessibility behavior. Old fuzzy/obsolete strings indicate terminology churn.
- **Study notes:** Prioritize terminology consistency across similar controls (“Enable”, “Delay”, “Beep”, “Notification”) and verify Arabic plural forms on spinbox suffixes.

### `sources/desktop/plasma-desktop/po/ar/kcm_activities.po`
- **Purpose:** Arabic localization for Activities KCM (create/edit/delete activity and behavior toggles).
- **Important symbols/config:** Activity editor labels (`Icon`, `Name`, `Description`), behavior permissions (tracking, screen-off, suspend), deletion confirmation with `%1`.
- **Dependencies:** `activityconfig.cpp`, `ui/ActivityEditor.qml`, `ui/main.qml`.
- **Integration role:** Controls user-facing management of Plasma Activities.
- **Risks:** Privacy-related wording (“tracking file and app use”) must be precise; deletion confirmation clarity is important.
- **Study notes:** File is relatively compact and clean; most historical complexity is now in obsolete entries.

### `sources/desktop/plasma-desktop/po/ar/kcm_baloofile.po`
- **Purpose:** Arabic localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** Modes for indexed data scope (none, names only, names+contents), hidden files option, include/exclude locations, index deletion warning with `%1`.
- **Dependencies:** `ui/main.qml` (QML-only surface in excerpt).
- **Integration role:** User control point for desktop search index behavior and storage cost tradeoffs.
- **Risks:** Miswording can cause users to unintentionally disable search or delete index data; warning strings are high consequence.
- **Study notes:** Verify action labels vs destructive impact (“Delete Index Data”, pause/resume) and ensure status words (`Indexed`/`Not indexed`) stay unambiguous.

### `sources/desktop/plasma-desktop/po/ar/kcm_desktoppaths.po`
- **Purpose:** Arabic localization for standard user-directory path settings (Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** Folder labels plus explanatory accessibility tooltips; includes “Projects folder” and URL requester action.
- **Dependencies:** `ui/main.qml`, `ui/UrlRequester.qml`.
- **Integration role:** Text for the KCM that maps XDG-like user content directories.
- **Risks:** Terminology consistency matters because these labels map to actual filesystem locations; mistranslation can confuse path migration decisions.
- **Study notes:** Mostly straightforward; legacy Konqueror-era text remains only as obsolete history.

### `sources/desktop/plasma-desktop/po/ar/kcm_device_automounter.po`
- **Purpose:** Arabic localization for removable-device automount policy KCM.
- **Important symbols/config:** Per-device automount flags (“On Login”, “On Attach”), remembered/unknown device behavior, “Forget Device”, UDI display.
- **Dependencies:** Qt Designer UI (`DeviceAutomounterKCM.ui`) and `DeviceModel.cpp`.
- **Integration role:** Governs automount defaults and overrides in Plasma’s storage stack.
- **Risks:** Policy wording is subtle (global vs per-device exceptions); translation ambiguity can lead to unintended auto-mounting.
- **Study notes:** Translator email has visible typo (`gamil.com`); low runtime impact but indicates metadata hygiene issue.

### `sources/desktop/plasma-desktop/po/ar/kcm_gamecontroller.po`
- **Purpose:** Arabic localization for game controller KCM (device inspection and input status).
- **Important symbols/config:** Device/controller taxonomy, connection types (`USB`, `Bluetooth`), button/axis status labels, “allow as pointer/keyboard” behavior.
- **Dependencies:** `device.cpp`, model classes (`axesmodel`, `buttonmodel`, etc.), `ui/main.qml`.
- **Integration role:** Exposes controller diagnostics and desktop-integration toggles.
- **Risks:** Hardware term translation must remain consistent with gaming conventions; wrong labels can impair troubleshooting.
- **Study notes:** Good coverage of modern controller families (DualSense, Luna, Joy-Con variants).

### `sources/desktop/plasma-desktop/po/ar/kcm_kded.po`
- **Purpose:** Arabic localization for background services manager KCM (`kded6`).
- **Important symbols/config:** Service start/stop failure strings, filtering by running state, startup autoload toggles.
- **Dependencies:** `kcmkded.cpp`, `ui/main.qml`.
- **Integration role:** User-facing control over KDE daemon services and autostart policy.
- **Risks:** Error messages are operationally critical; phrasing should clearly distinguish “failed to start” vs “failed to stop”.
- **Study notes:** Includes useful inline guidance about auto-restart behavior and non-running manager state.

### `sources/desktop/plasma-desktop/po/ar/kcm_keyboard.po`
- **Purpose:** Arabic localization for keyboard hardware/layout/repeat/switching KCM.
- **Important symbols/config:** Layout add/edit dialogs, model selection, NumLock startup policy, repeat delay/rate units, switching scope policies, shortcut labels.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `ui/*.qml`, plus `tastenbrett` keyboard preview app.
- **Integration role:** Central text layer for keyboard configuration and XKB-related options.
- **Risks:** High complexity and many context-sensitive strings; mistranslation in shortcuts/scope semantics can break user workflow.
- **Study notes:** Contains both modern and legacy shortcut concepts; careful QA needed for “legacy shortcuts” explanations.

### `sources/desktop/plasma-desktop/po/ar/kcm_keys.po`
- **Purpose:** Arabic localization for global shortcuts KCM.
- **Important symbols/config:** Conflict-resolution dialogs with rich placeholders, import/export shortcut scheme flows (`*.kksrc`), custom command/script editing.
- **Dependencies:** `kcm_keys.cpp`, models (`globalaccelmodel`, `basemodel`, `standardshortcutsmodel`), `ui/main.qml`, `ShortcutActionDelegate.qml`.
- **Integration role:** Defines all user-facing texts for shortcut management across apps/services/common actions.
- **Risks:** Placeholder-heavy conflict prompts are error-prone; any mismatch can invert reassignment meaning.
- **Study notes:** Good modern UX coverage (undo deletion, accessibility labels); ensure script file filter wording remains accurate.

### `sources/desktop/plasma-desktop/po/ar/kcm_krunnersettings.po`
- **Purpose:** Arabic localization for KRunner settings (position, history behavior, plugin entry point).
- **Important symbols/config:** History modes (`Disabled`, suggestions, auto-complete), per-activity/all-activity clear-history actions.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Lightweight KCM for runner behavior; links to plugin configuration module.
- **Risks:** History/privacy semantics must be precise to avoid false expectations.
- **Study notes:** Scope intentionally narrow; many older plugin-management strings moved to other module(s).

### `sources/desktop/plasma-desktop/po/ar/kcm_landingpage.po`
- **Purpose:** Arabic localization for Settings landing/quick-settings page.
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` keys (color scheme, single-click behavior, auto light/dark theme switching, animation speed).
- **Dependencies:** `ui/main.qml`, `ui/LookAndFeelBox.qml`, config schema.
- **Integration role:** First-touch UX for common appearance/behavior toggles and links to popular settings pages.
- **Risks:** Small wording differences can alter perceived behavior (select-vs-open click mode is especially sensitive).
- **Study notes:** Good example of short, high-visibility strings requiring polished terminology.

### `sources/desktop/plasma-desktop/po/ar/kcm_plasmasearch.po`
- **Purpose:** Arabic localization for Plasma Search plugin management and plugin installer dialogs.
- **Important symbols/config:** Favorite vs available plugin groups, install/uninstall confirmations, PackageKit/script risk warnings.
- **Dependencies:** `plasmasearch/ui/main.qml`, `plasmasearch/kcm.h`, and `plugininstaller/*` C++ classes.
- **Integration role:** Controls search plugin enablement/prioritization and extension lifecycle messaging.
- **Risks:** Security-warning text is critical; mistranslation could reduce informed consent for script/binary installs.
- **Study notes:** Overlaps conceptually with KRunner settings; this file carries heavier plugin-security language.

### `sources/desktop/plasma-desktop/po/ar/kcm_recentFiles.po`
- **Purpose:** Arabic localization for Recent Files / activity history retention controls.
- **Important symbols/config:** Retention durations (including “Forever”), forget presets (hour/day/everything), application allow/block lists.
- **Dependencies:** `kactivitymanagerd_plugins_settings.kcfg`, `kcm_recentFiles.cpp`, `ui/RecentFiles.ui`.
- **Integration role:** Frontend for activity-history policy in activity manager resources scoring plugin.
- **Risks:** Privacy/data-retention wording accuracy is essential; policy toggles must be clearly differentiated.
- **Study notes:** Useful reference for how activity-history concepts were historically represented before broader KCM refactors.

### `sources/desktop/plasma-desktop/po/ar/kcm_smserver.po`
- **Purpose:** Arabic localization for session management/login-restore behavior and firmware reboot option.
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `loginMode`, `excludeApps`), firmware-entry strings (`UEFI`/firmware setup), restore mode options.
- **Dependencies:** `ui/main.qml` + KConfig schema.
- **Integration role:** Governs logout confirmation, app session restore strategy, ignored apps list, and reboot-to-firmware UX.
- **Risks:** Mislabeling restore modes could cause unexpected auto-start behavior; firmware-entry action text must be unambiguous.
- **Study notes:** Contains both modern generalized firmware flow and older UEFI-specific legacy strings in obsolete section.

### `sources/desktop/plasma-desktop/po/ar/kcm_solid_actions.po`
- **Purpose:** Arabic localization for Solid device action editor (custom actions triggered by device predicates).
- **Important symbols/config:** Predicate types (“Property Match”, conjunction/disjunction, interface match), command expansions (`%f`, `%d`, `%i`), validation errors.
- **Dependencies:** `ActionEditor.*`, `SolidActions.*`, `PredicateItem.cpp`, `DesktopFileGenerator.cpp`, Qt `.ui` forms.
- **Integration role:** Advanced rule-based automation for device events/actions in KDE.
- **Risks:** Technical strings are complex; mistranslating predicate semantics can make rule authoring fail silently.
- **Study notes:** This is one of the more developer-facing translation surfaces in the set.

### `sources/desktop/plasma-desktop/po/ar/kcm_splashscreen.po`
- **Purpose:** Arabic localization for splash screen theme selection KCM.
- **Important symbols/config:** “None” option semantics, preview/remove actions, non-removable constraints (active/system-installed themes), `splashscreensettings.kcfg`.
- **Dependencies:** `kcm.cpp`, `ui/main.qml`, settings schema.
- **Integration role:** Manages boot/session-start visual theme selection and preview.
- **Risks:** Deletion constraints must be clear to avoid user confusion when remove action is disabled.
- **Study notes:** Small module; strings are mostly status/tooltip focused.

### `sources/desktop/plasma-desktop/po/ar/kcm_tablet.po`
- **Purpose:** Arabic localization for drawing tablet KCM (mapping, stylus, pad buttons/dials, calibration, tester).
- **Important symbols/config:** Orientation/mapping modes, action assignment dialog (keyboard/mouse/pen/scroll/defer/disabled), pressure curve/range UI, calibration workflow, tester event log strings.
- **Dependencies:** `kcmtablet.cpp`, `inputsequence.cpp`, and many QML files (`DisplayTab`, `StylusTab`, `PadTab`, `Calibration`, `Tester`, etc.).
- **Integration role:** Full configuration surface for tablet input behavior and diagnostics.
- **Risks:** Very high interaction complexity; mistranslations in action mapping or calibration instructions can directly break usability.
- **Study notes:** Strong candidate for focused linguistic QA with actual hardware due to nuanced input terminology and stateful workflows.

