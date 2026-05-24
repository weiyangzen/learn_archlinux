# Research: sources/desktop/plasma-desktop/po/fi/kcm_device_automounter.po

Source group: `group-012051-306a82dbb8a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/fi/kaccess.po`
- **Purpose:** Finnish localization for the `kaccess` accessibility helper (AccessX gestures, modifier/lock key state notifications, screen reader toggle prompts).
- **Important symbols/config:** Header metadata (`POT-Creation-Date: 2026-05-09`, `PO-Revision-Date: 2021-01-04`), many `kaccess.cpp` state strings, plural config `nplurals=2`.
- **Dependencies:** Tied to `kaccess.cpp` and `main.cpp` message IDs/context; relies on KDE i18n extraction (`kde-format`).
- **Integration role:** Supplies runtime UI/notification text for accessibility key-state UX in Plasma.
- **Risks:** Very old PO revision vs 2026 POT; typo risk visible (`"Alr Gr"`), legacy obsolete entries are large and can hide drift.
- **Study notes:** Prioritize auditing active (non-`#~`) entries first; compare with latest template for missing/changed msgids and consistency of “activate/deactivate” terminology.

## `sources/desktop/plasma-desktop/po/fi/kcm_access.po`
- **Purpose:** Finnish localization for Accessibility KCM (keyboard filters, sticky keys, bell, zoom/magnifier, screen reader, color correction, shake pointer, invert).
- **Important symbols/config:** Extensive `.kcfg` labels and QML UI contexts; many `@option/@label/@info` contexts; several `#, fuzzy` entries.
- **Dependencies:** Maps to `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, and many `ui/*.qml` files.
- **Integration role:** User-facing text layer for a large multi-tab accessibility control module.
- **Risks:** Fuzzy strings indicate pending review; some new English strings remain untranslated/empty (`msgstr ""` in a few items); terminology shifts (“cursor”→“pointer”) may be inconsistent.
- **Study notes:** Validate fuzzy entries in high-visibility controls first (sidebar categories, toggles, tooltips); verify accessible-label contexts remain semantically short/clear.

## `sources/desktop/plasma-desktop/po/fi/kcm_activities.po`
- **Purpose:** Finnish strings for Activities KCM (create/edit/delete activity, per-activity behavior toggles, switching shortcut).
- **Important symbols/config:** `activityconfig.cpp` and `ui/ActivityEditor.qml` / `ui/main.qml` text; includes modern context labels.
- **Dependencies:** Activity Manager backend naming and QML dialogs/buttons.
- **Integration role:** Provides management UX text for Plasma Activities.
- **Risks:** Contains fuzzy entries in new contexted strings; deletion confirmation phrasing must remain unambiguous.
- **Study notes:** Check consistency between “aktiviteetti” forms across title/tooltips/dialog actions to avoid mixed register.

## `sources/desktop/plasma-desktop/po/fi/kcm_baloofile.po`
- **Purpose:** Finnish localization for File Search/Baloo KCM (indexing mode, locations include/exclude, pause/resume, delete index data).
- **Important symbols/config:** Main options in `ui/main.qml` including indexing scope radios and status strings.
- **Dependencies:** Baloo indexer service state and KCM UI logic.
- **Integration role:** User messaging around indexing tradeoffs and data cleanup.
- **Risks:** Several fuzzy/new-context entries; one active string appears untranslated (`"Nothing (disable indexing entirely)"` empty msgstr).
- **Study notes:** Audit destructive-warning text carefully (delete index data) and ensure action labels align with actual backend behavior.

## `sources/desktop/plasma-desktop/po/fi/kcm_desktoppaths.po`
- **Purpose:** Finnish strings for standard user folders KCM (Desktop/Documents/Downloads/etc., now including Projects).
- **Important symbols/config:** `ui/main.qml` path labels + tooltip/accessible descriptions; shared chooser button text in `ui/UrlRequester.qml`.
- **Dependencies:** XDG user-dirs/path settings backend and path picker component.
- **Integration role:** Localizes folder semantics used across Plasma file dialogs/workflows.
- **Risks:** New “Projects folder” entries are fuzzy; inaccurate folder semantics can confuse defaults across apps.
- **Study notes:** Verify consistent Finnish naming between this KCM and file manager/app dialogs using same XDG dirs.

## `sources/desktop/plasma-desktop/po/fi/kcm_device_automounter.po`
- **Purpose:** Finnish localization for removable-device automount settings KCM.
- **Important symbols/config:** UI text from `DeviceAutomounterKCM.ui`; model labels/status from `DeviceModel.cpp` (`On Login`, `On Attach`, device groups).
- **Dependencies:** Solid hardware inventory and automount policy configuration.
- **Integration role:** Explains global policy + per-device overrides for automount behavior.
- **Risks:** PO revision is old (2021) vs 2026 POT; one key explanatory string is fuzzy and changed plurality/scope.
- **Study notes:** Recheck long explanatory paragraphs for correctness after upstream wording changes (“device” vs “devices”).

## `sources/desktop/plasma-desktop/po/fi/kcm_gamecontroller.po`
- **Purpose:** Finnish localization for game controller KCM (device info, button/axis state viewer, pointer/keyboard emulation option).
- **Important symbols/config:** Device/controller type enums from `device.cpp`; live status labels in `ui/main.qml`.
- **Dependencies:** Gamepad input subsystem and KCM QML diagnostics views.
- **Integration role:** Presents detected hardware capabilities and optional desktop-integration behavior.
- **Risks:** Some msgstr are empty (e.g., `Throttle`, Joy-Con variants, new feature text), causing fallback English in Finnish UI.
- **Study notes:** Prioritize untranslated hardware-type/action strings; ensure consistency for borrowed terms (e.g., “pointer”, “controller”).

## `sources/desktop/plasma-desktop/po/fi/kcm_kded.po`
- **Purpose:** Finnish strings for Background Services (kded6) KCM (start/stop services, autoload toggles, filters).
- **Important symbols/config:** Error/status messages from `kcmkded.cpp`; grouping/filter/action labels in `ui/main.qml`.
- **Dependencies:** `kded6` daemon communication and service metadata.
- **Integration role:** User control panel for startup and on-demand KDE services.
- **Risks:** One active string appears to preserve upstream typo semantics (“saved changed”); fuzzy contexts in UI status labels.
- **Study notes:** Confirm final source wording upstream and sync translated error grammar; service action labels should stay imperative and short.

## `sources/desktop/plasma-desktop/po/fi/kcm_keyboard.po`
- **Purpose:** Finnish localization for keyboard KCM (model/layouts, repeat settings, switching behavior, shortcuts, preview tool).
- **Important symbols/config:** `bindings.cpp`, `keyboardmodel.cpp`, `tastenbrett/main.cpp`, extensive `ui/*.qml`.
- **Dependencies:** XKB model/layout data, shortcut bindings system, preview application.
- **Integration role:** Core input-method configuration UX for Plasma desktop and phone form factor.
- **Risks:** High complexity and many contexts increase consistency risk; some wording appears typo-prone in source text blocks.
- **Study notes:** Validate terminology matrix (`layout`, `variant`, `shortcut`, `legacy`) across tabs; test with both desktop and `main_phone.qml` flows.

## `sources/desktop/plasma-desktop/po/fi/kcm_keys.po`
- **Purpose:** Finnish localization for global shortcuts KCM (applications/commands/system/common actions, import/export schemes, conflict resolution).
- **Important symbols/config:** Conflict dialogs in `kcm_keys.cpp`; model categories; detailed QML editor/import/export dialogs.
- **Dependencies:** Global accelerator daemon/service and shortcut persistence model.
- **Integration role:** Critical user-facing layer for editing system-wide keybindings.
- **Risks:** Some entries fuzzy; conflict dialog wording must remain precise to prevent accidental reassignment.
- **Study notes:** Review accessibility labels for edit/delete/add controls; ensure consistent translation of “scheme” vs “shortcut”.

## `sources/desktop/plasma-desktop/po/fi/kcm_krunnersettings.po`
- **Purpose:** Finnish strings for KRunner settings KCM (position, history mode, plugin configuration entrypoint).
- **Important symbols/config:** `ui/main.qml` grouped radio options for history behavior and clear-history actions by activity scope.
- **Dependencies:** KRunner history store, Activities integration, plugin settings module.
- **Integration role:** Lightweight policy/settings front for launcher search behavior.
- **Risks:** Old PO revision (2023) vs newer POT; multiple fuzzy entries in core options.
- **Study notes:** Verify translated distinctions between suggestions vs auto-complete; these options are easy to mistranslate semantically.

## `sources/desktop/plasma-desktop/po/fi/kcm_landingpage.po`
- **Purpose:** Finnish localization for quick settings landing page (theme quick switch, animation speed, click behavior, links to common KCMs).
- **Important symbols/config:** `.kcfg` keys for color scheme/click mode/look-and-feel; `ui/main.qml` groups and explanatory hints.
- **Dependencies:** Global theme/look-and-feel packages, KDE globals settings.
- **Integration role:** First-stop high-level personalization UX.
- **Risks:** Several fuzzy labels in central UI sections; short labels need tight consistency with actual behavior toggles.
- **Study notes:** Check sentence-fragment translations (“Clicking files or folders: opens/selects”) for grammatical fit in assembled UI.

## `sources/desktop/plasma-desktop/po/fi/kcm_plasmasearch.po`
- **Purpose:** Finnish localization for Plasma Search plugin management and plugin installer flows.
- **Important symbols/config:** `plasmasearch/ui/main.qml` plugin favorites/enablement; `plugininstaller/*` install/uninstall warnings, confirmations, errors.
- **Dependencies:** KRunner/Application Launcher plugin framework, PackageKit/script installer paths.
- **Integration role:** Governs search plugin prioritization and trusted-install messaging.
- **Risks:** Security warning text is safety-critical; mistranslation can weaken user caution. Some toolbar strings are fuzzy.
- **Study notes:** Keep risk/consent language explicit and consistent with security intent; verify “favorite” semantics in ordering UI.

## `sources/desktop/plasma-desktop/po/fi/kcm_recentFiles.po`
- **Purpose:** Finnish strings for recent files/activity history retention and clearing KCM.
- **Important symbols/config:** `kactivitymanagerd_plugins_settings.kcfg` keys, time-range actions in `kcm_recentFiles.cpp`, classic `RecentFiles.ui`.
- **Dependencies:** Activity Manager resource scoring/history backend.
- **Integration role:** Privacy/history retention controls for recent documents usage.
- **Risks:** Mixed old UI technology (`.ui`) plus settings text can drift from newer KCM patterns; phrasing around include/exclude app lists must be exact.
- **Study notes:** Validate retention unit handling (`month/months`) and “For ” prefix composition with Finnish spacing grammar.

## `sources/desktop/plasma-desktop/po/fi/kcm_smserver.po`
- **Purpose:** Finnish localization for session management KCM (logout confirmation, session restore mode, ignored apps, firmware/UEFI reboot option).
- **Important symbols/config:** `smserversettings.kcfg` and `ui/main.qml` with inline status messages and firmware actions.
- **Dependencies:** Plasma session manager and firmware-setup restart request path.
- **Integration role:** Controls login-session restore policy and power/logout UX defaults.
- **Risks:** Contains fuzzy status strings; UEFI vs generic firmware wording split may confuse if not kept consistent.
- **Study notes:** Review sentence fragments built from prefix/suffix labels; ensure ignored-apps help text examples remain technically accurate.

## `sources/desktop/plasma-desktop/po/fi/kcm_solid_actions.po`
- **Purpose:** Finnish localization for Solid device actions editor (rules/predicates, command templates, add/edit/remove custom actions).
- **Important symbols/config:** `ActionEditor.*`, `PredicateItem.cpp`, `SolidActions.*`, and desktop-file generator metadata.
- **Dependencies:** Solid hardware interfaces and predicate parser for device conditions.
- **Integration role:** Advanced automation layer for device-triggered actions.
- **Risks:** PO revision is old (2021); technical predicate/operator terms are dense and easy to mistranslate (`conjunction/disjunction/match`).
- **Study notes:** Validate command placeholder docs (`%f/%d/%i`) carefully; incorrect translation here can break user-authored actions.

## `sources/desktop/plasma-desktop/po/fi/kcm_splashscreen.po`
- **Purpose:** Finnish strings for splash screen KCM (select/preview/remove themes, fetch new themes).
- **Important symbols/config:** `kcm.cpp` default/no-splash text and delete restrictions; `splashscreensettings.kcfg`; `ui/main.qml` actions/tooltips.
- **Dependencies:** Splash theme plugin infrastructure and KNewStuff retrieval path.
- **Integration role:** Startup visual experience customization.
- **Risks:** Old PO revision (2023) vs 2026 POT; multiple fuzzy tooltips around remove/uninstall behavior.
- **Study notes:** Ensure distinction between “cannot delete active” and “cannot delete system-installed” remains clear in short tooltip space.

## `sources/desktop/plasma-desktop/po/fi/kcm_tablet.po`
- **Purpose:** Finnish localization for drawing tablet KCM (device mapping, stylus/pad actions, calibration, tester).
- **Important symbols/config:** `inputsequence.cpp`, `kcmtablet.cpp`, many QML tabs (`Display`, `Pen`, `Pad`, `Calibration`, `Tester`, action dialogs).
- **Dependencies:** Tablet input stack, screen mapping/orientation data, per-button binding model.
- **Integration role:** End-to-end tablet configuration and diagnostics UX in Plasma.
- **Risks:** Some active strings still empty (`Sync with mouse cursor`, a MissingPadTab explanation), plus fuzzy labels in key controls.
- **Study notes:** High interaction complexity: verify terminology consistency for ring/dial/pad/pen and for mapping modes (“Stretch and Fill”, aspect ratio, portion mapping).

