# Research: sources/desktop/plasma-desktop/po/pl/kcm_device_automounter.po

Source group: `group-012188-41570c1df4bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/pl/kaccess.po`
- **Purpose:** Polish localization for `kaccess` (keyboard accessibility daemon/UI messaging: Sticky/Slow/Bounce/Mouse keys, modifier/lock state, gesture confirmations).
- **Important symbols/config:** AccessX activation/deactivation prompts; shortcut category “Accessibility”; `%1..%4` parameterized confirmation strings; plural rules in header.
- **Dependencies:** Gettext PO tooling, KDE i18n runtime (`kde-format`), source callsites in `kaccess.cpp`/`main.cpp`.
- **Integration role:** Provides user-facing text for live notifications/dialogs when accessibility gestures/settings change.
- **Risks/study notes:** Large obsolete (`#~`) legacy block increases maintenance noise; one apparent semantic mismatch: English “Super key is now active.” is translated as **Meta** in one entry.

### `sources/desktop/plasma-desktop/po/pl/kcm_access.po`
- **Purpose:** Polish strings for Accessibility KCM (QML pages + kcfg-backed options + Orca integration errors + KWin effects toggles).
- **Important symbols/config:** Many `.kcfg` labels (keyboard filters, bell, invert, zoom, screen reader, shake cursor); `%1` numeric suffixes (`ms`, `min`), plural forms, shortcut config labels.
- **Dependencies:** QML UI files, KDE KConfigXT (`.kcfg`), KWin effects, Orca launch/gsettings paths.
- **Integration role:** Text layer for full Accessibility settings UI in System Settings.
- **Risks/study notes:** Very broad surface area; consistency risk across repeated “Enable”/tooltip variants; some Polish phrasing looks awkward/possibly typo-prone in long explanatory strings.

### `sources/desktop/plasma-desktop/po/pl/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activities, permissions while active, switch shortcut).
- **Important symbols/config:** Activity editor labels, delete confirmation with `%1`, “Create New…”.
- **Dependencies:** QML (`ActivityEditor.qml`, `main.qml`) and activity manager backend.
- **Integration role:** User text for activity lifecycle and per-activity behavior toggles.
- **Risks/study notes:** Active catalog is small/clean, but large obsolete history indicates feature churn and potential terminology drift (“activity history/privacy” legacy terms).

### `sources/desktop/plasma-desktop/po/pl/kcm_baloofile.po`
- **Purpose:** Polish UI for file indexing/search KCM (Baloo).
- **Important symbols/config:** Indexing mode radios (“nothing / names / names+contents”), hidden-files toggle, include/exclude locations, index status/progress `%1, %2%`.
- **Dependencies:** Baloo indexer state/actions, QML UI.
- **Integration role:** Controls search/index behavior used by KRunner/launchers/KDE apps.
- **Risks/study notes:** Messaging has high-impact consequences (deleting index data); wording clarity is critical to avoid accidental data/index reset confusion.

### `sources/desktop/plasma-desktop/po/pl/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user directory paths KCM (Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** Folder field labels + tooltips; reusable `UrlRequester` button text.
- **Dependencies:** QML UI + underlying XDG user dirs/path settings.
- **Integration role:** User-visible labels/help for default file locations.
- **Risks/study notes:** Mostly straightforward; old legacy block references historical behavior (auto-move prompts) not in active strings.

### `sources/desktop/plasma-desktop/po/pl/kcm_device_automounter.po`
- **Purpose:** Polish strings for removable-device automount settings.
- **Important symbols/config:** Per-device overrides (“On Login”, “On Attach”), “Forget Device”, remembered/unknown-device policy, UDI display.
- **Dependencies:** Qt UI (`.ui`), device model/backend (Solid/UDisks stack implied by context).
- **Integration role:** Governs automount policy and per-device exceptions.
- **Risks/study notes:** Security/usability-sensitive wording; one active translation appears semantically odd (“never mounted before” rendered as “only those never mounted”).

### `sources/desktop/plasma-desktop/po/pl/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller KCM (device info, live button/axis state, pointer/keyboard emulation toggle).
- **Important symbols/config:** Enumerations for controller/device/connection types; button labels; status “PRESSED”; UI warnings about sleep/lock behavior.
- **Dependencies:** C++ device model + QML UI, input stack providing controller events.
- **Integration role:** User-facing diagnostics/configuration for connected controllers.
- **Risks/study notes:** Contains likely typo in active string (“Wheel” translated as “Kołó”); watch terminology consistency for “controller/pad/joystick”.

### `sources/desktop/plasma-desktop/po/pl/kcm_kded.po`
- **Purpose:** Polish strings for Background Services (kded6) manager KCM.
- **Important symbols/config:** Start/stop failure messages, running-state filters, startup toggle actions, inlined operational warnings.
- **Dependencies:** kded6 service manager DBus/API + QML frontend.
- **Integration role:** Text for controlling and diagnosing KDE background services.
- **Risks/study notes:** One string appears linguistically corrupted (“submit zgłoś”); error messages are operationally important and should be polished.

### `sources/desktop/plasma-desktop/po/pl/kcm_keyboard.po`
- **Purpose:** Localization for Keyboard KCM (layouts, switching behavior, repeat rate, model selection, preview integration).
- **Important symbols/config:** Shortcut actions (`bindings.cpp`), layout dialog labels, repeat delay/rate units, switching-scope options, legacy X11 shortcut guidance.
- **Dependencies:** XKB data/model, KGlobalAccel bindings, QML pages (`main`, `Switching`, `KeyBindings`), preview tool (`tastenbrett`).
- **Integration role:** Central keyboard behavior and layout UX strings.
- **Risks/study notes:** Large and complex catalog with many `%1` substitutions; high risk of inconsistency across repeated “layout/switching/shortcut” terms.

### `sources/desktop/plasma-desktop/po/pl/kcm_keys.po`
- **Purpose:** Polish localization for global shortcuts KCM.
- **Important symbols/config:** Group labels (Applications/Commands/System Services/Common Actions), conflict-resolution dialogs, import/export scheme flow (`*.kksrc`), custom command editor.
- **Dependencies:** Global shortcut daemon/service, model classes (`globalaccelmodel`, `standardshortcutsmodel`), QML UI.
- **Integration role:** User text for defining, resolving, and exchanging shortcut schemes.
- **Risks/study notes:** Conflict dialogs are critical; placeholder-heavy strings (`%1..%5`) need strict formatting accuracy.

### `sources/desktop/plasma-desktop/po/pl/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings (position, history mode, per-activity history clearing, plugin config entrypoint).
- **Important symbols/config:** History mode triad (disabled/suggestions/autocomplete), clear-history menu with activity `%1`.
- **Dependencies:** KRunner config backend + QML UI.
- **Integration role:** Controls launcher/search interaction behavior from System Settings.
- **Risks/study notes:** Small active set; many removed legacy strings indicate recent UX simplification.

### `sources/desktop/plasma-desktop/po/pl/kcm_landingpage.po`
- **Purpose:** Polish strings for Settings landing page/quick settings.
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` keys (color scheme, single click, automatic light/dark LNF, animation speed), quick-switch labels/tooltips.
- **Dependencies:** KDE globals config, Look-and-Feel packages, QML UI.
- **Integration role:** First-touch appearance/behavior controls and links to common KCMs.
- **Risks/study notes:** “Theme/Mode” wording should stay consistent with wider Plasma terminology to avoid ambiguity.

### `sources/desktop/plasma-desktop/po/pl/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management and plugin installer flows.
- **Important symbols/config:** Favorites vs available plugins, toolbar actions, installer/uninstaller confirmation and security warnings, script/packagekit error paths.
- **Dependencies:** KRunner/Plasma search plugin system, plugin installer jobs, optional PackageKit/zypper/script execution.
- **Integration role:** Governs search plugin visibility/priority and new-plugin installation UX.
- **Risks/study notes:** Security-sensitive strings (script/binary install warnings) must remain clear and unambiguous.

### `sources/desktop/plasma-desktop/po/pl/kcm_recentFiles.po`
- **Purpose:** Polish strings for recent-files/activity-history retention KCM.
- **Important symbols/config:** Retention period (`Forever`, “month(s)”), quick forget options (last hour/day/everything), app allow/block policy labels from `.kcfg`.
- **Dependencies:** ActivityManager scoring/history plugin settings, Qt `.ui`.
- **Integration role:** Controls what file/app history is remembered and for how long.
- **Risks/study notes:** Header shows older revision date than POT creation; likely needs refresh for potential untranslated/new strings.

### `sources/desktop/plasma-desktop/po/pl/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, session restore policy, ignored apps, firmware reboot entry).
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`); firmware setup toggle strings; “Save Session” explanatory text.
- **Dependencies:** Session manager backend, firmware restart capability, QML UI.
- **Integration role:** Defines login restore semantics and shutdown/logout UX messaging.
- **Risks/study notes:** Mixed UEFI/firmware wording must stay coherent across platforms.

### `sources/desktop/plasma-desktop/po/pl/kcm_solid_actions.po`
- **Purpose:** Polish localization for Solid device action editor (custom actions triggered by device predicates).
- **Important symbols/config:** Predicate types (match/conjunction/disjunction/interface), command placeholders (`%f`, `%d`, `%i`), action validation errors.
- **Dependencies:** Solid hardware framework, Qt Widgets UIs (`.ui`), predicate parser/model.
- **Integration role:** Enables localized editing/validation of hardware-triggered custom actions.
- **Risks/study notes:** Older PO revision (2021) vs recent POT date suggests stale translation risk; technical placeholder docs must remain exact.

### `sources/desktop/plasma-desktop/po/pl/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme KCM.
- **Important symbols/config:** “None” pseudo-theme, preview/remove actions, failure states, `.kcfg` current theme key.
- **Dependencies:** Splash theme manager + QML UI.
- **Integration role:** User-facing theme selection/removal/preview texts.
- **Risks/study notes:** Short catalog; deletion constraints (active/system themes) are clearly exposed and should remain precise.

### `sources/desktop/plasma-desktop/po/pl/kcm_tablet.po`
- **Purpose:** Extensive Polish localization for drawing tablet KCM (display mapping, stylus, pad/rings/dials/buttons, calibration, tester).
- **Important symbols/config:** Action types (keyboard/mouse/pen/scroll/disabled), orientation/mapping modes, pressure curve and range labels, calibration workflow strings with countdown `%1`.
- **Dependencies:** Tablet input backend (libinput/KWin integration implied), QML multi-tab UI, per-device capabilities.
- **Integration role:** Primary UX text for advanced tablet configuration and diagnostics.
- **Risks/study notes:** High complexity and many dynamic placeholders; terminology consistency (pad/ring/dial/stylus/pen) is a key maintenance concern.

