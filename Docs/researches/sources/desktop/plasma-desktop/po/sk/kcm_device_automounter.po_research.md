# Research: sources/desktop/plasma-desktop/po/sk/kcm_device_automounter.po

Source group: `group-012259-03f4e3de395d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/sk/kaccess.po`
- **Purpose:** Slovak localization for the `kaccess` accessibility helper daemon/UI strings (AccessX, modifier/lock key feedback, gesture confirmations, screen reader toggle).
- **Important symbols/config:** `msgid/msgstr`, plural forms (`nplurals=3`), context tags (`msgctxt`), source anchors in `kaccess.cpp`/`main.cpp`.
- **Dependencies:** Runtime strings come from `kaccess.cpp` logic (state-change notifications, confirmation dialogs) and KDE i18n loading.
- **Integration role:** Supplies user-visible text for accessibility notifications and confirmation flows in Plasma.
- **Risks:** PO revision is old (`2020-12-18`) vs POT (`2026-05-09`), increasing risk of stale terms; archived obsolete strings (`#~`) indicate churn and possible terminology drift.
- **Study notes:** Focus on AccessX feature matrix (Slow/Bounce/Sticky/Mouse keys) and placeholder interpolation `%1..%4` correctness in multi-option dialog text.

## `sources/desktop/plasma-desktop/po/sk/kcm_access.po`
- **Purpose:** Slovak localization for Accessibility KCM (keyboard accessibility, bell, screen reader, zoom/magnifier, shake pointer, invert, color correction).
- **Important symbols/config:** Many `.kcfg` entry labels and QML section labels (`ui/*.qml`), plus Orca setup error strings from `kcmaccess.cpp`.
- **Dependencies:** KCM backend (`kcmaccess.cpp`), KConfigXT schemas (`kcmaccessibility*.kcfg`), QML pages, KWin effects and Orca integration.
- **Integration role:** Bridges low-level accessibility options into translated System Settings UI.
- **Risks:** Mixed-language output exists (several English strings left untranslated), and some Slovak strings appear semantically wrong (e.g., repeated “Či zatriasť kurzorom je zapnuté” for unrelated settings).
- **Study notes:** Prioritize QA on untranslated/incorrect strings in `Invert.qml`, `ModifierKeys.qml`, `ScreenReader.qml`, `ZoomMagnifier.qml`, and plugin toggles.

## `sources/desktop/plasma-desktop/po/sk/kcm_activities.po`
- **Purpose:** Slovak localization for Activities KCM (create/edit/delete activity, per-activity behavior allowances).
- **Important symbols/config:** `ActivityEditor.qml` and `main.qml` labels for name/description/icon, tracking/privacy-ish toggles, deletion confirmation.
- **Dependencies:** Activity manager backend (`activityconfig.cpp`) and QML editor list UI.
- **Integration role:** User-facing language for Plasma Activities lifecycle and settings.
- **Risks:** PO revision `2023-11-11` is older than POT `2026-01-08`; likely missing newer strings.
- **Study notes:** Verify translation consistency around “tracking file and app use” (privacy-sensitive wording).

## `sources/desktop/plasma-desktop/po/sk/kcm_baloofile.po`
- **Purpose:** Slovak localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** Index mode options (none/names/content), hidden file indexing, include/exclude locations, pause/resume indexer, delete index data prompt with `%1`.
- **Dependencies:** QML UI (`ui/main.qml`) and Baloo indexer control backend.
- **Integration role:** Controls discoverability/search behavior across KRunner/launcher/KDE apps through translated policy UI.
- **Risks:** Destructive-action wording must stay clear (delete index data and reindex implications).
- **Study notes:** Confirm `%1` size interpolation and UX clarity around disabling indexing side effects.

## `sources/desktop/plasma-desktop/po/sk/kcm_desktoppaths.po`
- **Purpose:** Slovak localization for standard user directories KCM (Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** Labels/tooltips for each XDG-like folder and chooser action in `UrlRequester.qml`.
- **Dependencies:** QML UI and backend writing path settings (likely xdg-user-dirs/KDE config).
- **Integration role:** Localized control point for default save/open locations used by apps.
- **Risks:** Incorrect phrasing can mislead data-location expectations; several strings imply load/save semantics broadly.
- **Study notes:** Ensure folder naming conventions match Slovak locale norms and filesystem expectations.

## `sources/desktop/plasma-desktop/po/sk/kcm_device_automounter.po`
- **Purpose:** Slovak localization for removable-device automount policy KCM.
- **Important symbols/config:** Automount-on-login/attach toggles, “unknown devices” behavior, per-device overrides in `DeviceModel.cpp`.
- **Dependencies:** UI (`DeviceAutomounterKCM.ui`), device model logic (`DeviceModel.cpp`), Solid/UDisks stack.
- **Integration role:** Governs mount policy and per-device remembered-state behavior.
- **Risks:** Old revision (`2022-06-26`) vs POT `2026-01-23`; policy strings are long and subtle, prone to mistranslation affecting security/usability.
- **Study notes:** Validate distinctions among “all removable media”, “known devices”, and remembered/manual-mount semantics.

## `sources/desktop/plasma-desktop/po/sk/kcm_gamecontroller.po`
- **Purpose:** Slovak localization for game controller KCM (device introspection, mapping state, pointer/keyboard emulation policy).
- **Important symbols/config:** Device/controller type enums, button labels, connection type labels, status placeholders.
- **Dependencies:** Backend C++ models (`device.cpp`, `buttonmodel.cpp`, etc.) plus QML detail panes.
- **Integration role:** Presents per-controller diagnostics and behavior toggles in System Settings.
- **Risks:** At least one suspicious translation mismatch (`Right analog stick` mapped to “Pozícia:”); could confuse testing/mapping.
- **Study notes:** Review enum coverage for newer controller types and consistency of action/button terminology.

## `sources/desktop/plasma-desktop/po/sk/kcm_kded.po`
- **Purpose:** Slovak localization for background services manager KCM (`kded6` services).
- **Important symbols/config:** Start/stop errors, startup auto-load toggles, running/not-running filters, advisory warnings.
- **Dependencies:** `kcmkded.cpp` service-control calls and QML service list/actions.
- **Integration role:** Localization for managing daemonized KDE services and startup behavior.
- **Risks:** Critical typo in error text (“saved changed” source typo is visible); operator-facing errors must remain clear.
- **Study notes:** Confirm localized wording distinguishes startup enablement from current running state.

## `sources/desktop/plasma-desktop/po/sk/kcm_keyboard.po`
- **Purpose:** Slovak localization for Keyboard KCM (layouts, model, repeat, switching behavior, legacy shortcuts).
- **Important symbols/config:** Actions from `bindings.cpp`, layout dialog strings, switching policy options, repeat delay/rate units.
- **Dependencies:** XKB models/options, KGlobalAccel bindings, QML pages (`main.qml`, `Switching.qml`, etc.), preview app (`tastenbrett`).
- **Integration role:** Central localized UX for keyboard hardware + layout behavior configuration.
- **Risks:** Mixed translation quality in long informational strings; some terminology complexity around legacy X11 vs Wayland behavior.
- **Study notes:** Pay attention to switching scope semantics (“all windows/current app/current window”) and shortcut conflict clarity.

## `sources/desktop/plasma-desktop/po/sk/kcm_keys.po`
- **Purpose:** Slovak localization for global/custom shortcuts KCM.
- **Important symbols/config:** Conflict-resolution dialogs with rich placeholders, import/export shortcut schemes (`*.kksrc`), custom command editor.
- **Dependencies:** `globalaccelmodel`, `kcm_keys.cpp`, QML delegate/editor pages, global shortcuts daemon.
- **Integration role:** Manages platform-wide action bindings across apps/services/commands.
- **Risks:** High placeholder density (`%1..%5`, `<shortcut>`, `<application>`) makes formatting errors impactful.
- **Study notes:** Validate accessibility labels and destructive actions (“remove all shortcuts”) for precise wording.

## `sources/desktop/plasma-desktop/po/sk/kcm_krunnersettings.po`
- **Purpose:** Slovak localization for KRunner behavior settings (position/history mode/clear history/plugin config entrypoint).
- **Important symbols/config:** History mode radios (`disabled/suggestions/auto-complete`), clear-history scope (all activities/current activity).
- **Dependencies:** QML settings page and KRunner/activity history backend.
- **Integration role:** Localized UX for launcher search behavior policy.
- **Risks:** Older revision (`2023-07-16`) vs POT `2026-03-19`; probable missing newer strings.
- **Study notes:** Differentiate this KCM from plugin-management KCM (`kcm_plasmasearch`) to avoid overlap confusion.

## `sources/desktop/plasma-desktop/po/sk/kcm_landingpage.po`
- **Purpose:** Slovak localization for Settings landing/quick settings page (theme mode, animation speed, click behavior, shortcuts to common pages).
- **Important symbols/config:** KConfig keys for look-and-feel, single-click, automatic day/night theme switching, animation factor.
- **Dependencies:** `landingpage_kdeglobalssettings.kcfg` and QML quick-settings UI.
- **Integration role:** First-stop UX layer exposing common personalization/behavior toggles.
- **Risks:** Ambiguity risk in behavioral sentence fragments (“Clicking files or folders …” must stay grammatically coherent).
- **Study notes:** Check consistency between “single-click opens” vs “single-click selects” modes.

## `sources/desktop/plasma-desktop/po/sk/kcm_plasmasearch.po`
- **Purpose:** Slovak localization for Plasma Search plugin management KCM.
- **Important symbols/config:** “Favorite Plugins” vs “Available Plugins”, favorite toggles, “Configure KRunner…”, “Get New Plugins…”, plugin installer warnings.
- **Dependencies:** `plasmasearch` UI/backend + plugin installer subcomponents (script/packagekit/zypper jobs).
- **Integration role:** Controls plugin enablement/prioritization and installation/uninstallation workflows.
- **Risks:** Security-warning strings are long and critical; mistranslation can weaken informed consent.
- **Study notes:** Review install/uninstall confirmation language and terminal/script error reporting consistency.

## `sources/desktop/plasma-desktop/po/sk/kcm_recentFiles.po`
- **Purpose:** Slovak localization for recent files/activity history retention KCM.
- **Important symbols/config:** Retention period (“Forever”, month pluralization), selective forgetting windows, per-app allow/block lists.
- **Dependencies:** `kcm_recentFiles.cpp`, KConfig plugin settings (`kactivitymanagerd_plugins_settings.kcfg`), Qt widget UI.
- **Integration role:** Governs history retention/privacy behavior for activity tracking.
- **Risks:** Confirmation/status text “Cleared the activity history.” translated like an imperative; may read oddly.
- **Study notes:** Validate plural handling and policy terms (“exclude apps not on list”) for privacy clarity.

## `sources/desktop/plasma-desktop/po/sk/kcm_smserver.po`
- **Purpose:** Slovak localization for session management KCM (logout confirmation, session restore mode, ignored apps, firmware reboot option).
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `loginMode`, `excludeApps`), QML radio/check options, firmware restart messages.
- **Dependencies:** Session manager backend, firmware restart capability, QML UI.
- **Integration role:** Defines login/logout restoration policy and related UX text.
- **Risks:** User-impactful semantics around “manual save session” vs “last logout”; must avoid ambiguity.
- **Study notes:** Confirm X11 executable-name note and desktop-file-id guidance in ignored-apps help text.

## `sources/desktop/plasma-desktop/po/sk/kcm_solid_actions.po`
- **Purpose:** Slovak localization for Solid device action editor (rules/predicates and command execution per device conditions).
- **Important symbols/config:** Predicate types (property match, conjunction/disjunction, device interface match), command expansions `%f/%d/%i`, action add/edit/remove UI.
- **Dependencies:** C++ editor/model classes (`ActionEditor`, `PredicateItem`, `SolidActions`) and Qt Designer `.ui` files.
- **Integration role:** Enables user-defined automations for device events via Solid.
- **Risks:** Very technical wording; invalid predicate/action error clarity is crucial to avoid broken actions.
- **Study notes:** Verify placeholder docs for command macros and logical operator translation accuracy (AND/OR semantics).

## `sources/desktop/plasma-desktop/po/sk/kcm_splashscreen.po`
- **Purpose:** Slovak localization for splash screen theme selection KCM.
- **Important symbols/config:** “None” special theme, preview/remove actions, deletion constraints (active/system-installed themes).
- **Dependencies:** KCM backend (`kcm.cpp`), splash settings KConfig, QML list/actions.
- **Integration role:** Localized UI for boot/login visual theme selection.
- **Risks:** Important guardrail messages (cannot delete active/system themes) must remain explicit.
- **Study notes:** Validate distinction between preview failure vs removal restrictions.

## `sources/desktop/plasma-desktop/po/sk/kcm_tablet.po`
- **Purpose:** Slovak localization for drawing tablet KCM (display mapping, stylus/pad button actions, calibration, tester).
- **Important symbols/config:** Mapping modes (“Stretch and Fill”, “Keep Aspect Ratio and Fit”, “Map to Portion”), action types (keyboard/mouse/pen/scroll/app-defined), calibration workflow text.
- **Dependencies:** Tablet backend (`kcmtablet.cpp`, `inputsequence.cpp`), extensive QML tabs/dialogs/tester.
- **Integration role:** Exposes full tablet input pipeline customization in System Settings.
- **Risks:** Many untranslated or partially translated English strings; some broken mixed-language sentences indicate QA gaps.
- **Study notes:** High-priority localization cleanup in `ActionDialog.qml`, `Calibration.qml`, `StylusTab.qml`, and device-managed-by-driver warning.

## `sources/desktop/plasma-desktop/po/sk/kcm_touchpad.po`
- **Purpose:** Slovak localization for touchpad configuration (device enablement, click/scroll/tap behavior, acceleration, gestures).
- **Important symbols/config:** Backend error messages (Wayland/X11), per-device selector, right/middle click emulation modes, natural scrolling, tap-and-drag options.
- **Dependencies:** Backend implementations (`kwin_wayland`, `x11/xlibbackend`), KCM controller (`kcm.cpp`), QML UI.
- **Integration role:** User-facing policy/control surface for pointer behavior on laptops and external touchpads.
- **Risks:** Misinterpretation of click emulation options can change core UX; warnings about latency and gaming interference are important.
- **Study notes:** Check semantic precision for “pressing vs tapping” and multi-finger mappings.

## `sources/desktop/plasma-desktop/po/sk/kcm_touchscreen.po`
- **Purpose:** Slovak localization for touchscreen device mapping KCM.
- **Important symbols/config:** Device enabled toggle, target display mapping, automatic mode, model/geometry labels.
- **Dependencies:** `kcmtouchscreen.cpp` model data + QML UI.
- **Integration role:** Minimal mapping/enablement UI for touch input routing.
- **Risks:** Small file but critical for multi-display setups; wrong mapping text can confuse hardware assignment.
- **Study notes:** Verify “Automatic” and target display wording aligns with tablet/touchpad mapping terminology for consistency.

