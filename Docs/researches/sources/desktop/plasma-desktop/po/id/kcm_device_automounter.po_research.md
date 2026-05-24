# Research: sources/desktop/plasma-desktop/po/id/kcm_device_automounter.po

Source group: `group-012085-06b77ef9139f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/id/kaccess.po`
- **Purpose:** Indonesian localization for the `kaccess` runtime accessibility helper (AccessX gestures, modifier/lock key notifications, activation/deactivation dialogs).
- **Important symbols/config:** Strings tied to `kaccess.cpp` and `main.cpp` (e.g., Sticky/Slow/Bounce/Mouse Keys prompts, confirmation wording, accessibility category, shortcut label).
- **Dependencies:** KDE i18n (`kde-format`), runtime notifications/dialogs, shortcut categories.
- **Integration role:** Supplies user-facing text for live keyboard accessibility state changes and confirmation flows in Plasma session.
- **Risks:** Multiple translation correctness issues visible: `Alt` inactive text translated as active, activation prompt translated as deactivation in one place, casing/typos (`ALt`, mixed pronouns), older fuzzy entries.
- **Study notes:** High-value QA target because these strings appear during critical input-mode changes and can mislead users if polarity is wrong.

## `sources/desktop/plasma-desktop/po/id/kcm_access.po`
- **Purpose:** Indonesian localization for Accessibility KCM UI and related plugin/effect settings (keyboard, bell, zoom/magnifier, screen reader, colorblindness, invert, shake pointer).
- **Important symbols/config:** Many `.kcfg` keys (`StickyKeys`, `SlowKeysDelay`, `VisibleBellColor`, `Enabled` for screen reader/effects) and QML pages (`ActivationShortcuts.qml`, `Bell.qml`, `ZoomMagnifier.qml`, etc.).
- **Dependencies:** KCM backend (`kcmaccess.cpp`), KWin effects, Orca/gsettings integration, Notifications KCM links, Wayland-specific zoom gesture messaging.
- **Integration role:** Main accessibility control-surface translation layer in System Settings.
- **Risks:** Significant untranslated msgstr entries (empty), plus many `#, fuzzy` markers; terminology drift (`pointer` vs `cursor`) may be inconsistent across tabs.
- **Study notes:** Prioritize completion of new 2026 strings in Zoom/Colorblindness/Invert pages to avoid mixed-language UI.

## `sources/desktop/plasma-desktop/po/id/kcm_activities.po`
- **Purpose:** Localization for Activities management KCM (create/edit/delete activity, permissions while active, switching shortcut).
- **Important symbols/config:** `ActivityEditor.qml`, `main.qml`, and `activityconfig.cpp` labels/dialogs.
- **Dependencies:** Activity Manager backend and QML editor workflow.
- **Integration role:** User-visible control for activity metadata and behavior toggles.
- **Risks:** Fuzzy markers on key labels; potential ambiguity in “allow tracking/sleep/screen off” options if wording not precise.
- **Study notes:** Check consistency with privacy-related wording used in `kcm_recentFiles.po`.

## `sources/desktop/plasma-desktop/po/id/kcm_baloofile.po`
- **Purpose:** Localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** Controls for indexing scope (`Nothing`, `File names only`, `File names and contents`), hidden files, include/exclude locations, indexer pause/resume/delete.
- **Dependencies:** Baloo indexer status/progress backend and QML table interactions.
- **Integration role:** Governs discoverability/search UX in KRunner/launchers via localized configuration messaging.
- **Risks:** New strings include fuzzy status labels; one translation for hidden files appears semantically wrong in old text (“Sembunyikan…”).
- **Study notes:** Validate destructive-action warning text clarity (`Delete Index Data`) because it affects storage and reindex cost expectations.

## `sources/desktop/plasma-desktop/po/id/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user directories KCM (Desktop/Documents/Downloads/etc., including Projects).
- **Important symbols/config:** `ui/main.qml` label+tooltip pairs for each XDG-like folder and `UrlRequester.qml`.
- **Dependencies:** KCM path mapping backend and file chooser integration.
- **Integration role:** Localized explanation for default save/open locations used system-wide.
- **Risks:** New “Projects folder” entries are fuzzy and may be inconsistent with older “path/folder” terminology.
- **Study notes:** Good candidate for terminology normalization pass across all folder labels.

## `sources/desktop/plasma-desktop/po/id/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount policy KCM.
- **Important symbols/config:** UI options for automount-on-login/attach and remembered/unknown devices; device list filtering/status strings from `DeviceModel.cpp`.
- **Dependencies:** Solid device model, automount daemon policy settings, Qt Designer `.ui`.
- **Integration role:** Communicates security/convenience policy around removable media mounting.
- **Risks:** Some fuzzy text and older wording; policy descriptions are long and complex, so mistranslation can change behavior understanding.
- **Study notes:** Review remembered-device semantics carefully; this text is policy-critical.

## `sources/desktop/plasma-desktop/po/id/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller KCM (device info, button/axis state, desktop-input bridging toggle).
- **Important symbols/config:** Device type/controller type/button-name enumerations in `device.cpp`, UI labels in `ui/main.qml`.
- **Dependencies:** Gamepad input stack, device model, live telemetry models (`axesmodel`, `buttonmodel`).
- **Integration role:** Provides diagnostics/config labels for controller integration in Plasma.
- **Risks:** Many untranslated strings (`Unknown`, controller families, button names, connection types), causing mixed-language UI.
- **Study notes:** Highest priority is enum coverage, since these strings are pervasive in device detail panels.

## `sources/desktop/plasma-desktop/po/id/kcm_kded.po`
- **Purpose:** Localization for Background Services (`kded6`) management KCM.
- **Important symbols/config:** Start/stop failure messages, status inline messages, filter categories, per-service startup toggles.
- **Dependencies:** kded service manager, KCM backend methods (`kcmkded.cpp`), QML service lists.
- **Integration role:** Operational control of session services with localized warnings.
- **Risks:** One backend error string appears typo-like in source context (“saved changed”); translator cannot fix source grammar.
- **Study notes:** Translation quality is generally good; verify accessibility labels for start/stop toggle buttons.

## `sources/desktop/plasma-desktop/po/id/kcm_keyboard.po`
- **Purpose:** Localization for keyboard model/layout/repeat/switching KCM and keyboard preview app.
- **Important symbols/config:** Shortcut action names (`bindings.cpp`), model/vendor labels, extensive QML for layouts and switching behavior.
- **Dependencies:** XKB data, global shortcuts, preview tool (`tastenbrett`), desktop/phone UIs.
- **Integration role:** Core input configuration localization for layout lifecycle and repeat behavior.
- **Risks:** Some fuzzy/new strings in mobile and key-binding screens; mistranslation in warning/help text could affect advanced setup.
- **Study notes:** Check consistency of “layout/switching/shortcut” terms across desktop and phone QML.

## `sources/desktop/plasma-desktop/po/id/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (applications/commands/services/common actions).
- **Important symbols/config:** Conflict-resolution dialogs (`kcm_keys.cpp`), import/export scheme workflow, custom command dialogs, shortcut delegate labels.
- **Dependencies:** Global shortcuts daemon/service, shortcut model layers (`globalaccelmodel`, `basemodel`), file dialog for `.kksrc`.
- **Integration role:** Localized management UI for system-wide keybindings and conflict handling.
- **Risks:** Some key section names still untranslated; mixed fuzzy states in UI button/tooling text.
- **Study notes:** Verify conflict dialog phrasing; it is safety-critical for reassignment decisions.

## `sources/desktop/plasma-desktop/po/id/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior KCM (screen position, history policy, plugin configuration handoff).
- **Important symbols/config:** `ui/main.qml` radio groups for history modes and “Clear History” activity-scoped actions.
- **Dependencies:** KRunner history backend, activity awareness, plugin configuration entry point.
- **Integration role:** User-facing quick controls for launcher/search behavior.
- **Risks:** Several fuzzy markers in key option labels (“Enable suggestions/auto-complete”); ambiguity may confuse expected history behavior.
- **Study notes:** Keep wording aligned with `kcm_plasmasearch` and recent-files privacy text.

## `sources/desktop/plasma-desktop/po/id/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing/quick settings page (theme mode, animation speed, click behavior, shortcuts to common KCMs).
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` keys (theme package, automatic look-and-feel, single-click, animation factor) and `ui/main.qml`.
- **Dependencies:** Global theme/look-and-feel manager, KDE globals settings.
- **Integration role:** First-touch UX text for appearance and behavior defaults.
- **Risks:** New automatic-theme strings partly untranslated; could leave hybrid UI in a prominent entry page.
- **Study notes:** High-visibility file; complete untranslated strings before release snapshots.

## `sources/desktop/plasma-desktop/po/id/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management KCM plus plugin installer messaging.
- **Important symbols/config:** Favorite/available plugin sections, “Configure KRunner/Get New Plugins,” and installer confirmation/error flows.
- **Dependencies:** KRunner plugin subsystem, plugininstaller jobs, PackageKit/script confirmation dialogs.
- **Integration role:** Bridges search plugin prioritization with install/uninstall trust prompts.
- **Risks:** Security-sensitive prompts rely on precise wording; mistranslation could alter risk comprehension.
- **Study notes:** Treat installer/confirmation text as compliance-critical localization.

## `sources/desktop/plasma-desktop/po/id/kcm_recentFiles.po`
- **Purpose:** Localization for recent files/activity history retention and clearing controls.
- **Important symbols/config:** `kactivitymanagerd_plugins_settings.kcfg` keys (`keepHistoryFor`, `whatToRemember`, app allow/block lists), clear-history options.
- **Dependencies:** Activity Manager scoring/resource plugin and legacy `.ui` form.
- **Integration role:** Privacy/history retention policy UI.
- **Risks:** Minor terminology quality issues (“Aaplikasi” typo), but core semantics are present.
- **Study notes:** Good cross-reference file for privacy wording consistency across Activities/KRunner modules.

## `sources/desktop/plasma-desktop/po/id/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, restore mode, ignored apps, firmware/UEFI reboot request).
- **Important symbols/config:** `smserversettings.kcfg` plus `ui/main.qml` groups for General, Session Restore, Firmware.
- **Dependencies:** Session manager backend, firmware reboot request capability, launcher integration for manual save-session flow.
- **Integration role:** Defines localized explanations for login restore behavior and reboot-to-firmware actions.
- **Risks:** Fuzzy strings around firmware wording; ambiguity between “UEFI settings” and generic firmware screen.
- **Study notes:** Ensure exactness for irreversible actions (`Restart Now`, firmware-entry messaging).

## `sources/desktop/plasma-desktop/po/id/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (rules/predicates, command templates, add/edit/remove actions).
- **Important symbols/config:** Predicate types (`Property Match`, conjunction/disjunction), command placeholders (`%f`, `%d`, `%i`), action validation errors.
- **Dependencies:** Solid DeviceInterface classes, predicate parser, Qt Designer forms.
- **Integration role:** Advanced customization text for auto-actions on hardware events.
- **Risks:** Complex technical descriptions; inaccurate translation can break user-authored rule logic comprehension.
- **Study notes:** Keep placeholder docs exact; these are functional mini-specs for users.

## `sources/desktop/plasma-desktop/po/id/kcm_splashscreen.po`
- **Purpose:** Localization for splash-screen theme KCM.
- **Important symbols/config:** “None” pseudo-theme, preview/remove actions, settings keys (`engine`, `theme`).
- **Dependencies:** Splash theme package manager and preview runner.
- **Integration role:** Startup appearance selection UI text.
- **Risks:** Mostly stable; check remove-tooltip distinctions (active vs system-installed) for clarity.
- **Study notes:** Small file, low complexity, but high user visibility.

## `sources/desktop/plasma-desktop/po/id/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet KCM (display mapping, stylus/pad actions, calibration, tester).
- **Important symbols/config:** Orientation/mapping modes, action types (keyboard/mouse/pen/scroll/application-defined/disabled), calibration workflow prompts.
- **Dependencies:** Tablet input stack, multi-device display mapping, calibration tool, event tester.
- **Integration role:** Full tablet configuration and diagnostics localization.
- **Risks:** Many untranslated/new strings across critical workflows; can severely degrade usability in Indonesian locale.
- **Study notes:** Prioritize calibration, action-dialog, and stylus mode strings first; they are task-critical and dense.

## `sources/desktop/plasma-desktop/po/id/kcm_touchpad.po`
- **Purpose:** Localization for touchpad KCM (device enablement, typing suppression, scrolling/click/tap behavior, acceleration).
- **Important symbols/config:** Backend error messages (`kwin_wayland`, `x11`), extensive QML option groups for gestures, click methods, scrolling modes, tap-and-drag.
- **Dependencies:** Input backend selection (Wayland/X11), live device hotplug handling, pointer config application.
- **Integration role:** Primary touch input behavior text and error reporting.
- **Risks:** Mixed fuzzy/new labels plus nuanced behavioral explanations; mistranslations can cause misconfiguration.
- **Study notes:** Validate semantic polarity in radio labels (“by pressing…”) and hotplug/disconnect status messages.

## `sources/desktop/plasma-desktop/po/id/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen KCM (device enable, target display mapping).
- **Important symbols/config:** `Automatic` target option, model+geometry labels, minimal `ui/main.qml` fields.
- **Dependencies:** Touchscreen device enumeration and display assignment backend.
- **Integration role:** Lightweight mapping UI for external/internal touchscreens.
- **Risks:** Limited scope; a few fuzzy markers but low structural complexity.
- **Study notes:** Keep wording consistent with tablet display-mapping terminology to reduce cross-device confusion.

