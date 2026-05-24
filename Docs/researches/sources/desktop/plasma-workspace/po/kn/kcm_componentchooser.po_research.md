# Research: sources/desktop/plasma-workspace/po/kn/kcm_componentchooser.po

Source group: `group-012881-05cca6952570`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/kn/freespacenotifier.po`
- **Purpose:** Kannada localization for Plasma’s low-disk-space notifier UI, settings, and notification text.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (from `.kcfg`); actions like “Open in Filelight/File Manager”, “Configure Warning…”, and partition-specific warning templates with `%1/%2/%3`.
- **Dependencies:** Tied to `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier.kcfg`, and `freespacenotifier_prefs_base.ui`.
- **Integration role:** Provides user-facing strings for threshold-based disk warning flow and settings page.
- **Risks:** Multiple empty/fuzzy translations; format placeholders and percentage text must stay exact; older Kannada phrasing may not reflect newer UX wording.
- **Study notes:** Verify plural/percentage wording consistency and ensure root/home/partition variants remain semantically distinct.

## `sources/desktop/plasma-workspace/po/kn/kcm_autostart.po`
- **Purpose:** Kannada translations for the Session Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** File validation errors (`absolute url`, `exists`, `readable`), unit state labels (`Running`, `Starting`, `Failed`), UI actions (`Add New`, login/logout scripts, logs refresh).
- **Dependencies:** `autostartmodel.cpp`, `unit.cpp`, QML UI (`ui/main.qml`, `ui/entry.qml`), systemd/journal integration strings.
- **Integration role:** Localizes autostart management, including status introspection and script onboarding.
- **Risks:** Many untranslated entries; status/action labels are high-visibility; accessibility/`msgctxt` distinctions must not collapse.
- **Study notes:** Prioritize translation of runtime states and actionable buttons first (highest UX impact).

## `sources/desktop/plasma-workspace/po/kn/kcm_colors.po`
- **Purpose:** Kannada localization for Color Scheme KCM, scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; import/install/remove scheme flows; CLI success/failure messages.
- **Dependencies:** `colors.cpp`, editor sources/UI (`scmeditor*`, `preview.ui`, `setpreview.ui`), QML (`ui/main.qml`, `AccentColorUI.qml`), CLI tool.
- **Integration role:** Covers both interactive theme editing and scriptable color-scheme application.
- **Risks:** Very large surface with many fuzzy/empty strings; terminology consistency (accent/link/visited/disabled) is easy to drift; short preview tokens (`a`, `i`, `+`, `!`) are context-sensitive.
- **Study notes:** Keep glossary for color roles and effects; validate placeholder-bearing CLI strings carefully.

## `sources/desktop/plasma-workspace/po/kn/kcm_componentchooser.po`
- **Purpose:** Kannada strings for selecting default apps by category (browser, mail, terminal, media, map, etc.).
- **Important symbols/config:** Component chooser prompts (`Select default ...`), MIME support warning overlay, “Open All in %1” / “Force All to Open in %1”.
- **Dependencies:** component chooser C++ modules and QML overlay/main UI.
- **Integration role:** Localizes default-app selection and MIME compatibility diagnostics.
- **Risks:** Many newly added strings untranslated; `%1/%2` MIME/app interpolation must remain precise.
- **Study notes:** Preserve distinction between “can open” vs “does not advertise support”.

## `sources/desktop/plasma-workspace/po/kn/kcm_cursortheme.po`
- **Purpose:** Kannada localization for pointer theme KCM, launch feedback dialog, and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch-feedback timeout settings, install/remove theme messages, restart-session notice.
- **Dependencies:** `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, QML (`Delegate.qml`, `LaunchFeedbackDialog.qml`, `main.qml`), `xcursortheme.cpp`.
- **Integration role:** Bridges UI configuration and command-line pointer theme application.
- **Risks:** “icon theme archive” wording appears in cursor context and may confuse; untranslated plural/time strings; restart requirement message must be clear.
- **Study notes:** Normalize terminology around pointer/cursor/theme/archive.

## `sources/desktop/plasma-workspace/po/kn/kcm_desktoptheme.po`
- **Purpose:** Kannada localization for Plasma Style (desktop theme) management UI and CLI.
- **Important symbols/config:** Current style setting (`name`), install/download/remove messages, filters (`All/Light/Dark/Color scheme compatible`), “Follows color scheme”.
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, `ui/main.qml`.
- **Integration role:** User-facing theme lifecycle management for Plasma shell visuals.
- **Risks:** Many fuzzy/empty strings; confusion risk between “theme” and “style” naming transitions.
- **Study notes:** Keep wording aligned with modern Plasma “Style” terminology.

## `sources/desktop/plasma-workspace/po/kn/kcm_fonts.po`
- **Purpose:** Kannada localization for system font settings KCM (font families + rendering/hinting/DPI).
- **Important symbols/config:** `forceFontDPI` (X11), font role entries (general/fixed/small/toolbar/menu/window title), anti-aliasing range, sub-pixel rendering, hinting modes.
- **Dependencies:** `kxftconfig.cpp`, `fontsaasettingsbase.kcfg`, `fontssettings.kcfg`, QML UI.
- **Integration role:** Exposes typographic and rendering controls to end users.
- **Risks:** Technical rendering terms are easy to mistranslate; warnings about “Display” fonts and minimum size constraints are currently mostly untranslated.
- **Study notes:** Validate Kannada clarity for anti-aliasing/subpixel/hinting tooltips, since these guide non-expert decisions.

## `sources/desktop/plasma-workspace/po/kn/kcm_icons.po`
- **Purpose:** Kannada localization for icon theme selection/install/remove UI.
- **Important symbols/config:** Current icon theme key (`Theme`), install-from-file/get-new/open theme, install progress/status and failure diagnostics.
- **Dependencies:** `main.cpp`, `iconssettingsbase.kcfg`, QML main page.
- **Integration role:** Supports icon theme lifecycle actions in System Settings.
- **Risks:** Some critical messages translated, but many new UI strings remain fuzzy/empty; deletion constraints (active/system themes) must be clear.
- **Study notes:** Check consistency of “theme installed successfully” phrasing across theme-related modules.

## `sources/desktop/plasma-workspace/po/kn/kcm_style.po`
- **Purpose:** Kannada strings for application widget style KCM, toolbar/icon behavior, and GTK style integration.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label policies; GTK theme archive handling.
- **Dependencies:** `kcmstyle.cpp`, `gtkpage.cpp`, `stylesettings.kcfg`, QML (`main.qml`, `GtkStylePage.qml`, `EffectSettingsPopup.qml`), preview UI.
- **Integration role:** Localizes Qt style selection and cross-toolkit (GTK) theme management entry points.
- **Risks:** Configuration dialog failure string exists; many modern labels untranslated; text-position options must remain semantically distinct.
- **Study notes:** Ensure toolbar label variants (“None/Text only/Beside/Below”) map cleanly in Kannada.

## `sources/desktop/plasma-workspace/po/kn/kcminit.po`
- **Purpose:** Kannada localization for `kcminit` startup utility CLI descriptions.
- **Important symbols/config:** App description, startup module listing option, “configuration module to run”.
- **Dependencies:** `main.cpp` for command-line help and metadata.
- **Integration role:** Minimal but important for localized CLI/help output during session initialization tooling.
- **Risks:** Small file, low complexity; mostly stable.
- **Study notes:** Verify wording keeps startup-init vs general init distinction.

## `sources/desktop/plasma-workspace/po/kn/kfontinst.po`
- **Purpose:** Large Kannada localization set for KDE Font Management stack (installer, viewer, printer, KCM, KIO backend, font engine metadata).
- **Important symbols/config:** Personal vs system install choice; group management; enable/disable/move/delete operations; duplicate scan; backend/job-runner errors; Unicode block/script labels; preview modes.
- **Dependencies:** `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/Fc*`, `viewpart/*`.
- **Integration role:** End-to-end localized UX for font lifecycle, preview/printing, and backend error reporting.
- **Risks:** Highest translation complexity in this group: plural forms, HTML-rich prompts, many technical strings, many legacy strings; operational safety prompts must remain unambiguous.
- **Study notes:** Prioritize action confirmations and backend error mapping first; then consistency pass for typography taxonomy (weight/width/slant terms).

## `sources/desktop/plasma-workspace/po/kn/kio_applications.po`
- **Purpose:** Kannada localization for `applications:/` KIO virtual folder labels/errors.
- **Important symbols/config:** Root labels (“Applications”, “Programs”), unknown folder error.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Localizes app-browser virtual filesystem entries used by file managers/launchers.
- **Risks:** Very small scope; one fuzzy error string.
- **Study notes:** Confirm terminology aligns with broader KDE Kannada wording for applications/programs.

