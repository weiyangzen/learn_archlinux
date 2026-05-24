# Research: sources/desktop/plasma-workspace/po/be@latin/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012713-6b117a6ffef1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/be@latin/kcm_autostart.po`
- **Purpose:** Belarusian Latin localization for Plasma Autostart KCM (apps/scripts/systemd units started at login/logout).
- **Important symbols/config:** Strings reference `autostartmodel.cpp`, `unit.cpp`, and QML UI (`ui/main.qml`, `ui/entry.qml`), including systemd states (`Running`, `Starting`, `Failed`), add/remove flows, and executable-file validation.
- **Dependencies:** KDE i18n pipeline (`kde-format`, `msgctxt`), Plasma QML UI, systemd unit status/log retrieval.
- **Integration role:** User-facing text layer for Autostart control panel; affects clarity of session startup management and error diagnostics.
- **Risks:** Many `msgstr ""` and `#, fuzzy` entries indicate incomplete/stale translation; users likely see mixed English/Belarusian. Accessibility contexts are present but mostly untranslated.
- **Study notes:** Compare against current `kcm_autostart.pot` and prioritize translating action labels, status text, and validation errors first.

## FILE: `sources/desktop/plasma-workspace/po/be@latin/kcm_colors.po`
- **Purpose:** Localization for Plasma color scheme KCM, color-scheme editor, and CLI helper (`plasma-apply-colorscheme`).
- **Important symbols/config:** Includes `colorssettings.kcfg` keys (`colorScheme`, `accentColor`, `accentColorFromWallpaper`), editor UI strings, disabled/inactive effects, and scheme install/import/remove flows.
- **Dependencies:** Qt/KConfigXT (`.kcfg`), QWidget `.ui` forms, QML UI, CLI tooling, KDE translation contexts.
- **Integration role:** Drives text for theme selection/editing, accent color behavior, and color accessibility configuration.
- **Risks:** Very large file with many fuzzy/untranslated entries and terminology drift (older “inactive” wording vs newer “disabled” semantics); potential confusion in advanced color-effect settings.
- **Study notes:** High-value translation targets: accent-color modes, scheme install/remove tooltips, and warning text about low contrast values.

## FILE: `sources/desktop/plasma-workspace/po/be@latin/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM (install/get/remove icon themes).
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), install-time messages in `main.cpp`, and QML actions (`Install from File…`, `Get New…`, delete constraints).
- **Dependencies:** Theme archive handling, KNewStuff UI flow, KDE i18n contexts/tooltips.
- **Integration role:** User text around icon theme lifecycle and permissions.
- **Risks:** Core new strings are untranslated; old deprecated strings dominate the file, increasing maintenance noise.
- **Study notes:** Focus on current active strings only (non-`#~`) to avoid spending effort on obsolete UI copy.

## FILE: `sources/desktop/plasma-workspace/po/be@latin/kcminit.po`
- **Purpose:** Localization for `KCMInit`, startup initializer for control modules.
- **Important symbols/config:** CLI/help strings in `main.cpp` (`List modules`, `Configuration module to run`).
- **Dependencies:** Minimal; command-line utility text only.
- **Integration role:** Affects diagnostic/help output during session startup tooling.
- **Risks:** Small scope; mostly translated. Obsolete “module not found” remains only in commented old entries.
- **Study notes:** Low-priority file; quick completeness pass is enough.

## FILE: `sources/desktop/plasma-workspace/po/be@latin/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO virtual directory labels/errors.
- **Important symbols/config:** Names for root nodes (`Applications`, `Programs`) and error (`Unknown application folder`).
- **Dependencies:** KIO worker/service naming.
- **Integration role:** Visible in file dialogs/file managers when browsing virtual app entries.
- **Risks:** Metadata says `kio_settings` while file is `kio_applications`; possible historical naming mismatch but not runtime-critical.
- **Study notes:** Small and mostly complete; verify consistency of terminology between “Applications” and “Programs”.

## FILE: `sources/desktop/plasma-workspace/po/be@latin/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager (config dialogs, popup menu, QML history UI, action-command system).
- **Important symbols/config:** `klipper.kcfg` keys (history size, clipboard/selection sync, image handling, action popup timeout), action editor dialogs (`editactiondialog.cpp`, `editcommanddialog.cpp`), and QML pages (history filtering, QR code, editing).
- **Dependencies:** Clipboard internals, regex-based action matching, command execution, QML applet UI, KDE shortcuts/i18n.
- **Integration role:** Critical UX layer for clipboard history behavior and automation actions.
- **Risks:** Mixed translation quality with many fuzzy/untranslated modern strings; high chance of inconsistent UX language in complex settings and safety prompts.
- **Study notes:** Prioritize safety/behavioral toggles, delete confirmations, and action-command descriptions to reduce user misconfiguration.

## FILE: `sources/desktop/plasma-workspace/po/be@latin/krdb.po`
- **Purpose:** Localization for `krdb` generated header comments in exported resource/config files.
- **Important symbols/config:** Template comment in `krdb.cpp` (`# created by KDE Plasma, %1`).
- **Dependencies:** Plasma theme/config export path.
- **Integration role:** Mostly informational comments in generated files.
- **Risks:** Tiny scope; untranslated current string means English header in generated output.
- **Study notes:** Easy completion candidate; also review obsolete explanatory block for possible reintroduction if upstream still needs it.

## FILE: `sources/desktop/plasma-workspace/po/be@latin/libkworkspace.po`
- **Purpose:** Localization for session display/TTY/X login descriptions from display manager integration.
- **Important symbols/config:** Strings in `kdisplaymanager.cpp` with context-sensitive labels (`%1: TTY login`, `X login on %1`, `Unused`).
- **Dependencies:** Display/session discovery backend.
- **Integration role:** Used where Plasma surfaces session/login slot information.
- **Risks:** Mostly translated but marked fuzzy in key entries; punctuation/context changes may need refresh.
- **Study notes:** Verify placeholder/context correctness (`msgctxt` refinements with ellipsis-style labels).

## FILE: `sources/desktop/plasma-workspace/po/be@latin/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock applet configuration and tooltip.
- **Important symbols/config:** QML config labels (`Show seconds hand`, `Show time zone`) and runtime tooltip (`Current time is %1; Current date is %2`).
- **Dependencies:** Plasma applet QML i18n.
- **Integration role:** Affects clock settings discoverability and tooltip readability.
- **Risks:** New active strings mostly untranslated/fuzzy; users get mixed-language minimal UI.
- **Study notes:** Small file, high impact per string; complete translation is quick.

## FILE: `sources/desktop/plasma-workspace/po/be@latin/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for Device Notifier applet (mount/eject/remove/check/repair flows, status and error reporting).
- **Important symbols/config:** Action labels (`Mount`, `Eject`, `Safely remove`, `Try to Fix`), status messages from `messageinfo.cpp`, and QML device states (`Checking…`, `Repairing…`, transfer warnings).
- **Dependencies:** Solid hardware stack, mount/unmount permissions, filesystem check/repair, QML applet.
- **Integration role:** User-critical feedback for removable storage safety and authorization failures.
- **Risks:** Many new strings untranslated and some fuzzy legacy translations; safety/error messages may appear in English, reducing clarity during risky operations.
- **Study notes:** Prioritize authorization errors, “busy/open files” diagnostics, and “safe to remove” messaging.

## FILE: `sources/desktop/plasma-workspace/po/be@latin/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Localization for image wallpaper plugin, slideshow config, and wallpaper CLI/apply helpers.
- **Important symbols/config:** QML config for positioning/fill modes, dynamic wallpaper switching (light/dark/day-night), slideshow ordering/timing/folders, and CLI messages in `plasma-apply-wallpaperimage.cpp`.
- **Dependencies:** Plasma wallpaper plugin backend, KPackage wallpapers, file dialogs, DBus wallpaper apply path.
- **Integration role:** Controls end-user wallpaper setup across desktop and lockscreen, including batch slideshow behavior.
- **Risks:** Numerous untranslated current strings; plural entries for time units are empty, risking poor runtime localization quality.
- **Study notes:** Check plural forms for `%1 hour/minute/second` and translate command-line error messages for support/debug usability.

## FILE: `sources/desktop/plasma-workspace/po/be@latin/soliduiserver.po`
- **Purpose:** Localization for Solid UI server password prompt when accessing protected devices.
- **Important symbols/config:** Single active prompt in `soliduiserver.cpp`.
- **Dependencies:** Solid device access/auth prompts.
- **Integration role:** Security-sensitive prompt text for encrypted/protected storage access.
- **Risks:** Active string is translated; low risk. Remaining content is obsolete.
- **Study notes:** Maintain concise, clear password prompt wording; minimal ongoing maintenance needed.

