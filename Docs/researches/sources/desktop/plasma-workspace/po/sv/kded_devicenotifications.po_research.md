# Research: sources/desktop/plasma-workspace/po/sv/kded_devicenotifications.po

Source group: `group-013030-9c171732f9b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/sv/freespacenotifier.po`
- Purpose: Swedish localization for low-disk-space notifier UI, settings, and alert messages.
- Important symbols/configuration: `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (from `freespacenotifier.kcfg`), actions like “Open in Filelight/File Manager”, “Configure Warning…”.
- Dependencies: `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and Qt `.ui` forms.
- Integration role: User-facing text for disk-space monitoring KCM/notifier in Plasma Workspace.
- Risks: Mixed legacy/obsolete strings (`#~`) indicate behavior evolution; placeholder formatting around percentages must stay consistent.
- Study notes: Threshold logic implies dual condition (MiB and %) and separate root/home/general partition messaging paths.

## `sources/desktop/plasma-workspace/po/sv/kcm_autostart.po`
- Purpose: Swedish strings for Autostart KCM (apps/scripts/systemd units).
- Important symbols/configuration: validation errors in `autostartmodel.cpp`, unit lifecycle labels (`Running`, `Failed`, etc.), categories (`Applications`, `Login Scripts`, `Logout Scripts`, `Pre-startup Scripts`).
- Dependencies: QML UI (`ui/main.qml`, `ui/entry.qml`), backend model code, systemd/journal-related paths (`unit.cpp`).
- Integration role: Localization for configuring per-user startup behavior and runtime status/log inspection.
- Risks: String precision matters for file validation errors and start/stop actions; stale obsolete entries suggest large recent UX changes.
- Study notes: Strong systemd integration is visible from start/stop actions and journal load errors.

## `sources/desktop/plasma-workspace/po/sv/kcm_colors.po`
- Purpose: Swedish localization for color scheme KCM, color scheme editor, and `plasma-apply-colorscheme` CLI.
- Important symbols/configuration: `colorScheme`, `accentColor`, `accentColorFromWallpaper`, editor tabs/options/effects, CLI messages for applying/listing schemes.
- Dependencies: `colors.cpp`, editor C++/UI files, QML UI, `.kcfg`, CLI tool source.
- Integration role: Covers both interactive theme editing and command-line application of color/accent settings.
- Risks: Some untranslated/empty `msgstr` and `#, fuzzy` markers can degrade UX consistency; many nuanced tooltip strings are easy to mistranslate.
- Study notes: This file spans multiple subcomponents (KCM + editor + CLI), so translation updates must be coordinated across all flows.

## `sources/desktop/plasma-workspace/po/sv/kcm_componentchooser.po`
- Purpose: Swedish localization for default-application selection KCM.
- Important symbols/configuration: component chooser categories (browser, mail, calendar, terminal, PDF, etc.), MIME compatibility warnings, “Force All to Open in %1”.
- Dependencies: chooser component C++ classes and QML overlays/pages.
- Integration role: Text layer for assigning default handlers and resolving MIME association mismatch warnings.
- Risks: At least one untranslated/fuzzy entry (`Calendar:` context area) indicates partial localization.
- Study notes: Overlay distinguishes “advertised support” vs forced association, important for user trust and correctness messaging.

## `sources/desktop/plasma-workspace/po/sv/kcm_cursortheme.po`
- Purpose: Swedish localization for pointer theme KCM and `plasma-apply-cursortheme`.
- Important symbols/configuration: `cursorTheme`, `cursorSize`, install/remove flow, launch feedback dialog options, CLI options (`--size`, list themes).
- Dependencies: `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, QML UI, `.kcfg`, XCursor theme metadata.
- Integration role: User and CLI control over pointer theme, size, and launch-feedback animation behavior.
- Risks: Large terminology migration cursor→pointer includes many fuzzy strings; incomplete updates can produce inconsistent UI wording.
- Study notes: Includes both theme management and launch-feedback settings in the same localization surface.

## `sources/desktop/plasma-workspace/po/sv/kcm_desktoptheme.po`
- Purpose: Swedish strings for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- Important symbols/configuration: active theme name setting, install/remove/apply feedback, theme filtering (all/light/dark/color-scheme-compatible).
- Dependencies: `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, QML main UI, `.kcfg`.
- Integration role: Localization for selecting and applying Plasma visual shell styles.
- Risks: New deletion-tooltip strings include empty translations; install/remove error clarity is important for filesystem/package failures.
- Study notes: Distinct from global look-and-feel KCM; this one targets Plasma Style specifically.

## `sources/desktop/plasma-workspace/po/sv/kcm_feedback.po`
- Purpose: Swedish localization for user-feedback consent/settings UI.
- Important symbols/configuration: central disablement notice, privacy explanation, sent-data view.
- Dependencies: QML-only surface (`ui/main.qml`) plus feedback backend.
- Integration role: Communicates telemetry scope and privacy expectations.
- Risks: Very old PO revision vs newer POT; fuzzy/empty entries likely cause mixed-language UI.
- Study notes: Privacy text is compliance-sensitive; translation drift is a governance risk, not just UX polish.

## `sources/desktop/plasma-workspace/po/sv/kcm_fonts.po`
- Purpose: Swedish localization for system font configuration KCM.
- Important symbols/configuration: font categories (`font`, `fixed`, `smallestReadableFont`, etc.), anti-aliasing, hinting, subpixel rendering, forced DPI on X11.
- Dependencies: `kxftconfig.cpp`, QML forms, `.kcfg`.
- Integration role: Front-end text for typography rendering controls that affect Qt/KDE app readability.
- Risks: Misleading translation around DPI/scaling guidance can cause unusable setups; tooltip text is technical and dense.
- Study notes: Strong UX guidance discourages DPI misuse in favor of global scaling, indicating deliberate policy direction.

## `sources/desktop/plasma-workspace/po/sv/kcm_icons.po`
- Purpose: Swedish localization for icon theme KCM.
- Important symbols/configuration: current `Theme` setting, install-from-file/get-new/remove tooltips, archive validation/install statuses.
- Dependencies: `main.cpp`, `iconssettingsbase.kcfg`, QML UI.
- Integration role: User-facing layer for icon theme lifecycle (download/import/remove/select).
- Risks: Empty translations for some new deletion-related tooltips; archive error messages must remain precise.
- Study notes: Many legacy entries show major simplification from older “icon effects/sizes” UI.

## `sources/desktop/plasma-workspace/po/sv/kcm_lookandfeel.po`
- Purpose: Swedish localization for Global Theme KCM and `lnftool`.
- Important symbols/configuration: `lookAndFeelPackage`, day/night automatic switching options, apply subsets (appearance/layout), snapshot/save-current-theme flow.
- Dependencies: `.kcfg`, `tool/lnftool.cpp`, multiple QML dialogs/pages.
- Integration role: High-level orchestrator for applying bundled appearance presets across many subsystems.
- Risks: Some untranslated entries (e.g., “Pointers”) and deletion labels may surface mixed language; destructive layout-apply warning must stay accurate.
- Study notes: This KCM is cross-cutting and coordinates settings owned by multiple other KCMs.

## `sources/desktop/plasma-workspace/po/sv/kcm_nightlight.po`
- Purpose: Swedish localization for Night Light (blue light filter) controls.
- Important symbols/configuration: switching modes (always off/on, sunrise/sunset), day/night temperature sliders in Kelvin, transition messaging.
- Dependencies: QML (`ui/main.qml`, `ui/DayNightView.qml`) and nighttime scheduling backend.
- Integration role: User controls for display color-temperature behavior tied to day/night cycle.
- Risks: Fuzzy entries and at least one empty translation (`%1 K`) can produce awkward rendering.
- Study notes: This file now appears streamlined compared with older location-heavy configuration text.

## `sources/desktop/plasma-workspace/po/sv/kcm_nighttime.po`
- Purpose: Swedish localization for shared day/night cycle settings KCM.
- Important symbols/configuration: mode for sunrise/sunset determination (device location vs custom times), transition duration, GeoClue/manual coordinates, sun-path tooltips.
- Dependencies: QML pages (`WorldMap.qml`, `SunPath.qml`, `TimeField.qml`) and geolocation/time backend.
- Integration role: Central timing source likely consumed by Night Light and dynamic wallpaper features.
- Risks: Polar day/night edge-case messages are critical; mistranslation could block user recovery path.
- Study notes: This module separates “cycle determination” from consumer features, improving architecture clarity.

## `sources/desktop/plasma-workspace/po/sv/kcm_notifications.po`
- Purpose: Swedish localization for system/app notification behavior KCM.
- Important symbols/configuration: Do Not Disturb toggles, popup visibility/timeouts/location, badges, app progress handling, per-app event config.
- Dependencies: `kcm.cpp`, `sourcesmodel.cpp`, multiple QML pages/dialogs.
- Integration role: Central UX surface for notification policy across Plasma and applications.
- Risks: Terminology consistency around DND/history/popup visibility is essential; backend-provider warning strings must stay unambiguous.
- Study notes: Supports both global policy and per-source event-level customization, indicating mature notification architecture.

## `sources/desktop/plasma-workspace/po/sv/kcm_regionandlang.po`
- Purpose: Swedish localization for region/language/locale configuration KCM.
- Important symbols/configuration: language priority list, locale category overrides (numbers/time/currency/etc.), binary dialect options (IEC/JEDEC/SI), locale generation/install messages.
- Dependencies: multiple backend models/helpers (`localectl`, `locale-gen`, Ubuntu package helper), QML pages.
- Integration role: System-locale orchestration UI with distro-specific helper integration.
- Risks: Some new placeholder/help strings are untranslated; failure-path messaging is numerous and operationally important.
- Study notes: This file is backend-heavy for a KCM, with notable privilege/process/packaging error surfaces.

## `sources/desktop/plasma-workspace/po/sv/kcm_soundtheme.po`
- Purpose: Swedish localization for sound theme KCM.
- Important symbols/configuration: fallback “FreeDesktop” theme description, notification sounds toggle, preview controls, install/import archive statuses.
- Dependencies: `kcm_soundtheme.cpp` and QML UI.
- Integration role: Manages event sound theme selection and preview.
- Risks: Several key strings are currently untranslated (empty `msgstr`), including install status and file dialog labels.
- Study notes: Newer module with incomplete localization; likely high-priority for translation completion.

## `sources/desktop/plasma-workspace/po/sv/kcm_style.po`
- Purpose: Swedish localization for application style KCM (Qt style + GTK bridge + toolbar/icon options).
- Important symbols/configuration: `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label styles, GTK theme archive install/preview.
- Dependencies: `kcmstyle.cpp`, `gtkpage.cpp`, QML popup/pages, `.kcfg`, preview `.ui`.
- Integration role: Controls non-Plasma widget styling and interoperability with GNOME/GTK app theming.
- Risks: Style-config dialog load/apply failures are explicitly exposed; translation must preserve troubleshooting clarity.
- Study notes: Combines Qt style selection with GTK theme management in one control surface.

## `sources/desktop/plasma-workspace/po/sv/kcm_users.po`
- Purpose: Swedish localization for user account management KCM.
- Important symbols/configuration: create/edit/delete users, account type changes, password changes, avatar selection/cropping, fingerprint enrollment and error handling.
- Dependencies: C++ models (`fingerprintmodel`, `user`, `usermodel`) and extensive QML UI pages/dialogs.
- Integration role: Front-end for account administration and biometric enrollment workflows.
- Risks: Security-sensitive strings (deletion, privilege changes, fingerprint auth scope) must be exact; includes many state/error variants.
- Study notes: Clear separation between UI flows and backend permission/save errors is visible from msgids.

## `sources/desktop/plasma-workspace/po/sv/kcm_wallpaper.po`
- Purpose: Swedish localization for wallpaper KCM.
- Important symbols/configuration: “Set for all screens”, wallpaper type selector, plugin download action.
- Dependencies: QML (`ui/main.qml`) and wallpaper plugin infrastructure.
- Integration role: Basic shell for selecting wallpaper providers/configuring per-screen behavior.
- Risks: Minimal file now; future plugin-driven strings may expand quickly.
- Study notes: Likely a recently split or simplified module (small string surface).

## `sources/desktop/plasma-workspace/po/sv/kcminit.po`
- Purpose: Swedish localization for `kcminit` startup utility.
- Important symbols/configuration: app description, startup module listing, module run argument.
- Dependencies: `main.cpp` for CLI utility.
- Integration role: Startup-time control module initialization runner.
- Risks: Very old translation metadata (2008) vs recent POT date suggests probable drift.
- Study notes: Small but foundational boot/session component; CLI/help text should still be reviewed for modern terminology.

## `sources/desktop/plasma-workspace/po/sv/kded_devicenotifications.po`
- Purpose: Swedish localization for KDED device notification daemon.
- Important symbols/configuration: display connected/disconnected notifications, USB connected/disconnected notifications, optional device-name interpolation (`%1`).
- Dependencies: `devicenotifications.cpp` and Plasma notification service.
- Integration role: Runtime hardware event announcements to users.
- Risks: Must handle both named and unnamed device branches clearly; notification titles should stay concise.
- Study notes: Recent wording changed from “plugged” to “connected/disconnected,” indicating terminology normalization.

## `sources/desktop/plasma-workspace/po/sv/kded_donationmessage.po`
- Purpose: Swedish localization for KDE donation prompt notification.
- Important symbols/configuration: notification title/body and two action buttons (“Donate…”, “No Thanks”).
- Dependencies: `donationmessage.cpp` and notification system.
- Integration role: Periodic fundraising prompt delivered via desktop notifications.
- Risks: CTA strings are intentionally short; overlong translations could hurt notification layout.
- Study notes: Messaging is policy/comms-sensitive; tone consistency across locales matters.

## `sources/desktop/plasma-workspace/po/sv/kded_geotimezoned.po`
- Purpose: Swedish localization for geo-timezone daemon messages.
- Important symbols/configuration: OSD for timezone/clock change, refresh-in-progress status, invalid timezone error.
- Dependencies: `geotimezonemodule.cpp`, location/timezone detection services.
- Integration role: User-visible feedback when automatic timezone updates occur.
- Risks: OSD strings require brevity; invalid-timezone and concurrent-refresh errors need clear operator meaning.
- Study notes: Shows both background daemon behavior and user-notification contract for auto-timezone adjustments.

