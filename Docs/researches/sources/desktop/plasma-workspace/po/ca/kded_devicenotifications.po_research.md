# Research: sources/desktop/plasma-workspace/po/ca/kded_devicenotifications.po

Source group: `group-012724-8b5ffb2848dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/ca/freespacenotifier.po`
- **Purpose:** Catalan localization for low-disk-space notifier UI, settings labels, and notification text.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (from `freespacenotifier.kcfg`); actions like “Open in Filelight”, “Configure Warning…”.
- **Dependencies implied:** Filelight, file manager integration, KDE notification framework, KConfigXT, Qt `.ui`.
- **Integration role:** Bridges backend checks (`module.cpp`, `freespacenotifier.cpp`) to user-facing strings in System Settings and runtime alerts.
- **Risks/study notes:** Translation quality risk around nuanced threshold logic (“MiB and percentage” conjunction); verify localized wording preserves AND-condition semantics.

## `sources/desktop/plasma-workspace/po/ca/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM covering app/script entries and systemd unit lifecycle.
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (absolute URL, existence, readability), unit states in `unit.cpp` (Running/Failed/etc), categories (Applications/Login/Pre-startup/Logout Scripts).
- **Dependencies implied:** systemd DBus/unit control, journald logs, QML UI (`ui/main.qml`, `ui/entry.qml`), executable permission checks.
- **Integration role:** User-facing layer for creating/managing autostart entries and controlling running units.
- **Risks/study notes:** “URL” wording may confuse when paths are expected; confirm whether model expects `QUrl` file URLs or filesystem paths.

## `sources/desktop/plasma-workspace/po/ca/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM + color scheme editor + CLI apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; editor tabs/options/effects; CLI messages in `plasma-apply-colorscheme.cpp`.
- **Dependencies implied:** KConfigXT, QML/Qt Widgets editor UIs, KNewStuff/install flows, wallpaper-accent extraction.
- **Integration role:** Central theme/color management surface used by global appearance workflows and command-line automation.
- **Risks/study notes:** Very high string volume and semantic density; easy for inconsistency across KCM/editor/CLI. One visible typo in Catalan (“Clor d'accent”) suggests QA need.

## `sources/desktop/plasma-workspace/po/ca/kcm_componentchooser.po`
- **Purpose:** Localization for default applications selector (browser, mail, file manager, media, map, etc.).
- **Important symbols/config:** Component chooser classes per app category; MIME support warning/overlay actions (“Open All in %1”, “Force All…”).
- **Dependencies implied:** XDG default apps/MIME associations, QML overlays.
- **Integration role:** Front-end for default app routing and MIME handling policy.
- **Risks/study notes:** Distinction between “advertised support” and “forced open” is important; mistranslation could cause unsafe user expectations.

## `sources/desktop/plasma-workspace/po/ca/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme selection, installation, size handling, and launch feedback settings.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, `cursorTimeout`, `taskbarTimeout`; CLI tool `plasma-apply-cursortheme`.
- **Dependencies implied:** icon/cursor theme archives, filesystem install under icons, session restart behavior, QML for launch feedback animations.
- **Integration role:** Controls pointer visuals and startup feedback animation policy for Plasma session.
- **Risks/study notes:** Restart-required warnings are operationally critical; ensure consistent phrasing between KCM and CLI.

## `sources/desktop/plasma-workspace/po/ca/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`Theme.name`), theme install/remove messages, filtering (light/dark/compatible).
- **Dependencies implied:** Plasma theme packaging, KNS download/install path, CLI (`plasma-apply-desktoptheme`).
- **Integration role:** Applies shell-level visual style and enables theme lifecycle management.
- **Risks/study notes:** “Theme” vs “Plasma style” wording consistency matters to avoid confusion with global themes.

## `sources/desktop/plasma-workspace/po/ca/kcm_feedback.po`
- **Purpose:** Localization for user telemetry consent and visibility UI.
- **Important symbols/config:** Central disable notice, privacy-policy link, data preview labels.
- **Dependencies implied:** KDE user feedback subsystem and distro policy overrides.
- **Integration role:** Transparency/consent entry point for telemetry level and sent data inspection.
- **Risks/study notes:** Privacy text must remain legally/ethically precise; small translation shifts can overstate guarantees.

## `sources/desktop/plasma-workspace/po/ca/kcm_fonts.po`
- **Purpose:** Localization for font selection and rendering settings KCM.
- **Important symbols/config:** Font role keys (`font`, `fixed`, `menuFont`, etc.), anti-aliasing, subpixel rendering modes, hinting, forced DPI on X11.
- **Dependencies implied:** Fontconfig/Xft (`kxftconfig.cpp`), QML controls, display scaling KCM linkage.
- **Integration role:** Governs typography defaults and rasterization policy across desktop apps.
- **Risks/study notes:** Critical UX warnings (very small/large fonts, DPI conflicts) should be validated for clarity; these are high-impact settings.

## `sources/desktop/plasma-workspace/po/ca/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM install/remove/select flows.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), archive validation/install progress.
- **Dependencies implied:** icon theme archive handling, KNS “Get New”.
- **Integration role:** Defines icon look used system-wide in Plasma/KDE apps.
- **Risks/study notes:** Historical removed strings show feature simplification (icon sizes moved elsewhere); avoid resurrecting stale assumptions.

## `sources/desktop/plasma-workspace/po/ca/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme (Look and Feel) KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switching by time/idle interval; apply/reset-layout CLI options.
- **Dependencies implied:** Global theme packages, day/night cycle config, desktop layout reset mechanics.
- **Integration role:** Top-level orchestration of multiple appearance subsystems (colors/icons/fonts/plasma style/layout).
- **Risks/study notes:** Destructive layout warning is crucial; translation must clearly convey deletion/replacement of panels/widgets/desktops.

## `sources/desktop/plasma-workspace/po/ca/kcm_nightlight.po`
- **Purpose:** Localization for blue-light filter controls.
- **Important symbols/config:** Switching modes (off/on/sunrise-sunset), day/night temperature sliders in Kelvin.
- **Dependencies implied:** Night Color backend, day/night scheduling source.
- **Integration role:** Visual comfort feature bound to time-based transitions.
- **Risks/study notes:** Time-transition phrasing includes two timestamps; readability in Catalan should be checked for AM/PM/24h locale behavior.

## `sources/desktop/plasma-workspace/po/ca/kcm_nighttime.po`
- **Purpose:** Localization for shared day-night cycle configuration used by time-based features.
- **Important symbols/config:** Location-based vs custom sunrise/sunset, transition duration, manual lat/long, polar-day/night fallback warnings.
- **Dependencies implied:** GeoClue2 or alternative geolocation service, map widget, GeoIP privacy notice.
- **Integration role:** Common scheduler source for Night Light, dynamic wallpaper, and related features.
- **Risks/study notes:** Privacy/service-description text is sensitive; custom-service fallback message intentionally asks users to file bug reports, which is unusual but deliberate.

## `sources/desktop/plasma-workspace/po/ca/kcm_notifications.po`
- **Purpose:** Localization for notification behavior KCM (global and per-application/event).
- **Important symbols/config:** Do Not Disturb triggers (mirroring, screen sharing, fullscreen), popup timing/position, critical/low-priority visibility, badges/history.
- **Dependencies implied:** Plasma notification daemon/widget presence, app event metadata model, sound preview.
- **Integration role:** Policy control plane for notification delivery and UX noise management.
- **Risks/study notes:** Distinguishing “show popup” vs “show in history” vs “show in DND” is behavior-critical; mistranslation can invert policy expectations.

## `sources/desktop/plasma-workspace/po/ca/kcm_regionandlang.po`
- **Purpose:** Localization for language/locale/format preferences and locale generation workflow.
- **Important symbols/config:** Option domains (Language, Numbers, Time, Currency, Measurements, etc.), binary dialects (IEC/JEDEC/Metric), locale generation/install status messaging.
- **Dependencies implied:** `localectl`, `locale-gen`, distro helper (`check-language-support` on Ubuntu), privileged helper for `/etc/locale.gen`.
- **Integration role:** Core internationalization settings with both UI-level formatting and system-level locale package provisioning.
- **Risks/study notes:** Error messages expose platform-specific behavior; test across distros. Also includes nuanced warnings about language ordering under English.

## `sources/desktop/plasma-workspace/po/ca/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM including preview and installation.
- **Important symbols/config:** Fallback “FreeDesktop” theme metadata, notification-sound enable toggle, inheritance display (“Based on”).
- **Dependencies implied:** Sound theme spec archives, playback backend for previews.
- **Integration role:** Manages auditory identity and per-theme sample validation.
- **Risks/study notes:** Missing-sound fallback message is user-facing diagnosis; helpful for packaging QA.

## `sources/desktop/plasma-workspace/po/ca/kcm_style.po`
- **Purpose:** Localization for application style KCM (Qt style + GTK style integration + toolbar/icon behavior).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label policies; GTK theme archive install path.
- **Dependencies implied:** Qt style plugins, GTK theme management bridge, style-specific config dialogs.
- **Integration role:** Controls widget appearance and mixed Qt/GTK visual coherence.
- **Risks/study notes:** Minor formatting bug visible in message `%1no` (missing space) likely source/string issue worth upstream check.

## `sources/desktop/plasma-workspace/po/ca/kcm_users.po`
- **Purpose:** Localization for user-account management KCM (profile, password, account type, avatar, fingerprint).
- **Important symbols/config:** Fingerprint enrollment feedback/errors, admin vs standard account logic, delete-user with/without files, KWallet password prompt.
- **Dependencies implied:** Accounts service backend, fingerprint daemon/hardware, KWallet, image crop/resize pipeline.
- **Integration role:** System admin UX for local account lifecycle and auth-method configuration.
- **Risks/study notes:** Security-sensitive wording (cannot delete self/change own username while logged in) must remain exact; typo “es bot desbloquejar” indicates translation QA gap.

## `sources/desktop/plasma-workspace/po/ca/kcm_wallpaper.po`
- **Purpose:** Localization for wallpaper KCM.
- **Important symbols/config:** “Set for all screens”, wallpaper type selector, plugin acquisition.
- **Dependencies implied:** Wallpaper plugin framework, multi-screen config.
- **Integration role:** Entry point for background provider/type selection.
- **Risks/study notes:** Small file; ensure plugin terminology aligns with rest of Plasma (“plugins/connectors”).

## `sources/desktop/plasma-workspace/po/ca/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initializer CLI.
- **Important symbols/config:** list startup modules; run specific config module.
- **Dependencies implied:** KDE control module startup pipeline.
- **Integration role:** Early-session initialization orchestrator.
- **Risks/study notes:** PO appears old (revision 2015) despite newer POT date; likely under-maintained translation surface.

## `sources/desktop/plasma-workspace/po/ca/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device connection/disconnection notifications (display, USB).
- **Important symbols/config:** Titles “Display Detected/Removed”, “USB Device Detected/Removed”; generic vs named-device body.
- **Dependencies implied:** Hardware event monitoring in `devicenotifications.cpp`, Plasma notification service.
- **Integration role:** Runtime hardware feedback channel.
- **Risks/study notes:** Generic USB naming fallback is useful; confirm `%1` substitution handles missing/unsafe device names.

## `sources/desktop/plasma-workspace/po/ca/kded_donationmessage.po`
- **Purpose:** Localization for one-shot/periodic KDE donation prompt notification.
- **Important symbols/config:** Title, persuasive body copy, short action buttons (“Donate…”, “No Thanks”).
- **Dependencies implied:** KDED notification trigger logic.
- **Integration role:** Community funding outreach from desktop runtime.
- **Risks/study notes:** CTA brevity requirement is explicit; translation should remain short to fit notification buttons.

## `sources/desktop/plasma-workspace/po/ca/kded_geotimezoned.po`
- **Purpose:** Localization for geolocation-driven timezone daemon feedback.
- **Important symbols/config:** OSD text for timezone/clock changes; refresh-in-progress and invalid-timezone errors.
- **Dependencies implied:** Geolocation provider + timezone mapping backend, OSD display mechanism.
- **Integration role:** Automatic timezone correction UX and diagnostics.
- **Risks/study notes:** Time/zone change messages must stay compact (“keep short” context) to avoid OSD truncation.

## `sources/desktop/plasma-workspace/po/ca/kfontinst.po`
- **Purpose:** Large localization set for KDE font management stack (installer, viewer, printer, KCM, KIO worker, backend errors).
- **Important symbols/config:** Personal vs System install target, group management, enable/disable/move/delete flows, duplicate detection, preview modes, Unicode block/script labels.
- **Dependencies implied:** Fontconfig backend, KIO font protocol, system daemon/helper, Qt UI and print pipeline.
- **Integration role:** Full lifecycle tooling for font assets across user/system scope.
- **Risks/study notes:** Extremely broad surface and many destructive actions; ensure confirmation dialogs are unambiguous. Several advanced backend errors are critical for troubleshooting.

## `sources/desktop/plasma-workspace/po/ca/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO virtual directory labels/errors.
- **Important symbols/config:** Root labels “Applications/Programs”; unknown-folder error.
- **Dependencies implied:** KIO slave for application menu hierarchy.
- **Integration role:** Exposes app catalog as a filesystem-like source.
- **Risks/study notes:** Very old translation revision; may lag terminology used elsewhere.

## `sources/desktop/plasma-workspace/po/ca/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO virtual directory label.
- **Important symbols/config:** “Desktop Folder”.
- **Dependencies implied:** KIO desktop protocol.
- **Integration role:** Names virtual desktop directory source in file dialogs/tools.
- **Risks/study notes:** Minimal scope; likely stable, but old translation date suggests low maintenance attention.

