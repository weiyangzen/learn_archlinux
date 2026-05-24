# Research: sources/desktop/plasma-desktop/po/he/kcm_device_automounter.po

Source group: `group-012072-fc54004101f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/he/kaccess.po`
- **Purpose:** Hebrew localization for the `kaccess` accessibility helper (AccessX toggles, modifier/lock key state announcements, confirmation dialogs, screen-reader shortcut text).
- **Important symbols/config:** Header metadata (`POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms` with 4 Hebrew plural cases), many `%1..%4` placeholders in activation/deactivation prompts, accessibility category and shortcut labels.
- **Dependencies:** Tied to source strings from `kaccess.cpp` and `main.cpp`; consumed by KDE i18n tooling (`gettext`/KDE `kde-format` context handling).
- **Integration role:** Provides runtime UI/notification text for keyboard accessibility behavior in Plasma desktop.
- **Risks:** Placeholder/order mistakes can break sentence logic; wording mismatch between similar key terms (Win/Meta/Super/Hyper/AltGr) can confuse users; stale obsolete entries may hide drift.
- **Study notes:** Verify `%` substitutions and quoted feature names in Hebrew punctuation; check consistency of “enabled/disabled/active/inactive” terminology across notifications.

## `sources/desktop/plasma-desktop/po/he/kcm_access.po`
- **Purpose:** Hebrew localization for the Accessibility KCM (keyboard filters, sticky/bounce/slow keys, bell, zoom/magnifier, screen reader, shake pointer, color-blindness correction, invert).
- **Important symbols/config:** Multiple `.kcfg` key labels, rich QML UI strings with contexts (`@label`, `@option:check`), pluralized unit suffixes (`ms`, `min`, `px`), Wayland-only hint text.
- **Dependencies:** Source refs span `kcmaccess.cpp`, many `ui/*.qml`, and several `kcmaccessibility*.kcfg` schemas.
- **Integration role:** Supplies all user-facing text for one of the largest settings modules in Plasma accessibility.
- **Risks:** High risk of semantic drift because this file tracks many fast-moving features; accessibility wording must remain precise; unit/plural handling must stay correct.
- **Study notes:** Audit strings describing gestures and key combos for clarity and consistency with `kaccess.po`; check that tooltip explanations remain aligned with actual behavior on Wayland/X11.

## `sources/desktop/plasma-desktop/po/he/kcm_activities.po`
- **Purpose:** Hebrew localization for Activities KCM (create/edit/delete activity, per-activity behavior toggles, shortcut labeling).
- **Important symbols/config:** Activity editor labels (`Icon`, `Name`, `Description`), deletion confirmation with `%1`, toggles for tracking and power-related behavior.
- **Dependencies:** Mapped to `activityconfig.cpp` and `ui/ActivityEditor.qml` / `ui/main.qml`.
- **Integration role:** Defines text for managing Plasma Activities lifecycle and options.
- **Risks:** `%1` activity-name interpolation must remain grammatically clear; old obsolete strings indicate prior UI redesign and possible translation drift.
- **Study notes:** Re-check privacy/tracking phrasing for user intent clarity; ensure delete confirmation tone matches KDE conventions.

## `sources/desktop/plasma-desktop/po/he/kcm_baloofile.po`
- **Purpose:** Hebrew localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** Critical warnings about disabling indexing and deleting index data; indexing scope radio options; include/exclude locations UI; progress status strings.
- **Dependencies:** Primarily `ui/main.qml` strings consumed by Baloo settings UI.
- **Integration role:** Communicates indexing impact across KRunner/launcher and metadata availability.
- **Risks:** Misleading wording can cause accidental data/index deletion; status/action ambiguity (“pause/resume”, “indexed/not indexed”) affects user decisions.
- **Study notes:** Validate safety-warning readability and `%1` disk-space interpolation in deletion dialog.

## `sources/desktop/plasma-desktop/po/he/kcm_desktoppaths.po`
- **Purpose:** Hebrew localization for standard user directories KCM (Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** Folder labels and explanatory tooltips, URL chooser action text.
- **Dependencies:** `ui/main.qml`, `ui/UrlRequester.qml`.
- **Integration role:** Text layer for mapping XDG-like user paths in Plasma settings.
- **Risks:** Terminology inconsistency across folder names could confuse path semantics; changes in supported folders may leave stale strings.
- **Study notes:** Keep phrasing concise and parallel across all folder descriptions.

## `sources/desktop/plasma-desktop/po/he/kcm_device_automounter.po`
- **Purpose:** Hebrew localization for removable-device automount KCM.
- **Important symbols/config:** Detailed “what’s this” explanations for global/per-device automount logic, known/unknown device behavior, model columns (On Login/On Attach).
- **Dependencies:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`.
- **Integration role:** Provides explanatory and status text for mount policy controls.
- **Risks:** This file contains a likely semantic inconsistency: Hebrew translation of `kcfg_AutomountUnknownDevices` appears inverted relative to English meaning (“automatically mount devices never mounted before” vs “only previously mounted”).
- **Study notes:** Prioritize review of unknown-device toggle and long explanatory paragraphs; confirm policy wording against actual checkbox state logic.

## `sources/desktop/plasma-desktop/po/he/kcm_gamecontroller.po`
- **Purpose:** Hebrew localization for game controller KCM (device type, controller type, connection type, button/axis state display, pointer/keyboard emulation option).
- **Important symbols/config:** Enum-like strings for controller families and button names; status labels (`PRESSED`, `Value`, `State`); warnings about sleep/lock behavior.
- **Dependencies:** `device.cpp`, model classes, and `ui/main.qml`.
- **Integration role:** UI text for controller diagnostics and basic behavior configuration in Plasma.
- **Risks:** Hardware terms must be exact; mistranslating controller class names or buttons can impair troubleshooting.
- **Study notes:** Check idiomatic Hebrew for specialized terms (arcade stick/pad, paddle, touchpad button) and ensure consistency with gaming conventions.

## `sources/desktop/plasma-desktop/po/he/kcm_kded.po`
- **Purpose:** Hebrew localization for background services (kded6) manager KCM.
- **Important symbols/config:** Start/stop failure messages, kded notification failure, filters (“All Services/Running/Not Running”), startup/load-on-demand sections.
- **Dependencies:** `kcmkded.cpp`, `ui/main.qml`.
- **Integration role:** User-facing control panel text for service lifecycle and autoload behavior.
- **Risks:** One translated inline message contains a probable typo in service name (`kdad6` vs `kded6`), which can reduce trust and clarity.
- **Study notes:** Validate all operational error messages and service-manager terminology for precision.

## `sources/desktop/plasma-desktop/po/he/kcm_keyboard.po`
- **Purpose:** Hebrew localization for keyboard hardware/layout KCM (models, repeat, layout list, switching behavior, shortcuts, preview).
- **Important symbols/config:** Binding action names, `NumLock on startup` options, repeat units (`ms`, `repeats/s`), layout management actions, switching policies.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, preview app (`tastenbrett`), many QML views (`main.qml`, `Switching.qml`, dialogs).
- **Integration role:** Core localization for keyboard layout and behavior configuration.
- **Risks:** High placeholder/context density; potential wording bug where “Switch to Last-Used Keyboard Layout” is translated as “next layout”.
- **Study notes:** Audit shortcut-related strings and switching semantics carefully, especially legacy/X11 vs Wayland guidance.

## `sources/desktop/plasma-desktop/po/he/kcm_keys.po`
- **Purpose:** Hebrew localization for global shortcut management KCM (applications/commands/system/common actions, conflict resolution, import/export schemes).
- **Important symbols/config:** Conflict dialogs with rich placeholders (`%1..%5`), command/script add/edit dialogs, shortcut tables, deletion undo status.
- **Dependencies:** `basemodel.cpp`, `globalaccelmodel.cpp`, `kcm_keys.cpp`, `ui/*.qml`.
- **Integration role:** Text interface for Plasma’s global accelerator system and user-defined commands.
- **Risks:** Conflict-resolution text must be unambiguous; export/import terminology must align with actual file operations (`*.kksrc`).
- **Study notes:** Validate accessibility labels and action phrasing consistency (“Reassign”, “Undo deletion”, “No active shortcuts”).

## `sources/desktop/plasma-desktop/po/he/kcm_krunnersettings.po`
- **Purpose:** Hebrew localization for KRunner behavior settings (position, history mode, clearing history scope, plugin config handoff).
- **Important symbols/config:** History modes (`Disabled`, suggestions, auto-complete), per-activity history clearing entries.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Controls runner UX text distinct from plugin management module.
- **Risks:** Similarity with `kcm_plasmasearch` can cause conceptual overlap in translation; history-mode wording must clearly distinguish suggestions vs completion.
- **Study notes:** Keep “history” terms aligned with activity-aware deletion menu labels.

## `sources/desktop/plasma-desktop/po/he/kcm_landingpage.po`
- **Purpose:** Hebrew localization for System Settings landing page quick controls (theme mode, animation speed, single/double click behavior, shortcuts to common pages).
- **Important symbols/config:** KConfig keys for color scheme/look-and-feel/animation/single-click, day/night automatic theme tooltip with `%1/%2`.
- **Dependencies:** `landingpage_kdeglobalssettings.kcfg`, `ui/main.qml`, `ui/LookAndFeelBox.qml`.
- **Integration role:** First-touch settings UX language for appearance and behavior.
- **Risks:** Ambiguous behavior strings (single-click select/open) can mislead if not explicit; theme automation text must map to actual daytime logic.
- **Study notes:** Confirm sentence fragments compose naturally in Hebrew where UI concatenates clauses.

## `sources/desktop/plasma-desktop/po/he/kcm_plasmasearch.po`
- **Purpose:** Hebrew localization for search plugin management (favorites vs available plugins, KRunner config jump, plugin install/uninstall flow messaging).
- **Important symbols/config:** Plugin installer security confirmations, script/package install warnings, “Accept Risk And Continue”, file/script viewing actions.
- **Dependencies:** `plasmasearch/ui/main.qml`, `plugininstaller/*` C++ classes and dialogs.
- **Integration role:** Combines search-plugin ranking UI with installer safety UX.
- **Risks:** Security-warning phrasing quality is high-impact; mistranslation could reduce caution around arbitrary install scripts.
- **Study notes:** Re-verify all install/uninstall risk dialogs and failure messages; maintain strict clarity around trust and manual removal paths.

## `sources/desktop/plasma-desktop/po/he/kcm_recentFiles.po`
- **Purpose:** Hebrew localization for activity/recent-files history retention and clearing policies.
- **Important symbols/config:** KConfig labels for retention months and app allow/block lists, clear-history scope presets, pluralized “month(s)”.
- **Dependencies:** `kactivitymanagerd_plugins_settings.kcfg`, `kcm_recentFiles.cpp`, `ui/RecentFiles.ui`.
- **Integration role:** User-facing privacy/history retention control text.
- **Risks:** Retention duration and clear-history actions are sensitive; mistranslation can cause accidental privacy loss or misunderstanding.
- **Study notes:** Check grammar around app lists (“applications whose history to save/not save”) and ensure singular/plural output remains natural.

## `sources/desktop/plasma-desktop/po/he/kcm_smserver.po`
- **Purpose:** Hebrew localization for session management KCM (logout confirmation, restore mode, ignored apps, firmware setup-on-reboot).
- **Important symbols/config:** KConfig keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), firmware restart request statuses, manual session-save explanation.
- **Dependencies:** `smserversettings.kcfg`, `ui/main.qml`.
- **Integration role:** Text for session restore policy and reboot-to-firmware UX.
- **Risks:** Firmware/UEFI wording must be precise; one string has a typo (“קושלה”) indicating QA gap.
- **Study notes:** Verify ignored-app identifier instructions (desktop IDs vs executable names on X11) for technical correctness.

## `sources/desktop/plasma-desktop/po/he/kcm_solid_actions.po`
- **Purpose:** Hebrew localization for Solid device actions editor (rule predicates, command templates, add/edit/remove custom actions).
- **Important symbols/config:** Predicate types (property match, conjunction/disjunction, interface match), command expansion tokens `%f/%d/%i`, parse/error diagnostics.
- **Dependencies:** `ActionEditor.*`, `SolidActions.*`, `PredicateItem.cpp`, related `.ui` forms.
- **Integration role:** Enables localization of advanced rule-based device action authoring.
- **Risks:** Technical-token explanation must stay exact; translation of logical predicate terms affects admin comprehension.
- **Study notes:** Validate `%f/%d/%i` docs and predicate sentence templates; check for any variable/reference mismatch in translated validation errors.

## `sources/desktop/plasma-desktop/po/he/kcm_splashscreen.po`
- **Purpose:** Hebrew localization for splash screen selection KCM.
- **Important symbols/config:** “None” pseudo-theme, preview/remove actions, delete constraints (active/system-installed themes), kcfg theme key labels.
- **Dependencies:** `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- **Integration role:** User-facing management text for startup splash theme.
- **Risks:** Low technical risk; main concern is clear distinction between removable vs non-removable themes.
- **Study notes:** Ensure warning strings remain concise and consistent with destructive-action UX patterns.

## `sources/desktop/plasma-desktop/po/he/kcm_tablet.po`
- **Purpose:** Hebrew localization for drawing-tablet KCM (display mapping, stylus/pad button actions, pressure curve, calibration, tester event log).
- **Important symbols/config:** Orientation/mapping enums, action types (keyboard/mouse/pen/wheel/application-defined/disabled), calibration flow messages with countdown `%1`, tester telemetry labels (X/Y/P/TX/TY, V120).
- **Dependencies:** `kcmtablet.cpp`, `inputsequence.cpp`, many QML tabs/dialogs (`DisplayTab`, `StylusTab`, `PadTab`, `Calibration`, `Tester`).
- **Integration role:** Full UI text for complex tablet configuration and diagnostics in Plasma.
- **Risks:** High complexity and dense terminology; mistranslation can break advanced workflows (button remapping, calibration safety, pressure interpretation).
- **Study notes:** Re-check all inserted context fragments (“pad button %1”, “pen button %1”) and event-log technical labels for consistency.

## `sources/desktop/plasma-desktop/po/he/kcm_touchpad.po`
- **Purpose:** Hebrew localization for touchpad KCM (enable/disable logic, scrolling/click/tap behavior, acceleration, button emulation).
- **Important symbols/config:** Backend error strings (Wayland/X11), many behavioral options (disable while typing/mouse connected, tap-and-drag lock, gesture-based clicks), speed labels and hints.
- **Dependencies:** Backend C++ files (`kwin_wayland`, `x11`), `kcm.cpp`, `ui/main.qml`.
- **Integration role:** Main localization surface for touchpad behavior across session types.
- **Risks:** Large behavioral matrix; ambiguous click-mode phrasing can produce wrong expectations; warnings about latency and game interference are important.
- **Study notes:** Cross-check right/middle-click mapping texts and natural-scrolling description; ensure state/error messages are actionable.

## `sources/desktop/plasma-desktop/po/he/kcm_touchscreen.po`
- **Purpose:** Hebrew localization for touchscreen KCM (device enable and target display mapping).
- **Important symbols/config:** “Automatic” display option, device list formatting `%1 - (%2,%3 %4×%5)`, no-device placeholder text.
- **Dependencies:** `kcmtouchscreen.cpp`, `ui/main.qml`.
- **Integration role:** Minimal but essential text for assigning touchscreen to output.
- **Risks:** Low complexity; key risk is clarity in multi-display mapping terminology.
- **Study notes:** Keep “target display” and enabled-state phrasing consistent with tablet display-mapping module for user familiarity.

