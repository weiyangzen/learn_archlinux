# Research: sources/desktop/plasma-workspace/po/gu/kcm_componentchooser.po

Source group: `group-012815-ec68606c5fc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/gu/freespacenotifier.po`
- **Purpose:** Gujarati localization for Plasma low-disk-space notifier UI, notifications, and settings text.
- **Important symbols/config:** References `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`freespacenotifier.kcfg`), plus actions like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier_prefs_base.ui`, KDE i18n (`kde-format`), plural rule `nplurals=2`.
- **Integration role:** Supplies runtime strings for warning notifications and KCM/preferences widgets.
- **Risks:** Many untranslated `msgstr ""` and `#, fuzzy` entries; old PO revision date (2010) vs modern POT (2025) suggests mixed Gujarati/English UI and potential wording drift.
- **Study notes:** Check placeholder fidelity (`%1/%2/%3`, `%`) and verify old obsolete messages are no longer used.

## FILE: `sources/desktop/plasma-workspace/po/gu/kcm_autostart.po`
- **Purpose:** Gujarati localization for Autostart KCM (apps/scripts/systemd unit status, logs, add/remove/start/stop flows).
- **Important symbols/config:** Strings mapped to `autostartmodel.cpp`, `unit.cpp`, `ui/main.qml`, `ui/entry.qml`; includes categories (Applications/Login/Pre-startup/Logout scripts).
- **Dependencies:** QML front-end, systemd unit status reporting, journal/log loading paths.
- **Integration role:** User-facing text for managing login/logout scripts and autostart services in System Settings.
- **Risks:** Heavy untranslated/fuzzy coverage, especially new systemd/log-related strings; status/action ambiguity if untranslated.
- **Study notes:** Prioritize translation of control actions (`Start/Stop/Refresh/Remove`) and warnings about executable scripts.

## FILE: `sources/desktop/plasma-workspace/po/gu/kcm_colors.po`
- **Purpose:** Localization for Color Scheme KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI messages.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; editor tabs/options (`Options`, `Colors`, `Disabled`, effects/tint/contrast controls).
- **Dependencies:** C++ KCM/editor code, Qt Designer `.ui` files, QML UI, CLI tool option/error text.
- **Integration role:** Drives localized UX for selecting/editing/installing/deleting schemes and applying accent colors.
- **Risks:** Very large surface area with many fuzzy/untranslated strings; high chance of inconsistent terminology across editor/QML/CLI; old translation base.
- **Study notes:** Validate specialized terms (accent, tint, contrast, inactive/disabled) and confirm tooltip clarity for derived colors/backgrounds.

## FILE: `sources/desktop/plasma-workspace/po/gu/kcm_componentchooser.po`
- **Purpose:** Localization for default-app chooser KCM (browser, mail, calendar, PDF, terminal, media, map, etc.).
- **Important symbols/config:** Component chooser backends (`componentchooser*.cpp`) and QML (`ComponentOverlay.qml`, `main.qml`) including MIME-type compatibility warnings.
- **Dependencies:** Application model resolution, MIME association management, category-based UI.
- **Integration role:** User-visible strings for setting system default handlers and handling mismatched MIME support.
- **Risks:** New warning/detail flows mostly untranslated; could reduce confidence when forcing associations.
- **Study notes:** Ensure accurate translation of “default”, “force open”, and MIME warning semantics.

## FILE: `sources/desktop/plasma-workspace/po/gu/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM and `plasma-apply-cursortheme` CLI.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback settings (`cursorTimeout`, `taskbarTimeout`), install/remove/open-theme actions.
- **Dependencies:** Theme archive handling, XCursor size availability, session restart messaging, QML launch feedback dialog.
- **Integration role:** Localized management of cursor themes, sizes, and launch animations.
- **Risks:** Terminology confusion (“icon theme archive” wording in cursor context), many untranslated strings, restart requirement messages may remain English.
- **Study notes:** Verify consistency between “pointer theme/cursor theme” and review pluralized second(s) strings.

## FILE: `sources/desktop/plasma-workspace/po/gu/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` key `name` (current Plasma Style), QML filters (all/light/dark/color-scheme-compatible), install/get/edit/remove actions.
- **Dependencies:** Theme package install/remove flow, CLI theme listing and apply path.
- **Integration role:** Localized control of Plasma style selection and lifecycle operations.
- **Risks:** Significant untranslated strings and fuzzy labels; deletion/tooltips may be inconsistent in Gujarati.
- **Study notes:** Ensure “Plasma Style” vs “Theme” wording is uniform across KCM and CLI output.

## FILE: `sources/desktop/plasma-workspace/po/gu/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font role selection, antialiasing, subpixel rendering, hinting, DPI).
- **Important symbols/config:** `forceFontDPI` (X11), font role keys (`font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`), UI warnings about display fonts/global scale.
- **Dependencies:** `kxftconfig.cpp` enumerations (subpixel/hinting modes), QML settings pages/tooltips.
- **Integration role:** Provides instructional and warning text for rendering-quality and scaling decisions.
- **Risks:** Technical tooltip strings are long and many untranslated; user guidance may degrade; old Gujarati terms may not match current Plasma wording.
- **Study notes:** High-value to validate antialiasing/hinting/subpixel translations for correctness and readability.

## FILE: `sources/desktop/plasma-workspace/po/gu/kcm_icons.po`
- **Purpose:** Localization for Icons KCM (icon theme install/get/remove/open).
- **Important symbols/config:** `iconssettingsbase.kcfg` key `Theme`, install progress/status strings in `main.cpp`, QML removal guard tooltips.
- **Dependencies:** Theme archive validation and installation backend.
- **Integration role:** Localizes icon theme management UI and progress messaging.
- **Risks:** Core actions partially untranslated; mixed old/new ellipsis styles; potential UX inconsistency in destructive actions.
- **Study notes:** Confirm archive/error strings and deletion constraints are translated before release.

## FILE: `sources/desktop/plasma-workspace/po/gu/kcm_style.po`
- **Purpose:** Localization for Application Style KCM, including GNOME/GTK style integration and icon/toolbar effect settings.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, `toolButtonStyle`, `toolButtonStyleOtherToolbars`; QML pages for GTK theme selection/install/preview.
- **Dependencies:** Qt style plugins, GTK theme archive handling, toolbar label mode enums.
- **Integration role:** User-facing style and cross-toolkit appearance configuration text.
- **Risks:** Many untranslated modern strings; possible confusion around “main vs secondary toolbar label” options.
- **Study notes:** Check short enum labels (“None”, “Text only”, “Beside icons”, “Below icon”) for consistent UI tone.

## FILE: `sources/desktop/plasma-workspace/po/gu/kcminit.po`
- **Purpose:** Localization for `kcminit` startup utility CLI/help text.
- **Important symbols/config:** Options for listing startup modules and selecting configuration module to run.
- **Dependencies:** `main.cpp` CLI metadata and translator tags.
- **Integration role:** Affects command help/output rather than rich GUI.
- **Risks:** Small file but mostly legacy translation; low surface area.
- **Study notes:** Minimal maintenance burden; ensure option descriptions remain synchronized with current CLI behavior.

## FILE: `sources/desktop/plasma-workspace/po/gu/kfontinst.po`
- **Purpose:** Very large Gujarati localization for KDE Font Installer/Manager stack (installer, printer, viewer, KCM, KIO backend, preview engine).
- **Important symbols/config:** Major modules include `Installer.cpp`, `Printer.cpp`, `Viewer.cpp`, `KCmFontInst.cpp`, `FontList.cpp`, `GroupList.cpp`, `JobRunner.cpp`, `KioFonts.cpp`, plus Unicode block/script labels and font metadata constants.
- **Dependencies:** KIO `fonts:/` backend, fontconfig/Fc engine, system daemon/backend, auth flow, UI dialogs for move/enable/disable/delete/export/duplicates.
- **Integration role:** Central translation layer across font management workflows, batch jobs, error handling, and preview tooling.
- **Risks:** Very broad and old translation base with many newer untranslated/fuzzy entries; high regression risk in confirmation/error messages and backend diagnostics.
- **Study notes:** Prioritize operational strings (install/move/delete/enable/disable errors), then cleanup consistency of ellipsis/terminology across apps/KCM/backend.

## FILE: `sources/desktop/plasma-workspace/po/gu/kio_applications.po`
- **Purpose:** Localization for KIO `applications:/` virtual directory labels/errors.
- **Important symbols/config:** “Applications/Programs”, unknown application folder error.
- **Dependencies:** `kio_applications.cpp` KIO slave behavior.
- **Integration role:** Affects folder naming and error text in file managers and URL handlers for applications view.
- **Risks:** Low complexity, but incorrect translation impacts discoverability/navigation wording.
- **Study notes:** Small file; easy candidate for complete translation and consistency pass.

