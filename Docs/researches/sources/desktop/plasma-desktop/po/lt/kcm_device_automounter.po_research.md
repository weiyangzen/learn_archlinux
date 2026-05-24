# Research: sources/desktop/plasma-desktop/po/lt/kcm_device_automounter.po

Source group: `group-012144-8a3563571bcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/lt/kaccess.po`
- Purpose: Lithuanian localization for the `kaccess` accessibility daemon/UI prompts (AccessX gestures, modifier/lock key state notifications, enable/disable confirmations, screen reader toggle).
- Important symbols/configuration: Strong use of `%1..%4` placeholders in multi-feature activation dialogs; `msgctxt` for translator metadata and shortcut category naming; plural forms declared for Lithuanian.
- Dependencies: Strings map to `kaccess.cpp` and `main.cpp`; runtime uses KDE i18n (`kde-format`) and notification/dialog systems.
- Integration role: User-facing safety layer for accidental/accessibility shortcut activation and status feedback of Sticky/Slow/Bounce/Mouse keys.
- Risks: `PO-Revision-Date` (2020) is much older than `POT-Creation-Date` (2026), so likely partial staleness; many obsolete entries indicate UI churn and possible terminology drift.
- Study notes: Verify consistency of modifier-key naming (`Shift` translated as `Lyg2`) across current Plasma accessibility modules.

### `sources/desktop/plasma-desktop/po/lt/kcm_access.po`
- Purpose: Lithuanian localization for the Accessibility KCM (System Settings module) covering bell, keyboard filters, mouse keys, screen reader, zoom/magnifier, invert, shake pointer, color-blindness correction.
- Important symbols/configuration: Extensive `.kcfg` key labels (`Gestures`, `SlowKeysDelay`, `MouseKeys`, `Enabled`, etc.); rich QML context labels (`@option`, `@label`, `@info`); pluralized unit suffixes (`ms`, `min`, `px`).
- Dependencies: `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, and many QML files under `ui/`.
- Integration role: Localizes a large multi-tab settings surface and exposes backend actions (e.g., Orca setup, KWin invert shortcuts).
- Risks: Very high placeholder/markup density (`<shortcut>`, `%1`, `msgid_plural`) increases breakage risk if translations alter structure; translator metadata shows recent update, but obsolete/fuzzy history suggests migration complexity.
- Study notes: Prioritize QA on accessibility wording clarity and unit labels, since these settings are assistive and error-sensitive.

### `sources/desktop/plasma-desktop/po/lt/kcm_activities.po`
- Purpose: Lithuanian localization for Activities KCM (activity creation, editing, deletion, and per-activity behavior allowances).
- Important symbols/configuration: Strings for activity editor fields, permissions toggles (tracking, screen-off, suspend/shutdown), and delete confirmation (`%1` activity name).
- Dependencies: `activityconfig.cpp` and QML (`ui/ActivityEditor.qml`, `ui/main.qml`).
- Integration role: User controls lifecycle and privacy/power behavior per activity.
- Risks: Small active string set but many obsolete legacy entries; possible conceptual mismatch between old “privacy/history” wording and current activity UX.
- Study notes: Validate that translated action verbs (`Create`, `Delete`, `Save`) align with current KDE HIG tone.

### `sources/desktop/plasma-desktop/po/lt/kcm_baloofile.po`
- Purpose: Lithuanian localization for File Search (Baloo indexer) KCM.
- Important symbols/configuration: Index scope modes (“Nothing”, “File names only”, “File names and contents”), hidden files toggle, include/exclude locations, index delete warning with `%1` space reclaimed.
- Dependencies: QML UI (`ui/main.qml`) and Baloo indexing status/progress exposure.
- Integration role: Governs desktop search capability impact across KRunner/launcher/KDE apps.
- Risks: Misleading translation here can cause destructive choices (deleting index data, disabling search); critical warning text must preserve consequence semantics.
- Study notes: Re-check status/progress phrase accuracy and “pause/resume indexer” wording for operational clarity.

### `sources/desktop/plasma-desktop/po/lt/kcm_desktoppaths.po`
- Purpose: Lithuanian localization for standard user directory path KCM (Desktop/Documents/Downloads/etc.).
- Important symbols/configuration: Per-folder labels plus explanatory tooltips for default save/open targets; reusable “Choose new location” action in `UrlRequester.qml`.
- Dependencies: QML-only surface (`ui/main.qml`, `ui/UrlRequester.qml`) tied to XDG user-dir settings backend.
- Integration role: Localizes core filesystem-path defaults used by many apps.
- Risks: Incorrect folder semantics can cause user confusion about where files go; wording should stay platform-neutral and precise.
- Study notes: Confirm consistency with other Lithuanian translations of XDG folder names across Plasma and Dolphin.

### `sources/desktop/plasma-desktop/po/lt/kcm_device_automounter.po`
- Purpose: Lithuanian localization for removable-device automount KCM.
- Important symbols/configuration: Key policy toggles (“automount unknown devices”, per-device “On Login/On Attach”), explanatory `whatsThis` texts, device grouping labels.
- Dependencies: Qt Designer UI (`DeviceAutomounterKCM.ui`) and `DeviceModel.cpp`.
- Integration role: Communicates storage auto-mount policy and per-device overrides to users.
- Risks: Long policy explanations are nuanced; mistranslation can invert trust/safety expectations (remembered vs unknown devices).
- Study notes: Validate consistency between checkbox labels and explanatory paragraphs, especially for “remembered devices” logic.

### `sources/desktop/plasma-desktop/po/lt/kcm_gamecontroller.po`
- Purpose: Lithuanian localization for Game Controller KCM (device info, button/axis state display, optional pointer/keyboard behavior).
- Important symbols/configuration: Enumerations for device types, controller families, connection types; dynamic status strings (`PRESSED`, button names, `%1 (%2)` device label).
- Dependencies: C++ models (`device.cpp`, `buttonmodel.cpp`, `axesmodel.cpp`, `devicemodel.cpp`) plus QML UI.
- Integration role: Surface for diagnostics and behavior opt-in for non-game app interaction.
- Risks: Auto-generated translator metadata suggests limited human review; hardware taxonomy terms should remain consistent and recognizable.
- Study notes: Verify capitalization and brand spellings (e.g., Xbox/NVIDIA) against KDE style conventions.

### `sources/desktop/plasma-desktop/po/lt/kcm_kded.po`
- Purpose: Lithuanian localization for Background Services (`kded6`) manager KCM.
- Important symbols/configuration: Start/stop failure messages, status filters (“All/Running/Not Running”), startup autoload toggles.
- Dependencies: `kcmkded.cpp` backend control paths and `ui/main.qml`.
- Integration role: User control over autostart and runtime state of KDE background services.
- Risks: Operational strings must clearly distinguish “startup load” vs “currently running”; there are visible grammar issues (“tarnyba” case) that may reduce polish.
- Study notes: Check translated imperative labels for grammatical correctness and consistency in service-management terminology.

### `sources/desktop/plasma-desktop/po/lt/kcm_keyboard.po`
- Purpose: Lithuanian localization for keyboard hardware/layout/switching KCM and keyboard preview app.
- Important symbols/configuration: Layout switching actions, model/vendor display, key repeat timing/rate, NumLock startup policy, spare layouts, shortcut configuration pages.
- Dependencies: `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `tastenbrett/main.cpp`, multiple QML pages.
- Integration role: Core localization for keyboard input behavior and multilingual layout workflow.
- Risks: High complexity and many shortcut-related labels; ambiguity between similar controls (“Configure Switching”, “Key Bindings”, legacy shortcuts) can confuse users if wording drifts.
- Study notes: Audit terminology consistency for layout vs variant vs model and for rate/delay units.

### `sources/desktop/plasma-desktop/po/lt/kcm_keys.po`
- Purpose: Lithuanian localization for global shortcuts KCM (apps, commands/scripts, system services, common actions).
- Important symbols/configuration: Conflict-resolution dialogs with rich markup (`<shortcut>`, `<application>`, `<interface>`), import/export scheme flow (`*.kksrc`), add/edit command dialogs.
- Dependencies: `kcm_keys.cpp`, model classes (`globalaccelmodel`, `basemodel`, `standardshortcutsmodel`) and QML delegates/dialogs.
- Integration role: Central UI for assigning and managing global accelerators.
- Risks: Conflict dialogs are high-stakes; placeholder or markup mistakes can break clarity; command/script wording impacts security comprehension.
- Study notes: Verify consistency between “shortcut scheme” import/export terminology across buttons, dialogs, and accessibility labels.

### `sources/desktop/plasma-desktop/po/lt/kcm_krunnersettings.po`
- Purpose: Lithuanian localization for KRunner behavior settings (position, history mode, clear history scope, plugin config entry point).
- Important symbols/configuration: Three history modes (disabled/suggestions/auto-complete), per-activity history clearing menu with `%1`.
- Dependencies: QML UI (`ui/main.qml`) and KRunner settings backend.
- Integration role: Controls search UX defaults and discoverability of plugin configuration.
- Risks: History/privacy semantics are subtle; mistranslation can misstate what data is retained or suggested.
- Study notes: Compare wording with `kcm_plasmasearch.po` to avoid duplicate but inconsistent plugin/search phrasing.

### `sources/desktop/plasma-desktop/po/lt/kcm_landingpage.po`
- Purpose: Lithuanian localization for System Settings landing page quick controls (theme mode, animation speed, click behavior, links to common pages).
- Important symbols/configuration: `.kcfg` keys for color scheme/look-and-feel/automatic day-night switching/single-click; concise UX toggles (“Selects them” vs “Opens them”).
- Dependencies: `landingpage_kdeglobalssettings.kcfg`, `ui/main.qml`, `ui/LookAndFeelBox.qml`.
- Integration role: First-touch personalization entry point tying multiple downstream KCMs.
- Risks: Short phrase fragments are context-dependent; incorrect translation can invert behavior meaning.
- Study notes: Validate sentence-fragment grammar in Lithuanian when composed in UI (“Clicking files or folders: …”).

### `sources/desktop/plasma-desktop/po/lt/kcm_plasmasearch.po`
- Purpose: Lithuanian localization for Plasma Search plugin management (favorites ordering, enable/disable, plugin install/uninstall flows).
- Important symbols/configuration: Dual categories (“Favorite Plugins”, “Available Plugins”), install-security confirmation texts, script/packagekit job status messages.
- Dependencies: `plasmasearch/kcm.h`, `plasmasearch/ui/main.qml`, `plugininstaller/*` C++ helpers/dialogs.
- Integration role: Bridges everyday plugin toggles with privileged plugin installation/removal workflows.
- Risks: Security-sensitive confirmation text must be accurate; script execution warnings are critical and verbose.
- Study notes: Review consistency of security warning language with other KDE installer prompts to preserve user trust cues.

### `sources/desktop/plasma-desktop/po/lt/kcm_recentFiles.po`
- Purpose: Lithuanian localization for recent files/activity history retention and clearing policy.
- Important symbols/configuration: `.kcfg` entries for retention duration and app filters; pre-defined forgetting windows (last hour/two hours/day/everything); pluralized month units.
- Dependencies: `kcm_recentFiles.cpp` and `ui/RecentFiles.ui`.
- Integration role: Privacy/data-retention control for activity manager resource history.
- Risks: `PO-Revision-Date` (2024) predates `POT` (2025), potential staleness; retention labels must be exact to avoid accidental data-loss misunderstandings.
- Study notes: Confirm radio options map correctly to include/exclude application-list behavior.

### `sources/desktop/plasma-desktop/po/lt/kcm_smserver.po`
- Purpose: Lithuanian localization for session management KCM (logout confirmation, session restore mode, ignored apps, firmware-reboot option).
- Important symbols/configuration: `.kcfg` keys (`confirmLogout`, `loginMode`, `excludeApps`), firmware setup strings with error/result states, explanatory text for manual session save.
- Dependencies: `smserversettings.kcfg` and `ui/main.qml`.
- Integration role: Controls login-session restore policy and exposes boot-to-firmware request path.
- Risks: Semantics around “restore on last logout” vs “manual save” are easily confused; firmware wording must not overpromise platform capability.
- Study notes: Check ignored-apps hint text carefully (desktop file IDs vs executables on X11).

### `sources/desktop/plasma-desktop/po/lt/kcm_solid_actions.po`
- Purpose: Lithuanian localization for Solid device action editor (custom actions triggered by device predicates).
- Important symbols/configuration: Predicate editor terms (property match, conjunction/disjunction, interface match), command macro expansions (`%f`, `%d`, `%i`), validation/error messages.
- Dependencies: Classic QWidget UI (`ActionEditor.ui`, `AddAction.ui`, `SolidActions.ui`) and backend classes (`ActionEditor.cpp`, `PredicateItem.cpp`, `SolidActions.cpp`).
- Integration role: Advanced automation surface linking hardware events to commands.
- Risks: Complex predicate logic terminology and command placeholders are error-prone; mistranslation can lead to invalid rules or unsafe command assumptions.
- Study notes: Preserve technical terms consistently (“predicate”, “device interface”, “contains/equals”) to aid expert users.

### `sources/desktop/plasma-desktop/po/lt/kcm_splashscreen.po`
- Purpose: Lithuanian localization for splash screen theme selector KCM.
- Important symbols/configuration: Built-in “None” option semantics, preview/remove actions, guardrails against deleting active/system themes.
- Dependencies: `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- Integration role: Cosmetic startup-experience configuration and theme management.
- Risks: Deletion constraints must be clearly translated to prevent user confusion when remove is unavailable.
- Study notes: Verify distinction between “No splash screen will be shown” and theme-selection fallback behavior.

### `sources/desktop/plasma-desktop/po/lt/kcm_tablet.po`
- Purpose: Lithuanian localization for drawing tablet KCM (display mapping, stylus behavior, pressure curve, calibration, pad/dial/button bindings, tester).
- Important symbols/configuration: Rich action-type matrix (keyboard, mouse, pen button, scroll wheel, app-defined, disabled), orientation/mapping modes, calibration workflow text with timeout `%1`, live tester event formats (`X/Y/P/TX/TY`).
- Dependencies: `kcmtablet.cpp`, `inputsequence.cpp`, and many QML tabs/dialogs (`DisplayTab`, `StylusTab`, `PadTab`, `Calibration`, `Tester`).
- Integration role: High-complexity hardware configuration and diagnostics UI for tablets.
- Risks: Large volume of technical strings and formatted telemetry outputs raises consistency/accuracy risk; mislabeling input actions can materially break user workflows.
- Study notes: Prioritize QA on calibration instructions, pressure terminology, and action-binding labels, since these are precision-critical for creators.

