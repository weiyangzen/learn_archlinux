# Research: sources/desktop/plasma-desktop/po/pa/kcm_device_automounter.po

Source group: `group-012186-045ba0f3745c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/pa/kaccess.po`
- **Purpose:** Punjabi localization for the `kaccess` accessibility helper (AccessX gestures, modifier/toggle key state notifications, activation/deactivation confirmations).
- **Important symbols/config:** Strings tied to `kaccess.cpp` and `main.cpp`; includes key-state announcements (`Shift/Ctrl/Alt/Meta/Super/Hyper/AltGraph`, lock keys), feature names (`Slow/Bounce/Sticky/Mouse keys`), and multi-feature confirmation templates with `%1..%4`.
- **Dependencies/integration:** Consumed by KDE i18n runtime for the `kaccess` binary/UI dialogs/notifications and shortcut category labels.
- **Risks:** Several `msgstr ""` untranslated entries remain; could cause mixed English/Punjabi UX. Placeholder-heavy confirmation strings need strict `%` token preservation.
- **Study notes:** Tracks old/obsolete strings (`#~`) and prior fuzzy history; useful for regression checks when source text changes.

## `sources/desktop/plasma-desktop/po/pa/kcm_access.po`
- **Purpose:** Punjabi translations for the Accessibility KCM (keyboard/mouse accessibility, bell, screen reader, zoom/magnifier, invert, shake pointer, color blindness correction).
- **Important symbols/config:** Large set of `.kcfg` labels and QML UI contexts (`@option:check`, `@label`, `@title`), KWin plugin toggles, Orca setup/error strings, and shortcut-related UI text.
- **Dependencies/integration:** Binds to `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, and many `ui/*.qml` pages in Plasma System Settings.
- **Risks:** Many untranslated/fuzzy strings in new QML text; accessibility-focused module makes translation completeness especially user-visible.
- **Study notes:** Good reference for how modern KCMs use contextual translation metadata (`msgctxt`) to disambiguate identical words like “Enable”.

## `sources/desktop/plasma-desktop/po/pa/kcm_activities.po`
- **Purpose:** Punjabi localization for Activities KCM (create/edit/delete activities, per-activity behavior toggles, switching shortcut).
- **Important symbols/config:** `ActivityEditor.qml` and `main.qml` strings; includes activity deletion confirmation with `%1`.
- **Dependencies/integration:** Driven by activity manager backend (`activityconfig.cpp`) and QML front-end.
- **Risks:** Some fuzzy/older strings indicate terminology drift (“Activity Manager” vs older wording).
- **Study notes:** Obsolete section shows removed privacy/history UI from older versions.

## `sources/desktop/plasma-desktop/po/pa/kcm_baloofile.po`
- **Purpose:** Punjabi translations for File Search (Baloo) KCM: indexing scope, include/exclude paths, index lifecycle actions.
- **Important symbols/config:** `ui/main.qml` entries for pause/resume, delete index data, index mode radios, hidden files, location table, live status.
- **Dependencies/integration:** Integrates with Baloo indexer state and KRunner/launcher search behavior messaging.
- **Risks:** High-impact warning strings must remain accurate; mistranslation could lead to unintended index deletion.
- **Study notes:** New phrasing emphasizes functional consequences (search disabled, metadata removed).

## `sources/desktop/plasma-desktop/po/pa/kcm_desktoppaths.po`
- **Purpose:** Punjabi localization for standard user folder path settings (Desktop/Documents/Downloads/etc., including Projects).
- **Important symbols/config:** `ui/main.qml` label+tooltip pairs and `UrlRequester.qml` action text.
- **Dependencies/integration:** Mirrors XDG user-dir style path settings exposed via KCM UI.
- **Risks:** Path-purpose descriptions must be clear; mistranslation can confuse default save/open locations.
- **Study notes:** “Projects folder” appears as newer addition and is currently fuzzy.

## `sources/desktop/plasma-desktop/po/pa/kcm_device_automounter.po`
- **Purpose:** Punjabi strings for removable-media automount policy KCM.
- **Important symbols/config:** UI help text for remember/unknown-device policy, per-device toggles (“On Login”/“On Attach”), model filters (“Attached/Disconnected”).
- **Dependencies/integration:** `DeviceAutomounterKCM.ui` and `DeviceModel.cpp`; tied to Solid device identity (`UDI: %1`).
- **Risks:** Long explanatory `whatsThis` strings are partially untranslated; policy misunderstandings can cause privacy/security surprises.
- **Study notes:** Per-device override language is explicit and useful for documenting effective policy precedence.

## `sources/desktop/plasma-desktop/po/pa/kcm_gamecontroller.po`
- **Purpose:** Punjabi localization for game controller KCM (device info, buttons/axes status, optional pointer/keyboard emulation).
- **Important symbols/config:** Device/category enums in `device.cpp`, button names, connection types, and QML labels for live input telemetry.
- **Dependencies/integration:** Uses C++ models (`axesmodel`, `buttonmodel`, `devicemodel`) + `ui/main.qml`.
- **Risks:** Many untranslated hardware labels/types may reduce usability for Punjabi users.
- **Study notes:** Rich `msgctxt` helps preserve semantic precision for button naming across controller vendors.

## `sources/desktop/plasma-desktop/po/pa/kcm_kded.po`
- **Purpose:** Punjabi translations for background services manager KCM (kded6 startup/run state and control actions).
- **Important symbols/config:** Service start/stop failure messages, inlinemessages about kded6 availability/restart effects, list filters.
- **Dependencies/integration:** C++ backend (`kcmkded.cpp`) plus QML list/actions; runtime dependency on `kded6`.
- **Risks:** New error text about “saved changed” appears untranslated and may include typo upstream; could surface raw English.
- **Study notes:** Distinguishes startup services vs load-on-demand in UI sections.

## `sources/desktop/plasma-desktop/po/pa/kcm_keyboard.po`
- **Purpose:** Punjabi localization for Keyboard KCM (layout/model, repeat, switching behavior, key bindings, preview).
- **Important symbols/config:** Layout actions in `bindings.cpp`, model formatting, preview app text, many QML pages (`main`, `Switching`, `LayoutDialog`, `KeyBindings`).
- **Dependencies/integration:** Interacts with XKB/layout switching stack and KGlobalAccel shortcuts.
- **Risks:** Dense shortcut and behavior text means small translation errors can alter user understanding of switching scope.
- **Study notes:** Contains newer concepts like “spare layouts” and OSD popup wording; useful for feature-diff tracking.

## `sources/desktop/plasma-desktop/po/pa/kcm_keys.po`
- **Purpose:** Punjabi translation for global shortcuts KCM (applications, commands/scripts, system/common actions, import/export schemes).
- **Important symbols/config:** Conflict resolution dialogs, export/import flow labels, command editor dialog, shortcut delegate states.
- **Dependencies/integration:** `globalaccelmodel`, `kcm_keys.cpp`, QML delegates; depends on global shortcuts daemon/service.
- **Risks:** Conflict prompts and reassignment wording are safety-critical; untranslated errors reduce diagnosability.
- **Study notes:** Strong accessibility text (`accessible`, `whatsthis`) indicates modern UI accessibility coverage.

## `sources/desktop/plasma-desktop/po/pa/kcm_krunnersettings.po`
- **Purpose:** Punjabi localization for KRunner behavior settings (position, history mode, history clearing scope, plugin config jump).
- **Important symbols/config:** Radio groups for history behavior, per-activity clear history menu items.
- **Dependencies/integration:** `ui/main.qml`; integrates with Activities and KRunner plugin configuration.
- **Risks:** History mode terms (“suggestions” vs “auto-complete”) need precision to avoid behavior confusion.
- **Study notes:** Lean file; mostly UX copy around privacy/history.

## `sources/desktop/plasma-desktop/po/pa/kcm_landingpage.po`
- **Purpose:** Punjabi text for System Settings landing/quick settings page (theme mode, animation speed, click behavior, quick links).
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` keys (color scheme, single-click, automatic look-and-feel switching), QML labels/tooltips.
- **Dependencies/integration:** Bridges to global appearance/behavior KCMs and look-and-feel packages.
- **Risks:** Automatic day/night theme description currently untranslated in places.
- **Study notes:** Useful map of which core desktop globals are exposed as “quick settings”.

## `sources/desktop/plasma-desktop/po/pa/kcm_plasmasearch.po`
- **Purpose:** Punjabi localization for Plasma Search/KRunner plugin management and plugin installer flows.
- **Important symbols/config:** Favorite/available plugin labels, toolbar actions, installer confirmation/security warnings, CLI installer argument help.
- **Dependencies/integration:** `plasmasearch` QML + plugin installer C++ jobs (PackageKit/script/zypper backends).
- **Risks:** Security-warning strings are long and must be clear; untranslated segments can weaken trust prompts.
- **Study notes:** Good source for plugin install threat-model messaging in KDE UI.

## `sources/desktop/plasma-desktop/po/pa/kcm_recentFiles.po`
- **Purpose:** Punjabi localization for recent files/activity history retention and clearing policies.
- **Important symbols/config:** `kactivitymanagerd_plugins_settings.kcfg` labels, forget-range actions, retention pluralization.
- **Dependencies/integration:** KCM backend (`kcm_recentFiles.cpp`) + Qt Designer UI (`RecentFiles.ui`), tied to ActivityManager scoring plugin settings.
- **Risks:** Policy wording (“exclude applications not on list”) must remain unambiguous for privacy expectations.
- **Study notes:** Includes explicit time-window forgetting actions (hour/day/everything).

## `sources/desktop/plasma-desktop/po/pa/kcm_smserver.po`
- **Purpose:** Punjabi localization for session manager KCM (logout confirmation, session restore policy, firmware restart-to-setup).
- **Important symbols/config:** `smserversettings.kcfg` keys, QML inlinemessages for firmware request results, ignored-apps field help.
- **Dependencies/integration:** Session restore subsystem + firmware reboot request support.
- **Risks:** Firmware/UEFI wording differences matter; mistranslation may mislead about next-boot behavior.
- **Study notes:** Includes newer “Save Session” explanatory help text for manual restore mode.

## `sources/desktop/plasma-desktop/po/pa/kcm_solid_actions.po`
- **Purpose:** Punjabi strings for Solid device action editor (define predicates + command actions for device events).
- **Important symbols/config:** Predicate types (property/device interface/content conjunction/disjunction), parameter editor controls, command expansion placeholders (`%f`, `%d`, `%i`), parse/validation errors.
- **Dependencies/integration:** `ActionEditor`, `PredicateItem`, `SolidActions` classes and UI forms.
- **Risks:** Technical strings and command placeholder docs are partially untranslated; high chance of user misconfiguration.
- **Study notes:** One of the more logic-heavy translation files; valuable for understanding legacy Solid action rule model.

## `sources/desktop/plasma-desktop/po/pa/kcm_splashscreen.po`
- **Purpose:** Punjabi localization for splash screen theme selection KCM.
- **Important symbols/config:** “None” option semantics, preview/remove actions, deletion constraints (active/system themes), `splashscreensettings.kcfg`.
- **Dependencies/integration:** KCM backend (`kcm.cpp`) and QML list/actions.
- **Risks:** Removal tooltips differ by reason (active vs system-installed); clarity needed to avoid confusion.
- **Study notes:** Smaller module; mostly theme management copy.

## `sources/desktop/plasma-desktop/po/pa/kcm_tablet.po`
- **Purpose:** Punjabi localization for drawing tablet KCM (display mapping, stylus/pad actions, calibration, tester).
- **Important symbols/config:** Orientation/mapping modes, action typing (keyboard/mouse/pen/scroll/application-defined), calibration workflow text, tester event log formats.
- **Dependencies/integration:** `kcmtablet.cpp`, `inputsequence.cpp`, many QML tabs/dialogs (`Display`, `Pen`, `Pad`, `Tester`, `Calibration`).
- **Risks:** Large number of untranslated strings; this can significantly reduce usability for complex tablet setup.
- **Study notes:** Rich contextual messages make it a strong reference for advanced input-device UX in Plasma.

## `sources/desktop/plasma-desktop/po/pa/kcm_touchpad.po`
- **Purpose:** Punjabi localization for touchpad KCM (enablement, acceleration, scrolling, click/tap gestures, device selection).
- **Important symbols/config:** Backend error strings (X11/Wayland), many gesture-mode and click-method options in QML, contextual help tooltips.
- **Dependencies/integration:** Multiple backends (`kwin_wayland`, `xlib`) + KCM orchestration (`kcm.cpp`) + QML UI.
- **Risks:** Frequent untranslated/new strings in behavior-rich UI; ambiguous gesture text can cause wrong interaction expectations.
- **Study notes:** Shows transition from older terminology to clearer sentence-based options.

## `sources/desktop/plasma-desktop/po/pa/kcm_touchscreen.po`
- **Purpose:** Punjabi localization for touchscreen mapping KCM (device enable and target display mapping).
- **Important symbols/config:** Automatic target option, device-list formatting, placeholder guidance when no touchscreen exists.
- **Dependencies/integration:** `kcmtouchscreen.cpp` + minimal `ui/main.qml`.
- **Risks:** Compact module; low structural risk, but untranslated helper text can still impair setup.
- **Study notes:** Small, focused file useful as baseline for simple device-mapping KCM localization.

