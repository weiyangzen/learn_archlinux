# Research: sources/desktop/plasma-desktop/po/da/kcm_device_automounter.po

Source group: `group-011990-c43767c5e215`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/da/kaccess.po`
- Purpose: Danish localization for the `kaccess` accessibility helper (AccessX gestures, sticky/slow/bounce/mouse keys, lock-key notifications, confirmation dialogs).
- Important symbols/configuration: Header metadata (`POT-Creation-Date: 2026-05-09`, `PO-Revision-Date: 2022-08-20`), many strings mapped to `kaccess.cpp` and `main.cpp`; includes translator contexts and `%1..%4` placeholder dialogs.
- Dependencies: KDE i18n runtime (`kde-format`), source string keys in `kaccess.cpp`, keyboard-accessibility feature naming consistency across modules.
- Integration role: Supplies end-user Danish text for runtime notifications and confirmation prompts when accessibility gestures or modifiers change state.
- Risks: Old revision date vs new POT suggests drift; several likely quality issues (e.g., `"Toggle Screen Reader On and Off" -> "Skift skærm"` appears truncated; punctuation/wording inconsistency like `Ctrl-tast` vs `Ctrl-tasten`).
- Study notes: High-value review targets are gesture-triggered warnings, `%1` placeholder correctness, and parity with newer terminology used in newer KCMs.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_access.po`
- Purpose: Danish localization for Accessibility KCM (QML UI + KConfig labels + backend error messages, including Orca and KWin effects).
- Important symbols/configuration: Many `.kcfg` entries (`kcmaccessibility*.kcfg`) and QML screens (`ActivationShortcuts.qml`, `Bell.qml`, `ZoomMagnifier.qml`, etc.); has many `#, fuzzy` markers.
- Dependencies: KCM backend (`kcmaccess.cpp`), KWin effect toggles, Orca setup execution, Plasma notifications KCM.
- Integration role: User-facing translation layer for almost all accessibility subpages (bell, keyboard filters, screen reader, shake pointer, zoom/magnifier, colorblind correction).
- Risks: Fuzzy entries and untranslated/new strings increase UX inconsistency risk; mixed old/new terminology (e.g., cursor/pointer migration) can confuse users.
- Study notes: Prioritize fuzzy cleanup, accessibility context labels (`@option`, `@label`, `@info`) and new Wayland/X11-specific hints.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_activities.po`
- Purpose: Danish strings for Activities KCM (create/edit/delete activities, activity-specific behavior toggles).
- Important symbols/configuration: `activityconfig.cpp` title plus `ui/ActivityEditor.qml` and `ui/main.qml` actions/dialogs.
- Dependencies: Activities backend/service, QML editor workflow, shortcut binding UI.
- Integration role: Localizes core activity lifecycle flows and permission-like toggles (tracking, auto screen-off, auto sleep/shutdown).
- Risks: Some fuzzy entries remain; activity deletion confirmation must stay precise to avoid destructive mistakes.
- Study notes: Verify wording consistency for “activity” actions and user-facing privacy/behavior toggles that replaced older strings.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_baloofile.po`
- Purpose: Danish localization for File Search/Baloo KCM (indexing mode, locations include/exclude, status/actions).
- Important symbols/configuration: `ui/main.qml` actions (`Pause/Resume Indexer`, `Delete Index Data`), indexing modes (“nothing”, “names only”, “names and contents”), location state labels.
- Dependencies: Baloo indexer service status/progress, KRunner/app-launcher integration messaging.
- Integration role: Presents operational controls and warnings around indexing, storage impact, and searchable scope.
- Risks: Fuzzy markers in primary controls/warnings; deletion prompt clarity is critical due to irreversible index purge and rebuild cost.
- Study notes: Validate mode semantics translation and ensure “include vs exclude” folder dialogs are unambiguous.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_desktoppaths.po`
- Purpose: Danish localization for Desktop Paths KCM (XDG user directories like Desktop/Documents/Downloads/etc.).
- Important symbols/configuration: `ui/main.qml` labels/tooltips and `ui/UrlRequester.qml` action button.
- Dependencies: Underlying XDG path config handling and file-dialog URL requester.
- Integration role: Localizes path purpose descriptions used when users remap standard folders.
- Risks: Low functional risk, but incorrect wording can cause user confusion about default save/open behavior.
- Study notes: Check consistency of folder naming style (e.g., “Downloads folder” vs legacy “path” phrasing).

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_device_automounter.po`
- Purpose: Danish localization for removable-media automount KCM (global policy and per-device overrides).
- Important symbols/configuration: UI `.ui` explanatory `whatsThis` text, `DeviceModel.cpp` columns/status tooltips (`On Login`, `On Attach`, `UDI`).
- Dependencies: Solid device enumeration/state, automount policy backend.
- Integration role: Provides detailed policy explanations and per-device status text used in table views.
- Risks: Policy text is complex; mistranslation could invert behavior understanding (unknown vs remembered devices).
- Study notes: Re-check long explanatory paragraphs for precision and consistency with toggles.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_gamecontroller.po`
- Purpose: Danish localization for Game Controller KCM (device info, button/axis state, pointer/keyboard passthrough option).
- Important symbols/configuration: `device.cpp` enums for device types/controller types/button names/connection types; `ui/main.qml` status/help.
- Dependencies: Input device discovery and gamecontroller backend models (`axesmodel`, `buttonmodel`, `devicemodel`).
- Integration role: Maps low-level controller metadata to readable UI labels.
- Risks: Many strings are still empty/untranslated in Danish (`msgstr ""`), causing mixed-language UI; fuzzy mappings from old strings.
- Study notes: Prioritize full translation coverage for device/type/button enums to avoid major UX gaps.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_kded.po`
- Purpose: Danish localization for Background Services (kded6) KCM.
- Important symbols/configuration: Backend error messages in `kcmkded.cpp`; filtering/grouping/action labels in `ui/main.qml`.
- Dependencies: kded6 DBus/service manager availability and service lifecycle operations.
- Integration role: Localizes service state reporting, startup toggles, and run/stop controls.
- Risks: Error strings must stay exact enough for troubleshooting; one typo in source-derived message (“saved changed”) reflects upstream text.
- Study notes: Verify status messages for restart side-effects and make sure startup vs on-demand terminology remains clear.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_keyboard.po`
- Purpose: Danish localization for Keyboard KCM (layouts, switching policy, repeat settings, model selection, preview).
- Important symbols/configuration: `bindings.cpp` shortcut actions, `ui/main.qml`, `ui/Switching.qml`, `ui/KeyBindings.qml`, plus preview app (`tastenbrett`).
- Dependencies: XKB models/layouts/options, shortcut infrastructure, keyboard preview rendering.
- Integration role: Drives localized wording for both core settings and advanced switching/legacy shortcut behavior.
- Risks: High string volume and nuanced terminology (layout/model/variant/legacy X11) can create misunderstandings if inconsistent.
- Study notes: Audit accessibility labels and switching-policy text; check grammar in technical warnings (preview limitations outside system xkb dir).

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_keys.po`
- Purpose: Danish localization for Global Shortcuts KCM (applications/commands/services/common actions, import/export schemes).
- Important symbols/configuration: Conflict resolution dialogs in `kcm_keys.cpp`; QML flows for adding commands, editing shortcuts, undo deletion, import/export.
- Dependencies: Global shortcuts daemon/service, command/script entry handling, scheme serialization.
- Integration role: Localizes all user workflows for assigning/reassigning/removing shortcuts.
- Risks: Conflict dialogs and destructive actions require precise wording; fuzzy labels could reduce clarity in accessibility text.
- Study notes: Validate `%1..%5` placeholder ordering in conflict prompts and consistency of “shortcut scheme” terminology.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_krunnersettings.po`
- Purpose: Danish localization for KRunner behavior settings (position, history mode, plugin configuration entry point).
- Important symbols/configuration: `ui/main.qml` grouped radio options and clear-history per-activity menu actions.
- Dependencies: KRunner history subsystem and plugin-management KCM linkage.
- Integration role: Provides concise localized controls for launcher/search behavior.
- Risks: Small module but terminology overlap with `kcm_plasmasearch`; inconsistent wording can fragment search UX.
- Study notes: Align history-option phrasing (“suggestions” vs “auto-complete”) with current KRunner behavior labels.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_landingpage.po`
- Purpose: Danish localization for Settings landing page quick appearance/behavior controls.
- Important symbols/configuration: KConfig keys for global theme/single-click/automatic look-and-feel/animation speed; `ui/main.qml` and `LookAndFeelBox.qml`.
- Dependencies: `kdeglobals`/look-and-feel packages, animation factor setting, links to other KCM pages.
- Integration role: Entry-level UX text for “quick settings” before deep navigation.
- Risks: Ambiguous brief labels can mislead; fuzzy tags present in key group headers.
- Study notes: Ensure consistency with Workspace KCM wording for single-click and animation behaviors.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_plasmasearch.po`
- Purpose: Danish localization for Plasma Search plugin management and KRunner plugin installer flow.
- Important symbols/configuration: KCM sections “Favorite/Available Plugins”; installer job messages (`AbstractJob`, `PackageKitJob`, `ScriptConfirmationDialog`, etc.).
- Dependencies: KRunner plugin ecosystem, PackageKit/zypper/script-based install paths, confirmation dialogs with risk warnings.
- Integration role: Bridges search plugin UX and security-sensitive install/uninstall messaging.
- Risks: Security prompts must be crystal-clear; mistranslation around script risk and manual uninstall could cause unsafe actions.
- Study notes: Review all confirmation dialog texts and action button labels for high-stakes accuracy.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_recentFiles.po`
- Purpose: Danish localization for Recent Files/activity history retention and clearing controls.
- Important symbols/configuration: KConfig keys for retention length/data scope/allow-block app lists; `kcm_recentFiles.cpp` forget presets and month pluralization.
- Dependencies: `kactivitymanagerd` resource scoring plugin settings and UI form (`RecentFiles.ui`).
- Integration role: Localizes privacy/history retention controls across applications.
- Risks: Retention semantics (“Forever”, forgetting ranges) must be exact; app include/exclude mode can be misread.
- Study notes: Validate plural and preposition output (“For X months”) and policy radio-button wording.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_smserver.po`
- Purpose: Danish localization for Session Management KCM (logout confirmation, session restore policy, firmware-entry reboot option).
- Important symbols/configuration: `smserversettings.kcfg` keys and `ui/main.qml` sections (General, Session Restore, Firmware).
- Dependencies: Session manager behavior, app exclusion parsing, firmware restart request support (UEFI/firmware setup).
- Integration role: User-visible policy layer for login-session restoration and shutdown/restart-related behavior.
- Risks: Long help text with examples (`xterm:org.kde.konsole.desktop`) must remain syntactically correct; fuzzy entries around firmware notices.
- Study notes: Re-check terminology consistency: “UEFI firmware settings” vs generic “firmware setup screen”.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_solid_actions.po`
- Purpose: Danish localization for Solid device action editor (rules/predicates, command templates, add/edit/remove actions).
- Important symbols/configuration: `ActionEditor.*`, `PredicateItem.cpp`, `SolidActions.*`, plus generator utility descriptions.
- Dependencies: Solid DeviceInterface classes, predicate parsing/validation, command token expansion (`%f`, `%d`, `%i`).
- Integration role: Enables localized rule authoring and diagnostics for automatic device-triggered actions.
- Risks: This PO is older (`PO-Revision-Date: 2021`) relative to 2026 POT; potential outdated strings and wording drift.
- Study notes: Prioritize validation/error messages and parameter-type labels since they encode logic semantics.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_splashscreen.po`
- Purpose: Danish localization for Splash Screen KCM (select/preview/remove themes, get new themes).
- Important symbols/configuration: `kcm.cpp` core messages (`None`, delete restrictions), `splashscreensettings.kcfg`, `ui/main.qml` toolbar/tooltips.
- Dependencies: Splash theme packages and preview mechanism.
- Integration role: Localized management UI for boot/login visual theme selection.
- Risks: Fuzzy entries in top-level actions/tooltips; deletion constraints need clear messaging to prevent confusion.
- Study notes: Verify tooltip distinctions for active theme vs system-installed theme deletion restrictions.

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_touchpad.po`
- Purpose: Danish localization for Touchpad KCM (device selection, pointer behavior, scrolling, tapping/click emulation).
- Important symbols/configuration: Backend error strings for Wayland/X11 backends; extensive `ui/main.qml` options (speed, acceleration, gestures, click mapping).
- Dependencies: libinput/kwin/xlib backend capabilities, device hotplug events, pointer configuration APIs.
- Integration role: Exposes hardware/input tuning options with substantial guidance text.
- Risks: Mixed terminology after “touchpad” vs generalized “pointer device” changes; fuzzy entries and some phrasing issues could mislead behavior expectations.
- Study notes: Reconcile updated wording around “pointer” and verify gesture/click mapping explanations (especially two/three-finger behavior).

## FILE: `sources/desktop/plasma-desktop/po/da/kcm_workspace.po`
- Purpose: Danish localization for general workspace behavior options (tooltips/OSD, scrolling, clicking, drag-and-drop, tablet mode).
- Important symbols/configuration: `ui/main.qml` grouped controls and restart notice; `workspaceoptions_*.kcfg` keys for KDE/KWin/Plasma settings.
- Dependencies: Plasma shell behavior flags, KWin tablet mode + primary selection, global input preferences.
- Integration role: Centralized localization for broad desktop interaction policies.
- Risks: Fuzzy strings in several important toggles; some long tooltip text introduced recently may still need wording polish.
- Study notes: Align single-click and tablet/touch terminology with `kcm_landingpage` and `kcm_touchpad` for coherence.

## FILE: `sources/desktop/plasma-desktop/po/da/kcmkclock.po`
- Purpose: Danish localization for Date & Time KCM (manual/automatic time, timezone, NTP-related errors).
- Important symbols/configuration: `dateandtime.ui` tabs/controls, `dtime.cpp` explanatory help, `main.cpp` failure messages for setting NTP/time/timezone.
- Dependencies: System time services/privileges (root/polkit), timezone backend, automatic time sync subsystem.
- Integration role: User-facing localization for system clock administration flows and privilege/error explanations.
- Risks: Older revision date (`2024-07`) vs recent POT (`2026-05-18`) indicates possible untranslated/new strings outside excerpt.
- Study notes: Focus on admin/error strings because they directly guide corrective action when privileged operations fail.

