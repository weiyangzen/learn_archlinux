# Research: sources/desktop/plasma-workspace/po/ms/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012905-0089644182bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/ms/freespacenotifier.po`
- **Purpose:** Malay localization for the low-disk-space notifier module.
- **Important symbols/config:** Covers action labels (`Open in Filelight`, `Open in File Manager`, `Configure Warning…`), thresholds from `freespacenotifier.kcfg` (`minimumSpace`, `minimumSpacePercentage`, `enableNotification`), and warning message templates with `%1/%2/%3`.
- **Dependencies/integration:** Bound to C++ (`freespacenotifier.cpp`, `module.cpp`), KConfigXT, and prefs UI (`freespacenotifier_prefs_base.ui`).
- **Risks:** Many untranslated/fuzzy entries; old `PO-Revision-Date` (2011) vs new POT (2025) suggests user-visible English fallback and inconsistent Malay quality.
- **Study notes:** Verify placeholder order and punctuation in disk-space warnings; check plural/percentage phrasing for Malay readability.

## `sources/desktop/plasma-workspace/po/ms/kcm_autostart.po`
- **Purpose:** Malay strings for Session/Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation errors (`not absolute url`, `does not exist`, `not readable`), runtime controls (`Start/Stop`), unit status labels (`Running`, `Failed`, etc.), and category labels (Applications/Login/Pre-startup/Logout scripts).
- **Dependencies/integration:** Connects C++ backend (`autostartmodel.cpp`, `unit.cpp`) with QML UI (`ui/main.qml`, `ui/entry.qml`), including journal/log loading.
- **Risks:** Numerous untranslated/fuzzy strings; accessibility/context strings (`@label`, `@action`) may degrade UX if untranslated.
- **Study notes:** Prioritize status/action strings and error paths first, because they are high-frequency and operationally important.

## `sources/desktop/plasma-workspace/po/ms/kcm_colors.po`
- **Purpose:** Malay localization for color scheme management and color-scheme editor tooling.
- **Important symbols/config:** Includes install/apply errors, kcfg keys (`colorScheme`, `accentColor`, `accentColorFromWallpaper`), editor UI labels for color sets/effects, and CLI tool `plasma-apply-colorscheme`.
- **Dependencies/integration:** Spans C++ backend, many `.ui` forms, QML pages, and command-line utility strings; tightly tied to KColorScheme editor components.
- **Risks:** Very large file with many fuzzy/empty translations; high chance of mixed-language UI in complex dialogs.
- **Study notes:** Validate technical terms consistency (`accent`, `tint`, `contrast`, `inactive`) and ensure `%1`/`%2` placeholders in CLI/error messages remain intact.

## `sources/desktop/plasma-workspace/po/ms/kcm_componentchooser.po`
- **Purpose:** Localization for selecting default applications by category.
- **Important symbols/config:** Per-component prompts (browser, mail, terminal, map, PDF, etc.), MIME support warnings, and override actions (`Open All in %1`, `Force All to Open in %1`).
- **Dependencies/integration:** C++ component chooser classes + QML (`ui/main.qml`, `ComponentOverlay.qml`) for per-MIME detail handling.
- **Risks:** Many fuzzy entries; mistranslated defaults could confuse system association choices.
- **Study notes:** Check terminology consistency for “default”, “open”, and MIME-related warnings.

## `sources/desktop/plasma-workspace/po/ms/kcm_cursortheme.po`
- **Purpose:** Malay localization for cursor theme selection/installation and launch feedback settings.
- **Important symbols/config:** kcfg entries (`cursorTheme`, `cursorSize`, feedback timeouts), install/download/overwrite flows, and CLI `plasma-apply-cursortheme` messages.
- **Dependencies/integration:** Backend C++ (`kcmcursortheme.cpp`, `xcursortheme.cpp`), launch feedback kcfg, and QML pages/dialogs.
- **Risks:** Uses “icon theme archive” wording in cursor context (from source); translation must avoid compounding that ambiguity.
- **Study notes:** Verify restart-required messaging and size-availability fallback text for clarity.

## `sources/desktop/plasma-workspace/po/ms/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and CLI apply tool.
- **Important symbols/config:** kcfg key `Theme/name`, install/remove error states, filter categories (all/light/dark/color-scheme-compatible), delete constraints.
- **Dependencies/integration:** C++ KCM/CLI + QML UI for browsing, installing, editing, removing styles.
- **Risks:** Old translation base (2010) vs 2026 POT; likely many missing new workflow strings.
- **Study notes:** Keep “theme/style” wording consistent across UI and tool output.

## `sources/desktop/plasma-workspace/po/ms/kcm_fonts.po`
- **Purpose:** Malay strings for font configuration KCM (font roles + antialias/hinting/subpixel/DPI).
- **Important symbols/config:** kcfg keys for font roles and X11 DPI forcing, enum-like choices (`Vendor default`, `RGB/BGR`, hinting levels), and warnings about tiny/huge fonts.
- **Dependencies/integration:** C++ rendering config (`kxftconfig.cpp`) + QML settings UI with rich tooltips.
- **Risks:** Technical text-heavy tooltips mostly untranslated; users may miss critical behavior warnings.
- **Study notes:** Preserve platform-specific nuance (X11 vs scaling feature) and validate unit formatting (`pt`, `%1 pt`).

## `sources/desktop/plasma-workspace/po/ms/kcm_icons.po`
- **Purpose:** Localization for icon theme management.
- **Important symbols/config:** Theme install/open/remove flow, active/system-theme deletion constraints, install progress (`Installing %1 theme…`).
- **Dependencies/integration:** C++ installer logic and QML management interface.
- **Risks:** Partial translation means mixed language in destructive actions/tooltips.
- **Study notes:** Prioritize install/remove error and safety strings.

## `sources/desktop/plasma-workspace/po/ms/kcm_style.po`
- **Purpose:** Malay localization for application style KCM, toolbar/icon display options, and GTK theme integration.
- **Important symbols/config:** kcfg entries (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes), GTK theme archive handling, style config errors.
- **Dependencies/integration:** C++ style controller + QML pages (`GtkStylePage`, `EffectSettingsPopup`, main UI).
- **Risks:** Missing/fuzzy strings in configuration dialogs can reduce discoverability of important appearance settings.
- **Study notes:** Ensure label options (`Text only`, `Beside icons`, `Below icon`) stay semantically distinct.

## `sources/desktop/plasma-workspace/po/ms/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initializer utility.
- **Important symbols/config:** CLI description and options (`list startup modules`, `module to run`).
- **Dependencies/integration:** Single C++ entrypoint (`main.cpp`) used in session startup path.
- **Risks:** Small file, low risk; mostly legacy and stable.
- **Study notes:** Keep CLI wording concise and command-line oriented.

## `sources/desktop/plasma-workspace/po/ms/kfontinst.po`
- **Purpose:** Large localization set for font installer/manager/viewer/printer stack.
- **Important symbols/config:** Install scope choice (personal/system), font/group operations (enable/disable/move/delete/export), duplicate scan flows, backend error mapping, Unicode preview labels.
- **Dependencies/integration:** Multiple binaries (`Installer`, `Printer`, `Viewer`), KCM (`KCmFontInst`), KIO slave (`KioFonts`), shared lib/viewpart.
- **Risks:** High complexity + many fuzzy strings; operation confirmations and backend errors are safety-critical.
- **Study notes:** Audit all `%1/%2` placeholders and plural forms; verify consistency of “Personal/System/All” and action verbs in destructive prompts.

## `sources/desktop/plasma-workspace/po/ms/kio_applications.po`
- **Purpose:** Malay strings for `applications:/` KIO virtual folder.
- **Important symbols/config:** Top-level labels (`Applications`, `Programs`) and unknown-folder error.
- **Dependencies/integration:** `kio_applications.cpp` only.
- **Risks:** Minimal.
- **Study notes:** Straightforward; ensure folder naming matches broader desktop terminology.

## `sources/desktop/plasma-workspace/po/ms/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager (history, actions, QR/barcode, editing).
- **Important symbols/config:** General/action/history settings from `klipper.kcfg`, action/command editors with regex support, QML menu/delegate controls, do-not-disturb-like action popup behaviors.
- **Dependencies/integration:** Mixed C++ dialogs/models + declarative QML applet UI.
- **Risks:** Very broad feature surface; untranslated help/tooltips reduce safe usage (especially regex/action command behavior).
- **Study notes:** Focus on action-command semantics (`Ignore`, `Replace`, `Append`) and destructive confirms (`clear history`, deleting actions/commands).

## `sources/desktop/plasma-workspace/po/ms/krdb.po`
- **Purpose:** Localization for `krdb` resource/database generation note header.
- **Important symbols/config:** Generated comment line template (`# created by KDE Plasma, %1`).
- **Dependencies/integration:** `krdb.cpp`, influences generated config text.
- **Risks:** Very low functional risk.
- **Study notes:** Mostly metadata; translation affects comments, not runtime UI controls.

## `sources/desktop/plasma-workspace/po/ms/ksmserver.po`
- **Purpose:** Localization for Plasma session manager/server startup/logout messages.
- **Important symbols/config:** Startup access failures, session exit status, XSMP description/options, resource exhaustion notifications.
- **Dependencies/integration:** Core session components (`main.cpp`, `server.cpp`, `logout.cpp`).
- **Risks:** Error/reporting paths must stay clear; mistranslation can hinder troubleshooting startup/session-restore failures.
- **Study notes:** Validate technical messages around resource exhaustion and broken app restoration.

## `sources/desktop/plasma-workspace/po/ms/libkworkspace.po`
- **Purpose:** Malay strings for display manager/session listing labels.
- **Important symbols/config:** Session descriptors (`TTY login`, `X login`, `Unused`, `%1: %2`).
- **Dependencies/integration:** `kdisplaymanager.cpp`, likely used by session/user switcher tooling.
- **Risks:** Low; mostly status labeling.
- **Study notes:** Keep concise “location/session” phrasing for list UIs.

## `sources/desktop/plasma-workspace/po/ms/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for analog clock applet config and tooltip.
- **Important symbols/config:** Appearance settings (`Show seconds hand`, `Show time zone`) and combined time/date tooltip.
- **Dependencies/integration:** QML config and main applet.
- **Risks:** Small but visible; untranslated tooltip impacts everyday UX.
- **Study notes:** Ensure concise config wording for small panel settings UI.

## `sources/desktop/plasma-workspace/po/ms/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable-device notifier applet and storage actions.
- **Important symbols/config:** Action verbs (`Mount`, `Eject`, `Safely remove`, `Check for Errors`), authorization/error messages, device-state short statuses (`Accessing…`, `Removing…`, `Repairing…`).
- **Dependencies/integration:** C++ action/message backend + QML representations.
- **Risks:** Safety-critical wording; unclear translations could cause improper unplug/removal behavior.
- **Study notes:** Prioritize status/action clarity and busy-device diagnostics with app list interpolation.

## `sources/desktop/plasma-workspace/po/ms/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout/power applet actions.
- **Important symbols/config:** Action catalog in `data.js` (`Lock`, `Switch user…`, `Shut down`, `Restart`, `Log out`, `Sleep`, `Hibernate`) and config availability states.
- **Dependencies/integration:** QML config + JS action metadata.
- **Risks:** Power-action mistranslations can lead to wrong user expectations.
- **Study notes:** Keep imperative/action phrasing distinct between “log out”, “restart”, and “shut down”.

## `sources/desktop/plasma-workspace/po/ms/plasma_applet_org.kde.plasma.notifications.po`
- **Purpose:** Localization for notifications/jobs applet (history, DND, job progress, inline actions/replies).
- **Important symbols/config:** Time-relative labels, progress units (`%1/s`, `%1%`), DND presets (“For 1 hour”, “Until Monday”), file context menu actions, global shortcuts messages.
- **Dependencies/integration:** Heavy QML component set + C++ helpers (`filemenu.cpp`, `globalshortcuts.cpp`, `fileinfo.cpp`).
- **Risks:** Many untranslated strings in high-visibility UI; plural/time formatting and short labels are especially sensitive.
- **Study notes:** Verify compact strings marked “keep short”, and ensure plural forms are natural in Malay for notifications/jobs counts.

## `sources/desktop/plasma-workspace/po/ms/plasma_containmentactions_contextmenu.po`
- **Purpose:** Localization for desktop/panel context-menu containment actions.
- **Important symbols/config:** Entries like `Show KRunner`, `Open Terminal`, `Lock Screen`, `Show Logout Screen`, `Display Configuration`, plus plugin config labels.
- **Dependencies/integration:** `menu.cpp` for containment action plugin.
- **Risks:** Core shell-entry labels currently sparse/fuzzy; mixed language likely in right-click desktop menu.
- **Study notes:** Keep action names short and consistent with other Plasma modules to avoid duplicated terminology drift.

