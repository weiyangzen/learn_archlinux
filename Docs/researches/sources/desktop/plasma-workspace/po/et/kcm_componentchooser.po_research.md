# Research: sources/desktop/plasma-workspace/po/et/kcm_componentchooser.po

Source group: `group-012791-a6e5828f0290`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/et/freespacenotifier.po`
- **Purpose:** Estonian localization for the low-disk-space notifier and its settings UI.
- **Important symbols/configuration:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`freespacenotifier.kcfg`); actions like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, prefs UI (`freespacenotifier_prefs_base.ui`), KDE i18n formatting (`kde-format`).
- **Integration role:** Provides user-visible warnings for root/home/partition free-space thresholds and settings labels in System Settings.
- **Risks:** Multiple `#, fuzzy` entries and empty translations (`%`, long explanatory sentence) indicate potentially stale/incomplete Estonian text; old PO revision (2020) vs recent POT.
- **Study notes:** Verify plural/placeholder ordering for `%1/%2/%3` in warning messages; confirm dual-threshold logic wording (“MiB and percentage”) matches runtime behavior.

### `sources/desktop/plasma-workspace/po/et/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units) in Estonian.
- **Important symbols/configuration:** Validation errors from `autostartmodel.cpp` (absolute URL, exists, readable, file type), unit states in `unit.cpp` (“Running”, “Starting”, etc.), add-menu actions in `ui/main.qml`.
- **Dependencies:** QML UI (`ui/main.qml`, `ui/entry.qml`), systemd/journal integration (`unit.cpp`), KCM backend model.
- **Integration role:** Supports configuring login/logout/pre-start scripts and controlling/viewing systemd-backed autostart entries.
- **Risks:** Many untranslated strings and `fuzzy` markers reduce UX quality; potential ambiguity around “Start/Stop” state language in Estonian.
- **Study notes:** Prioritize translating systemd status/log messages and accessibility context strings (`@label`, `@action`) since they affect both usability and a11y.

### `sources/desktop/plasma-workspace/po/et/kcm_colors.po`
- **Purpose:** Localization for color scheme management/editor and color-scheme CLI helpers.
- **Important symbols/configuration:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; CLI messages from `plasma-apply-colorscheme.cpp`; extensive editor UI terms (`scmeditor*`, previews/effects/options).
- **Dependencies:** KCM UI/QML, color scheme editor dialogs/UI, KConfig (`colorssettings.kcfg`), CLI tool.
- **Integration role:** Drives color scheme selection, accent policy, import/install/remove flow, and applies scheme/accent to current Plasma session.
- **Risks:** Very large surface area with mixed old/new strings; multiple fuzzy/untranslated entries can create inconsistent terminology (“accent”, “header”, warnings).
- **Study notes:** Standardize vocabulary for “accent”, “tint”, “contrast”, and ensure `%1` placeholders in CLI errors/success output remain intact.

### `sources/desktop/plasma-workspace/po/et/kcm_componentchooser.po`
- **Purpose:** Localization for default application/component chooser.
- **Important symbols/configuration:** Component selectors (browser, email, calendar, file manager, terminal, media, map, archive, PDF, dialer), MIME support overlay actions (“Open All in %1”, “Force All…”).
- **Dependencies:** Backend chooser components (`componentchooser*.cpp`) plus QML pages/overlay.
- **Integration role:** Lets users set default handlers and inspect MIME compatibility gaps per app.
- **Risks:** Many new strings empty/fuzzy; manual-config and MIME warning messages may be unclear or untranslated.
- **Study notes:** Verify consistency between category labels (“Internet”, “Documents”, etc.) and field labels (`%1:` patterns removed in new UI).

### `sources/desktop/plasma-workspace/po/et/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme selection/install and launch-feedback settings.
- **Important symbols/configuration:** `cursorTheme`, `cursorSize` (renamed conceptually to pointer), install/overwrite/remove flows, `plasma-apply-cursortheme` CLI messages, launch feedback options/timeouts.
- **Dependencies:** KCM backend (`kcmcursortheme.cpp`), QML UI, xcursor theme metadata (`xcursortheme.cpp`), launch feedback kcfg.
- **Integration role:** Controls pointer visuals and some app-launch animation behavior in Plasma.
- **Risks:** Terminology migration (“cursor” → “pointer”) is partial; fuzzy entries can produce inconsistent phrasing in one screen.
- **Study notes:** Audit all old “cursor” translations and align with new UI naming while preserving technical correctness.

### `sources/desktop/plasma-workspace/po/et/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/configuration:** `desktopthemesettings.kcfg` key `name`; install/remove errors; filters (all/light/dark/color-scheme-compatible).
- **Dependencies:** KCM backend (`kcm.cpp`), `plasma-apply-desktoptheme.cpp`, QML main page.
- **Integration role:** Handles Plasma style listing, installation, activation, and deletion constraints.
- **Risks:** Several modern UI strings are untranslated/fuzzy; user-facing failure messages may be uneven.
- **Study notes:** Check theme deletion tooltip triad (active/system-installed/not-delete) for precise and consistent wording.

### `sources/desktop/plasma-workspace/po/et/kcm_feedback.po`
- **Purpose:** Localization for Plasma user-feedback privacy/telemetry settings.
- **Important symbols/configuration:** Central-disable warning, privacy explanation text, “Read more…” link label, data preview text.
- **Dependencies:** QML-only KCM UI (`ui/main.qml`), KDE user feedback subsystem.
- **Integration role:** Communicates consent model and transparency of sent data.
- **Risks:** Intro text changed; previous policy-link sentence moved/trimmed; fuzzy status suggests possible message drift.
- **Study notes:** Validate line-break semantics (`<nl/>`) and policy wording tone for legal/privacy clarity.

### `sources/desktop/plasma-workspace/po/et/kcm_fonts.po`
- **Purpose:** Localization for system font configuration, AA/subpixel/hinting, and DPI handling.
- **Important symbols/configuration:** font roles in `fontssettings.kcfg`; `forceFontDPI` in `fontsaasettingsbase.kcfg`; subpixel and hinting enums from `kxftconfig.cpp`; global-scale guidance in QML.
- **Dependencies:** QML UI plus font rendering backend/X11-specific DPI logic.
- **Integration role:** Central typography tuning for Plasma and Qt apps.
- **Risks:** Tooltip texts are long and technical; fuzzy/new strings can degrade clarity, especially around “Display” fonts and DPI caveats.
- **Study notes:** Ensure translation preserves distinction between scaling UI globally vs forcing DPI; keep option semantics precise.

### `sources/desktop/plasma-workspace/po/et/kcm_icons.po`
- **Purpose:** Localization for icon theme management.
- **Important symbols/configuration:** current icon theme key (`iconssettingsbase.kcfg`), archive install progress/status, remove constraints tooltips.
- **Dependencies:** Backend installer (`main.cpp`), QML UI.
- **Integration role:** Manages icon theme discovery, install, activation, and deletion restrictions.
- **Risks:** Some updated ellipsis-style labels are fuzzy; progress strings changed (“Installing …”).
- **Study notes:** Recheck archive error messages and partial-install warning wording for user actionability.

### `sources/desktop/plasma-workspace/po/et/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme selection/application, day/night auto-switching, and snapshot/export-like creation.
- **Important symbols/configuration:** `lookAndFeelPackage`, `defaultLightLookAndFeel`, `defaultDarkLookAndFeel`, `automaticLookAndFeel*`; `lnftool` CLI options (`--apply`, `--resetLayout`, list).
- **Dependencies:** KCM QML pages (`DayNightLookAndFeel`, `StaticLookAndFeel`, `MoreOptions`, snapshot dialog) and CLI tool.
- **Integration role:** Orchestrates coordinated theme application across colors/icons/fonts/plasma style/layout.
- **Risks:** Broad settings impact (layout reset warning); many untranslated modern strings in dialogs/options.
- **Study notes:** Prioritize translating destructive-action confirmations and apply-scope descriptions to reduce misconfiguration risk.

### `sources/desktop/plasma-workspace/po/et/kcm_nightlight.po`
- **Purpose:** Localization for Night Light / blue-light filter scheduling and temperature controls.
- **Important symbols/configuration:** switching modes (“Always off/on”, “Sunrise and sunset”), day/night temperature sliders (`%1 K`), transition status sentences.
- **Dependencies:** QML UI (`main.qml`, `DayNightView.qml`) and Night Color backend.
- **Integration role:** User-facing control of circadian color temperature behavior.
- **Risks:** Fuzzy rewrites from old “Night Color” wording to “blue light filter” terminology; possible semantic mismatch in transition messages.
- **Study notes:** Verify time-sentence directionality (“to night time” vs “to day time”) and user expectations around mode naming.

### `sources/desktop/plasma-workspace/po/et/kcm_notifications.po`
- **Purpose:** Localization for notification settings (global + per-application/event).
- **Important symbols/configuration:** Do Not Disturb auto triggers (mirroring, screen sharing, fullscreen focus), popup location/timeout, badges/history, app event sound controls.
- **Dependencies:** QML pages (`main.qml`, `SourcesPage.qml`, `ApplicationConfiguration.qml`), KCM backend models (`sourcesmodel.cpp`), global shortcut action.
- **Integration role:** Governs notification visibility, persistence, and feedback behavior across Plasma.
- **Risks:** Some strings recently retitled/retargeted and fuzzy; subtle distinctions (“show popup” vs “show in history”) can be lost.
- **Study notes:** Audit terminology consistency for DND, critical/low-priority behavior, and system-vs-app settings navigation labels.

### `sources/desktop/plasma-workspace/po/et/kcm_regionandlang.po`
- **Purpose:** Localization for language/locale/regional format management.
- **Important symbols/configuration:** locale categories (language, numbers, time, currency, measurements, paper, address, name style, phone, data/storage sizes), binary dialect choices (IEC/JEDEC/SI), locale generation/install status/errors.
- **Dependencies:** Multiple backend models (`languagelistmodel`, `localelistmodel`, `optionsmodel`, locale generator helpers) and QML pages.
- **Integration role:** Controls display language priority and locale formatting with package/locale generation workflow.
- **Risks:** Numerous untranslated strings in newer flows (package install errors, unsupported language hints, helper errors); high user-impact if misunderstood.
- **Study notes:** Focus translation on actionable failure messages (`locale-gen`, `check-language-support`, auth errors) and nuanced defaults/inheritance labels.

### `sources/desktop/plasma-workspace/po/et/kcm_style.po`
- **Purpose:** Localization for Qt widget style KCM plus GTK theme integration.
- **Important symbols/configuration:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label style settings in `stylesettings.kcfg`; GTK theme archive validation/install prompts.
- **Dependencies:** C++ backend (`kcmstyle.cpp`, `gtkpage.cpp`), QML pages, preview UI.
- **Integration role:** Sets application widget style and related icon/toolbar presentation, including GNOME/GTK theme mapping.
- **Risks:** Fuzzy modernization (ellipsis, tooltip wording); mixed legacy/new strings can cause inconsistent UI tone.
- **Study notes:** Reconcile toolbar label option names (“None/Text only/Beside/Below”) and ensure GTK archive error strings stay explicit.

### `sources/desktop/plasma-workspace/po/et/kcm_users.po`
- **Purpose:** Localization for user account management KCM, including passwords, avatars, account type, and fingerprint enrollment.
- **Important symbols/configuration:** fingerprint error/status strings (`fingerprintmodel.cpp`), delete-account safety dialogs, wallet password follow-up flow, avatar selection/cropping.
- **Dependencies:** QML dialogs/pages, user backend (`user.cpp`, `usermodel.cpp`), fingerprint subsystem, wallet integration.
- **Integration role:** End-user and admin account lifecycle operations in Plasma settings.
- **Risks:** Many new security-critical strings untranslated (fingerprint guidance/errors, logged-in deletion constraints); misunderstanding can cause lockout/confusion.
- **Study notes:** Prioritize completion of auth/security prompts and tooltip constraints (self-delete, username changes, admin minimum requirements).

### `sources/desktop/plasma-workspace/po/et/kcminit.po`
- **Purpose:** Localization for `kcminit` startup utility CLI/help text.
- **Important symbols/configuration:** app identity (“KCMInit”), startup module listing option, “configuration module to run” argument.
- **Dependencies:** `main.cpp` command-line parser/help output.
- **Integration role:** Initializes control modules at session startup; this PO affects mostly CLI/help and translated metadata.
- **Risks:** Very old PO revision (2008) vs recent POT; likely outdated language/terminology.
- **Study notes:** Low UI exposure but worth refreshing for consistency with modern Plasma naming and startup terminology.

