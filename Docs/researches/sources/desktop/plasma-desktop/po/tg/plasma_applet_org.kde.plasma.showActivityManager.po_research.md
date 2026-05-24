# Research: sources/desktop/plasma-desktop/po/tg/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012329-140f1836ac5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/tg/kaccess.po`
- Purpose: Tajik localization for `kaccess` (keyboard accessibility daemon/UI), including AccessX gesture confirmations, modifier-key state notifications, and screen-reader toggle action text.
- Important symbols/configuration: Strings map to `kaccess.cpp` and `main.cpp`; includes feature names (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`) and multi-parameter activation/deactivation prompts.
- Dependencies: KDE i18n (`kde-format`), gettext PO pipeline, runtime `kaccess` sources.
- Integration role: Provides user-facing text for accessibility behavior changes triggered by keyboard gestures/apps.
- Risks: Many `msgstr` entries are empty; `PO-Revision-Date` is 2019 while POT is 2026; multiple fuzzy/legacy entries indicate partial drift.
- Study notes: Compare with current `kaccess.cpp` logic for `%1..%4` prompt variants and gesture-trigger paths to prioritize missing translations.

## FILE: `sources/desktop/plasma-desktop/po/tg/kcm_access.po`
- Purpose: Tajik localization for Accessibility KCM (QML UI + related config entries) covering bell, sticky/slow/bounce keys, mouse keys, screen reader, zoom/magnifier, invert, shake pointer, colorblind correction.
- Important symbols/configuration: Extensive `.kcfg` keys (`StickyKeys`, `MouseKeys`, `Enabled`, plugin toggles) and QML texts (`ui/*.qml`) for controls, tooltips, and accessibility labels.
- Dependencies: KDE System Settings KCM framework, KConfigXT-generated settings, KWin effects, Orca integration messages.
- Integration role: Localizes nearly all accessibility settings surfaces in Plasma System Settings.
- Risks: Large number of untranslated strings and fuzzy items; plural forms present but many plural `msgstr` empty; stale 2019 revision vs 2026 POT.
- Study notes: Audit untranslated high-frequency labels/buttons first (`Enable`, category names, dialog buttons), then long explanatory tooltips.

## FILE: `sources/desktop/plasma-desktop/po/tg/kcm_activities.po`
- Purpose: Tajik localization for Activities KCM/editor (create/edit/delete activities, metadata, behavior permissions).
- Important symbols/configuration: `ActivityEditor.qml`, `main.qml`, and `activityconfig.cpp` labels for activity properties, power/privacy-related toggles, shortcut assignment.
- Dependencies: Plasma Activities subsystem, QML KCM UI.
- Integration role: Text shown in Activity management workflows and deletion confirmations.
- Risks: Multiple fuzzy strings; most new UI strings untranslated; old translation epoch (2019) with 2026 template.
- Study notes: Validate terminology consistency for “Activity”, “privacy/tracking”, and action verbs across this file and activity applets.

## FILE: `sources/desktop/plasma-desktop/po/tg/kcm_baloofile.po`
- Purpose: Tajik localization for File Search (Baloo) KCM: enabling/disabling indexing, scope, locations, and index data lifecycle.
- Important symbols/configuration: `ui/main.qml` strings for index mode radio options, include/exclude folder dialogs, status/progress messaging.
- Dependencies: Baloo indexer services, KDE search integrations (KRunner/launchers).
- Integration role: User guidance for balancing search capability, privacy, and storage/performance impact.
- Risks: Most current strings untranslated, including warning texts; potential user misunderstanding of destructive “Delete Index Data” action.
- Study notes: Prioritize translating warnings and mode descriptions to reduce misconfiguration risk.

## FILE: `sources/desktop/plasma-desktop/po/tg/kcm_desktoppaths.po`
- Purpose: Tajik localization for Desktop Paths KCM (XDG user directories mapping).
- Important symbols/configuration: `ui/main.qml` labels/tooltips for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects; location chooser action.
- Dependencies: KCM UI + underlying directory settings layer.
- Integration role: Governs default save/open locations and desktop folder mapping text.
- Risks: Mostly untranslated modern strings; older translated labels retained in obsolete entries only.
- Study notes: Ensure folder naming conventions align with existing Tajik KDE terminology for XDG dirs.

## FILE: `sources/desktop/plasma-desktop/po/tg/kcm_kded.po`
- Purpose: Tajik localization for Background Services KCM (`kded6`) to manage startup/load-on-demand services.
- Important symbols/configuration: `kcmkded.cpp` failure notifications; `ui/main.qml` filters, status labels, start/stop/toggle actions.
- Dependencies: KDE service manager (`kded6`), DBus/service control pathways.
- Integration role: Presents operational state/errors for system background components.
- Risks: Critical failure strings untranslated; typo in source msgid (“saved changed”) is preserved, so translation matching may be brittle.
- Study notes: Focus on translating error/inlinemessage text first, since they are operationally important.

## FILE: `sources/desktop/plasma-desktop/po/tg/kcm_keyboard.po`
- Purpose: Tajik localization for Keyboard KCM: layout switching, repeat behavior, model/layout management, shortcuts, preview.
- Important symbols/configuration: `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, and many QML pages (`Switching.qml`, `LayoutDialog.qml`, `main.qml`).
- Dependencies: XKB layout infrastructure, KDE shortcut framework, keyboard preview tool (`tastenbrett`).
- Integration role: Localizes both basic and advanced keyboard configuration workflows (desktop + phone-style UI).
- Risks: Significant untranslated/fuzzy content; many accessibility labels and option descriptions missing; 2019 revision lag.
- Study notes: Cross-check terminology for layout/switching/symbols across KCM and lock screen keyboard layout switcher strings.

## FILE: `sources/desktop/plasma-desktop/po/tg/kcm_krunnersettings.po`
- Purpose: Tajik localization for KRunner behavior KCM (position, history policy, plugin configuration entry point).
- Important symbols/configuration: `ui/main.qml` groups for screen position, history mode, per-activity history clearing.
- Dependencies: KRunner configuration backend, plugin settings KCM linkage.
- Integration role: Controls launcher/search UX preferences and privacy behavior.
- Risks: Core UI strings untranslated; fuzzy retained legacy entries may hide coverage gaps.
- Study notes: Align “history/suggestions/auto-complete” wording with `kcm_plasmasearch.po` to avoid inconsistent search terminology.

## FILE: `sources/desktop/plasma-desktop/po/tg/kcm_plasmasearch.po`
- Purpose: Tajik localization for Plasma Search plugin management and KRunner plugin installer/uninstaller messaging.
- Important symbols/configuration: `plasmasearch/ui/main.qml`, `plasmasearch/kcm.h`, and `plugininstaller/*` security confirmation texts.
- Dependencies: KRunner plugin ecosystem, PackageKit/script-based install paths, KNewStuff-style plugin workflows.
- Integration role: Exposes plugin prioritization/favorites and installation risk confirmations.
- Risks: Security-critical warnings largely untranslated; could impair user understanding of script/binary trust prompts.
- Study notes: Prioritize installer confirmation dialogs and failure messages; keep imperative security language explicit.

## FILE: `sources/desktop/plasma-desktop/po/tg/kcm_smserver.po`
- Purpose: Tajik localization for Session Management KCM (logout confirmation, restore mode, ignored apps, firmware reboot option).
- Important symbols/configuration: `smserversettings.kcfg` entries and `ui/main.qml` sections for General, Session Restore, Firmware.
- Dependencies: Plasma session manager, login/restore machinery, firmware-restart hooks.
- Integration role: Affects login-session restoration semantics and restart-to-UEFI flow.
- Risks: Most modern strings untranslated; actionable firmware messages may be unclear to users.
- Study notes: Verify accurate terms for “session restore” vs “login behavior” to prevent misinterpretation.

## FILE: `sources/desktop/plasma-desktop/po/tg/kcm_splashscreen.po`
- Purpose: Tajik localization for Splash Screen KCM (theme selection, preview, removal constraints).
- Important symbols/configuration: `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml` actions (`Get New…`, preview/remove tooltips).
- Dependencies: KSplash theme management, KNewStuff retrieval.
- Integration role: Controls startup visual theme presentation.
- Risks: New failure/tooltip strings untranslated; deletion constraints may be missed by users.
- Study notes: Translate state/error strings first (`Failed to show preview`, deletion restrictions).

## FILE: `sources/desktop/plasma-desktop/po/tg/kcmkclock.po`
- Purpose: Tajik localization for Date & Time KCM, including auto time sync (NTP), timezone, and privilege-sensitive operations.
- Important symbols/configuration: `dateandtime.ui`, `dtime.cpp`, `main.cpp` error paths (`Unable to set timezone`, etc.).
- Dependencies: Time service backend (NTP/systemd-timedated-like behavior), privileged settings application.
- Integration role: Localizes critical system clock/timezone controls and failure guidance.
- Risks: Some important explanatory/error strings untranslated; legacy obsolete content suggests historical backend changes.
- Study notes: Ensure admin/privilege messaging remains clear and non-ambiguous in Tajik.

## FILE: `sources/desktop/plasma-desktop/po/tg/kcmmouse.po`
- Purpose: Tajik localization for Mouse KCM: device selection, pointer/scrolling behavior, acceleration, button mapping, extra-button key bindings.
- Important symbols/configuration: `kcm.cpp` runtime error texts; `ui/main.qml` and `ui/bindings.qml` settings and action prompts.
- Dependencies: Input backend abstraction (including Wayland backend `kwin_wl_backend.cpp`), device hotplug handling.
- Integration role: User control panel for per-device pointer behavior and productivity bindings.
- Risks: Error and help texts mostly untranslated; could reduce diagnosability for backend/device issues.
- Study notes: Prioritize backend failure messages and high-impact toggles (left-handed mode, accel, scrolling inversion).

## FILE: `sources/desktop/plasma-desktop/po/tg/knetattach.po`
- Purpose: Tajik localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB remote mounts/bookmarks).
- Important symbols/configuration: `knetattach.cpp` connection instructions/errors; `knetattach.ui` wizard page fields (server/port/protocol/folder/encryption).
- Dependencies: KDE I/O slaves/protocol handlers, network filesystem integration.
- Integration role: Guides users through creating reusable remote location entries.
- Risks: Many onboarding/instruction strings untranslated; protocol-specific guidance may be lost.
- Study notes: Translate protocol descriptions and connect failure text first for usability.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_applet_org.kde.desktopcontainment.po`
- Purpose: Tajik localization for Desktop containment / Folder View applet configuration and context actions.
- Important symbols/configuration: `package/contents/ui/*.qml`, `plugins/folder/*.cpp` strings for location, filtering, sorting, previews, desktop actions, trash/link handling.
- Dependencies: Plasma containment framework, folder model/view plugins, file operations/trash integration.
- Integration role: Major desktop interaction surface (icon layout, context menus, desktop behavior).
- Risks: Huge file with mixed old/new entries; many fuzzy translations and untranslated modern accessibility strings; high UX impact.
- Study notes: Sequence review by user path: location setup → icon view options → context menu actions → notifications/errors.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_applet_org.kde.panel.po`
- Purpose: Tajik localization for panel containment editing overlay and widget actions.
- Important symbols/configuration: `ConfigOverlay.qml`, `main.qml` strings for remove/configure/alternatives, spacer width/flex, add widgets.
- Dependencies: Plasma panel editing mode and widget management UI.
- Integration role: Localizes panel customization actions.
- Risks: Short but mostly untranslated modern strings; fuzzy legacy wording.
- Study notes: Keep wording consistent with shell-level panel config strings in `plasma_shell_org.kde.plasma.desktop.po`.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_applet_org.kde.plasma.kicker.po`
- Purpose: Tajik localization for Kicker application launcher variant.
- Important symbols/configuration: `ConfigGeneral.qml`, menu representations, badge labels (`New!`), tools.js favorite/activity actions.
- Dependencies: App launcher model, search integration, activity-aware pinning.
- Integration role: Affects app discovery/start UX and category/favorites behavior text.
- Risks: Many new configuration strings untranslated (sorting, dark mode preference, category toggles).
- Study notes: Harmonize terms with Kickoff/KRunner/search plugins to avoid fragmented launcher vocabulary.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_applet_org.kde.plasma.kickoff.po`
- Purpose: Tajik localization for Kickoff application launcher.
- Important symbols/configuration: `ConfigGeneral.qml`, `Footer.qml`, `LeaveButtons.qml`, delegates for app badges/actions and layout choices.
- Dependencies: Launcher model, session/power actions, plugin search config handoff.
- Integration role: Core start-menu experience localization.
- Risks: Partial translation state; many modern accessibility/tooltips and layout options untranslated; stale revision.
- Study notes: Prioritize top-level controls (search, sidebar, favorites layout, power/session buttons) for immediate usability.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_applet_org.kde.plasma.pager.po`
- Purpose: Tajik localization for Pager applet (virtual desktops/activities overview and switching).
- Important symbols/configuration: `qml/configGeneral.qml` options for outlines, text mode, current desktop behavior, layout orientation; context menu actions.
- Dependencies: Virtual desktop manager, Activities subsystem, compositor support.
- Integration role: Workspace navigation and desktop/activity switching UI.
- Risks: Several new strings untranslated; desktop/activity dual wording increases translation consistency burden.
- Study notes: Standardize “desktop” vs “activity” phrasing across toggles and tooltips.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_applet_org.kde.plasma.showActivityManager.po`
- Purpose: Tajik localization for “Show Activity Manager” applet and its appearance config.
- Important symbols/configuration: icon/title mode options and tooltip/action texts in `qml/*`.
- Dependencies: Activities manager UI.
- Integration role: Quick access to activity management from panel/desktop.
- Risks: Small file but key interactive labels mostly fuzzy/untranslated.
- Study notes: Align with activity terminology used in `kcm_activities.po` and pager/showdesktop family.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_applet_org.kde.plasma.showdesktop.po`
- Purpose: Tajik localization for Show Desktop / Minimize All applet.
- Important symbols/configuration: `MinimizeAllController.qml`, `PeekController.qml`, indicator accessible label.
- Dependencies: Window management actions (minimize/restore/peek).
- Integration role: Desktop reveal interaction feedback and tooltip/menu text.
- Risks: New accessible labels and “peek” semantics not fully translated.
- Study notes: Ensure distinction between persistent minimize-all and temporary peek is explicit in translation.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_applet_org.kde.plasma.taskmanager.po`
- Purpose: Tajik localization for Task Manager applet, including behavior config, tooltips, context menus, audio/media controls, pinning, grouping.
- Important symbols/configuration: `qml/ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`, backend recent-items labels.
- Dependencies: Window/task models, activities/desktops integration, media/session APIs, launcher pinning infrastructure.
- Integration role: One of the most interaction-heavy Plasma components; translation quality directly affects daily navigation and window control.
- Risks: Very large and mostly untranslated modern strings; high complexity with many conditional phrases and accessibility text.
- Study notes: Translate in priority tiers: window actions → grouping/sorting settings → media/audio controls → advanced filters and inline guidance.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_applet_org.kde.plasma.trash.po`
- Purpose: Tajik localization for Trash applet status and context menu actions.
- Important symbols/configuration: `main.qml` statuses (`Emptying…`, item counts), actions (`Open`, `Empty`, `Trash Settings…`).
- Dependencies: Trash backend and Plasma widget shell.
- Integration role: Quick trash status/action entry point in panel/desktop.
- Risks: Some current state strings fuzzy/untranslated; plural display accuracy matters.
- Study notes: Verify plural handling and tense consistency for “emptying” vs “empty”.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_applet_org.kde.plasma.windowlist.po`
- Purpose: Tajik localization for Window List applet (active app representation, hover-open, filtering, sorting).
- Important symbols/configuration: `ConfigGeneral.qml` options and `main.qml` empty-state/title strings.
- Dependencies: Window model, desktop/activity/screen filters.
- Integration role: Alternative task-switching UI.
- Risks: Nearly all new configuration labels untranslated; could hinder discoverability of filtering/sorting behavior.
- Study notes: Keep filter labels consistent with Task Manager equivalents.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_runner_kwin.po`
- Purpose: Tajik localization for KRunner command that opens KWin debug console.
- Important symbols/configuration: `kwin-runner.cpp` command name and description.
- Dependencies: KRunner + KWin debug console availability.
- Integration role: Developer/advanced-user command discoverability in launcher.
- Risks: Low; file is small and already translated for core strings.
- Study notes: Check if terminology matches current KWin naming conventions in other locales.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_shell_org.kde.plasma.desktop.po`
- Purpose: Tajik localization for core Plasma desktop shell UI: activity manager, widget configuration/about dialogs, panel settings, lock screen, widget explorer, edit mode.
- Important symbols/configuration: Extensive `contents/configuration/*.qml`, `contents/explorer/*.qml`, `contents/lockscreen/*.qml`, `contents/views/*.qml`.
- Dependencies: Plasma shell framework, panel/desktop containment, widget metadata, lock screen auth/media/session actions.
- Integration role: Central localization file for shell-level UX across many subsystems.
- Risks: Very broad surface with many untranslated new strings and accessibility descriptions; stale revision introduces significant coverage gaps.
- Study notes: Prioritize by user-critical paths: lock screen actions/messages, panel settings, widget explorer actions, apply/cancel dialogs.

## FILE: `sources/desktop/plasma-desktop/po/tg/plasma_toolbox_org.kde.paneltoolbox.po`
- Purpose: Tajik localization for panel toolbox entry (“Configure Panel…”).
- Important symbols/configuration: `contents/ui/main.qml` accessible name/description.
- Dependencies: Plasma panel toolbox component.
- Integration role: Lightweight entry point into panel configuration.
- Risks: Minimal scope but key action label still fuzzy and description untranslated.
- Study notes: Keep label text synchronized with panel configuration wording elsewhere.

