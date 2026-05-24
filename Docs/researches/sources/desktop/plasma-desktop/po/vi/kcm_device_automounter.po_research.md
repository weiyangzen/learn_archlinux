# Research: sources/desktop/plasma-desktop/po/vi/kcm_device_automounter.po

Source group: `group-012382-fb288bceea3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/vi/kaccess.po`
- **Purpose:** Vietnamese localization for the `kaccess` accessibility helper (modifier/lock key notifications, AccessX confirmations, screen reader toggle action).
- **Important symbols/config:** PO header has `Plural-Forms: nplurals=1; plural=0;`; many strings map to `kaccess.cpp` state-change prompts and multi-argument confirmation templates (`%1..%4`).
- **Dependencies:** KDE i18n pipeline (`kde-format`), runtime strings emitted by `kaccess.cpp` and `main.cpp`.
- **Integration role:** User-facing text for keyboard accessibility toggles and warnings in Plasma accessibility flow.
- **Risks:** `PO-Revision-Date` (2021) is much older than `POT-Creation-Date` (2026), so new/changed source text may be untranslated or semantically stale.
- **Study notes:** Good file for tracing AccessX UX wording, especially activation/deactivation combinatorics and modifier-key naming consistency.

## `sources/desktop/plasma-desktop/po/vi/kcm_access.po`
- **Purpose:** Vietnamese localization for Accessibility KCM (`kcm_access`) including keyboard filters, bell, screen reader, zoom/magnifier, invert, shake pointer, color-blindness correction.
- **Important symbols/config:** Extensive coverage of `.kcfg` keys and QML UI labels; many entries are `#, fuzzy` and many new strings have empty `msgstr`.
- **Dependencies:** `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg` schemas, and many `ui/*.qml` pages.
- **Integration role:** Primary locale layer for the modern Accessibility settings panel.
- **Risks:** Significant partial translation state (fuzzy/untranslated) can cause mixed EN/VI UI and inconsistent terminology.
- **Study notes:** Prioritize fuzzy/untranslated segments in newer features (zoom tracking modes, color correction, activation shortcuts, Wayland-only hints).

## `sources/desktop/plasma-desktop/po/vi/kcm_activities.po`
- **Purpose:** Vietnamese localization for Activities KCM (activity creation/edit/delete and per-activity behavior controls).
- **Important symbols/config:** Strings tied to `activityconfig.cpp` and `ui/ActivityEditor.qml`/`ui/main.qml`; includes `%1` placeholders for activity names.
- **Dependencies:** Activities backend UI, QML dialogs and action buttons.
- **Integration role:** Localized CRUD and policy text for Plasma Activities management.
- **Risks:** Old revision date (2021) vs 2026 template; several fuzzy/empty translations.
- **Study notes:** Check consistency between “Activity” as product concept and normal noun usage in Vietnamese.

## `sources/desktop/plasma-desktop/po/vi/kcm_baloofile.po`
- **Purpose:** Localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** User choices for indexing scope (`Nothing`, `File names only`, `File names and contents`), folder include/exclude actions, indexer state/progress.
- **Dependencies:** `ui/main.qml` for Baloo controls and status text.
- **Integration role:** Governs discoverability and trust for indexing behavior, storage cost, and privacy tradeoffs.
- **Risks:** Several fuzzy entries in safety-critical explanatory text (deleting index data, disabling indexing).
- **Study notes:** Validate clarity of destructive prompts and progress/status labels.

## `sources/desktop/plasma-desktop/po/vi/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user folder path settings (Desktop, Documents, Downloads, etc.).
- **Important symbols/config:** QML labels/tooltips for each XDG-like folder and “Choose new location”.
- **Dependencies:** `ui/main.qml`, `ui/UrlRequester.qml`.
- **Integration role:** Localized explanation of default folder semantics across Plasma apps.
- **Risks:** Some fuzzy strings; tooltip wording precision matters to avoid misconfiguring data locations.
- **Study notes:** Ensure consistent “folder” terminology and actionability for path migration expectations.

## `sources/desktop/plasma-desktop/po/vi/kcm_device_automounter.po`
- **Purpose:** Localization for removable media automount policy KCM.
- **Important symbols/config:** UI text for “Automount on Login/Attach”, remembered vs unknown devices, and “Forget Device”.
- **Dependencies:** Qt `.ui` form plus `DeviceModel.cpp`.
- **Integration role:** Explains per-device overrides and global automount behavior.
- **Risks:** Ambiguous wording around “known/remembered” devices can cause user misunderstanding and data-access surprises.
- **Study notes:** Review distinction between “known”, “attached”, “disconnected” and policy precedence.

## `sources/desktop/plasma-desktop/po/vi/kcm_kded.po`
- **Purpose:** Localization for Background Services (`kded6`) management KCM.
- **Important symbols/config:** Error/status messages for start/stop/restart and startup enablement toggles.
- **Dependencies:** `kcmkded.cpp`, `ui/main.qml`.
- **Integration role:** Enables users to control daemon plugins and runtime service state.
- **Risks:** Messaging upgraded from `kded5` to `kded6`; fuzzy strings may leave outdated wording or mistranslations in critical warnings.
- **Study notes:** Verify service state labels and action verb consistency (“Start/Stop”, startup auto-load toggles).

## `sources/desktop/plasma-desktop/po/vi/kcm_keyboard.po`
- **Purpose:** Localization for Keyboard KCM (layouts, switching, repeat behavior, model, shortcuts, preview).
- **Important symbols/config:** Strings from `bindings.cpp`, `keyboardmodel.cpp`, `tastenbrett`, and many QML pages (`Switching`, `LayoutDialog`, `KeyBindings`).
- **Dependencies:** XKB model/options data, global shortcut infrastructure, keyboard preview app.
- **Integration role:** Central text layer for multilingual layout configuration and key behavior tuning.
- **Risks:** Large surface with many fuzzy/new entries; shortcut phrasing and policy descriptions can be misread if inconsistent.
- **Study notes:** Pay special attention to “legacy shortcuts vs modern shortcuts”, “spare layouts”, and per-scope switching semantics.

## `sources/desktop/plasma-desktop/po/vi/kcm_keys.po`
- **Purpose:** Localization for Global Shortcuts KCM (apps/commands/services/common actions).
- **Important symbols/config:** Conflict-resolution dialogs, import/export scheme flow (`*.kksrc`), custom command editor text.
- **Dependencies:** `globalaccelmodel`, `kcm_keys.cpp`, QML delegates/dialogs.
- **Integration role:** User trust and safety in assigning/reassigning shortcuts and handling conflicts.
- **Risks:** Fuzzy entries in conflict prompts may reduce clarity during destructive reassignment.
- **Study notes:** Validate action labels with accessibility contexts and ensure command-edit flow terms stay unambiguous.

## `sources/desktop/plasma-desktop/po/vi/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings (position, history mode, plugin configuration entry point).
- **Important symbols/config:** Radio groups for history behavior (`Disabled`, `Enable suggestions`, `Enable auto-complete`) and clear-history actions per activity.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Controls search UX and privacy expectations in KRunner.
- **Risks:** Older translation with newer options; partial untranslated state can mix language in sensitive privacy controls.
- **Study notes:** Confirm distinctions among history modes are explicit in Vietnamese.

## `sources/desktop/plasma-desktop/po/vi/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing/quick settings page (theme mode, animation speed, click behavior shortcuts to deeper KCMs).
- **Important symbols/config:** `.kcfg` entries for look-and-feel package and animation factor; QML text for automatic light/dark switching.
- **Dependencies:** `landingpage_kdeglobalssettings.kcfg`, `ui/LookAndFeelBox.qml`, `ui/main.qml`.
- **Integration role:** First-touch UX text for broad appearance/behavior controls.
- **Risks:** New automatic theme strings may remain untranslated; fuzzy labels on key CTA buttons.
- **Study notes:** Keep compact wording, since this page is navigational and scanned quickly.

## `sources/desktop/plasma-desktop/po/vi/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugins KCM and KRunner plugin installer flows.
- **Important symbols/config:** “Favorite Plugins” vs “Available Plugins”, plugin enable/order guidance, installer/uninstaller risk confirmation dialogs.
- **Dependencies:** `plasmasearch/ui/main.qml`, `plugininstaller/*` C++ classes.
- **Integration role:** Bridges plugin discovery/configuration with package/script installation trust prompts.
- **Risks:** Security-related confirmation text must be precise; stale translation can weaken user risk comprehension.
- **Study notes:** Review installer warning variants (no script, script risk, package backend limits).

## `sources/desktop/plasma-desktop/po/vi/kcm_recentFiles.po`
- **Purpose:** Localization for Recent Files / activity-history retention KCM.
- **Important symbols/config:** Time-retention options (“Forever”, months), quick forget ranges, include/exclude app list behavior.
- **Dependencies:** `kactivitymanagerd` plugin settings kcfg, `kcm_recentFiles.cpp`, Qt `.ui`.
- **Integration role:** User-facing control over activity/document history privacy and cleanup.
- **Risks:** One fuzzy string (“Exclude applications not on the list”); policy wording can invert meaning if mistranslated.
- **Study notes:** Validate blacklist/whitelist semantics carefully.

## `sources/desktop/plasma-desktop/po/vi/kcm_smserver.po`
- **Purpose:** Localization for Session Management KCM (logout confirmation, session restore mode, ignored apps, firmware-restart option).
- **Important symbols/config:** `smserversettings.kcfg` plus QML status messages for firmware/UEFI restart flow.
- **Dependencies:** session manager backend and `ui/main.qml`.
- **Integration role:** Critical for startup/restore expectations and safe firmware-entry messaging.
- **Risks:** Slightly different UEFI vs generic firmware wording; mixed translation here could confuse reboot behavior.
- **Study notes:** Check placeholder-rich help text for ignored apps (`desktop file id` vs executable on X11).

## `sources/desktop/plasma-desktop/po/vi/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (custom actions triggered by device predicates).
- **Important symbols/config:** Predicate types (`Property Match`, conjunction/disjunction, device interface match), command expansion tokens (`%f`, `%d`, `%i`).
- **Dependencies:** `ActionEditor.*`, `PredicateItem.cpp`, `SolidActions.cpp`, related `.ui` files.
- **Integration role:** Advanced automation customization for removable/storage device events.
- **Risks:** Technical terminology is dense; mistranslation may lead to invalid action conditions or unsafe command expectations.
- **Study notes:** Preserve exact meaning of predicate logic and token substitutions.

## `sources/desktop/plasma-desktop/po/vi/kcm_splashscreen.po`
- **Purpose:** Localization for Splash Screen theme KCM.
- **Important symbols/config:** Core options (`None`, preview/remove), constraints on deleting active/system-installed themes.
- **Dependencies:** `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- **Integration role:** Theme selection and management UX at login/startup visuals.
- **Risks:** Fuzzy labels on critical actions could cause accidental removal attempts/confusion.
- **Study notes:** Ensure “preview” vs “remove” tooltips are clearly differentiated.

## `sources/desktop/plasma-desktop/po/vi/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet KCM (display mapping, stylus/pad actions, calibration, tester).
- **Important symbols/config:** Modes (`Pen`, `Mouse`), mapping policies, pressure curve/range, per-button action types, calibration lifecycle messages.
- **Dependencies:** `kcmtablet.cpp`, `inputsequence.cpp`, multiple QML tabs/dialogs/tester views.
- **Integration role:** Complex hardware-configuration UI requiring precise interaction language.
- **Risks:** Large number of new untranslated/fuzzy strings; ambiguity here can break usability for critical input devices.
- **Study notes:** Prioritize calibration warnings, action-binding terminology, and ring/dial direction labels.

## `sources/desktop/plasma-desktop/po/vi/kcm_touchpad.po`
- **Purpose:** Localization for touchpad KCM (enablement, typing-disable, acceleration, scrolling, click/tap behavior).
- **Important symbols/config:** Backend error strings (Wayland/X11), placeholder states, many nuanced gesture/click options and explanatory tooltips.
- **Dependencies:** backend C++ (`kwin_wayland`, `x11`) and `ui/main.qml`.
- **Integration role:** Core pointer UX settings with immediate ergonomic impact.
- **Risks:** Many fuzzy items and behavior-heavy descriptions; mistranslations can invert gesture meanings (right/middle-click mappings).
- **Study notes:** Validate wording around “pressing” vs “tapping” and two-/three-finger role swaps.

## `sources/desktop/plasma-desktop/po/vi/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen-to-display mapping KCM.
- **Important symbols/config:** Device list, enabled toggle, target display assignment, “Automatic” display option.
- **Dependencies:** `kcmtouchscreen.cpp`, `ui/main.qml`.
- **Integration role:** Minimal but essential text for multi-display touch routing.
- **Risks:** Small file but high impact if mapping labels are unclear.
- **Study notes:** Keep “target display” language explicit to avoid misrouting touch input.

