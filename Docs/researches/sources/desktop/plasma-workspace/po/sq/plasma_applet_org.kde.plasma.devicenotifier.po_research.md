# Research: sources/desktop/plasma-workspace/po/sq/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-013017-8a74ac018e53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/sq/kcm_autostart.po`
- **Purpose:** Albanian localization for Plasma Autostart KCM (apps/scripts/systemd units at login/logout).
- **Important symbols/config:** Strings reference `autostartmodel.cpp`, `unit.cpp`, and QML (`ui/main.qml`, `ui/entry.qml`), including systemd state labels and file validation errors.
- **Dependencies/integration:** Consumed by KI18n in `kcm_autostart`; tightly coupled to systemd-facing UI and journald log actions.
- **Risks:** Many `msgstr` are empty/fuzzy; old translation metadata vs very new POT date suggests drift and user-facing English fallback.
- **Study notes:** Verify placeholders (`%1`) and status terminology consistency (`Start/Stop/Running/Failed`) across QML and backend states.

### `sources/desktop/plasma-workspace/po/sq/kcm_colors.po`
- **Purpose:** Albanian strings for Color Scheme KCM, color editor UI, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper-derived accent flags), many preview/editor UI labels, install/import/export messages.
- **Dependencies/integration:** Integrates with Plasma theme/color pipeline, KConfigXT, QML + QtWidgets editor, and command-line theme application.
- **Risks:** Very large surface with many fuzzy/untranslated strings; accessibility-sensitive wording (contrast/effects warnings) may be unclear if untranslated.
- **Study notes:** Prioritize completion of accent-color/workflow strings and all `%1`-bearing CLI errors/success paths.

### `sources/desktop/plasma-workspace/po/sq/kcm_componentchooser.po`
- **Purpose:** Localization for default-app chooser KCM (browser, email, PDF, map, terminal, etc.).
- **Important symbols/config:** Component chooser class labels and QML overlay warnings for MIME support mismatch/force-open actions.
- **Dependencies/integration:** Maps to MIME/application association logic and “Configure manually” path.
- **Risks:** Empty translations in core workflow text can reduce trust when warning about unsupported MIME types.
- **Study notes:** Review technical phrasing around “force all to open” vs normal default binding semantics.

### `sources/desktop/plasma-workspace/po/sq/kcm_cursortheme.po`
- **Purpose:** Albanian strings for cursor theme KCM and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), launch feedback dialog strings, install/remove/open theme flows.
- **Dependencies/integration:** Uses icon-theme archive handling, session restart messaging, and launch-feedback settings (`launchfeedbacksettings.kcfg`).
- **Risks:** Restart requirements and overwrite prompts are critical; untranslated text can cause user mistakes.
- **Study notes:** Validate plural forms (`%1 second(s)`) and consistency between GUI and CLI theme names.

### `sources/desktop/plasma-workspace/po/sq/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` current style name; install/remove/get-new/edit/filter tooltips.
- **Dependencies/integration:** Connected to theme package install/delete logic and current-session theme switching.
- **Risks:** Several fuzzy entries around “Plasma style/theme” terminology can confuse distinction from color schemes/icons.
- **Study notes:** Normalize wording for “theme” vs “Plasma style” in all tooltips/actions.

### `sources/desktop/plasma-workspace/po/sq/kcm_fonts.po`
- **Purpose:** Albanian localization of Fonts KCM (font roles, AA, hinting, subpixel, DPI).
- **Important symbols/config:** `fontssettings.kcfg` font roles, `fontsaasettingsbase.kcfg` DPI forcing, detailed explanatory tooltips.
- **Dependencies/integration:** X11-specific DPI behavior, rendering stack (`kxftconfig.cpp`), and global scale guidance in QML.
- **Risks:** Many educational tooltips untranslated; users may misconfigure DPI/AA and degrade UI quality.
- **Study notes:** Ensure technical terms (“hinting”, “sub-pixel”, “vendor default”) are consistently translated.

### `sources/desktop/plasma-workspace/po/sq/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM installation/removal UI.
- **Important symbols/config:** `iconssettingsbase.kcfg` current theme name; install progress/status strings in `main.cpp` and QML actions.
- **Dependencies/integration:** Icon archive validation and installation backend.
- **Risks:** Core operations (install/open/remove) mostly untranslated in active strings.
- **Study notes:** Check destructive-action tooltips and active/system-theme deletion guards.

### `sources/desktop/plasma-workspace/po/sq/kcm_style.po`
- **Purpose:** Albanian strings for application style KCM (Qt style + GTK style bridge + toolbar/icon behavior).
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icon visibility, toolbar label modes), GTK archive install and style config dialogs.
- **Dependencies/integration:** Integrates Qt style plugin config and GNOME/GTK theme selection.
- **Risks:** Mixed fuzzy legacy strings can blur current UI options.
- **Study notes:** Verify that toolbar label modes (“Text only/Beside icons/Below icon”) are clear and distinct.

### `sources/desktop/plasma-workspace/po/sq/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initialization utility.
- **Important symbols/config:** Minimal CLI/help text (`List modules`, `Configuration module to run`).
- **Dependencies/integration:** Startup execution path for Control Modules.
- **Risks:** Low volume, but CLI text accuracy matters for debugging startup issues.
- **Study notes:** This file is relatively complete compared to others.

### `sources/desktop/plasma-workspace/po/sq/kfontinst.po`
- **Purpose:** Large localization set for font installer/manager/viewer/printer components.
- **Important symbols/config:** Font CRUD, grouping, duplication scan, backend error mapping, Unicode preview metadata, KIO font protocol messages.
- **Dependencies/integration:** Deep integration with fontconfig, KIO, backend daemon, and multiple apps (`Installer`, `Viewer`, `Printer`, KCM).
- **Risks:** High risk from untranslated operational/error strings; many destructive operations and permission/auth errors rely on text clarity.
- **Study notes:** Prioritize backend error paths and confirmation dialogs; check placeholder correctness in rich-text messages.

### `sources/desktop/plasma-workspace/po/sq/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO slave labels/errors.
- **Important symbols/config:** “Applications/Programs” and unknown folder error.
- **Dependencies/integration:** Used by virtual filesystem browsing for app entries.
- **Risks:** Small file, low risk; mostly translated.
- **Study notes:** Ensure “Unknown application folder” stays user-comprehensible in file managers.

### `sources/desktop/plasma-workspace/po/sq/klipper.po`
- **Purpose:** Albanian localization for Klipper clipboard manager (history, actions, QR, edit flows, settings).
- **Important symbols/config:** `klipper.kcfg` behavior flags (sync selection/clipboard, image handling, popup timing, history size), extensive QML and dialog strings.
- **Dependencies/integration:** Clipboard history model, action regex engine, command execution, system tray/popup UI.
- **Risks:** Very broad and partially untranslated; misuse risk for destructive actions (“Clear history”, remove starred).
- **Study notes:** Validate regex/help phrasing and command output behaviors (`replace/append/ignore`) for user safety.

### `sources/desktop/plasma-workspace/po/sq/krdb.po`
- **Purpose:** Localization of KRDB-generated X resource header text.
- **Important symbols/config:** Template comment output from `krdb.cpp`.
- **Dependencies/integration:** Affects generated config comments for non-Qt app color application path.
- **Risks:** Minimal runtime risk; mainly informational comment text.
- **Study notes:** Keep wording aligned with current System Settings labels.

### `sources/desktop/plasma-workspace/po/sq/ksmserver.po`
- **Purpose:** Albanian strings for session manager startup/logout and session resource errors.
- **Important symbols/config:** Access checks, startup-failure diagnostics, command-line options, restoration exhaustion notifications.
- **Dependencies/integration:** Central to Plasma session lifecycle and XSMP behavior.
- **Risks:** Critical operational errors partly untranslated; impacts incident diagnosis.
- **Study notes:** Focus on new resource-exhaustion notifications and lock/session-start options.

### `sources/desktop/plasma-workspace/po/sq/libkworkspace.po`
- **Purpose:** Localization for session/display-manager descriptors in `kdisplaymanager`.
- **Important symbols/config:** Session labels (`TTY login`, `X login on %1`, `Unused`).
- **Dependencies/integration:** Used where session/user/display entries are shown.
- **Risks:** Low volume; contextual `msgctxt` should be preserved exactly.
- **Study notes:** Check ellipsis/context punctuation consistency from updated msgctxt text.

### `sources/desktop/plasma-workspace/po/sq/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Applet localization for analog clock config and tooltip.
- **Important symbols/config:** Settings for seconds hand/timezone display, tooltip with current time/date placeholders.
- **Dependencies/integration:** Small QML applet config/runtime display.
- **Risks:** Low; largely translated and recently maintained.
- **Study notes:** Ensure `%1/%2` tooltip order matches Albanian sentence flow.

### `sources/desktop/plasma-workspace/po/sq/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for Device Notifier actions/status/errors.
- **Important symbols/config:** Mount/eject/remove/repair flows, authorization failures, busy-device diagnostics, QML status labels.
- **Dependencies/integration:** Solid/UDisks style device operations and applet UI.
- **Risks:** High UX risk if action/error labels are untranslated or ambiguous during safe-removal operations.
- **Study notes:** Prioritize “remove vs unmount” wording and pluralized blocking-app messages.

### `sources/desktop/plasma-workspace/po/sq/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout applet actions.
- **Important symbols/config:** Action list in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate) and config availability.
- **Dependencies/integration:** Hooks into session and power management actions.
- **Risks:** Power/session action mistranslation can cause unintended user operations.
- **Study notes:** Harmonize terms with `ksmserver`/`plasma_runner_sessions` equivalents.

### `sources/desktop/plasma-workspace/po/sq/plasma_containmentactions_contextmenu.po`
- **Purpose:** Strings for desktop/panel context-menu containment actions plugin.
- **Important symbols/config:** KRunner, terminal, lock/logout screen, display configuration, plugin config labels.
- **Dependencies/integration:** Context menu action composition in Plasma containments.
- **Risks:** Mostly untranslated active strings reduce discoverability.
- **Study notes:** Keep plugin label vocabulary consistent with other containment actions files.

### `sources/desktop/plasma-workspace/po/sq/plasma_containmentactions_switchwindow.po`
- **Purpose:** Localization for “switch window” containment action plugin and config UI.
- **Important symbols/config:** Modes: all windows, per-desktop submenu, current-desktop-only.
- **Dependencies/integration:** Window listing behavior in context actions.
- **Risks:** Low-medium; mostly translated but some fuzzy plugin labels.
- **Study notes:** Ensure desktop/window terminology matches broader Plasma wording.

### `sources/desktop/plasma-workspace/po/sq/plasma_runner_bookmarksrunner.po`
- **Purpose:** KRunner runner strings for browser bookmarks search/list.
- **Important symbols/config:** Query description and keyword trigger (`bookmarks`).
- **Dependencies/integration:** KRunner plugin discovery and result labeling.
- **Risks:** Low; core strings translated.
- **Study notes:** Duplicate keyword entries likely intentional across browser backends.

### `sources/desktop/plasma-workspace/po/sq/plasma_runner_calculatorrunner.po`
- **Purpose:** KRunner calculator runner localization.
- **Important symbols/config:** “Copy to Clipboard”, function hints, approximation label.
- **Dependencies/integration:** KRunner math evaluation UI.
- **Risks:** Low; recently updated.
- **Study notes:** Mathematical symbol explanation is user-facing and should stay precise.

### `sources/desktop/plasma-workspace/po/sq/plasma_runner_locations.po`
- **Purpose:** Runner strings for local/network/internet path matching.
- **Important symbols/config:** Actions (`Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`).
- **Dependencies/integration:** KRunner + KIO location resolution.
- **Risks:** Minor untranslated action (`Send email to %1`).
- **Study notes:** Verify capitalization/imperative style consistency across action results.

### `sources/desktop/plasma-workspace/po/sq/plasma_runner_placesrunner.po`
- **Purpose:** Runner for file-manager places.
- **Important symbols/config:** Keyword `places` and description strings.
- **Dependencies/integration:** KRunner + file manager places model.
- **Risks:** One description remains English (`Finds file manager locations...`).
- **Study notes:** Small file, quick translation completion candidate.

### `sources/desktop/plasma-workspace/po/sq/plasma_runner_recentdocuments.po`
- **Purpose:** Runner for recently used documents.
- **Important symbols/config:** Action “Open Containing Folder” and query description.
- **Dependencies/integration:** KRunner + recent-documents source.
- **Risks:** Core action untranslated.
- **Study notes:** Ensure terminology matches file manager wording elsewhere.

### `sources/desktop/plasma-workspace/po/sq/plasma_runner_services.po`
- **Purpose:** Runner for applications/services by name/description; includes jump-list action formatting.
- **Important symbols/config:** `%1 - %2` jump-list format and match-description text.
- **Dependencies/integration:** KRunner app/service indexing and action metadata.
- **Risks:** Description remains English; discoverability impact.
- **Study notes:** Placeholder order in jump-list label must remain unchanged.

### `sources/desktop/plasma-workspace/po/sq/plasma_runner_sessions.po`
- **Purpose:** Runner handling session/power commands (logout/shutdown/restart/lock/save/switch user).
- **Important symbols/config:** Semicolon-separated keyword aliases, command result labels.
- **Dependencies/integration:** KRunner command triggers into session manager/power actions.
- **Risks:** Mixed fuzzy translation in keyword comments and command labels can break intent clarity.
- **Study notes:** Keep aliases untranslated only where intended for command matching policy; confirm with upstream runner behavior.

### `sources/desktop/plasma-workspace/po/sq/plasma_runner_shell.po`
- **Purpose:** Runner for shell command discovery/execution.
- **Important symbols/config:** “Run in Terminal Window”, match description, action `Run %1`.
- **Dependencies/integration:** KRunner shell execution pipeline.
- **Risks:** Low-medium; minor fuzzy label.
- **Study notes:** Safety-sensitive wording should clearly indicate command execution.

### `sources/desktop/plasma-workspace/po/sq/plasma_runner_webshortcuts.po`
- **Purpose:** Runner for web shortcuts/search providers and DuckDuckGo bang syntax.
- **Important symbols/config:** `Search %1 for %2`, private/incognito window actions.
- **Dependencies/integration:** KRunner web shortcut provider mapping.
- **Risks:** New privacy-related strings mostly untranslated.
- **Study notes:** Ensure “private” vs “incognito” distinction matches browser-specific behavior.

### `sources/desktop/plasma-workspace/po/sq/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Localization for image/slideshow wallpaper plugin and wallpaper apply CLI.
- **Important symbols/config:** Fill modes, dynamic wallpaper switching modes, slideshow timing/order, folder/image management, `plasma-apply-wallpaperimage` errors.
- **Dependencies/integration:** Wallpaper package handling, file dialogs, DBus/config integration for desktop/lockscreen.
- **Risks:** Large number of untranslated operational strings; includes destructive actions (remove wallpaper) and error diagnostics.
- **Study notes:** Prioritize fill-mode and dynamic-switching strings, plus CLI error messages with `%1`.

### `sources/desktop/plasma-workspace/po/sq/plasmashell.po`
- **Purpose:** Core Plasma Shell localization (desktop/panel controls, OSDs, startup failures, version banners, edit mode).
- **Important symbols/config:** `main.cpp` CLI/help, OSD status strings (audio/wifi/bluetooth/power profile), panel warnings, preview banner controls.
- **Dependencies/integration:** Central shell runtime UX; many strings tied to system state changes and notifications.
- **Risks:** High impact; untranslated new actions (copy version/report bug/hide banner) and technical warnings can affect support/debug flow.
- **Study notes:** Keep short OSD phrases concise; ensure power/profile toggles are semantically opposite pairs.

### `sources/desktop/plasma-workspace/po/sq/plasmashellprivateplugin.po`
- **Purpose:** Localization for private shell plugin pieces (calendar widgets, widget explorer, sessions model, timezone selector, battery naming).
- **Important symbols/config:** Applet categories, compatibility warnings for widget Plasma versions, timezone selectors, session lock settings kcfg.
- **Dependencies/integration:** Used by internal QML/CPP components backing applets/config UIs.
- **Risks:** Compatibility warning strings are critical for user diagnosis; must preserve `%1/%2` logic accurately.
- **Study notes:** Category taxonomy should match upstream UI exactly to avoid duplicate/misaligned filters.

### `sources/desktop/plasma-workspace/po/sq/soliduiserver.po`
- **Purpose:** Localization for Solid UI server auth prompt when accessing protected devices.
- **Important symbols/config:** Password-required prompt with `%1`.
- **Dependencies/integration:** Device access flow and authorization UI.
- **Risks:** Small file, but prompt clarity is security-critical.
- **Study notes:** Keep direct imperative wording; preserve device placeholder substitution.

