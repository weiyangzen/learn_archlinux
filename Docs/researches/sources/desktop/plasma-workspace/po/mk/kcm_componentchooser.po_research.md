# Research: sources/desktop/plasma-workspace/po/mk/kcm_componentchooser.po

Source group: `group-012898-b6f811e6c52e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/mk/kcm_autostart.po`

- **Purpose:** Macedonian localization catalog for Plasma Autostart KCM UI and runtime messages (apps/scripts at login/logout, status/log view, start/stop controls).
- **Important symbols/config:** PO header (`Language: mk`, plural rule with 3 forms), source anchors in `autostartmodel.cpp`, `unit.cpp`, `ui/main.qml`, `ui/entry.qml`; many new strings have empty `msgstr`.
- **Dependencies:** KDE i18n/Gettext pipeline; QML UI; autostart model/backend; systemd unit control/status/journal strings indicate runtime dependency on systemd/journald integration.
- **Integration role:** Supplies translated labels/errors for System Settings Autostart module and related CLI/runtime feedback.
- **Risks:** High untranslated/fuzzy count causes mixed-language UX; sensitive validation/error strings (`absolute url`, readability, file checks) may remain English; state labels (`Running/Failed/Starting`) untranslated can reduce operability.
- **Study notes:** Compare with current POT date (2025-11-17) vs old PO revision (2008) to prioritize refresh; verify placeholder `%1` handling and context (`msgctxt`) preservation.

## `sources/desktop/plasma-workspace/po/mk/kcm_colors.po`

- **Purpose:** Localization for Color Scheme KCM, color-scheme editor dialogs, previews, install/import flow, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** Strings tied to `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper-derived accent flags), many editor `.ui` preview labels/tooltips, CLI options/results for theme/accent application.
- **Dependencies:** KDE Frameworks i18n; Qt Widgets + QML UI; KConfigXT (`.kcfg`); theme install/download paths; Plasma session color application tooling.
- **Integration role:** User-facing text layer across interactive KCM + helper tools, including filtering schemes (all/light/dark) and accent-color source selection.
- **Risks:** Very old translation baseline with many fuzzy/empty entries; heavy use of contextual labels means wrong/unfinished translation can mislead in color editing semantics (selection/view/link/visited/active states).
- **Study notes:** Audit plural/context-rich preview labels first; ensure CLI messages stay precise since they are used in scripts and troubleshooting.

## `sources/desktop/plasma-workspace/po/mk/kcm_componentchooser.po`

- **Purpose:** Localization for default application chooser (browser, mail, calendar, terminal, file manager, media, map, etc.).
- **Important symbols/config:** Component-specific chooser classes in `components/componentchooser*.cpp`; QML overlay for MIME-type compatibility warnings and force/manual configuration actions.
- **Dependencies:** KDE mime/app association stack; QML KCM UI; application model (`applicationmodel.cpp`) with fallback `"Other…"`.
- **Integration role:** Bridges system default-app selection UX with MIME association integrity checks and warning/detail flows.
- **Risks:** Many current strings untranslated; mismatch between advertised MIME support and selected app warnings may be unclear for mk users; fuzzy legacy text from older KDE-era component chooser may be semantically outdated.
- **Study notes:** Focus on warning/action phrases (`View Details`, `Force All to Open in %1`) since they affect user decisions and file-opening behavior.

## `sources/desktop/plasma-workspace/po/mk/kcm_cursortheme.po`

- **Purpose:** Localization for pointer theme KCM, launch feedback dialog, and `plasma-apply-cursortheme` helper.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg` timeouts, install/remove prompts, available-size reporting.
- **Dependencies:** Icon/cursor theme archive handling; Plasma session theme application; QML UI; XCursor theme metadata.
- **Integration role:** User text for selecting/installing cursor themes and configuring app-launch pointer/task feedback behavior.
- **Risks:** Several critical operational messages still empty/fuzzy (restart requirement, invalid archive/download failure), which can block successful recovery from install/apply failures.
- **Study notes:** Validate terminology consistency (pointer vs cursor vs icon theme archive wording) and ensure plural forms for seconds are correct in mk.

## `sources/desktop/plasma-workspace/po/mk/kcm_desktoptheme.po`

- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config:** `desktopthemesettings.kcfg` current style name; install/remove/apply/list strings; QML filters (`all/light/dark/color scheme compatible`) and delete guards.
- **Dependencies:** Plasma theme package management; QML settings UI; session theme apply helper.
- **Integration role:** Provides mk UX text for browsing/installing/removing and switching Plasma styles.
- **Risks:** Old translation with many empty modern strings can create partially untranslated settings pages; delete-safety tooltips must be clear to avoid destructive mistakes.
- **Study notes:** Prioritize action labels/tooltips and apply-result messages for usability and supportability.

## `sources/desktop/plasma-workspace/po/mk/kcm_fonts.po`

- **Purpose:** Localization for Fonts KCM (font roles, anti-aliasing, hinting, subpixel rendering, DPI controls).
- **Important symbols/config:** `fontssettings.kcfg` role fonts (general/fixed/small/toolbar/menu/window title), `fontsaasettingsbase.kcfg` forced DPI on X11; rendering options in `kxftconfig.cpp`.
- **Dependencies:** Fontconfig/Xft-related backend semantics; QML KCM; display scaling guidance tied to Plasma Display settings.
- **Integration role:** User-facing configuration of typography/rendering quality and compatibility warnings.
- **Risks:** Precision-sensitive technical text (hinting/subpixel/DPI caveats) has many untranslated/fuzzy entries; incorrect wording can cause misconfiguration and readability regressions.
- **Study notes:** Check consistency between UI guidance and platform scope (X11-specific DPI force); preserve `%1 pt` formatting and tooltip markup correctness.

## `sources/desktop/plasma-workspace/po/mk/kcm_icons.po`

- **Purpose:** Localization for icon theme KCM (install/get/remove/select icon themes).
- **Important symbols/config:** `iconssettingsbase.kcfg` current icon theme name; installation progress and archive validation in `main.cpp`; QML delete-protection tooltips.
- **Dependencies:** Icon theme archive processing; KDE theme discovery/install mechanisms; QML System Settings UI.
- **Integration role:** mk text for icon theme lifecycle operations and safeguards against deleting active/system themes.
- **Risks:** Core failure and progress strings partly untranslated; users may not understand partial-install conditions (“most themes installed”) or deletion restrictions.
- **Study notes:** Verify archive-type wording and installation-status messaging clarity.

## `sources/desktop/plasma-workspace/po/mk/kcm_style.po`

- **Purpose:** Localization for Application Style KCM (Qt widget style), toolbar/icon display behavior, and GTK style integration page.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icons on buttons/menus, toolbar label modes); GTK theme archive validation (`gtkpage.cpp`); style config dialog/load/apply errors.
- **Dependencies:** Qt style plugins; GTK theme bridge/configurator; QML popup pages and preview UI.
- **Integration role:** Presents unified appearance controls for Qt and GTK apps and icon/toolbar labeling policy.
- **Risks:** Empty/fuzzy strings around failure paths (“Failed to apply selected style”) reduce diagnosability; terminology shifts (Text beside/below icon) must remain unambiguous.
- **Study notes:** Cross-check label choices with actual enum values in settings backend to avoid mismatch in persisted options.

## `sources/desktop/plasma-workspace/po/mk/kcminit.po`

- **Purpose:** Localization for `kcminit` command/tool descriptions (startup initialization runner for control modules).
- **Important symbols/config:** Minimal catalog: app name/description and CLI option descriptions (list startup modules, run module).
- **Dependencies:** KDE command-line translation domain; startup module infrastructure.
- **Integration role:** Helps localized help/output for administrators or scripts invoking `kcminit`.
- **Risks:** Low functional risk due to small surface area, but outdated revision may miss current/new options.
- **Study notes:** Ensure command-line wording stays exact and concise; less priority than UI-heavy catalogs.

## `sources/desktop/plasma-workspace/po/mk/kfontinst.po`

- **Purpose:** Large localization catalog for font management suite: installer, printer, viewer, KCM font manager, KIO fonts backend, and font metadata/Unicode previews.
- **Important symbols/config:** Extensive strings across `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/*`, `viewpart/*`; includes permissions/location choices (personal/system), job states, error taxonomy, filter criteria, Unicode block/script names.
- **Dependencies:** Fontconfig/Qt/KIO backend daemons; privileged operations for system fonts; file/archive/network handling; preview/render subsystems.
- **Integration role:** Critical translation layer across operational flows (install/move/enable/disable/delete/scan duplicates/print) and diagnostic messaging.
- **Risks:** Highest impact if stale: many action confirmations and backend error reasons; mistranslation can cause destructive actions; partial translations in technical Unicode/classification areas may degrade expert workflows.
- **Study notes:** Prioritize transactional dialogs, backend error messages, and status verbs; verify plurals and ellipsis modernizations (`…`) for consistency.

## `sources/desktop/plasma-workspace/po/mk/kio_applications.po`

- **Purpose:** Localization for KIO `applications:/` virtual directory labels and unknown-folder error.
- **Important symbols/config:** Small set in `kio_applications.cpp`: “Applications”, “Programs”, “Unknown application folder”.
- **Dependencies:** KIO slave/worker for app menu hierarchy.
- **Integration role:** Names and error text shown when browsing application entries through KIO-enabled file managers/tools.
- **Risks:** Low breadth but visible globally; stale translation can cause inconsistent naming between launcher/menu and file-browsing contexts.
- **Study notes:** Keep terminology aligned with current Plasma menu wording to avoid user confusion.

