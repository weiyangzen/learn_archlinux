# Research: sources/desktop/plasma-workspace/po/hr/kcm_componentchooser.po

Source group: `group-012825-a69cc17a8838`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/hr/freespacenotifier.po`
- **Purpose:** Croatian localization for Plasma’s low-disk-space notifier UI and messages.
- **Important symbols/configuration:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`freespacenotifier.kcfg`); actions like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies:** KDE i18n (`kde-format`), notifier code in `freespacenotifier.cpp`/`module.cpp`, settings UI `.ui` + `.kcfg`.
- **Integration role:** Provides translated labels for warning thresholds and runtime notifications for root/home/partition free-space alerts.
- **Risks:** Many empty/fuzzy entries; runtime may fall back to English. PO revision is old (2011) vs recent POT date (2025), indicating translation drift.
- **Study notes:** Check placeholder correctness (`%1`, `%2`, `%3`) and consistency of units (`MiB`, `%`) in Croatian.

## `sources/desktop/plasma-workspace/po/hr/kcm_autostart.po`
- **Purpose:** Localization for Session Autostart KCM (apps, login scripts, logout scripts, systemd unit status/logs).
- **Important symbols/configuration:** Validation errors from `autostartmodel.cpp`; unit states from `unit.cpp` (`Running`, `Starting`, `Failed`, etc.); QML actions (`Add New`, `Make Executable`, `Refresh`, `Remove entry`).
- **Dependencies:** Plasma KCM QML UI, systemd user units, journal/log retrieval path.
- **Integration role:** Translates management UI for creating/editing autostart entries and diagnosing activation status.
- **Risks:** Numerous untranslated/fuzzy strings reduce UX quality in diagnostics and warnings; old PO timestamp vs modern POT suggests incomplete migration.
- **Study notes:** Verify context-heavy labels (`@label`, `@action`) and accessibility strings to avoid ambiguous Croatian wording.

## `sources/desktop/plasma-workspace/po/hr/kcm_colors.po`
- **Purpose:** Localization for color-scheme KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/configuration:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`; editor tabs/options for disabled/inactive effects, tint strength, contrast.
- **Dependencies:** KDE color infrastructure, Qt Widgets + QML, KConfig (`.kcfg`), KNS/download/import workflow.
- **Integration role:** Covers full lifecycle: listing/filtering schemes, install/remove/import, editing, applying scheme/accent at session level.
- **Risks:** High string volume with many fuzzy/empty translations; technical warnings (contrast thresholds, invalid accent color, file validity) may remain untranslated and reduce safety/usability.
- **Study notes:** Prioritize translations of error/status/CLI output and accent-color mode labels, since these are user-decision points.

## `sources/desktop/plasma-workspace/po/hr/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser (browser, mail, terminal, map, media, editor, etc.).
- **Important symbols/configuration:** `componentchooser*.cpp` category prompts; QML overlay warnings about MIME support mismatch and manual override actions.
- **Dependencies:** MIME association system, KDE component chooser backend, QML UI.
- **Integration role:** Guides users in setting per-category defaults and handling incomplete MIME capability declarations.
- **Risks:** Untranslated warning/detail strings can hide compatibility caveats (“may not open all file types”).
- **Study notes:** Ensure MIME-related sentences remain precise and placeholders (`%1`, `%2`) map correctly to type/app names.

## `sources/desktop/plasma-workspace/po/hr/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM plus launch-feedback settings and `plasma-apply-cursortheme`.
- **Important symbols/configuration:** `cursorTheme`, `cursorSize`, launch feedback timeouts (`launchfeedbacksettings.kcfg`); apply/list CLI strings; restart-session notice.
- **Dependencies:** XCursor theme metadata, Plasma session config, QML dialogs, archive install pipeline.
- **Integration role:** User-facing theme installation/removal/selection and pointer launch animation behavior.
- **Risks:** Mixed “pointer/icon theme archive” wording can confuse translators/users; many new strings untranslated.
- **Study notes:** Verify terminology consistency (`pointer`, `cursor`, `theme`) and pluralized timeout strings.

## `sources/desktop/plasma-workspace/po/hr/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/configuration:** Current style name in `desktopthemesettings.kcfg`; install/remove/get-new flow; filter modes (`All`, `Light`, `Dark`, `Color scheme compatible`).
- **Dependencies:** Plasma theme packages, KNS/get-new mechanism, QML UI, session theme-apply utility.
- **Integration role:** Exposes style selection and package management with guardrails (cannot delete active/system styles).
- **Risks:** Critical install/remove failure strings mostly untranslated; old Croatian revision date implies stale coverage.
- **Study notes:** Validate destructive-action tooltips and failure messages first (they affect safe operations).

## `sources/desktop/plasma-workspace/po/hr/kcm_fonts.po`
- **Purpose:** Localization for system font settings KCM (font roles, anti-aliasing, subpixel rendering, hinting, DPI).
- **Important symbols/configuration:** `forceFontDPI` (X11), `font/fixed/smallestReadableFont/toolBarFont/menuFont/activeFont`; subpixel/hinting enums from `kxftconfig.cpp`.
- **Dependencies:** Fontconfig/Xft behavior, X11 DPI path, Plasma scaling guidance, QML UI warnings.
- **Integration role:** Central UI for typography rendering quality and font role assignments across desktop.
- **Risks:** Safety/usability warnings (too small fonts, display fonts, DPI conflicts) are partly untranslated; can lead to misconfiguration.
- **Study notes:** Focus on translating advisory texts and tooltips accurately; they encode non-obvious rendering tradeoffs.

## `sources/desktop/plasma-workspace/po/hr/kcm_icons.po`
- **Purpose:** Localization for icon-theme KCM.
- **Important symbols/configuration:** `Theme` setting in `iconssettingsbase.kcfg`; install/get-new/remove actions; archive validity and partial-install errors.
- **Dependencies:** Icon theme package format (`tar.gz`, `tar.bz2`), KIO/install backend, QML controls.
- **Integration role:** Lets users manage global icon theme and local theme archives.
- **Risks:** Partial success/failure strings may be missed in Croatian due to untranslated entries, making troubleshooting harder.
- **Study notes:** Confirm consistency for deletion guardrails (`active`, `system-installed`) and progress strings (`Installing …`).

## `sources/desktop/plasma-workspace/po/hr/kcm_style.po`
- **Purpose:** Localization for application style KCM (Qt widget style, icons/toolbars behavior, GTK style integration).
- **Important symbols/configuration:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes (`None`, `Text only`, etc.); GTK archive validation.
- **Dependencies:** Qt style plugins, GTK theme bridge/config page, QML settings popups.
- **Integration role:** Controls cross-toolkit appearance and toolbar/menu presentation defaults.
- **Risks:** Errors applying styles and invalid GTK archive messages are partly untranslated; can obscure failed configuration changes.
- **Study notes:** Validate wording for style-apply failures and GTK-specific actions, since they are high-impact support paths.

## `sources/desktop/plasma-workspace/po/hr/kcminit.po`
- **Purpose:** Localization for `KCMInit` utility (startup initialization of control modules).
- **Important symbols/configuration:** CLI descriptions for listing startup modules and selecting a module to run.
- **Dependencies:** Plasma startup sequence and KCM plugin discovery.
- **Integration role:** Mostly command-line/help text localization for diagnostics/admin use.
- **Risks:** Small file but very old revision; minor risk, mostly cosmetic unless CLI help is used operationally.
- **Study notes:** Minimal maintenance target; ensure terminology for “module” and “startup” matches other KDE Croatian files.

## `sources/desktop/plasma-workspace/po/hr/kfontinst.po`
- **Purpose:** Large Croatian localization for KDE Font Management stack (installer, viewer, printer, KCM UI, KIO backend, Unicode preview metadata).
- **Important symbols/configuration:** Operations (`Install`, `Delete`, `Move`, `Enable/Disable`), group model (`All/Personal/System/Unclassified`), backend job states/errors, font trait constants (weight/slant/width).
- **Dependencies:** Fontconfig, KIO fonts ioslave/backend daemon, privilege escalation for system fonts, Qt/KDE dialogs, Unicode block/script tables.
- **Integration role:** End-to-end font lifecycle UX: import, classify, duplicate scan, preview, print, backend error handling.
- **Risks:** Very high string volume + old PO date increases inconsistency risk; untranslated/ambiguous security/privilege prompts can cause user mistakes.
- **Study notes:** Prioritize backend error strings, destructive confirmations, and plural forms; these are operationally critical.

## `sources/desktop/plasma-workspace/po/hr/kio_applications.po`
- **Purpose:** Localization for `kio_applications` virtual directory labels/errors.
- **Important symbols/configuration:** Folder titles (`Applications`, `Programs`) and error (`Unknown application folder`).
- **Dependencies:** KIO slave for `applications:/`.
- **Integration role:** Affects how app-launcher filesystem-like views are labeled and error-reported.
- **Risks:** Small scope; mostly low-impact labeling, but untranslated errors can hinder debugging malformed paths.
- **Study notes:** Keep terms aligned with other Croatian KDE menu/application terminology.

