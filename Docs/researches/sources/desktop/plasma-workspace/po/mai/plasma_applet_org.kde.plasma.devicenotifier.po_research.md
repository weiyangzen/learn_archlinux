# Research: sources/desktop/plasma-workspace/po/mai/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012896-d67e0c1b8a61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/mai/freespacenotifier.po`
- **Purpose:** Maithili localization for low-disk-space notifier UI, settings, and notification text.
- **Important symbols/config:** Uses `%1/%2/%3` runtime placeholders and `Plural-Forms: nplurals=2; plural=(n!=1);`.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and `.ui` forms; KDE `kde-format` i18n pipeline.
- **Integration role:** Feeds translated strings into Plasma free-space warning actions (Filelight, file manager, configure warning).
- **Risks:** Most `msgstr` are empty; users likely see English fallback. Placeholder/order mistakes would break runtime messages.
- **Study notes:** Verify threshold semantics from `minimumSpace` + `minimumSpacePercentage` (“both conditions” wording) and check obsolete “Do Nothing” handling.

### `sources/desktop/plasma-workspace/po/mai/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd unit status, logs, add/remove actions).
- **Important symbols/config:** Heavy use of `msgctxt` for accessibility labels and unit-state labels; many `%1` placeholders.
- **Dependencies:** `autostartmodel.cpp`, `unit.cpp`, QML UI (`ui/main.qml`, `ui/entry.qml`), systemd/journal-facing backend text.
- **Integration role:** Drives visible text in session autostart management, including start/stop and script selection flows.
- **Risks:** Large untranslated/fuzzy surface; ambiguous old translations (“Startup”) reused for newer “Start/Starting” contexts.
- **Study notes:** Prioritize translating state/action strings consistently (`Running/Not running/Starting/Stopping/Failed`) to avoid UX confusion.

### `sources/desktop/plasma-workspace/po/mai/kcm_colors.po`
- **Purpose:** Localization for color-scheme KCM, scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** Extensive contextual keys (`color-kcm-preview`, `color-sets`, tooltip semantics), `%1/%2`, plural-sensitive entries.
- **Dependencies:** `colors.cpp`, editor C++/UI files, `colorssettings.kcfg`, QML main/accent UI, CLI tool.
- **Integration role:** Covers install/import/remove flows, preview labels, advanced effects, accent-color behavior.
- **Risks:** Very broad untranslated set; high chance of mixed-language UI. Tooltip text is long/technical and easy to mistranslate.
- **Study notes:** Validate terminology consistency across “accent”, “inactive/disabled”, “titlebar secondary”, and “contrast” options.

### `sources/desktop/plasma-workspace/po/mai/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser (browser, mail, PDF, terminal, map, etc.).
- **Important symbols/config:** MIME-support warning strings and overlay actions (“Open All in %1”, “Force All…”).
- **Dependencies:** `componentchooser*.cpp` modules and QML (`ComponentOverlay.qml`, `main.qml`).
- **Integration role:** User-facing defaults hub across app categories (Internet/Multimedia/Documents/Utilities/Map).
- **Risks:** Many empty strings; warning dialogs may remain English. “Other…” and manual config actions are key for fallback flows.
- **Study notes:** Check whether “default map”/dialer wording aligns with platform capabilities and installed handlers.

### `sources/desktop/plasma-workspace/po/mai/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM + launch feedback dialog + `plasma-apply-cursortheme`.
- **Important symbols/config:** Theme/size argument strings, restart-session warning, `%1` and quoted theme names.
- **Dependencies:** `kcmcursortheme.cpp`, `launchfeedbacksettings.kcfg`, QML pages, `xcursor` helper text.
- **Integration role:** Supports install/remove/apply pointer theme workflows and launch animation options.
- **Risks:** Message says “icon theme archive” in cursor context (source wording ambiguity); untranslated modern UI strings.
- **Study notes:** Confirm cursor-theme vs icon-theme terminology in source to avoid propagating misleading translations.

### `sources/desktop/plasma-workspace/po/mai/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config:** Filter labels (all/light/dark/color-scheme-compatible), install/get-new, deletion constraints.
- **Dependencies:** `kcm.cpp`, `desktopthemesettings.kcfg`, QML `ui/main.qml`, CLI apply tool.
- **Integration role:** User controls active Plasma style and style package lifecycle.
- **Risks:** Many empty strings in active UI paths; deletion warnings/tooltips may not be localized.
- **Study notes:** Harmonize “theme” vs “Plasma style” wording; this file intentionally uses both.

### `sources/desktop/plasma-workspace/po/mai/kcm_fonts.po`
- **Purpose:** Localization for font KCM (font roles, anti-aliasing, subpixel rendering, hinting, DPI).
- **Important symbols/config:** Enumerated rendering/hinting options (`Vendor default`, `RGB/BGR`, `None/Medium/Slight/Full`), `%1 pt`.
- **Dependencies:** `fontssettings.kcfg`, `fontsaasettingsbase.kcfg`, `kxftconfig.cpp`, QML UI.
- **Integration role:** Controls typography settings across Plasma/Qt, with warnings about scaling/DPI side effects.
- **Risks:** Technical tooltip text largely untranslated; mis-translation can cause bad config choices (especially DPI on X11).
- **Study notes:** Keep distinction clear between “font size”, “global scale”, and “forced DPI”.

### `sources/desktop/plasma-workspace/po/mai/kcm_icons.po`
- **Purpose:** Localization for icon-theme KCM (install/get/remove icon themes).
- **Important symbols/config:** `iconssettingsbase.kcfg` key `Theme`; install progress strings with `%1`.
- **Dependencies:** `main.cpp` installer logic, QML `ui/main.qml`.
- **Integration role:** Provides icon theme selection and package handling in System Settings.
- **Risks:** Current active-path strings mostly untranslated; users may get partial English UI.
- **Study notes:** Review ellipsis consistency (`…`) and action phrasing parity with other KCMs.

### `sources/desktop/plasma-workspace/po/mai/kcm_style.po`
- **Purpose:** Localization for application widget style KCM and GTK style bridge page.
- **Important symbols/config:** Toolbar icon/label modes, GNOME/GTK theme install/select, style config dialog errors.
- **Dependencies:** `kcmstyle.cpp`, `gtkpage.cpp`, `stylesettings.kcfg`, QML pages (`GtkStylePage.qml`, popup config).
- **Integration role:** Governs Qt widget style plus GTK theme integration surfaces.
- **Risks:** Missing strings in configure/install paths reduce usability; old translations may reflect GTK2-era wording.
- **Study notes:** Validate consistency of “application style” vs “GTK application style” and button/icon label terms.

### `sources/desktop/plasma-workspace/po/mai/kcminit.po`
- **Purpose:** Localization for `KCMInit` startup utility CLI/help text.
- **Important symbols/config:** Startup module listing/selection arguments and app description text.
- **Dependencies:** `main.cpp` in kcminit utility.
- **Integration role:** Non-GUI startup initializer for control modules; mainly terminal/help output.
- **Risks:** Limited scope but currently sparse translation; CLI help may remain English.
- **Study notes:** Low priority compared to interactive KCMs, but easy win for completeness.

### `sources/desktop/plasma-workspace/po/mai/kfontinst.po`
- **Purpose:** Localization for full font-management stack (installer/viewer/printer/KCM/KIO backend/viewpart).
- **Important symbols/config:** Large command/action inventory, many confirmation dialogs, heavy `%1/%2` and plural logic.
- **Dependencies:** `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/Fc*`, `viewpart/*` and Unicode block/script catalogs.
- **Integration role:** End-to-end font install/remove/enable/group/filter/preview/print workflows.
- **Risks:** Huge untranslated surface in operational/error paths; potential UX breakage if placeholders mishandled.
- **Study notes:** Prioritize critical destructive actions (“Delete”, “Move”, auth/permission/backend errors) before low-frequency Unicode labels.

### `sources/desktop/plasma-workspace/po/mai/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO slave labels/errors.
- **Important symbols/config:** Minimal entries: “Applications”, “Programs”, “Unknown application folder”.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Naming and error text for virtual applications directory browsing.
- **Risks:** Small file; low risk, mostly already translated.
- **Study notes:** Quick QA for synonym choice between “Applications” and “Programs”.

### `sources/desktop/plasma-workspace/po/mai/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager (history, actions, QR, edit, popup behavior).
- **Important symbols/config:** Rich `msgctxt` usage, many settings keys in `klipper.kcfg`, placeholders/units/plurals.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, QML declarative UI.
- **Integration role:** Core clipboard UX and automation (pattern-match commands, history lifecycle, DND-like behavior).
- **Risks:** Many new strings untranslated; behavior explanations are nuanced and easy to mistranslate.
- **Study notes:** Ensure precise distinction among selection, clipboard, and history; this is central to Klipper usability.

### `sources/desktop/plasma-workspace/po/mai/krdb.po`
- **Purpose:** Localization for generated X resource header comments created by `krdb`.
- **Important symbols/config:** Static template line `# created by KDE Plasma, %1`.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Affects comments in generated resource files, not primary interactive UI.
- **Risks:** Low functional risk; mostly cosmetic/documentational.
- **Study notes:** Legacy commented-out guidance shows historical GTK override messaging, useful for migration context.

### `sources/desktop/plasma-workspace/po/mai/ksmserver.po`
- **Purpose:** Localization for Plasma session manager messages (startup checks, logout/session state, resource exhaustion notices).
- **Important symbols/config:** Error diagnostics for read/write access, `%1` executable lists, status contexts.
- **Dependencies:** `main.cpp`, `logout.cpp`, `server.cpp`.
- **Integration role:** Session lifecycle reliability and user-facing failure diagnostics.
- **Risks:** Critical-path errors untranslated can hinder troubleshooting; new resource-exhaustion warnings are technical.
- **Study notes:** Translate high-severity startup failure blocks first; they are shown when session cannot start.

### `sources/desktop/plasma-workspace/po/mai/libkworkspace.po`
- **Purpose:** Localization for display manager/session listing text from `libkworkspace`.
- **Important symbols/config:** Context-heavy strings (`user: …`, location/session formatting `%1 (%2)`).
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Used where session/login sources are displayed.
- **Risks:** Formatting/context mistakes can make session lists ambiguous.
- **Study notes:** Keep concise labels for TTY/X login origin to preserve scanability.

### `sources/desktop/plasma-workspace/po/mai/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for analog clock applet config and tooltip.
- **Important symbols/config:** Appearance options (`Show seconds hand`, `Show time zone`), tooltip with `%1/%2`.
- **Dependencies:** QML `config*.qml`, `main.qml`.
- **Integration role:** Small but visible panel widget text.
- **Risks:** Mostly untranslated current strings; tooltip remains English.
- **Study notes:** Low complexity; quick completion candidate.

### `sources/desktop/plasma-workspace/po/mai/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for device notifier applet actions/status/errors.
- **Important symbols/config:** Action verbs (mount/eject/remove/check/repair), authorization and busy-device diagnostics.
- **Dependencies:** C++ actions/message handlers + QML device list UIs.
- **Integration role:** Critical user guidance during storage mount/unmount and safe removal.
- **Risks:** Incomplete translation in safety/error paths can cause user mistakes (e.g., unplugging during transfer).
- **Study notes:** Prioritize short status texts (“Accessing…”, “Removing…”, “Checking…”) and permission/busy failure messages.

### `sources/desktop/plasma-workspace/po/mai/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout applet actions (lock, switch user, shutdown, restart, sleep/hibernate).
- **Important symbols/config:** Action catalog in `data.js`, plus config/general labels.
- **Dependencies:** QML config + JavaScript action definitions.
- **Integration role:** Exposes session/power commands in panel widget.
- **Risks:** Many active labels empty -> mixed-language power menu.
- **Study notes:** Ensure terminology aligns with system-level wording used in ksmserver/power dialogs.

### `sources/desktop/plasma-workspace/po/mai/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for notifications/jobs applet (history, DND, job controls, reply UI, context menus).
- **Important symbols/config:** Dense pluralized counters, short-form time labels, many action labels and tooltips.
- **Dependencies:** Multiple QML components, `fileinfo.cpp`, `filemenu.cpp`, global shortcuts integration.
- **Integration role:** Central notification center + file job monitor.
- **Risks:** High volume untranslated; short-form strings require compact, consistent localization to avoid truncation.
- **Study notes:** Prioritize high-frequency labels (Clear, Close, Do not disturb, unread counts, job controls) and short time units.

### `sources/desktop/plasma-workspace/po/mai/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop/panel context-menu containment actions.
- **Important symbols/config:** Entries like KRunner, terminal, lock/logout screen, display config, separators.
- **Dependencies:** `menu.cpp` containment action plugin.
- **Integration role:** Right-click contextual actions on containment surface.
- **Risks:** Key quick actions currently untranslated; weak discoverability for non-English users.
- **Study notes:** Keep action verbs consistent with other applets/KCMs (“Lock Screen”, “Show Logout Screen”, “Open Terminal”).

