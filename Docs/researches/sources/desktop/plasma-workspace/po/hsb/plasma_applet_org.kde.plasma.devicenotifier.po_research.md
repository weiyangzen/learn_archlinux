# Research: sources/desktop/plasma-workspace/po/hsb/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012827-4f31fe836774`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/hsb/freespacenotifier.po`
- **Purpose:** Upper Sorbian localization for Plasma low-disk-space notifier UI, settings, and notifications.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`.kcfg`); actions like “Open in Filelight/File Manager,” “Configure Warning…”.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, `.ui`; KDE i18n (`kde-format`, `msgctxt`).
- **Integration role:** Translates notifier text shown in runtime warning popups and KCM settings.
- **Risks:** Many `msgstr` entries are empty; users may see English fallback. Old `PO-Revision-Date` (2021) vs newer POT suggests drift.
- **Study notes:** Verify placeholder ordering in `%1/%2/%3` disk-space messages and threshold semantics (`MiB` + `%` combined condition).

### `sources/desktop/plasma-workspace/po/hsb/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; systemd state strings in `unit.cpp`; add/remove/start/stop actions in QML.
- **Dependencies:** C++ model/backend + QML frontend (`ui/main.qml`, `ui/entry.qml`), journal/systemd integration.
- **Integration role:** User-facing text for autostart management workflow.
- **Risks:** Large untranslated surface; several `#, fuzzy` entries; very old translation revision (2008) increases mismatch risk with modern UX.
- **Study notes:** Check terminology consistency for “Login/Logout/Pre-startup Script” and systemd statuses.

### `sources/desktop/plasma-workspace/po/hsb/kcm_colors.po`
- **Purpose:** Localization for color-scheme KCM, editor dialogs, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`; extensive preview labels/tooltips; disabled effects options.
- **Dependencies:** `colors.cpp`, editor UI files, CLI tool, QML UI; KDE color infrastructure.
- **Integration role:** Bridges end-user theme editing/applying with localized options/messages.
- **Risks:** Very large file with mixed-era strings and many fuzzy/untranslated entries; potential confusion in advanced color/effect terminology.
- **Study notes:** Audit accent-color flow (scheme/wallpaper/custom) and wording for destructive actions (remove/overwrite/install).

### `sources/desktop/plasma-workspace/po/hsb/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser categories and MIME-association warnings.
- **Important symbols/config:** Component chooser classes per app type (browser, mail, terminal, PDF, etc.); “Configure Manually…” and MIME support diagnostics.
- **Dependencies:** C++ chooser components + QML configuration UI.
- **Integration role:** Text for selecting and validating system default handlers.
- **Risks:** Many untranslated modern strings; older legacy strings are only in obsolete (`#~`) history.
- **Study notes:** Verify consistent naming (“default map”, “phone numbers”, “archive manager”) and MIME warning clarity.

### `sources/desktop/plasma-workspace/po/hsb/kcm_cursortheme.po`
- **Purpose:** Localization for pointer-theme KCM, launch-feedback dialog, and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch-feedback timeout settings; install/overwrite/remove flow.
- **Dependencies:** KCM C++ backend, QML UI, CLI utility, xcursor theme metadata.
- **Integration role:** Localizes pointer theme management and launch animation options.
- **Risks:** Untranslated operational/error strings; restart-required messaging must remain precise.
- **Study notes:** Validate wording distinction between “remove”, “eject-like” delete behavior, and “active/system-installed” protections.

### `sources/desktop/plasma-workspace/po/hsb/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config:** `desktopthemesettings.kcfg` `name`; filters (all/light/dark/color-scheme compatible); install/remove/edit actions.
- **Dependencies:** Theme installer/removal backend (`kcm.cpp`), CLI apply tool, QML list UI.
- **Integration role:** User text for selecting/applying/removing Plasma styles.
- **Risks:** Sparse translated coverage for newer strings; possible inconsistent terminology (“theme” vs “Plasma style”).
- **Study notes:** Ensure delete restrictions and “follows color scheme” concept are clearly localized.

### `sources/desktop/plasma-workspace/po/hsb/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font roles, anti-aliasing, subpixel, hinting, DPI).
- **Important symbols/config:** Font role keys (`font`, `fixed`, `smallestReadableFont`, etc.); `forceFontDPI` (X11).
- **Dependencies:** `kxftconfig.cpp`, QML KCM UI, font rendering settings stack.
- **Integration role:** Translates typography/system-rendering controls and guidance text.
- **Risks:** New safety/tooltips mostly untranslated; incorrect interpretation can lead to usability regressions.
- **Study notes:** Review warnings around very small/large fonts and DPI scaling advice for correctness and tone.

### `sources/desktop/plasma-workspace/po/hsb/kcm_icons.po`
- **Purpose:** Localization for icon-theme KCM install/manage/remove workflow.
- **Important symbols/config:** Current theme key `Theme`; archive validation/install status; remove restrictions.
- **Dependencies:** `main.cpp` installer backend + QML frontend.
- **Integration role:** User-facing icon theme management strings.
- **Risks:** Partial modernization (some strings translated, some not); ellipsis/wording consistency issues.
- **Study notes:** Check install progress text and tooltip distinctions for active vs system-installed themes.

### `sources/desktop/plasma-workspace/po/hsb/kcm_style.po`
- **Purpose:** Localization for Qt widget style KCM and GTK theme bridge page.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes.
- **Dependencies:** Style backend (`kcmstyle.cpp`), GTK page handling, QML popups/pages, preview UI.
- **Integration role:** Localizes cross-toolkit appearance options and style configuration dialogs.
- **Risks:** Many key UI strings untranslated; potential mismatch between Qt/GTK wording.
- **Study notes:** Validate label-mode translations (“None/Text only/Beside/Below”) and GTK archive install errors.

### `sources/desktop/plasma-workspace/po/hsb/kcminit.po`
- **Purpose:** Localization for `KCMInit` startup initialization tool.
- **Important symbols/config:** App description and CLI options (“list modules”, “module to run”).
- **Dependencies:** `main.cpp` only; minimal surface.
- **Integration role:** Translates command-line help and metadata for control-module startup init.
- **Risks:** Low complexity; mostly already translated.
- **Study notes:** Keep terminology aligned with other startup/session modules.

### `sources/desktop/plasma-workspace/po/hsb/kfontinst.po`
- **Purpose:** Localization for full font-management stack (installer, printer, viewer, KCM, KIO slave, backend jobs).
- **Important symbols/config:** Personal/system install choice; duplicate scan; enable/disable/move/delete/export groups; extensive error mapping in `JobRunner`/`KioFonts`; Unicode preview metadata.
- **Dependencies:** Multiple binaries/components (`apps/*`, `kcmfontinst/*`, `kio/*`, `lib/*`, `viewpart/*`), Fontconfig, daemon backend.
- **Integration role:** Central i18n layer for font lifecycle operations across GUI and CLI.
- **Risks:** Very large, mixed-age catalog with many untranslated/fuzzy strings; high chance of inconsistent UX and fragile placeholders/plurals.
- **Study notes:** Prioritize QA on destructive confirmations, backend error messages, and plural forms for `%1` font counts.

### `sources/desktop/plasma-workspace/po/hsb/kio_applications.po`
- **Purpose:** Localization for `kio_applications` virtual folder labels/errors.
- **Important symbols/config:** “Applications/Programs”, “Unknown application folder”.
- **Dependencies:** `kio_applications.cpp` KIO protocol implementation.
- **Integration role:** User-visible names in file dialogs/file managers for `applications:/`.
- **Risks:** Small file; one key error string still untranslated.
- **Study notes:** Confirm naming consistency with launcher/menu terminology.

### `sources/desktop/plasma-workspace/po/hsb/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager, action rules, history UI, and QML applet pages.
- **Important symbols/config:** History behavior, selection-vs-clipboard sync, action popup timing, regex command actions, QR code/edit/star flows.
- **Dependencies:** C++ core (`configdialog`, `editactiondialog`, `historymodel`, `klipper`) + declarative QML pages.
- **Integration role:** Localizes both tray/app menu operations and advanced automation rules.
- **Risks:** Many modern explanatory/tooltips untranslated; regex/action semantics may be hard for users without full localization.
- **Study notes:** Verify placeholders (`%1`, `%s`, `%0..%9`) and critical confirmations (clear history/delete action/delete command).

### `sources/desktop/plasma-workspace/po/hsb/krdb.po`
- **Purpose:** Localization for `krdb` generated header/comments for X resource sync output.
- **Important symbols/config:** Created-by header text in `krdb.cpp`.
- **Dependencies:** `krdb.cpp`; integration with Plasma color/font export to X resources.
- **Integration role:** Mostly informational comments in generated config files.
- **Risks:** Minimal runtime impact; low priority.
- **Study notes:** Keep product naming (“KDE Plasma”) current.

### `sources/desktop/plasma-workspace/po/hsb/ksmserver.po`
- **Purpose:** Localization for Plasma session manager startup/logout/errors.
- **Important symbols/config:** Write/read access checks, startup failure diagnostics, session restore exhaustion warnings.
- **Dependencies:** `main.cpp`, `logout.cpp`, `server.cpp`; XSMP/session management.
- **Integration role:** Critical messages during login/logout/session restore.
- **Risks:** Several severe-path strings untranslated; can degrade troubleshooting in failure states.
- **Study notes:** Prioritize translation of error and notification paths before cosmetic strings.

### `sources/desktop/plasma-workspace/po/hsb/libkicker.po`
- **Purpose:** Localization for launcher/menu backend models (favorites, recent apps/files/places, system actions).
- **Important symbols/config:** `actionlist`, `rootmodel`, `recentusagemodel`, `systementry` labels and actions.
- **Dependencies:** `libkicker` C++ models used by kickoff/kicker/start menu UI.
- **Integration role:** Core text for application launcher navigation and context actions.
- **Risks:** Mixed translation completeness; action naming must stay consistent with other modules (e.g., lock/logout/power verbs).
- **Study notes:** Audit “Forget …” semantics and category names (“Recent Places/Folders/Files”) for consistency.

### `sources/desktop/plasma-workspace/po/hsb/libkworkspace.po`
- **Purpose:** Localization for workspace/session display-manager session labeling.
- **Important symbols/config:** TTY/X login labels, session/location formatting.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Used where Plasma presents active sessions/users/locations.
- **Risks:** Small but sensitive formatting (`%1: %2`, `%1 (%2)`); placeholder order must be preserved.
- **Study notes:** Validate terms for remote X login vs unused sessions.

### `sources/desktop/plasma-workspace/po/hsb/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock plasmoid config and tooltip.
- **Important symbols/config:** Appearance tab, “Show seconds hand,” “Show time zone,” tooltip with current time/date.
- **Dependencies:** QML config/main files.
- **Integration role:** User-facing clock settings and hover text.
- **Risks:** Small scope; mostly straightforward.
- **Study notes:** Confirm terminology aligns with Digital Clock equivalents.

### `sources/desktop/plasma-workspace/po/hsb/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global application menu plasmoid.
- **Important symbols/config:** Search prompt, single-button/full-menu options, cross-screen menu behavior.
- **Dependencies:** `appmenumodel.cpp`, QML config/menu delegate.
- **Integration role:** Text in appmenu widget and settings.
- **Risks:** One new option appears untranslated (“apps on different screens”).
- **Study notes:** Keep ellipsis and menu-action phrasing consistent with Plasma style.

### `sources/desktop/plasma-workspace/po/hsb/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for Calendar plasmoid configuration.
- **Important symbols/config:** Week numbers, compact icon mode (day/week number), calendar version.
- **Dependencies:** QML config files.
- **Integration role:** Controls date widget display behavior.
- **Risks:** Low; concise settings surface.
- **Study notes:** Check wording consistency with Digital Clock calendar page.

### `sources/desktop/plasma-workspace/po/hsb/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Localization for Clipboard plasmoid wrapper UI.
- **Important symbols/config:** Empty-state text, clear history, open clipboard settings.
- **Dependencies:** QML main view; integrates with Klipper backend.
- **Integration role:** Lightweight entry point to clipboard history.
- **Risks:** Mostly translated; verify punctuation/ellipsis consistency.
- **Study notes:** Ensure terminology matches `klipper.po` (“history” vs “contents”).

### `sources/desktop/plasma-workspace/po/hsb/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device notifier applet and storage actions.
- **Important symbols/config:** Mount/open/eject/safely remove/check/repair actions; auth/busy/error messages; device lists and popup behavior.
- **Dependencies:** Action C++ classes + QML UI; storage stack (udisks/solid path).
- **Integration role:** Critical UX for plugging, mounting, and safely removing devices.
- **Risks:** Several newer diagnostics untranslated; permission/busy error clarity is important to avoid unsafe unplug behavior.
- **Study notes:** Verify plurals and app-list formatting in “files opened in applications: %2”.

### `sources/desktop/plasma-workspace/po/hsb/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Localization for Digital Clock plasmoid (clock, calendar/events, timezone management).
- **Important symbols/config:** Appearance/calendar/timezone tabs; date/time formats; 12/24h/region defaults; manual font style; timezone switching and warnings.
- **Dependencies:** Multiple QML config/pages + plugin helpers (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Integration role:** High-visibility daily UI and time/calendar interactions.
- **Risks:** Large modern UI surface with untranslated strings; high user impact if mixed-language.
- **Study notes:** Prioritize translation of timezone-missing warnings, offset strings, and formatting help links/tooltips.

### `sources/desktop/plasma-workspace/po/hsb/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout plasmoid actions and labels.
- **Important symbols/config:** Actions from `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate) and config general page.
- **Dependencies:** QML + JS action metadata; integrates with session/power services.
- **Integration role:** Quick-access power/session control UI.
- **Risks:** Some state labels untranslated (“Unavailable”); action consistency with `libkicker`/`ksmserver` matters.
- **Study notes:** Ensure imperative verbs are consistent across all power/session entry points.

