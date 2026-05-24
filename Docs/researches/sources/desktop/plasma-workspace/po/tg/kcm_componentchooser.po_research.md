# Research: sources/desktop/plasma-workspace/po/tg/kcm_componentchooser.po

Source group: `group-013050-984232ee5fe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/tg/freespacenotifier.po`
- **Purpose:** Tajik localization for Plasma free-space notifier UI, settings, and warning messages.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`freespacenotifier.kcfg`); actions like “Open in Filelight/File Manager”, “Configure Warning…”.
- **Dependencies:** Plasma notifier module, KConfigXT (`.kcfg`), Qt UI (`.ui`), Filelight integration.
- **Integration role:** Supplies translated runtime strings for low-disk alerts and settings panel text.
- **Risks:** Many entries are `fuzzy` or empty `msgstr`; old translation date (2019) vs recent POT (2025) suggests incomplete modernization.
- **Study notes:** Verify placeholder ordering for `%1/%2/%3` partition warnings and confirm dual-threshold logic wording (“MiB and percentage”) is correctly conveyed.

## `sources/desktop/plasma-workspace/po/tg/kcm_autostart.po`
- **Purpose:** Tajik localization for Autostart KCM (apps/scripts/systemd units at login/logout).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (absolute URL/file/readability checks); unit states in `unit.cpp` (“Running”, “Failed”, etc.); QML actions for add/start/stop/remove/logs.
- **Dependencies:** systemd unit control, journal log reading, QML UI pages.
- **Integration role:** User-facing text for managing autostart entries and per-entry diagnostics.
- **Risks:** Numerous untranslated strings; accessibility/context (`msgctxt`) may be lost if untranslated.
- **Study notes:** Check terminology consistency for “Login Script”, “Pre-startup Scripts”, and systemd status labels.

## `sources/desktop/plasma-workspace/po/tg/kcm_colors.po`
- **Purpose:** Tajik localization for color scheme KCM plus color-scheme editor/CLI tooling.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`; editor tabs/options; `plasma-apply-colorscheme` CLI messages.
- **Dependencies:** KConfigXT, Qt Widgets + QML, KDE color scheme files (`*.colors`), command-line apply tool.
- **Integration role:** Covers both GUI and CLI feedback for installing/editing/applying schemes and accent color handling.
- **Risks:** Very large file with many new untranslated messages; potential mismatch in technical color terms and effect names.
- **Study notes:** Prioritize high-impact paths: install/apply failures, delete restrictions, and accent-source options (scheme/wallpaper/custom).

## `sources/desktop/plasma-workspace/po/tg/kcm_componentchooser.po`
- **Purpose:** Tajik localization for default application chooser KCM.
- **Important symbols/config:** Category choosers (browser, email, PDF, terminal, etc.); MIME compatibility warning/overlay actions (“Open All in %1”, “Force All…”).
- **Dependencies:** MIME association model, app metadata, QML overlay details UI.
- **Integration role:** Drives default-app assignment UX and mismatch diagnostics.
- **Risks:** Many empty translations; nuanced MIME warnings may confuse users if untranslated.
- **Study notes:** Validate wording around “does not advertise support” vs “force open anyway”.

## `sources/desktop/plasma-workspace/po/tg/kcm_cursortheme.po`
- **Purpose:** Tajik localization for pointer theme KCM and `plasma-apply-cursortheme` CLI.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeout settings; install/archive validation; theme overwrite prompts.
- **Dependencies:** cursor theme archives (`tar.gz/tar.bz2`), Plasma session behavior, launch-feedback QML.
- **Integration role:** Provides UI/CLI strings for pointer theme selection, installation, and launch animation settings.
- **Risks:** Mixed old/new terminology (“cursor” vs “pointer”), untranslated new entries, restart-required messaging clarity.
- **Study notes:** Check consistency of pointer-theme deletion constraints and size availability fallback text.

## `sources/desktop/plasma-workspace/po/tg/kcm_desktoptheme.po`
- **Purpose:** Tajik localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` key for current style; install/remove errors; filter modes (all/light/dark/color-scheme compatible).
- **Dependencies:** Plasma theme packages, QML management UI, `plasma-apply-desktoptheme`.
- **Integration role:** Text layer for selecting/installing/editing/removing Plasma styles.
- **Risks:** Several modern strings empty/fuzzy; tooltip restrictions (active/system-installed) may be untranslated.
- **Study notes:** Ensure distinction between “theme” and “Plasma style” remains consistent across UI and CLI.

## `sources/desktop/plasma-workspace/po/tg/kcm_fonts.po`
- **Purpose:** Tajik localization for font settings KCM (font roles, AA, hinting, DPI).
- **Important symbols/config:** font role keys (`font`, `fixed`, `smallestReadableFont`, etc.); AA subpixel/hinting enums; forced DPI on X11.
- **Dependencies:** fontconfig/X11 DPI behavior, QML controls/tooltips.
- **Integration role:** User guidance for typography rendering and scaling strategy.
- **Risks:** Heavy informational tooltips mostly untranslated; misinterpretation risk for DPI/subpixel settings.
- **Study notes:** Translate warning/help texts first (global scale guidance, minimum 4pt constraint, DPI caveats).

## `sources/desktop/plasma-workspace/po/tg/kcm_icons.po`
- **Purpose:** Tajik localization for icon theme KCM.
- **Important symbols/config:** current icon theme key (`Theme`), install/archive validation errors, deletion restrictions for active/system themes.
- **Dependencies:** icon theme archives, QML theme list UI.
- **Integration role:** Strings for install/get-new/remove icon theme workflows.
- **Risks:** Core operational messages untranslated; users may miss partial-install warning.
- **Study notes:** Focus on install failure diagnostics and deletion guardrail messages.

## `sources/desktop/plasma-workspace/po/tg/kcm_lookandfeel.po`
- **Purpose:** Tajik localization for Global Theme (Look and Feel) KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switching flags and idle interval; snapshot/save current theme flow.
- **Dependencies:** global theme packages, day/night scheduling, idle detection, CLI tool options.
- **Integration role:** Central text for whole-desktop appearance bundles and optional layout application.
- **Risks:** Many new 2026 strings empty; high UX risk due to destructive layout-apply warnings if untranslated.
- **Study notes:** Prioritize day/night auto-switch strings, “what will be applied” summaries, and delete confirmations.

## `sources/desktop/plasma-workspace/po/tg/kcm_notifications.po`
- **Purpose:** Tajik localization for notification settings KCM (system + app-specific behavior).
- **Important symbols/config:** Do Not Disturb toggles/auto rules, popup location/timeout, per-app event config, badges/history/progress options.
- **Dependencies:** Plasma notification widget presence, app/event notification sources, QML configuration pages.
- **Integration role:** Governs all user-visible notification policy text.
- **Risks:** Multiple fuzzy strings; untranslated warnings about non-Plasma providers could reduce diagnosability.
- **Study notes:** Check consistency of “Do Not Disturb” capitalization and critical/low-priority behavior descriptions.

## `sources/desktop/plasma-workspace/po/tg/kcm_style.po`
- **Purpose:** Tajik localization for application style KCM (Qt style + GTK style bridge + icon/toolbar text options).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label style keys; GTK theme archive validation.
- **Dependencies:** Qt style plugins, GTK theme management, QML settings popups.
- **Integration role:** Provides strings for cross-toolkit style coherence settings.
- **Risks:** Some operational errors untranslated; potential ambiguity between “style”, “theme”, and “toolbar label”.
- **Study notes:** Verify translated options map clearly to actual enum behavior (`None`, `Text only`, `Beside icons`, `Below icon`).

## `sources/desktop/plasma-workspace/po/tg/kcm_users.po`
- **Purpose:** Tajik localization for Users KCM (account management, avatars, passwords, fingerprints).
- **Important symbols/config:** fingerprint enrollment/error flows; user creation/deletion constraints; wallet-password follow-up dialog.
- **Dependencies:** user management backend, fingerprint device stack, KWallet, QML account editor.
- **Integration role:** Security-sensitive UI text for identity and authentication management.
- **Risks:** Many untranslated security/biometric messages; could hinder safe user decisions.
- **Study notes:** Prioritize translation of destructive actions, logged-in-user constraints, and fingerprint recovery prompts.

## `sources/desktop/plasma-workspace/po/tg/kcminit.po`
- **Purpose:** Tajik localization for `kcminit` startup initialization tool.
- **Important symbols/config:** startup module listing and target module argument messages.
- **Dependencies:** KCM initialization pipeline at session startup.
- **Integration role:** CLI/system-level diagnostics during control module init.
- **Risks:** Small file, low coverage risk; mostly stable legacy text.
- **Study notes:** Minimal follow-up needed; confirm terminology consistency for startup/init modules.

## `sources/desktop/plasma-workspace/po/tg/kfontinst.po`
- **Purpose:** Tajik localization for full font-management stack (installer, printer, viewer, KCM, KIO backend, Unicode preview).
- **Important symbols/config:** install scope (personal/system), group operations, enable/disable/move/delete flows, backend/daemon errors, preview modes, Unicode block/script labels.
- **Dependencies:** KIO `fonts:/`, fontconfig backend, privileged system daemon, Qt/KCM tools.
- **Integration role:** End-to-end font lifecycle UX and diagnostics.
- **Risks:** Very large surface with many untranslated strings; high risk for broken UX in error paths and admin-auth flows.
- **Study notes:** Triage by user impact: install/delete/auth errors first, then group management, then preview metadata/unicode labels.

## `sources/desktop/plasma-workspace/po/tg/kio_applications.po`
- **Purpose:** Tajik localization for KIO `applications:/` virtual directory.
- **Important symbols/config:** root labels (“Applications”, “Programs”) and unknown-folder error.
- **Dependencies:** KIO slave for application entries.
- **Integration role:** Provides display names/errors when browsing app launcher hierarchy as a filesystem.
- **Risks:** Low complexity; mostly complete.
- **Study notes:** Verify “Unknown application folder” wording aligns with other KIO error style.

## `sources/desktop/plasma-workspace/po/tg/kio_desktop.po`
- **Purpose:** Tajik localization for KIO desktop virtual folder label.
- **Important symbols/config:** single key string “Desktop Folder”.
- **Dependencies:** `desktop:/` KIO integration.
- **Integration role:** Naming of virtual desktop location in file dialogs/browsers.
- **Risks:** Minimal.
- **Study notes:** No major follow-up beyond consistency with other folder naming conventions.

