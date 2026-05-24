# Research: sources/desktop/plasma-desktop/po/ro/kcm_device_automounter.po

Source group: `group-012230-72b031d06ce0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ro/kaccess.po`
- Purpose: Romanian localization for the `kaccess` accessibility helper/daemon prompts (AccessX, modifier state notifications, confirmation dialogs).
- Important symbols/configuration: Messages tied to `kaccess.cpp` and `main.cpp`; heavy use of `%1..%4` placeholders; keyboard gesture copy (Shift 5x, Shift 8s); accessibility shortcut category text.
- Dependencies: `kaccess` runtime strings, KDE i18n (`kde-format`), and AccessX-related features (Slow/Bounce/Sticky/Mouse keys).
- Integration role: User-facing text for runtime notifications and dialogs when accessibility keyboard features toggle.
- Risks: At least one suspicious translation mismatch (`"The Meta key is now active."` translated as Alt active); many combinational confirmation strings increase placeholder-order error risk.
- Study notes: Verify placeholder quoting consistency (`„%1”` vs escaped quotes), and check all modifier-name strings against actual key map terminology.

## `sources/desktop/plasma-desktop/po/ro/kcm_access.po`
- Purpose: Romanian localization for the Accessibility KCM (QML UI + kcfg schema labels + backend errors).
- Important symbols/configuration: Strings map to `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg` entries, and QML pages (`Bell.qml`, `KeyboardFilters.qml`, `ZoomMagnifier.qml`, etc.).
- Dependencies: KWin effects (invert/zoom/shake), Orca integration (`gsettings`, `orca --setup`), Notifications KCM links, Wayland/X11-specific behavior text.
- Integration role: Provides all labels/help/tooltips for accessibility configuration across keyboard, mouse, bell, zoom, screen reader, and color correction.
- Risks: Very large surface area; context-sensitive identical labels (“Enable”, “Delay”) can regress if msgctxt is mishandled; old/fuzzy obsolete strings show active historical churn.
- Study notes: Audit terminology consistency (`maus/șoricel`, “apropiere/mărire”), and verify `%1` unit suffix plural behavior (`ms`, `px`, `min`) in UI.

## `sources/desktop/plasma-desktop/po/ro/kcm_activities.po`
- Purpose: Romanian localization for Activities KCM (activity creation/edit/delete UI).
- Important symbols/configuration: `activityconfig.cpp` + `ui/ActivityEditor.qml` and `ui/main.qml`; per-activity name/description/privacy/shortcut controls.
- Dependencies: Activity Manager backend and activity metadata controls.
- Integration role: Text for managing lifecycle and settings of Plasma Activities.
- Risks: Privacy semantics are sensitive (“tracking file and app use”); deletion confirmation must stay unambiguous.
- Study notes: Re-check older removed privacy strings to ensure current wording matches new policy model.

## `sources/desktop/plasma-desktop/po/ro/kcm_baloofile.po`
- Purpose: Romanian localization for File Search/Baloo indexing KCM.
- Important symbols/configuration: QML `ui/main.qml` text for index mode (none/names/content), hidden files, include/exclude locations, pause/resume, delete index data.
- Dependencies: Baloo indexer state/progress APIs, KRunner and launcher search integration messaging.
- Integration role: User controls for indexing scope and operational state.
- Risks: Destructive prompt (“Delete Index Data”) wording must clearly communicate reindex cost; status strings must align with backend states.
- Study notes: Validate space/quantity placeholder `%1` in storage-freeing text and consistency of “indexare/indexator”.

## `sources/desktop/plasma-desktop/po/ro/kcm_desktoppaths.po`
- Purpose: Romanian localization for Desktop Paths KCM (XDG user directories).
- Important symbols/configuration: `ui/main.qml` labels/tooltips for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects; `UrlRequester.qml`.
- Dependencies: XDG user-dir settings and folder chooser component.
- Integration role: Human-readable descriptions for default save/open locations across Plasma apps.
- Risks: Path semantics are user-critical; mistranslation can cause wrong expectations about file moves/defaults.
- Study notes: Confirm consistent folder naming style (e.g., “Dosar cu …” vs “Dosarul …”) and accessibility tooltip clarity.

## `sources/desktop/plasma-desktop/po/ro/kcm_device_automounter.po`
- Purpose: Romanian localization for removable-device automount KCM.
- Important symbols/configuration: Qt Designer UI (`DeviceAutomounterKCM.ui`) explanatory text plus `DeviceModel.cpp` states/categories and per-device tooltips.
- Dependencies: Solid device discovery, automount policy settings, remembered/unknown-device logic.
- Integration role: Exposes global and per-device automount behavior at login/attach.
- Risks: Long explanatory strings are policy-dense and easy to misread; “remembered device” concept must stay precise.
- Study notes: Check consistency between checkbox labels and explanatory paragraphs for unknown/familiar device behavior.

## `sources/desktop/plasma-desktop/po/ro/kcm_gamecontroller.po`
- Purpose: Romanian localization for Game Controller KCM diagnostics/config UI.
- Important symbols/configuration: `device.cpp` enums (device/controller/button/connection types), models (`axesmodel`, `buttonmodel`), and `ui/main.qml`.
- Dependencies: SDL/libinput-like controller metadata, live button/axis state reporting.
- Integration role: Device identification, status display, and pointer/keyboard emulation option text.
- Risks: Multiple active untranslated `msgstr ""` entries (e.g., Arcade Stick, pen/button labels, warnings) and fuzzy entries; visible mixed-language UI likely.
- Study notes: Prioritize filling untranslated hardware taxonomy strings and reviewing ambiguous “controller/pad/stick” Romanian equivalents.

## `sources/desktop/plasma-desktop/po/ro/kcm_kded.po`
- Purpose: Romanian localization for Background Services (`kded6`) KCM.
- Important symbols/configuration: Error/status strings in `kcmkded.cpp`; service list/filter/start/stop/startup toggles in QML.
- Dependencies: KDE Service Manager (`kded6`) DBus/service control.
- Integration role: User feedback for service lifecycle control and save/apply effects.
- Risks: One typo-like source text “saved changed” reflected in translation context; operational errors must stay explicit.
- Study notes: Validate consistency between per-service action labels and generic buttons (“Start %1” vs “Start Service”).

## `sources/desktop/plasma-desktop/po/ro/kcm_keyboard.po`
- Purpose: Romanian localization for Keyboard KCM (model/layout/repeat/switching/options/preview).
- Important symbols/configuration: Backend strings (`bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`), QML pages (`main.qml`, `Switching.qml`, `LayoutDialog.qml`, `KeyBindings.qml`), and `tastenbrett` preview warnings.
- Dependencies: XKB models/options/layouts, global shortcuts, OSD, Wayland/X11 behavior.
- Integration role: Core localization for keyboard hardware and layout workflow.
- Risks: Complex domain terminology and policy text; legacy-vs-modern shortcut paths can confuse if wording drifts.
- Study notes: Cross-check “layout/aranjament”, “switching/schimbare”, and “legacy shortcuts” terms for consistency across pages.

## `sources/desktop/plasma-desktop/po/ro/kcm_keys.po`
- Purpose: Romanian localization for Global Shortcuts KCM.
- Important symbols/configuration: Conflict dialogs in `kcm_keys.cpp`, model categories (`basemodel`, `standardshortcutsmodel`), and extensive QML for import/export/add/edit/delete shortcut schemes.
- Dependencies: Global shortcuts daemon/service, component/action models, scheme file format (`*.kksrc`).
- Integration role: End-user editing of app/system/common shortcut bindings and custom commands/scripts.
- Risks: Conflict resolution prompts are high-stakes; placeholder-rich multi-entity messages can break clarity if order is wrong.
- Study notes: Verify command/script chooser copy and accessibility labels for editing/capturing shortcuts.

## `sources/desktop/plasma-desktop/po/ro/kcm_krunnersettings.po`
- Purpose: Romanian localization for KRunner behavior settings KCM.
- Important symbols/configuration: `ui/main.qml` groups for screen position, history mode, scoped history clearing, and plugin-configuration entry point.
- Dependencies: KRunner history backend and activity-aware history actions.
- Integration role: Controls top/center position and suggestion/autocomplete behavior; routes to plugin config.
- Risks: History mode labels are subtle (“suggestions” vs “auto-complete”); easy UX ambiguity.
- Study notes: Ensure per-activity clear-history phrasing clearly distinguishes global vs current activity.

## `sources/desktop/plasma-desktop/po/ro/kcm_landingpage.po`
- Purpose: Romanian localization for System Settings landing/quick-settings page.
- Important symbols/configuration: `landingpage_kdeglobalssettings.kcfg` keys (theme, single-click, auto look-and-feel, animation factor) and QML quick controls.
- Dependencies: Global theme packages, KDE globals, animation speed and click behavior settings.
- Integration role: First-layer appearance/behavior toggles linking to deeper KCMs.
- Risks: Mixed “theme/look and feel/color scheme” terminology can confuse model boundaries.
- Study notes: Reconcile wording between “tematică globală” and underlying package concepts; verify day/night automatic theme tooltip clarity.

## `sources/desktop/plasma-desktop/po/ro/kcm_plasmasearch.po`
- Purpose: Romanian localization for Plasma Search plugin management KCM.
- Important symbols/configuration: `plasmasearch/kcm.h` section names; QML controls for favorite/available plugins and plugin ordering; plugin installer warnings/errors.
- Dependencies: KRunner/Application Launcher/Overview plugin ecosystem, PackageKit/scripts/zypper install flows.
- Integration role: Enables/disables/prioritizes search plugins and handles plugin installation UX.
- Risks: Security-sensitive confirmation text (scripts/binaries) must be precise; many warning variants increase maintenance burden.
- Study notes: Compare overlap with `kcm_krunnersettings` wording to avoid divergent terminology for plugin controls.

## `sources/desktop/plasma-desktop/po/ro/kcm_recentFiles.po`
- Purpose: Romanian localization for recent-files/activity-history retention KCM.
- Important symbols/configuration: `kactivitymanagerd_plugins_settings.kcfg` entries, `kcm_recentFiles.cpp` retention/forget presets, and `ui/RecentFiles.ui`.
- Dependencies: Activity Manager resource scoring/history backend.
- Integration role: Controls history duration, remember policy, per-app inclusion/exclusion.
- Risks: Policy labels (“exclude apps not on list”) can be misapplied if not crystal-clear.
- Study notes: Validate month pluralization and “For ” prefix composition in Romanian sentence flow.

## `sources/desktop/plasma-desktop/po/ro/kcm_smserver.po`
- Purpose: Romanian localization for session management/login-logout KCM.
- Important symbols/configuration: `smserversettings.kcfg` (confirm logout, leave option, login mode, excluded apps) and QML UI for restore policy + firmware restart entry.
- Dependencies: Plasma session restore subsystem and firmware-reboot request support.
- Integration role: Governs session restore style, ignored app list, and one-shot firmware setup reboot flow.
- Risks: Firmware messaging differs between UEFI/general firmware; must avoid ambiguity on next-boot behavior.
- Study notes: Check ignored-app identifier instructions (desktop file IDs vs X11 executables) for technical accuracy and readability.

## `sources/desktop/plasma-desktop/po/ro/kcm_solid_actions.po`
- Purpose: Romanian localization for Solid device action editor (custom actions on hardware events).
- Important symbols/configuration: `ActionEditor.*`, predicate logic strings (`Property Match`, conjunction/disjunction, interface match), command expansion tokens (`%f`, `%d`, `%i`), and `SolidActions.*`.
- Dependencies: Solid DeviceInterface classes, desktop-file generator tooling, predicate parser.
- Integration role: UI and diagnostics for defining/editing/removing device-triggered actions.
- Risks: PO is notably stale (`PO-Revision-Date: 2021-07-25` vs 2026 POT); high probability of missing/new untranslated strings.
- Study notes: Priority audit target for modernization and terminology refresh (predicate/requirement logic wording).

## `sources/desktop/plasma-desktop/po/ro/kcm_splashscreen.po`
- Purpose: Romanian localization for Splash Screen KCM.
- Important symbols/configuration: `kcm.cpp` default/none/remove constraints; `splashscreensettings.kcfg`; QML actions for get new/preview/remove and deletion constraints.
- Dependencies: Splash theme metadata and KNewStuff acquisition flow.
- Integration role: Select/preview/manage splash themes during Plasma startup.
- Risks: Distinguishing removable user themes vs non-removable system/active themes must remain explicit.
- Study notes: Verify consistency between “None” description and active-theme deletion restrictions.

## `sources/desktop/plasma-desktop/po/ro/kcm_tablet.po`
- Purpose: Romanian localization for drawing tablet KCM (display mapping, stylus/pad actions, calibration, testing).
- Important symbols/configuration: `kcmtablet.cpp` orientation/mapping enums, `inputsequence.cpp` action labels, and extensive QML (`DisplayTab`, `StylusTab`, `PadTab`, `ActionDialog`, `Calibration`, `Tester`).
- Dependencies: Tablet input stack, screen topology mapping, calibration backend, event tester.
- Integration role: Full tablet configuration surface, including button/ring/dial bindings and pressure curve tuning.
- Risks: Many active untranslated/fuzzy strings (mouse-button names, mapping modes, pad/stylus helper texts) indicate incomplete Romanian coverage.
- Study notes: Prioritize untranslated action/mapping strings and ensure technical terms (“dial/ring”, “map to portion”, pressure clamp text) are standardized.

