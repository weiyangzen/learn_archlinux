# Research: sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.analogclock.po

Source group: `group-013022-7002049e25d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/freespacenotifier.po`
- **Purpose:** Serbian (Ijekavian) localization for Plasma low-disk-space notifier UI, warnings, and settings.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; actions like “Open in Filelight/File Manager”, “Configure Warning…”, and partition-specific warnings (`%1`, `%2`, `%3` placeholders).
- **Dependencies/integration:** Bound to `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier.kcfg`, and `freespacenotifier_prefs_base.ui`; participates in runtime notifications and KCM settings text.
- **Risks/study notes:** Many `fuzzy` and empty `msgstr` entries; old PO revision (2014) vs new POT (2025) suggests translation drift and possible mixed old/new wording.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units at login/logout/startup).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; unit state labels in `unit.cpp` (`Running`, `Starting`, `Failed`, etc.); QML labels for Add New, script selection, logs, and actions.
- **Dependencies/integration:** References C++ backend (`autostartmodel.cpp`, `unit.cpp`) plus `ui/*.qml`; directly affects systemd-unit control UX.
- **Risks/study notes:** Significant untranslated/fuzzy strings and old revision date (2017); likely inconsistent terminology around systemd and script lifecycle.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kcm_colors.po`
- **Purpose:** Large localization surface for Color Scheme KCM, editor, and CLI apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, contrast/tint/inactive effects, preview labels, install/import/remove/edit scheme flows.
- **Dependencies/integration:** Spans `colors.cpp`, `colorssettings.kcfg`, `editor/*`, `ui/*.qml`, and `plasma-apply-colorscheme.cpp`; central to theme pipeline.
- **Risks/study notes:** Very large PO with many fuzzy/untranslated strings; high regression risk for nuanced UI text (tooltips/warnings) and CLI feedback consistency.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kcm_componentchooser.po`
- **Purpose:** Localization for default application chooser (browser, mail, PDF, terminal, etc.).
- **Important symbols/config:** Component selector prompts and MIME override/force-open details (`ComponentOverlay.qml`), category grouping in main UI.
- **Dependencies/integration:** `components/componentchooser*.cpp`, `applicationmodel.cpp`, QML overlay/main view; integrates with MIME/default-app association behavior.
- **Risks/study notes:** Newer strings mostly untranslated; mistakes here can mislead users about MIME force-assignment semantics.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM and cursor apply CLI.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch-feedback settings (`cursorTimeout`, `taskbarTimeout`), install/remove theme flows, restart-session warning.
- **Dependencies/integration:** `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, `xcursor/xcursortheme.cpp`, `ui/*.qml`, `.kcfg`.
- **Risks/study notes:** Terminology shift from “cursor theme” to “icon theme archive” strings may confuse; many untranslated entries and old revision (2016).

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) management and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` `name`, install/remove/edit/get-new workflows, filters (all/light/dark/color-scheme-compatible).
- **Dependencies/integration:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, `ui/main.qml`; ties into session theme switching and package management.
- **Risks/study notes:** Partial modern coverage; untranslated strings can degrade critical install/remove error comprehension.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM including anti-aliasing, hinting, DPI, and font-role selection.
- **Important symbols/config:** `forceFontDPI` (X11), role keys (`font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`), subpixel/hinting enums.
- **Dependencies/integration:** `fontssettings.kcfg`, `fontsaasettingsbase.kcfg`, `kxftconfig.cpp`, `ui/main.qml`.
- **Risks/study notes:** High-impact warnings/tooltips (scaling vs DPI) are partially untranslated; user guidance may be inconsistent and cause misconfiguration.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM install/select/remove UI.
- **Important symbols/config:** `Theme` key in `iconssettingsbase.kcfg`, archive install error states, deletion restrictions for active/system themes.
- **Dependencies/integration:** `main.cpp`, `ui/main.qml`; integrates with icon theme package installation and session icon set selection.
- **Risks/study notes:** Mixed old/new text and fuzzy markers; potential inconsistency in install progress/status wording.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme (Look and Feel) KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, dark/light alternates, automatic switching (`automaticLookAndFeel*`), idle interval, snapshot/save-current-theme UI.
- **Dependencies/integration:** `lookandfeelsettings.kcfg`, `tool/lnftool.cpp`, multiple QML pages for apply/options/day-night.
- **Risks/study notes:** Complex option semantics (layout reset vs appearance-only apply) need precise translation; many untranslated modern strings increase UX risk.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kcm_nightlight.po`
- **Purpose:** Localization for Night Light KCM (blue light filter scheduling and temperatures).
- **Important symbols/config:** Modes (`Always off/on`, `Sunrise and sunset`), day/night temperature sliders (`%1 K`), transition timing messaging.
- **Dependencies/integration:** `ui/main.qml`, `ui/DayNightView.qml`.
- **Risks/study notes:** Compact file but many blank entries; scheduler/temperature labels are safety-relevant for user understanding.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kcm_style.po`
- **Purpose:** Localization for application widget style KCM, toolbar/icon effects, and GTK style bridge.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes; GTK theme install/select text.
- **Dependencies/integration:** `kcmstyle.cpp`, `gtkpage.cpp`, `stylesettings.kcfg`, `ui/*.qml`.
- **Risks/study notes:** Fuzzy legacy strings vs modern QML wording; risk of mismatched labels for icon/toolbar behavior toggles.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initialization tool help/output.
- **Important symbols/config:** CLI/help text for listing startup modules and specifying module to run.
- **Dependencies/integration:** `main.cpp` only; startup pipeline support utility.
- **Risks/study notes:** Minimal surface, but very old revision (2007); verify terminology consistency with Plasma naming today.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kfontinst.po`
- **Purpose:** Extensive localization for font installer/manager, printer, viewer, KIO backend, and Unicode preview metadata.
- **Important symbols/config:** Install scope (personal/system), duplicate scan, group management, enable/disable/move/delete flows, backend/KIO error mapping, preview modes/Unicode blocks/scripts.
- **Dependencies/integration:** Wide cross-module coverage (`apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/*`, `viewpart/*`).
- **Risks/study notes:** Very large, operationally sensitive PO; mixed-era translations and many fuzzy entries can affect destructive actions and error interpretation.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kio_applications.po`
- **Purpose:** Localization for KIO slave exposing application/program folders.
- **Important symbols/config:** Top-level labels (`Applications`, `Programs`) and unknown-folder error.
- **Dependencies/integration:** `kio_applications.cpp`; used by virtual `applications:/` browsing.
- **Risks/study notes:** Small file; old revision (2009), but low complexity.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/kio_desktop.po`
- **Purpose:** Localization for desktop KIO endpoint label.
- **Important symbols/config:** `Desktop Folder` string.
- **Dependencies/integration:** `kio_desktop.cpp`; affects `desktop:/` presentation.
- **Risks/study notes:** Tiny scope, low risk.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/klipper.po`
- **Purpose:** Large localization for Klipper clipboard manager config, actions, and QML popup/history UI.
- **Important symbols/config:** History size, selection/clipboard sync policies, action popup timing, regex-based action commands (`%s`, `%0..%9`), starred items, QR code actions.
- **Dependencies/integration:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.kcfg`, QML views, runtime menu actions.
- **Risks/study notes:** Many new UX strings untranslated; high risk around destructive actions (clear history/remove starred) and complex selection semantics.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/krdb.po`
- **Purpose:** Localization for KRDB-generated resource header text.
- **Important symbols/config:** Creation banner with Plasma version token `%1`.
- **Dependencies/integration:** `krdb.cpp`; participates in X resource/database generation comments.
- **Risks/study notes:** Minimal functional impact; mostly cosmetic metadata text.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/krunner.po`
- **Purpose:** Localization for KRunner CLI and QML shell.
- **Important symbols/config:** CLI options (`-c` clipboard query, background mode, replace instance, plugin filtering/listing), placeholder/search UI, recent queries, pin/keep-open actions.
- **Dependencies/integration:** `main.cpp`, `qml/RunCommand.qml`, `view.cpp`.
- **Risks/study notes:** Many untranslated modern strings; plugin-specific help and search prompts may be inconsistent.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/ksmserver.po`
- **Purpose:** Localization for session manager startup/shutdown diagnostics and notifications.
- **Important symbols/config:** Access errors (`No write/read access`), installation/start failures, session exit status, resource exhaustion warnings and restore-failure notices.
- **Dependencies/integration:** `main.cpp`, `logout.cpp`, `server.cpp`; core session lifecycle messaging.
- **Risks/study notes:** Some translator identity strings empty and several new warnings untranslated; high severity if users cannot understand session failure causes.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/libkicker.po`
- **Purpose:** Localization for Kickoff/Kicker models: app actions, favorites, recents, system actions, search results.
- **Important symbols/config:** Actions like pin/add/hide/edit/uninstall, sections (`Favorites`, `Recent Files`, `Power / Session`), forget-item operations.
- **Dependencies/integration:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`.
- **Risks/study notes:** Many new strings (files/folders/places/system actions) partial; wrong wording can affect destructive “forget” actions and discoverability.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/libkworkspace.po`
- **Purpose:** Localization for display/session descriptors in workspace library.
- **Important symbols/config:** Session/location formatting (`%1: TTY login`, `Unused`, `X login on %1`, `%1 (%2)`).
- **Dependencies/integration:** `kdisplaymanager.cpp`; used in user/session display lists.
- **Risks/study notes:** Mostly complete; fuzzy context markers updated but low functional risk.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for analog clock applet config and tooltip.
- **Important symbols/config:** Appearance page, toggles (`Show seconds hand`, `Show time zone`), tooltip text with time/date placeholders.
- **Dependencies/integration:** `qml/config.qml`, `qml/configGeneral.qml`, `qml/main.qml`.
- **Risks/study notes:** Small file; one newer tooltip string untranslated.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global app menu applet search/config UX.
- **Important symbols/config:** Search field labels, single-button/full-menu toggles, multi-screen menu option, delegate usage tip.
- **Dependencies/integration:** `appmenumodel.cpp`, QML config/delegate files.
- **Risks/study notes:** Some key strings untranslated (search/usagetip), likely visible in primary interaction path.

## `sources/desktop/plasma-workspace/po/sr@ijekavian/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for calendar applet configuration (full/compact behavior).
- **Important symbols/config:** Calendar version mode, week numbers, compact icon content (day-of-month vs week number).
- **Dependencies/integration:** `qml/config.qml`, `qml/configGeneral.qml`.
- **Risks/study notes:** Several newer labels untranslated; older legacy strings indicate evolving option model.



