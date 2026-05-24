# Research: sources/desktop/plasma-workspace/po/pt/kcm_componentchooser.po

Source group: `group-012940-0cd6531962a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/pt/freespacenotifier.po`
- Purpose: Portuguese localization for the free-space warning module and its settings UI.
- Important symbols/configuration: `minimumSpace` (MiB), `minimumSpacePercentage` (%), `enableNotification`; warning text indicates both MiB and percentage thresholds are used.
- Dependencies: Strings map to `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and `.ui` resources; integrates with Filelight and file manager actions.
- Integration role: Localizes runtime alerts for root/home/partition low-space notifications and KCM “General” page.
- Risks/study notes: Multiple `#, fuzzy` and empty `msgstr` entries indicate incomplete/outdated PT translation for newer wording and percentage-based logic.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_autostart.po`
- Purpose: PT localization for Autostart KCM (apps/scripts/systemd units at login/logout/pre-startup).
- Important symbols/configuration: Validation errors in `autostartmodel.cpp` (absolute URL, exists, file, readable); UI actions for add/remove/start/stop/log refresh.
- Dependencies: QML UI (`ui/main.qml`, `ui/entry.qml`) plus backend `unit.cpp` (systemd status/journal/log retrieval).
- Integration role: Bridges desktop autostart configuration with script executability checks and per-unit status/logs.
- Risks/study notes: Many untranslated/fuzzy entries in newer systemd-centric UI text; potential mixed-language UX.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_colors.po`
- Purpose: PT localization for color scheme KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- Important symbols/configuration: `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; install/import/delete/edit flows.
- Dependencies: C++ (`colors.cpp`, editor files, CLI), `.kcfg`, `.ui`, and QML (`ui/main.qml`, `ui/AccentColorUI.qml`).
- Integration role: Covers both interactive KCM and command-line theme/accent application, including preview/editor terminology.
- Risks/study notes: Large surface area with several fuzzy/untranslated new strings (filters, delete tooltips, accent options), increasing regression risk in localized settings discoverability.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_componentchooser.po`
- Purpose: PT localization for default-application chooser across categories (browser, email, calendar, phone, media, docs, utilities, map).
- Important symbols/configuration: Component-specific selector prompts; MIME compatibility/details overlay with “open all” and force-association actions.
- Dependencies: Component chooser C++ classes and QML overlay/main UI.
- Integration role: Localizes app-default assignment and MIME mismatch warnings for safer default-app changes.
- Risks/study notes: Fuzzy/new strings around calendar/phone labels and MIME details may cause terminology inconsistency.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_cursortheme.po`
- Purpose: PT localization for pointer theme KCM and pointer-related CLI/tooling.
- Important symbols/configuration: `cursorTheme`/`cursorSize` entries now worded as pointer theme/size; launch feedback settings (pointer/task-manager animation/timeouts).
- Dependencies: KCM backend (`kcmcursortheme.cpp`), CLI (`plasma-apply-cursortheme.cpp`), QML pages, `.kcfg`.
- Integration role: Localizes install/overwrite/remove/apply flows and runtime restart requirements.
- Risks/study notes: Ongoing “cursor” → “pointer” migration leaves many fuzzy strings; potential mixed terminology in UI/docs.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_desktoptheme.po`
- Purpose: PT localization for Plasma Style (desktop theme) KCM and apply CLI.
- Important symbols/configuration: Current style key (`desktopthemesettings.kcfg`), theme filtering (all/light/dark/color-scheme compatible), install/remove/edit actions.
- Dependencies: `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, `ui/main.qml`.
- Integration role: Localizes both GUI and command-line theme switching/reporting.
- Risks/study notes: Fuzzy/new tooltip strings around deletion constraints likely incomplete.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_feedback.po`
- Purpose: PT localization for Plasma user-feedback/privacy KCM.
- Important symbols/configuration: Central-disable notice, anonymity explanation, “read privacy policy”, data-preview labels.
- Dependencies: QML-only surface (`ui/main.qml`) tied to telemetry backend.
- Integration role: Presents privacy posture and feedback level messaging to users.
- Risks/study notes: One major explanatory paragraph marked fuzzy; privacy wording drift is a sensitive localization risk.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_fonts.po`
- Purpose: PT localization for system font configuration KCM.
- Important symbols/configuration: Font role keys (general/fixed/small/toolbar/menu/title), anti-aliasing/subpixel/hinting options, force DPI on X11.
- Dependencies: `.kcfg`, `kxftconfig.cpp` enum labels, QML UI and warnings (global scale guidance, display-font cautions).
- Integration role: Localizes typography rendering controls and safety/usability warnings.
- Risks/study notes: New warnings and labels include untranslated/fuzzy entries; could weaken guidance around extreme sizes and display fonts.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_icons.po`
- Purpose: PT localization for icon-theme KCM.
- Important symbols/configuration: Current icon theme key, install/get-new/remove/open-theme actions, system-theme deletion constraints.
- Dependencies: `main.cpp`, `iconssettingsbase.kcfg`, QML UI.
- Integration role: User-facing theme management feedback during archive validation/install.
- Risks/study notes: Some newer tooltip/action strings remain fuzzy/untranslated.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_lookandfeel.po`
- Purpose: PT localization for Global Theme KCM and `lnftool`.
- Important symbols/configuration: `lookAndFeelPackage`, alternate light/dark packages, automatic day/night and idle-delay switching.
- Dependencies: `lookandfeelsettings.kcfg`, `tool/lnftool.cpp`, multiple QML dialogs/pages (selector, snapshot, deletion, options).
- Integration role: Central orchestrator text for applying global bundles (appearance + layout) and optional partial application.
- Risks/study notes: Many brand-new features (day/night switching, save current theme, screenshot preview) have empty/fuzzy translations.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_nightlight.po`
- Purpose: PT localization for Night Light (blue-light filter) KCM.
- Important symbols/configuration: Switching modes (always off/on/sunrise-sunset), day/night temperature sliders (`%1 K`), transition status sentences.
- Dependencies: QML pages (`ui/main.qml`, `ui/DayNightView.qml`).
- Integration role: Localizes schedule and temperature controls for eye-comfort feature.
- Risks/study notes: Terminology transition from “night color” to “night light” shows fuzzy/obsolete entries; consistency risk in user comprehension.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_notifications.po`
- Purpose: PT localization for Notifications KCM (global and app-specific).
- Important symbols/configuration: Do Not Disturb automation conditions, critical/low-priority visibility rules, popup location/timeout indicator, per-event sound selection.
- Dependencies: C++ (`kcm.cpp`, `sourcesmodel.cpp`) plus multiple QML config pages.
- Integration role: Localizes controls for notification routing, history, badges, and event-level overrides.
- Risks/study notes: Several recently added labels/tooltips are fuzzy/untranslated; mixed phrasing may affect policy clarity.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_regionandlang.po`
- Purpose: PT localization for region/language KCM, locale generation, and format customization.
- Important symbols/configuration: Locale categories (language/numbers/time/currency/measurements/paper/address/name/phone/data sizes), binary dialect modes (IEC/JEDEC/SI), default inheritance labels.
- Dependencies: Backend models/utilities (`binarydialectmodel`, `localelistmodel`, `localegeneratorubuntu`, helper using `localectl`/`locale-gen`) and QML UI.
- Integration role: Localizes both user-facing format selection and operational messages during package/locale generation.
- Risks/study notes: Complex distro-specific error paths and newer data-size options include untranslated strings; high chance of confusing failure reporting.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_style.po`
- Purpose: PT localization for application style KCM (Qt styles + GTK theme integration).
- Important symbols/configuration: `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label policies (main/secondary).
- Dependencies: C++ style backend (`kcmstyle.cpp`, `gtkpage.cpp`), preview UI, QML settings pages.
- Integration role: Localizes visual-style selection, style-specific config dialogs, and GTK theme import.
- Risks/study notes: Some updated strings are fuzzy; potential mismatch between old and new action wording.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcm_users.po`
- Purpose: PT localization for user-account KCM (account details, password, avatar, fingerprint).
- Important symbols/configuration: Fingerprint enrollment feedback/error matrix, account type switching constraints, delete-user safeguards (self/logged-in cases), KWallet password follow-up.
- Dependencies: C++ models (`fingerprintmodel`, `user`, `usermodel`) and extensive QML workflow pages.
- Integration role: High-impact admin UI text for identity/security operations.
- Risks/study notes: New safety/tooltip strings include untranslated/fuzzy entries; this area is sensitive to ambiguity due to irreversible actions.

## FILE: `sources/desktop/plasma-workspace/po/pt/kcminit.po`
- Purpose: PT localization for `KCMInit` startup initialization tool.
- Important symbols/configuration: CLI options to list startup modules and run a specified configuration module.
- Dependencies: `main.cpp` for command-line tool only.
- Integration role: Localizes diagnostics/help text for boot-time control-module initialization.
- Risks/study notes: Translation is old (2008 revision), likely lagging modern terminology/style.

## FILE: `sources/desktop/plasma-workspace/po/pt/kfontinst.po`
- Purpose: PT localization for full font management stack (installer, printer, viewer, KCM, KIO backend, preview library).
- Important symbols/configuration: Install scope (personal/system), enable/disable/move/delete fonts, group management, duplicate scan, print samples, unicode/script preview modes, backend error taxonomy.
- Dependencies: Broad cross-component set: apps (`Installer/Printer/Viewer`), KCM (`KCmFontInst`, `FontList`, `GroupList`, `JobRunner`), KIO fonts slave, lib/fontconfig helpers, viewpart preview.
- Integration role: Central localization surface for nearly all font lifecycle operations and failure handling.
- Risks/study notes: Very large and legacy-heavy PO with many historical strings; consistency and maintenance burden is high.

## FILE: `sources/desktop/plasma-workspace/po/pt/kio_applications.po`
- Purpose: PT localization for `applications:/` KIO worker.
- Important symbols/configuration: Root labels (“Applications”, “Programs”) and unknown-folder error.
- Dependencies: `kio_applications.cpp`.
- Integration role: Provides localized virtual filesystem labels/errors for application entries.
- Risks/study notes: Small/old file; low complexity but revision age suggests potential staleness.

## FILE: `sources/desktop/plasma-workspace/po/pt/kio_desktop.po`
- Purpose: PT localization for `desktop:/` KIO worker.
- Important symbols/configuration: “Desktop Folder” label.
- Dependencies: `kio_desktop.cpp`.
- Integration role: Localized naming for desktop virtual folder endpoint.
- Risks/study notes: Minimal surface; low risk aside from age-related staleness.

