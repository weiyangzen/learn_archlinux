# Research: sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-013055-e94ab389d51b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/tok/freespacenotifier.po`
- **Purpose:** Toki Pona localization for low-disk-space notifier UI and warnings.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; actions like “Open in Filelight/File Manager”.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, KCM prefs UI (`.ui`), KDE i18n.
- **Integration role:** Localizes both runtime notifications and settings page text for threshold behavior.
- **Risks/study notes:** Multiple `fuzzy`/empty entries suggest possible outdated phrasing after upstream message changes.

## `sources/desktop/plasma-workspace/po/tok/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units at login/logout).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; unit state labels in `unit.cpp`; add-menu actions in `ui/main.qml`.
- **Dependencies:** QML UI, Systemd unit control/log viewing, file permission/executable checks.
- **Integration role:** User-facing strings for managing startup entries and logs.
- **Risks/study notes:** Several new menu/accessibility strings are empty or fuzzy, so mixed-language UX is likely.

## `sources/desktop/plasma-workspace/po/tok/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM + color scheme editor + CLI apply tool.
- **Important symbols/config:** `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper accent flags); editor previews and effects options.
- **Dependencies:** KCM UI/QML, editor dialogs/UI forms, `plasma-apply-colorscheme.cpp`.
- **Integration role:** Covers install/import/export/edit/apply paths for schemes and accent colors.
- **Risks/study notes:** Large file with many untranslated recent strings (deletion constraints, CLI help/errors, accent source labels).

## `sources/desktop/plasma-workspace/po/tok/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM and launch feedback dialog.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), launch feedback timeouts.
- **Dependencies:** Theme archive install pipeline, `plasma-apply-cursortheme` CLI, QML config screens.
- **Integration role:** User-visible text for pointer theme selection, install/remove, and startup animation preferences.
- **Risks/study notes:** Many newer strings (pointer wording, launch feedback UI) are untranslated/fuzzy.

## `sources/desktop/plasma-workspace/po/tok/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` current theme name; theme filters (all/light/dark/compatible).
- **Dependencies:** Theme install/remove backend, `plasma-apply-desktoptheme.cpp`, QML management UI.
- **Integration role:** Localizes style selection, installation, and deletion guardrails.
- **Risks/study notes:** Essentially untranslated; fallback to source language expected across the module.

## `sources/desktop/plasma-workspace/po/tok/kcm_feedback.po`
- **Purpose:** Localization for User Feedback settings.
- **Important symbols/config:** Central disable warning, privacy explanation, sent-data preview labels.
- **Dependencies:** QML-only KCM surface, KDE telemetry framework integration (implied by strings).
- **Integration role:** Communicates consent/privacy and data level controls.
- **Risks/study notes:** Untranslated policy messaging is high impact for trust/compliance perception.

## `sources/desktop/plasma-workspace/po/tok/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font families, AA/hinting/subpixel/DPI).
- **Important symbols/config:** `fontssettings.kcfg` font roles; `fontsaasettingsbase.kcfg` DPI forcing; hinting/subpixel enums in `kxftconfig.cpp`.
- **Dependencies:** QML UI, font rendering config backend (X11-specific DPI path noted).
- **Integration role:** Guides typography and rasterization behavior across desktop apps.
- **Risks/study notes:** Mostly untranslated; tooltips contain critical technical guidance that users may miss.

## `sources/desktop/plasma-workspace/po/tok/kcm_icons.po`
- **Purpose:** Localization for Icon Theme KCM.
- **Important symbols/config:** `iconssettingsbase.kcfg` current theme; install/error states in `main.cpp`.
- **Dependencies:** Theme archive install backend + QML theme list/remove UI.
- **Integration role:** User-facing icon theme lifecycle (install/select/delete).
- **Risks/study notes:** New strings largely missing; delete-safety tooltips likely not localized.

## `sources/desktop/plasma-workspace/po/tok/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool` CLI.
- **Important symbols/config:** `lookandfeelsettings.kcfg` active package + auto day/night switching + idle interval.
- **Dependencies:** QML flows for applying/saving/snapshotting themes, layout reset options, CLI package apply/list.
- **Integration role:** High-level orchestration of multiple appearance/layout subsystems.
- **Risks/study notes:** Untranslated across many critical confirmations (deletion, apply scope, destructive layout reset warnings).

## `sources/desktop/plasma-workspace/po/tok/kcm_nightlight.po`
- **Purpose:** Localization for Night Light KCM.
- **Important symbols/config:** Switching modes (`Always off/on`, `Sunrise and sunset`), day/night temperature sliders in Kelvin.
- **Dependencies:** QML settings UI + scheduler/geo logic (inferred from sunrise/sunset strings).
- **Integration role:** Controls color temperature transitions for eye comfort.
- **Risks/study notes:** Mostly untranslated; mode descriptions and schedule text are core usability strings.

## `sources/desktop/plasma-workspace/po/tok/kcm_notifications.po`
- **Purpose:** Localization for Notifications KCM (global + per-app/event controls).
- **Important symbols/config:** Do Not Disturb automation rules, popup placement/timeouts, history/badges/sounds.
- **Dependencies:** Notification service widget presence checks, QML app/event configuration pages.
- **Integration role:** Policy layer for how notifications are shown/suppressed/stored.
- **Risks/study notes:** Mixed completion; many newer configuration strings are untranslated, causing fragmented UI.

## `sources/desktop/plasma-workspace/po/tok/kcm_regionandlang.po`
- **Purpose:** Localization for Region & Language KCM and locale generation workflows.
- **Important symbols/config:** Category options (`Language`, `Numbers`, `Time`, etc.), binary dialect choices, locale generation/install warnings.
- **Dependencies:** `localectl`, `locale-gen`, distro helpers (`check-language-support`), QML multi-page selectors.
- **Integration role:** Central locale policy and language-pack install flow.
- **Risks/study notes:** Large operational/error surface; untranslated failures may block troubleshooting for users.

## `sources/desktop/plasma-workspace/po/tok/kcm_style.po`
- **Purpose:** Localization for Application Style KCM (Qt/GTK style config).
- **Important symbols/config:** `stylesettings.kcfg` style + icon-on-buttons/menus + toolbar label policies.
- **Dependencies:** Style preview UI, GTK theme installer path, per-style config dialog.
- **Integration role:** Defines widget look and toolbar/menu presentation behavior.
- **Risks/study notes:** Mostly untranslated; fallback English likely in configuration-heavy dialogs.

## `sources/desktop/plasma-workspace/po/tok/kcm_users.po`
- **Purpose:** Localization for Users KCM (accounts, passwords, avatars, fingerprints).
- **Important symbols/config:** Fingerprint enrollment feedback/state errors; account type constraints; delete-account confirmations.
- **Dependencies:** Fingerprint backend, user management backend, QML dialogs/sheets for avatars/passwords.
- **Integration role:** Frontend for identity lifecycle and auth-factor setup.
- **Risks/study notes:** Security-critical prompts exist; partial translation can increase user error in destructive actions.

## `sources/desktop/plasma-workspace/po/tok/kcminit.po`
- **Purpose:** Localization for `kcminit` startup module runner CLI.
- **Important symbols/config:** Startup listing/run arguments; tool description.
- **Dependencies:** Plasma startup pipeline and control modules.
- **Integration role:** Initializes selected KCM startup modules during session boot.
- **Risks/study notes:** Mostly untranslated, but low end-user UI impact (mostly CLI/admin).

## `sources/desktop/plasma-workspace/po/tok/kfontinst.po`
- **Purpose:** Localization for full font management stack (installer, viewer, printer, KCM, KIO backend).
- **Important symbols/config:** Personal vs system install choice; duplicate scan/delete; enable/disable/move/export groups; extensive font metadata labels.
- **Dependencies:** Fontconfig/FC engine, backend daemon, KIO fonts protocol, multiple apps/dialogs.
- **Integration role:** Comprehensive font lifecycle management across user/system scopes.
- **Risks/study notes:** Very large and partially translated; many operational/error prompts untranslated could hinder safe administration.

## `sources/desktop/plasma-workspace/po/tok/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO virtual directory.
- **Important symbols/config:** Root labels (`Applications`, `Programs`) and unknown-folder error.
- **Dependencies:** KIO slave/service menu model.
- **Integration role:** Provides translatable virtual app hierarchy in file dialogs/managers.
- **Risks/study notes:** Minimal scope; untranslated labels still visible in core navigation.

## `sources/desktop/plasma-workspace/po/tok/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO entry.
- **Important symbols/config:** “Desktop Folder” label.
- **Dependencies:** KIO desktop protocol.
- **Integration role:** Names virtual desktop location in file operations.
- **Risks/study notes:** Tiny file; mostly complete.

## `sources/desktop/plasma-workspace/po/tok/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager + QML applet + action system.
- **Important symbols/config:** History policies, selection vs clipboard sync, action popup behavior, regex-based command actions, shortcuts.
- **Dependencies:** C++ config dialogs, QML history UI, command execution hooks, barcode/QR generation view.
- **Integration role:** Governs clipboard persistence, automation, and interactive history workflows.
- **Risks/study notes:** Many untranslated new strings; this module is behaviorally dense and needs precise wording.

## `sources/desktop/plasma-workspace/po/tok/krdb.po`
- **Purpose:** Localization for KRDB-generated resource header comments.
- **Important symbols/config:** Template comment lines emitted by `krdb.cpp`.
- **Dependencies:** KRDB X resource/database integration.
- **Integration role:** Minor textual output in generated config context.
- **Risks/study notes:** Very low risk; file is small and translated.

## `sources/desktop/plasma-workspace/po/tok/krunner.po`
- **Purpose:** Localization for KRunner executable and QML run UI.
- **Important symbols/config:** CLI flags (`-c`, background, replace instance, plugin filtering/listing), search placeholders.
- **Dependencies:** Runner plugin system + QML frontend.
- **Integration role:** Central command/search launcher UX.
- **Risks/study notes:** Mostly untranslated; command-line help and launcher UI consistency affected.

## `sources/desktop/plasma-workspace/po/tok/ksmserver.po`
- **Purpose:** Localization for session manager (`ksmserver`) status/errors.
- **Important symbols/config:** startup preflight read/write checks, session-exit status, restore-resource exhaustion warnings.
- **Dependencies:** X11 session management protocol (XSMP), logout/server components.
- **Integration role:** Core session lifecycle and restoration messaging.
- **Risks/study notes:** Untranslated failure diagnostics reduce debuggability during session startup issues.

## `sources/desktop/plasma-workspace/po/tok/libkicker.po`
- **Purpose:** Localization for launcher/menu backend library (`libkicker`).
- **Important symbols/config:** actions (pin, add to desktop/panel, hide/unhide), recent usage categories, system actions (lock/restart/shutdown).
- **Dependencies:** App models, runner integration, system/session action providers.
- **Integration role:** Text layer for app launcher, favorites, recent, and power sections.
- **Risks/study notes:** Partial translation; key launcher interactions may appear mixed-language.

## `sources/desktop/plasma-workspace/po/tok/libkworkspace.po`
- **Purpose:** Localization for workspace display/session metadata strings.
- **Important symbols/config:** login/session labels (`TTY login`, `Unused`, `X login on host`).
- **Dependencies:** display manager/session query APIs.
- **Integration role:** Supplies human-readable session descriptors used by workspace tools.
- **Risks/study notes:** Small surface, mostly untranslated.

## `sources/desktop/plasma-workspace/po/tok/libnotificationmanager.po`
- **Purpose:** Localization for shared notification/job model library.
- **Important symbols/config:** pluralized copy progress phrases, unread-notification summary title/body, “Show Notifications” action.
- **Dependencies:** notification aggregation models and job tracking internals.
- **Integration role:** Backend strings reused by notification UI and jobs.
- **Risks/study notes:** Untranslated plural-heavy strings can degrade clarity in transfer progress.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Localization for Activity Bar applet.
- **Important symbols/config:** activity switch action, open activity manager/configure actions.
- **Dependencies:** Plasma Activities subsystem + applet QML.
- **Integration role:** Quick activity switching/control surface in panel/desktop.
- **Risks/study notes:** Mostly untranslated, low complexity.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock applet.
- **Important symbols/config:** show seconds hand, show time zone, tooltip date/time text.
- **Dependencies:** Applet QML config and runtime tooltip formatting.
- **Integration role:** Clock display settings for analog variant.
- **Risks/study notes:** Very small file; untranslated config labels remain visible.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for App Menu applet.
- **Important symbols/config:** search labels; options for single button/full menu/cross-screen menus.
- **Dependencies:** App menu model + applet QML.
- **Integration role:** Exposes global/application menu navigation in panel.
- **Risks/study notes:** Mostly untranslated.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for compact calendar applet options.
- **Important symbols/config:** week numbers, calendar version, compact icon behavior.
- **Dependencies:** Calendar applet QML config.
- **Integration role:** Controls calendar icon/content presentation.
- **Risks/study notes:** Minimal but untranslated.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Localization for clipboard applet wrapper UI.
- **Important symbols/config:** empty-state, clear history, open clipboard config.
- **Dependencies:** Applet QML; integrates with Klipper backend.
- **Integration role:** Quick-access surface for clipboard history.
- **Risks/study notes:** Untranslated but small scope.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device notifier applet and actions.
- **Important symbols/config:** mount/open/eject/safe-remove/check-repair flows; detailed authorization/error messages.
- **Dependencies:** Device action classes, storage backend (mount/unmount/fsck-like checks), QML representation.
- **Integration role:** Main user-facing path for removable media lifecycle.
- **Risks/study notes:** Many critical error/safety strings untranslated; potential user confusion in risky operations.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Localization for Digital Clock applet + calendar/events/timezone configuration.
- **Important symbols/config:** date/time display modes, timezone list/switching, custom format docs link, DND-like UI tips.
- **Dependencies:** QML config pages, timezone model/plugin, calendar integration.
- **Integration role:** High-visibility clock/calendar/timezone UX.
- **Risks/study notes:** Large file, mostly untranslated; impacts daily core panel interaction.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Localization for Icon widget/applet.
- **Important symbols/config:** icon widget file creation/copy errors, properties/open-containing-folder actions.
- **Dependencies:** icon applet backend + file ops.
- **Integration role:** Desktop/panel shortcut-style icon behavior.
- **Risks/study notes:** Partial translation; operational errors mostly untranslated.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for Lock/Logout applet action labels.
- **Important symbols/config:** lock/switch user/shutdown/restart/logout/sleep/hibernate action names and tooltips.
- **Dependencies:** Applet JS action data + config UI.
- **Integration role:** Quick session/power controls in panel.
- **Risks/study notes:** Mostly untranslated; high-importance action text.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Localization for virtual keyboard status/control applet.
- **Important symbols/config:** states (`unavailable`, `disabled`, `visible`) and show-mode options.
- **Dependencies:** Input method/virtual keyboard subsystem + applet QML.
- **Integration role:** Accessibility/input mode control.
- **Risks/study notes:** Untranslated status strings can obscure current keyboard state.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Localization for media controller applet.
- **Important symbols/config:** playback controls, shuffle/repeat/speed, player selection, tooltip interaction hints.
- **Dependencies:** MPRIS-like media control backend + QML UI.
- **Integration role:** Unified transport controls in system tray/panel.
- **Risks/study notes:** Mostly untranslated; playback state/action clarity may be reduced.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for Notifications applet UI and job cards.
- **Important symbols/config:** DND modes/durations, clear history, reply/action controls, progress/job detail strings.
- **Dependencies:** Notification manager library, QML components, global shortcuts.
- **Integration role:** Primary notification center and transient popups.
- **Risks/study notes:** Large mixed-state file; many modern strings untranslated while some legacy strings translated.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.systemmonitor.po`
- **Purpose:** Localization for System Monitor applet summary widget.
- **Important symbols/config:** appearance/sensor details labels; action “Open System Monitor…”.
- **Dependencies:** Sensor data plumbing + applet QML config.
- **Integration role:** Lightweight panel monitor gateway to full monitor app.
- **Risks/study notes:** Small and mostly translated.

## `sources/desktop/plasma-workspace/po/tok/plasma_applet_org.kde.plasma.systemtray.po`
- **Purpose:** Localization for System Tray applet and extensive config UI.
- **Important symbols/config:** entry visibility policies, icon size/spacing/direction, risk warnings for disabling clipboard/notifications tray items.
- **Dependencies:** Tray item models, QML config and expanded/hidden item views.
- **Integration role:** Central status/indicator aggregation and behavior policy surface.
- **Risks/study notes:** Mixed translation with fuzzy/new strings; warnings are important and partly untranslated.

## `sources/desktop/plasma-workspace/po/tok/plasma_containmentactions_applauncher.po`
- **Purpose:** Localization for desktop/panel containment action plugin that opens app launcher.
- **Important symbols/config:** option `Show applications by name`; plugin configure label.
- **Dependencies:** Plasma containment action plugin interface.
- **Integration role:** Binds mouse/context action to launcher behavior.
- **Risks/study notes:** Tiny file, untranslated.

## `sources/desktop/plasma-workspace/po/tok/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for containment context menu action plugin.
- **Important symbols/config:** entries like `Show KRunner`, `Open Terminal`, `Lock Screen`, `Display Configuration`, separators/groups.
- **Dependencies:** Plasma containment action system + contextual menu builder.
- **Integration role:** Right-click desktop/panel action menu composition.
- **Risks/study notes:** Mostly untranslated; power/session entries are user-critical.

## `sources/desktop/plasma-workspace/po/tok/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for containment action plugin that shows window switch lists.
- **Important symbols/config:** display mode radio options (all windows/submenu by desktop/current desktop).
- **Dependencies:** Window model per desktop + containment plugin interface.
- **Integration role:** Alternative quick window-switch menu from containment action.
- **Risks/study notes:** Small file, untranslated.

## `sources/desktop/plasma-workspace/po/tok/plasma_lookandfeel_org.kde.lookandfeel.po`
- **Purpose:** Localization for look-and-feel package UI strings (logout screen/splash).
- **Important symbols/config:** restart/shutdown/logout countdowns, update-aware actions, firmware/boot-entry restart hints, sleep/hibernate buttons.
- **Dependencies:** QML in look-and-feel package (`contents/logout`, `contents/splash`).
- **Integration role:** End-session UX text shown to all users.
- **Risks/study notes:** Entirely untranslated; high-visibility session-end interface impact.

## `sources/desktop/plasma-workspace/po/tok/plasma_runner_appstream.po`
- **Purpose:** Localization for AppStream KRunner plugin.
- **Important symbols/config:** runner description for non-installed components; action label `Get %1…`.
- **Dependencies:** KRunner plugin + AppStream metadata.
- **Integration role:** Enables software discovery/install prompts from launcher queries.
- **Risks/study notes:** Minimal file, untranslated.

