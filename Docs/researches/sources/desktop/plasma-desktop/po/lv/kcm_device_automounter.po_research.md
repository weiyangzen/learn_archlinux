# Research: sources/desktop/plasma-desktop/po/lv/kcm_device_automounter.po

Source group: `group-012146-ebce483ba1ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/lv/kaccess.po`
- **Purpose:** Latvian localization for the `kaccess` accessibility helper (AccessX gestures, modifier/lock key feedback, activation/deactivation confirmations).
- **Important symbols/config:** High density of runtime notifications and pluralized activation dialogs (`%1..%4` substitution-heavy prompts); translator metadata + Latvian plural form rule.
- **Dependencies:** Strings are consumed by `kaccess.cpp`/`main.cpp`; relies on KDE i18n formatting (`kde-format`, `msgctxt`).
- **Integration role:** User-facing text for keyboard accessibility toggles and warning flows in Plasma accessibility stack.
- **Risks:** Contains obsolete/fuzzy history; current strings look mostly complete, but subtle punctuation/spacing inconsistencies can degrade UX in confirmation dialogs.
- **Study notes:** Verify parameterized dialogs for grammatical correctness in Latvian when multiple feature names are inserted.

## `sources/desktop/plasma-desktop/po/lv/kcm_access.po`
- **Purpose:** Latvian localization for Accessibility KCM (bell, keyboard filters, modifier keys, mouse navigation, zoom/magnifier, invert, screen reader, shake pointer, color blindness correction).
- **Important symbols/config:** Large coverage of `.kcfg` labels and QML UI strings; many accessibility-context `msgctxt` markers and pluralized time/value suffixes (`ms`, `min`, `%1`).
- **Dependencies:** `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, and many `ui/*.qml`; references to Orca/gsettings/KWin effects.
- **Integration role:** Main translation surface for Accessibility settings pages in System Settings.
- **Risks:** One visible untranslated string (`"Sharpen screen content while zoomed in"`), plus legacy fuzzy/obsolete segments indicate active churn.
- **Study notes:** Prioritize completeness checks for new Zoom/Wayland-related strings and Orca error flows.

## `sources/desktop/plasma-desktop/po/lv/kcm_activities.po`
- **Purpose:** Latvian localization for Activities KCM (create/edit/delete activities, per-activity behavior toggles).
- **Important symbols/config:** Activity editor fields (icon/name/description), privacy/power behavior toggles, per-activity shortcut text.
- **Dependencies:** `activityconfig.cpp`, `ui/ActivityEditor.qml`, `ui/main.qml`.
- **Integration role:** Defines UI text for activity lifecycle and policy controls.
- **Risks:** Small catalog but high-impact destructive action text (delete confirmations) must stay unambiguous.
- **Study notes:** Re-check delete confirmation quoting/escaping and privacy wording for policy clarity.

## `sources/desktop/plasma-desktop/po/lv/kcm_baloofile.po`
- **Purpose:** Latvian localization for Baloo file indexing settings.
- **Important symbols/config:** Index mode radios (none/names/content), hidden files toggle, include/exclude paths, pause/resume, delete index data warning with `%1` size.
- **Dependencies:** `ui/main.qml` for Baloo KCM.
- **Integration role:** User guidance for search/indexing behavior impacting KRunner and app metadata.
- **Risks:** Data-loss/performance warnings must be precise; mistranslation could cause accidental index deletion.
- **Study notes:** Validate warning tone and the distinction between disabling indexing vs deleting stored index data.

## `sources/desktop/plasma-desktop/po/lv/kcm_desktoppaths.po`
- **Purpose:** Latvian localization for standard user folders path KCM (Desktop, Documents, Downloads, etc.).
- **Important symbols/config:** Folder labels and tooltip-style explanations; includes new “Projects folder” entries.
- **Dependencies:** `ui/main.qml`, `ui/UrlRequester.qml`.
- **Integration role:** Localized UX for XDG-like path management in Plasma settings.
- **Risks:** Contains active `fuzzy` markers for new Projects-related strings; possible stale translations.
- **Study notes:** Review semantic consistency (some tooltip text appears reused, potentially mismatched like “video” vs “image”).

## `sources/desktop/plasma-desktop/po/lv/kcm_device_automounter.po`
- **Purpose:** Latvian localization for removable-media automount policy KCM.
- **Important symbols/config:** Global/unknown-device automount semantics, per-device overrides (`On Login`, `On Attach`), “Forget Device”.
- **Dependencies:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`.
- **Integration role:** Text layer for safety/usability-critical automount decisions.
- **Risks:** Complex conditional wording can be misunderstood; impacts privacy/security of removable media handling.
- **Study notes:** Confirm terminology consistency for “known/remembered/unknown” devices across UI and help text.

## `sources/desktop/plasma-desktop/po/lv/kcm_gamecontroller.po`
- **Purpose:** Latvian localization for Game Controller KCM (device info and input state visualization).
- **Important symbols/config:** Device/controller type enums, button/axis labels, connection types, “use as pointer/keyboard” policy text.
- **Dependencies:** `device.cpp`, models (`axesmodel`, `buttonmodel`, `devicemodel`), `ui/main.qml`.
- **Integration role:** Localized diagnostics/configuration for controller integration in Plasma.
- **Risks:** Hardware taxonomy strings need consistency; mistranslation can confuse troubleshooting.
- **Study notes:** Verify brand/type naming conventions (Xbox/Sony/Switch) and button nomenclature in Latvian.

## `sources/desktop/plasma-desktop/po/lv/kcm_kded.po`
- **Purpose:** Latvian localization for background services manager (kded6) KCM.
- **Important symbols/config:** Start/stop failure messages, filters (`All/Running/Not Running`), startup auto-load toggles.
- **Dependencies:** `kcmkded.cpp`, `ui/main.qml`.
- **Integration role:** Operational UI text for service lifecycle control and error reporting.
- **Risks:** Error strings are user support critical; typo/grammar issues in failure messages can reduce diagnosability.
- **Study notes:** Check wording around auto-restarted services and manual start behavior in current environment.

## `sources/desktop/plasma-desktop/po/lv/kcm_keyboard.po`
- **Purpose:** Latvian localization for keyboard model/layout/repeat/switching KCM.
- **Important symbols/config:** Layout switching scopes, key repeat timing/rate units, spare layouts, shortcut configuration, preview app errors.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `ui/*.qml`, `tastenbrett/main.cpp`.
- **Integration role:** Core localization for multi-layout workflow and keyboard behavior tuning.
- **Risks:** One string appears semantically wrong (`"Switch keyboard layout to %1"` translated as error-like text), which can mislead users.
- **Study notes:** Audit dynamic action labels and switching dialog strings where `%1` is injected.

## `sources/desktop/plasma-desktop/po/lv/kcm_keys.po`
- **Purpose:** Latvian localization for global shortcuts KCM.
- **Important symbols/config:** Export/import scheme flow (`*.kksrc`), conflict resolution dialogs, custom command editor, category names.
- **Dependencies:** `kcm_keys.cpp`, models (`basemodel`, `globalaccelmodel`, `standardshortcutsmodel`), `ui/*.qml`.
- **Integration role:** Translation surface for shortcut management across apps/services/common actions.
- **Risks:** Conflict-resolution prompts are high-stakes; mistranslation may cause unintended reassignment.
- **Study notes:** Validate consistency of “shortcut/scheme/action” terminology and accessibility labels.

## `sources/desktop/plasma-desktop/po/lv/kcm_krunnersettings.po`
- **Purpose:** Latvian localization for KRunner behavior settings.
- **Important symbols/config:** Position (top/center), history modes (disabled/suggestions/autocomplete), clear-history per activity, plugin config link.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** User-facing text for launcher search UX behavior.
- **Risks:** Low complexity; main risk is ambiguity in history mode distinctions.
- **Study notes:** Confirm “suggestions” vs “auto-complete” wording maps clearly to behavior.

## `sources/desktop/plasma-desktop/po/lv/kcm_landingpage.po`
- **Purpose:** Latvian localization for Settings landing page quick controls (theme, animation speed, click behavior).
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` keys (color scheme, single-click, auto look-and-feel, animation factor), quick toggles in QML.
- **Dependencies:** `ui/main.qml`, `ui/LookAndFeelBox.qml`, KConfig entries.
- **Integration role:** First-touch UX text linking into broader appearance/behavior settings.
- **Risks:** Contains fuzzy/unfinished legacy entries; quick actions must stay concise and clear.
- **Study notes:** Reconcile terminology with `kcm_workspace` to avoid duplicate concepts translated differently.

## `sources/desktop/plasma-desktop/po/lv/kcm_plasmasearch.po`
- **Purpose:** Latvian localization for Plasma Search/KRunner plugin management and plugin installer dialogs.
- **Important symbols/config:** Favorites vs available plugin lists, installer safety confirmations, script/package install/uninstall messaging.
- **Dependencies:** `plasmasearch/ui/main.qml`, `plugininstaller/*` classes, `plasmasearch/kcm.h`.
- **Integration role:** Localized control plane for search plugin enablement and third-party plugin installation.
- **Risks:** Security-critical warnings (script execution, trust) must be exact; typo-level issues can affect user trust decisions.
- **Study notes:** Validate risk-language clarity and ensure “install vs mark installed” distinctions are obvious.

## `sources/desktop/plasma-desktop/po/lv/kcm_recentFiles.po`
- **Purpose:** Latvian localization for recent files/activity history retention KCM.
- **Important symbols/config:** Retention duration (months/forever), selective forgetting windows (hour/day/all), app allow/block behavior.
- **Dependencies:** `kcm_recentFiles.cpp`, `kactivitymanagerd_plugins_settings.kcfg`, `ui/RecentFiles.ui`.
- **Integration role:** Text for privacy/history policy control in activity tracking.
- **Risks:** Data-retention semantics are privacy-sensitive; “for”/duration grammar should be checked.
- **Study notes:** Verify plural handling in month strings and action labels for history clearing scopes.

## `sources/desktop/plasma-desktop/po/lv/kcm_smserver.po`
- **Purpose:** Latvian localization for session management KCM (logout confirmation, restore policy, firmware reboot target).
- **Important symbols/config:** Login restore modes, ignored apps list format, UEFI/firmware restart requests and errors.
- **Dependencies:** `smserversettings.kcfg`, `ui/main.qml`.
- **Integration role:** User messaging for session lifecycle and reboot-to-firmware behavior.
- **Risks:** Restart/firmware strings are operationally sensitive; ambiguity may cause unintended reboot behavior.
- **Study notes:** Check distinction between UEFI-specific and generic firmware path wording.

## `sources/desktop/plasma-desktop/po/lv/kcm_solid_actions.po`
- **Purpose:** Latvian localization for Solid device action editor (legacy QWidget-based module).
- **Important symbols/config:** Predicate/action editing vocabulary (property match, conjunction/disjunction, interface match), command expansion tokens `%f/%d/%i`.
- **Dependencies:** `ActionEditor.*`, `SolidActions.*`, `PredicateItem.cpp`, related `.ui` files.
- **Integration role:** Translation layer for defining device-triggered custom actions.
- **Risks:** Technical predicate wording is dense; errors can break rule comprehension and safe command authoring.
- **Study notes:** Ensure token descriptions stay exact; users rely on these for scripting/device rule correctness.

## `sources/desktop/plasma-desktop/po/lv/kcm_splashscreen.po`
- **Purpose:** Latvian localization for splash screen theme KCM.
- **Important symbols/config:** “None” theme behavior, preview/remove actions, deletion constraints (active/system themes).
- **Dependencies:** `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- **Integration role:** User-facing text for startup splash selection and management.
- **Risks:** Minimal; deletion constraints must remain explicit to prevent confusion.
- **Study notes:** Keep action wording consistent with other KCMs using “Get New…/Remove”.

## `sources/desktop/plasma-desktop/po/lv/kcm_tablet.po`
- **Purpose:** Latvian localization for drawing tablet KCM (display mapping, stylus, pad buttons/rings/dials, calibration, tester).
- **Important symbols/config:** Orientation/mapping modes, action binding modes (keyboard/mouse/pen/scroll), calibration workflow, pressure curve and range.
- **Dependencies:** `kcmtablet.cpp`, `inputsequence.cpp`, many `ui/*.qml` components.
- **Integration role:** Comprehensive configuration text for tablet hardware behavior in Plasma.
- **Risks:** Very broad and technical; mistranslated controls can cause unusable input mappings.
- **Study notes:** Validate consistency across “button/ring/dial” terminology and calibration instructions with countdown/revert semantics.

## `sources/desktop/plasma-desktop/po/lv/kcm_touchpad.po`
- **Purpose:** Latvian localization for touchpad KCM across Wayland/X11 backends.
- **Important symbols/config:** Backend errors, enable/disable logic, acceleration/scrolling/tap/click emulation modes, device hotplug status messages.
- **Dependencies:** `backends/kwin_wayland/*`, `backends/x11/*`, `kcm.cpp`, `ui/main.qml`.
- **Integration role:** Main user text for pointer gesture/click behavior tuning.
- **Risks:** Contains fuzzy/new wording shifts from “touchpad” to “pointer device”; partial inconsistency may confuse users.
- **Study notes:** Focus review on recently generalized strings and behavioral tooltips (latency/gesture side effects).

## `sources/desktop/plasma-desktop/po/lv/kcm_touchscreen.po`
- **Purpose:** Latvian localization for touchscreen KCM (device enable + target display mapping).
- **Important symbols/config:** Device selector, enabled toggle, automatic display mapping.
- **Dependencies:** `kcmtouchscreen.cpp`, `ui/main.qml`.
- **Integration role:** Lightweight text surface for touchscreen-to-display assignment.
- **Risks:** Low complexity; ensure “Automatic” mapping is clearly understood.
- **Study notes:** Check consistency with tablet/touchpad device naming conventions.

## `sources/desktop/plasma-desktop/po/lv/kcm_workspace.po`
- **Purpose:** Latvian localization for workspace behavior KCM (tooltips/OSD, scrolling, clicking, DnD policy, tablet mode).
- **Important symbols/config:** Multiple KConfig backends (`workspaceoptions_*settings.kcfg`) and rich behavioral toggles; includes restart-needed notice for middle-click paste.
- **Dependencies:** `ui/main.qml`, KDE globals/KWin/Plasma settings schemas.
- **Integration role:** Cross-cutting behavior settings text used widely in desktop interaction.
- **Risks:** Contains fuzzy/renamed “Touch Mode”→“Tablet Mode” transitions; inconsistent terminology can mislead feature expectations.
- **Study notes:** Align wording with `kcm_landingpage` and `kcm_touch*` modules to keep interaction model coherent across settings.

