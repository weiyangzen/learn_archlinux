# Research: sources/desktop/plasma-desktop/po/tr/kcm_device_automounter.po

Source group: `group-012333-004e81420049`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/tr/kaccess.po`
- **Purpose:** Turkish localization for the `kaccess` accessibility helper (AccessX gestures, modifier/toggle key state announcements, activation/deactivation confirmations, screen reader toggle).
- **Important symbols/config:** Many `%1..%4` placeholder-heavy confirmation strings; accessibility feature labels (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`); metadata shows `POT-Creation-Date: 2026-05-09`.
- **Dependencies/integration role:** Bound to `kaccess.cpp` and `main.cpp` runtime notifications/dialogs; integrates with keyboard accessibility gesture flows and shortcut categories.
- **Risks:** High risk of semantic drift in state messages; one visible likely error: Caps Lock inactive maps to “Seçenek düğmesi şimdi etkin değil.” (Option key), which is inconsistent.
- **Study notes:** Validate all lock/modifier on/off pairs and quote/placeholder integrity in multi-item confirmation dialogs.

## `sources/desktop/plasma-desktop/po/tr/kcm_access.po`
- **Purpose:** Turkish localization for Accessibility KCM (QML UI + KConfig labels) covering zoom, invert, bell, keyboard filters, mouse keys, screen reader, color correction, shake pointer.
- **Important symbols/config:** Extensive `.kcfg` keys (`StickyKeys`, `BounceKeys`, `Zoom`, `Magnifier`, etc.); rich QML contexts (`@option:check`, `@label:valuesuffix`, plurals).
- **Dependencies/integration role:** Drives UI copy across many QML pages and links to KWin effects/Orca control paths (`orca --setup`, gsettings errors).
- **Risks:** Very high placeholder/markup risk (`<shortcut>`, `%1 ms`, plurals); very broad surface means regressions are likely during upstream UI churn.
- **Study notes:** Prioritize checks for accessibility clarity, units, and consistency between KConfig key labels and QML presentation labels.

## `sources/desktop/plasma-desktop/po/tr/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activities, permissions while active, switching shortcut).
- **Important symbols/config:** Strings for `ActivityEditor.qml` and `main.qml`; `%1` activity name interpolation in delete prompts/tooltips.
- **Dependencies/integration role:** Used in activity manager/editor workflows and deletion confirmation dialogs.
- **Risks:** Incorrect translator metadata email domain typo (`îcloud.com`) is non-functional but indicates metadata quality issues; `%1` quoting must remain exact.
- **Study notes:** Confirm “allow tracking/auto screen off/auto sleep” phrasing remains policy-clear.

## `sources/desktop/plasma-desktop/po/tr/kcm_baloofile.po`
- **Purpose:** Localization for File Search/Baloo indexing settings (pause/resume indexer, indexed data scope, include/exclude locations).
- **Important symbols/config:** Indexed-data mode triad (“nothing / names only / names+contents”), `%1` freed-space warning, progress `%2% complete`.
- **Dependencies/integration role:** UI for Baloo indexer control in System Settings; impacts KRunner/launcher behavior messaging.
- **Risks:** Data-loss style warning strings must remain precise; `%` formatting in progress string is fragile.
- **Study notes:** Re-check terminology consistency for “index/indexer/indexing” across all states.

## `sources/desktop/plasma-desktop/po/tr/kcm_desktoppaths.po`
- **Purpose:** Localization for user directories/path defaults (Desktop, Documents, Downloads, etc.).
- **Important symbols/config:** Field labels + explanatory tooltips for each XDG-style folder; chooser action in `UrlRequester.qml`.
- **Dependencies/integration role:** Settings UI for default filesystem paths used by KDE apps.
- **Risks:** Subtle ambiguity between “open/save default location” vs “contains files” can confuse users if wording diverges.
- **Study notes:** Ensure terminology aligns with other KDE modules using same folder names.

## `sources/desktop/plasma-desktop/po/tr/kcm_device_automounter.po`
- **Purpose:** Localization for removable-media automount policy and per-device rules.
- **Important symbols/config:** Device-level columns (`Automount Device`, `On Login`, `On Attach`), remembered/unknown media policy text, UDI display.
- **Dependencies/integration role:** Qt UI (`DeviceAutomounterKCM.ui`) + `DeviceModel.cpp` status descriptions.
- **Risks:** Long explanatory strings are complex and easy to mistranslate semantically; policy reversals (“checked/unchecked”) are error-prone.
- **Study notes:** Validate negation logic and “remembered device” explanation accuracy.

## `sources/desktop/plasma-desktop/po/tr/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller KCM (device identification, button/axis state visualization, pointer/keyboard emulation toggle).
- **Important symbols/config:** Enumerations for device type/controller type/connection type; per-button human labels (A/B/X/Y, paddles, touchpad).
- **Dependencies/integration role:** Backed by models (`axesmodel`, `buttonmodel`, `device`, `devicemodel`) and `ui/main.qml`.
- **Risks:** Technical naming consistency (brand/device families) and action labels must stay stable for troubleshooting.
- **Study notes:** Check capitalization/brand spellings and ensure warning about sleep/lock behavior stays clear.

## `sources/desktop/plasma-desktop/po/tr/kcm_kded.po`
- **Purpose:** Localization for background services manager KCM (`kded6`) start/stop/autoload management.
- **Important symbols/config:** Failure messages for service control and change notification to `kded6`; filters (“All/Running/Not Running”).
- **Dependencies/integration role:** UI and backend error reporting around service lifecycle operations.
- **Risks:** Error strings are operationally important; typo in msgid “saved changed” comes from source and may propagate awkwardly.
- **Study notes:** Verify action labels (“Start/Stop %1”) and status labels remain unambiguous.

## `sources/desktop/plasma-desktop/po/tr/kcm_keyboard.po`
- **Purpose:** Localization for keyboard model/layout/repeat settings, layout switching behavior, shortcuts, and preview tool.
- **Important symbols/config:** `bindings.cpp` actions, `Switching.qml` policy options, repeat units (`ms`, `repeats/s`), spare-layout concept.
- **Dependencies/integration role:** Integrates with XKB options, layout indicator behavior, and key binding dialogs.
- **Risks:** Heavy shortcut terminology and nuanced scope options (“all windows/current app/current window”) can be mistranslated.
- **Study notes:** Re-validate long explanatory texts and consistency between desktop and phone QML variants.

## `sources/desktop/plasma-desktop/po/tr/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (applications/commands/system services/common actions, import/export schemes).
- **Important symbols/config:** Conflict-resolution dialogs with `<shortcut>`, `<application>`, `<interface>` markup and reassignment flow.
- **Dependencies/integration role:** UI strings map to global accelerator daemon communication/error paths.
- **Risks:** Markup-rich conflict messages are sensitive to placeholder order; mistakes can break clarity in high-stakes remap prompts.
- **Study notes:** Confirm all import/export flow labels are consistent and distinguish “Export…” vs “Export”.

## `sources/desktop/plasma-desktop/po/tr/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings (screen position, history/autocomplete mode, history clearing scope).
- **Important symbols/config:** Activity-scoped history actions (`For all activities` / `For activity "%1"`), plugin config entrypoint.
- **Dependencies/integration role:** Feeds KRunner settings page and link-out to search plugin configuration.
- **Risks:** Option semantics (“suggestions” vs “auto-complete”) need precise distinction.
- **Study notes:** Check consistency with related `kcm_plasmasearch` plugin wording.

## `sources/desktop/plasma-desktop/po/tr/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing page quick controls (theme mode, animation speed, click behavior, navigation links).
- **Important symbols/config:** KConfig entries for global look-and-feel and animation speed; day/night automatic theme tooltip `%1/%2`.
- **Dependencies/integration role:** Bridges quick toggles to broader appearance/behavior KCMs.
- **Risks:** “Single click opens/selects” wording must align with workspace settings to avoid contradictory UX.
- **Study notes:** Verify shared terminology with `kcm_workspace` to avoid duplication drift.

## `sources/desktop/plasma-desktop/po/tr/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma search plugin management and installer/uninstaller messaging.
- **Important symbols/config:** Favorite/available plugin groups; installer warning/confirmation dialogs; script/package install error paths.
- **Dependencies/integration role:** Spans KCM UI (`plasmasearch/ui/main.qml`) plus plugin installer backend classes/jobs.
- **Risks:** Security-critical warning text quality is essential; mistranslation could weaken user risk comprehension.
- **Study notes:** Audit all “Accept Risk” and script-view prompts for explicitness.

## `sources/desktop/plasma-desktop/po/tr/kcm_recentFiles.po`
- **Purpose:** Localization for recent files/activity history retention and deletion controls.
- **Important symbols/config:** Retention horizon (`Forever`, months pluralization), clear-history scopes (last hour/day/everything), application include/exclude rules.
- **Dependencies/integration role:** Tied to `kactivitymanagerd` plugin settings and a classic `.ui` form.
- **Risks:** Policy inversion risk around “exclude applications not on list” and remember/do-not-remember radio groups.
- **Study notes:** Confirm time-window labels match backend behavior exactly.

## `sources/desktop/plasma-desktop/po/tr/kcm_smserver.po`
- **Purpose:** Localization for session restore and logout behavior KCM, including firmware setup on next restart.
- **Important symbols/config:** Login restore modes, ignored-app list format guidance, firmware restart messages.
- **Dependencies/integration role:** QML settings for session manager + firmware-entry request feedback.
- **Risks:** Guidance strings include complex identifier syntax (`xterm:org.kde.konsole.desktop`); translation must preserve exact examples.
- **Study notes:** Validate wording difference between UEFI settings and generic firmware setup screen.

## `sources/desktop/plasma-desktop/po/tr/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (conditions/predicates, command templates, add/edit/remove actions).
- **Important symbols/config:** Predicate semantics (`Property Match`, conjunction/disjunction), command substitutions `%f/%d/%i`.
- **Dependencies/integration role:** Used by Qt Widgets UIs and editor/model classes handling device-triggered actions.
- **Risks:** Technical condition logic is nuanced; mistranslation can invert meaning of device matching rules.
- **Study notes:** Re-check parameter-type and predicate explanation accuracy against actual condition parser behavior.

## `sources/desktop/plasma-desktop/po/tr/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection/manage/preview KCM.
- **Important symbols/config:** “None” mode semantics, deletion constraints (active/system-installed), “Get New…” action.
- **Dependencies/integration role:** Supports theme lifecycle operations and preview failure reporting.
- **Risks:** Deletion-prevention messages must clearly distinguish active vs system-installed constraints.
- **Study notes:** Confirm consistency between tooltip and hard error strings for undeletable themes.

## `sources/desktop/plasma-desktop/po/tr/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet configuration (mapping, orientation, stylus pressure, pad button actions, calibration, testing).
- **Important symbols/config:** Extensive action-type options (keyboard/mouse/pen/scroll/disabled), calibration lifecycle messages with `%1` countdown.
- **Dependencies/integration role:** Drives multiple QML tabs (`Display`, `Pen`, `Pad`) and live tester event logs.
- **Risks:** Very high complexity and dense technical terminology; formatting/percent values and input-action semantics are fragile.
- **Study notes:** Validate consistency of “left-handed mode”, “pen vs mouse mode”, and calibration recovery instructions.

## `sources/desktop/plasma-desktop/po/tr/kcm_touchpad.po`
- **Purpose:** Localization for touchpad behavior KCM (enablement, typing-disable, click methods, scrolling/tapping/gestures, speed/acceleration).
- **Important symbols/config:** Backend error messages (Wayland/X11), many mutually exclusive radio/checkbox behavior modes.
- **Dependencies/integration role:** Frontend to backend-specific device config application and runtime device hotplug events.
- **Risks:** Interaction model text is subtle; wrong phrasing can cause misconfiguration, especially right/middle click method combinations.
- **Study notes:** Cross-check gesture explanations and “natural scroll” phrasing against mouse/touchscreen modules for coherence.

## `sources/desktop/plasma-desktop/po/tr/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen-to-display mapping and enable/disable controls.
- **Important symbols/config:** Device selector, enabled flag, target display (including “Automatic”).
- **Dependencies/integration role:** Simple mapping UI integrated with display topology metadata (`%1 - (%2,%3 %4×%5)`).
- **Risks:** Minimal, mainly display-target ambiguity when multiple screens exist.
- **Study notes:** Confirm “Automatic” maps to expected backend behavior in multilingual contexts.

## `sources/desktop/plasma-desktop/po/tr/kcm_workspace.po`
- **Purpose:** Localization for general workspace interaction behavior (tooltips/OSD, scrolling behavior, click/open mode, DnD policy, tablet mode).
- **Important symbols/config:** Multiple KConfig domains (`kdeglobals`, `kwinsettings`, `plasmasettings`); restart-needed notice for middle-click paste.
- **Dependencies/integration role:** Central behavior KCM overlapping with landing page quick settings and input semantics.
- **Risks:** Shared concepts with other KCMs can drift; restart-required message must be prominent and accurate.
- **Study notes:** Verify cross-module consistency for single-click and tablet mode wording.

## `sources/desktop/plasma-desktop/po/tr/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM (manual set, timezone, automatic time/NTP errors).
- **Important symbols/config:** UI tab labels, auto-set checkbox, explanatory help text, backend failure messages for NTP/timezone/time set.
- **Dependencies/integration role:** Hooks into privileged system time operations and timezone viewer.
- **Risks:** Permission/privilege explanation is critical for user troubleshooting; old/legacy strings present in obsolete section may confuse future diffs.
- **Study notes:** Check admin/root guidance tone and ensure modern terminology remains consistent with current privilege model.

## `sources/desktop/plasma-desktop/po/tr/kcmmouse.po`
- **Purpose:** Localization for mouse KCM (device enablement, handedness swap, acceleration/speed, scrolling behavior, extra button bindings).
- **Important symbols/config:** Device hotplug/runtime errors, extra-button binding workflow prompts, middle-button scrolling option.
- **Dependencies/integration role:** Works with pointer backend selection and per-device config application; separate bindings subdialog.
- **Risks:** Input-binding prompts must be exact to prevent user confusion during capture mode.
- **Study notes:** Ensure consistency with touchpad wording for shared concepts (speed, acceleration, invert scroll).

