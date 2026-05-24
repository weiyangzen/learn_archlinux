# Research: sources/desktop/plasma-workspace/po/nb/kded_devicenotifications.po

Source group: `group-012907-3f4ee6c0d473`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/nb/freespacenotifier.po`
- **Purpose:** Norwegian Bokmål localization for low-disk-space notifier UI, warnings, and config labels.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `.kcfg`; actions like “Open in Filelight/File Manager”, warning text with `%1/%2/%3` placeholders.
- **Dependencies/integration:** Tied to `freespacenotifier.cpp`, `module.cpp`, `.ui` config dialog, and KDE i18n formatting/plural rules.
- **Risks:** String quality issues (e.g., typo-like phrasing), and placeholder correctness is critical for partition/free-space values.
- **Study notes:** Good example of dual-threshold logic messaging (absolute MiB + percentage) reflected in user-facing text.

### `sources/desktop/plasma-workspace/po/nb/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd unit management).
- **Important symbols/config:** Validation/error strings in `autostartmodel.cpp`; unit state labels in `unit.cpp`; QML actions for add/start/stop/remove entries.
- **Dependencies/integration:** Integrates with systemd unit status/logs and login/logout script pickers in QML.
- **Risks:** Absolute URL/file checks and systemd status terms must stay precise; mixed use of “script/app/unit” can confuse if inconsistent.
- **Study notes:** Strong mapping from backend model errors to UX actions; useful for tracing autostart lifecycle.

### `sources/desktop/plasma-workspace/po/nb/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM, editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorssettings.kcfg` keys (`colorScheme`, `accentColor`, wallpaper-derived accent); many editor preview/set labels; CLI option/help/error texts.
- **Dependencies/integration:** Depends on KColorScheme editor UI, theme install paths, accent color parsing (SVG names/hex), and session-level apply tools.
- **Risks:** Contains fuzzy/untranslated entries; huge surface area raises consistency risk (e.g., “accent” terminology, tooltip accuracy).
- **Study notes:** Central reference for Plasma color taxonomy (View/Window/Button/Selection/Tooltip/Header and semantic text roles).

### `sources/desktop/plasma-workspace/po/nb/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser (browser, mail, calendar, etc.).
- **Important symbols/config:** Component chooser titles, MIME compatibility warning text, “force open in app” actions.
- **Dependencies/integration:** Bridges app association models, MIME types, and per-category selectors in QML.
- **Risks:** Multiple fuzzy strings and some translation quality issues can degrade trust in default-app configuration prompts.
- **Study notes:** Useful for understanding Plasma’s “declared support vs forced association” UX pattern.

### `sources/desktop/plasma-workspace/po/nb/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), launch feedback settings, install/remove/theme apply messages.
- **Dependencies/integration:** Cursor theme archives, icons folder operations, launch feedback dialog, per-session apply behavior.
- **Risks:** Fuzzy updates from “cursor” to “pointer”; restart requirement text must remain explicit.
- **Study notes:** Captures both theme management and launch feedback settings in one module.

### `sources/desktop/plasma-workspace/po/nb/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` current style key; install/remove failure paths; filter labels (light/dark/compatible).
- **Dependencies/integration:** Theme package install/remove, current-session theme switch, QML UI delete constraints.
- **Risks:** Some new tooltip strings appear untranslated/fuzzy; deletion constraints need clear wording to avoid destructive confusion.
- **Study notes:** Mirrors structure seen in icons/cursor/colors KCMs, useful for cross-module consistency checks.

### `sources/desktop/plasma-workspace/po/nb/kcm_feedback.po`
- **Purpose:** Localization for user-feedback/privacy settings KCM.
- **Important symbols/config:** Central-disable warning, privacy explanation, links to policy and “view sent data”.
- **Dependencies/integration:** Connects Plasma telemetry controls with policy UI flow.
- **Risks:** Fuzzy/truncated privacy paragraph compared to older richer message; potential loss of legal/clarity detail.
- **Study notes:** Small file but high sensitivity; wording quality matters disproportionately.

### `sources/desktop/plasma-workspace/po/nb/kcm_fonts.po`
- **Purpose:** Localization for font configuration KCM (families, AA, hinting, subpixel, DPI).
- **Important symbols/config:** `fontssettings.kcfg` font roles; `fontsaasettingsbase.kcfg` force DPI on X11; rendering mode enums in `kxftconfig.cpp`.
- **Dependencies/integration:** Qt/QML font pickers, display scaling guidance, X11-specific DPI behavior.
- **Risks:** Technical tooltips are dense; mistranslation can cause misconfiguration (DPI/subpixel/hinting).
- **Study notes:** Good source for UX guidance strategy: discouraging extreme font sizes and steering toward global scaling.

### `sources/desktop/plasma-workspace/po/nb/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM.
- **Important symbols/config:** `iconssettingsbase.kcfg` current theme name, install pipeline statuses, delete tooltip constraints.
- **Dependencies/integration:** Theme archive handling and theme list management in QML.
- **Risks:** Fuzzy tooltip strings and untranslated constraint messages can reduce safety around theme deletion.
- **Study notes:** Similar operational pattern to cursor/desktop theme modules.

### `sources/desktop/plasma-workspace/po/nb/kcm_lookandfeel.po`
- **Purpose:** Localization for global Look-and-Feel KCM and `lnftool`.
- **Important symbols/config:** `lookandfeelsettings.kcfg` package IDs and automatic day/night switching settings; snapshot/save current theme UI.
- **Dependencies/integration:** Applies bundles across layout + appearance subsystems; optional day/night cycle linkage.
- **Risks:** Broad blast radius (layout reset warnings); wording must clearly communicate destructive layout replacement.
- **Study notes:** Key integration hub across Colors/Icons/Fonts/Pointers/Window decoration/etc.

### `sources/desktop/plasma-workspace/po/nb/kcm_nightlight.po`
- **Purpose:** Localization for Night Light blue-light filter controls.
- **Important symbols/config:** switching modes (`Always off/on`, sunrise/sunset), day/night temperature sliders with Kelvin formatting.
- **Dependencies/integration:** Day-night timing configuration dialog and color temperature backend.
- **Risks:** One fuzzy string (“Always on”) and ambiguous labels could confuse mode semantics.
- **Study notes:** Minimal but tightly tied to circadian timing UX.

### `sources/desktop/plasma-workspace/po/nb/kcm_nighttime.po`
- **Purpose:** Localization for shared day-night cycle settings (used by Night Light/dynamic wallpaper).
- **Important symbols/config:** source of sunrise/sunset times (device location vs custom), transition duration, geolocation info text.
- **Dependencies/integration:** GeoClue2/GeoIP location updates, map selector, sunrise/sunset visual (`SunPath.qml`).
- **Risks:** Error texts for polar day/night and geolocation disclosures must remain clear and accurate.
- **Study notes:** Important shared service layer messaging, not just Night Light-specific UI.

### `sources/desktop/plasma-workspace/po/nb/kcm_notifications.po`
- **Purpose:** Localization for notification behavior KCM (global + per-application).
- **Important symbols/config:** DND automation conditions, popup timeout/location, history/badges/progress settings, source-page app/service segmentation.
- **Dependencies/integration:** Notification plasmoid presence checks, app-specific event configuration, system/service sources model.
- **Risks:** Numerous toggles with subtle differences (“show popup” vs “history” vs “DND”) create high ambiguity risk if wording drifts.
- **Study notes:** Strong example of policy matrix UX in Plasma settings.

### `sources/desktop/plasma-workspace/po/nb/kcm_regionandlang.po`
- **Purpose:** Localization for language/locale/format settings and locale generation flows.
- **Important symbols/config:** locale option categories (`Language`, `Numbers`, `Time`, etc.), binary dialect models (IEC/JEDEC/SI), helper errors (`locale-gen`, `localectl`).
- **Dependencies/integration:** System locale tools, distro-specific package install helpers, map/region selection in QML.
- **Risks:** Critical system-level operations; mistranslated warnings/errors can mislead users during locale generation.
- **Study notes:** Dense integration with OS tooling; key file for studying Plasma’s locale orchestration.

### `sources/desktop/plasma-workspace/po/nb/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme selection and preview.
- **Important symbols/config:** fallback “FreeDesktop” theme metadata, install-from-archive statuses, per-sound preview actions.
- **Dependencies/integration:** Theme inheritance display, notification sounds toggle, archive import.
- **Risks:** Multiple empty/untranslated strings; plural handling for install success needs verification.
- **Study notes:** Small module with clear install/preview workflow, good for i18n completeness checks.

### `sources/desktop/plasma-workspace/po/nb/kcm_style.po`
- **Purpose:** Localization for application style KCM (Qt style + GTK style bridge).
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icons on buttons/menus, toolbar label styles), GTK theme archive import text.
- **Dependencies/integration:** Qt style config dialogs, GTK theme management page, preview UI controls.
- **Risks:** Style apply failures need precise messages; mixed Qt/GTK terminology can become inconsistent.
- **Study notes:** Useful for understanding cross-toolkit theming touchpoints in Plasma.

### `sources/desktop/plasma-workspace/po/nb/kcm_users.po`
- **Purpose:** Localization for Users KCM (accounts, passwords, avatars, fingerprints).
- **Important symbols/config:** fingerprint enrollment/error states, account type safeguards, delete-user flows, KWallet follow-up prompt.
- **Dependencies/integration:** User management backend, biometric device support, image crop/resize paths, auth/permission saving.
- **Risks:** Security-sensitive wording; typo-level issues (e.g., “passport” for password) can reduce credibility/usability.
- **Study notes:** High-stakes UX surface with many edge-case prompts (logged-in user deletion, admin fallback constraints).

### `sources/desktop/plasma-workspace/po/nb/kcm_wallpaper.po`
- **Purpose:** Localization for wallpaper settings shell.
- **Important symbols/config:** per-screen apply toggle, wallpaper plugin type, “Get New Plugins”.
- **Dependencies/integration:** Wallpaper plugin ecosystem and multi-screen targeting.
- **Risks:** Small file, low functional risk; clarity around “all screens” is key.
- **Study notes:** Minimal localization footprint for a plugin-driven module.

### `sources/desktop/plasma-workspace/po/nb/kcminit.po`
- **Purpose:** Localization for `KCMInit` startup-initialization CLI/service text.
- **Important symbols/config:** module listing and run options at startup.
- **Dependencies/integration:** Plasma startup pipeline for control modules.
- **Risks:** Very old translation revision date vs recent POT suggests potential staleness.
- **Study notes:** Useful historical/infra component; little UI, mostly diagnostic/help text.

### `sources/desktop/plasma-workspace/po/nb/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device connect/disconnect notifications.
- **Important symbols/config:** display and USB detected/removed titles and body variants with `%1`.
- **Dependencies/integration:** Device event daemon feeding Plasma notifications.
- **Risks:** Low complexity; `%1` device-name substitution must stay intact.
- **Study notes:** Straight event-to-notification mapping.

### `sources/desktop/plasma-workspace/po/nb/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation reminder notification.
- **Important symbols/config:** title/body and two action buttons (“Donate…”, “No Thanks”).
- **Dependencies/integration:** KDED timed/conditional notification delivery.
- **Risks:** Tone and brevity matter; action labels should remain short and unambiguous.
- **Study notes:** Compact but user-facing advocacy copy.

### `sources/desktop/plasma-workspace/po/nb/kded_geotimezoned.po`
- **Purpose:** Localization for geolocation-driven timezone updates.
- **Important symbols/config:** OSD messages for timezone and clock changes, refresh/error statuses.
- **Dependencies/integration:** Geolocation service + timezone setter + OSD/notification output.
- **Risks:** Invalid/no-timezone error text should remain explicit for troubleshooting.
- **Study notes:** Good tracepoint for automatic timezone change UX.

### `sources/desktop/plasma-workspace/po/nb/kfontinst.po`
- **Purpose:** Large localization catalog for font installer/manager/viewer/printer stack.
- **Important symbols/config:** install scope selection (personal/system), duplicate scanning, enable/disable/move/delete flows, KIO backend errors, Unicode block/script labels.
- **Dependencies/integration:** KCM UI, backend daemon, KIO fonts protocol, fontconfig/Fc engine, viewer/print tools.
- **Risks:** Very broad surface and many error paths; translation accuracy directly impacts destructive actions and recovery guidance.
- **Study notes:** Core reference for Plasma font-management architecture and i18n of technical typography concepts.

### `sources/desktop/plasma-workspace/po/nb/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO slave labels/errors.
- **Important symbols/config:** top-level names (“Applications”, “Programs”), unknown folder error.
- **Dependencies/integration:** KIO virtual filesystem for app menu hierarchy.
- **Risks:** Old revision date indicates possible stale terminology.
- **Study notes:** Small but foundational for virtual resource browsing labels.

### `sources/desktop/plasma-workspace/po/nb/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO slave naming.
- **Important symbols/config:** “Desktop Folder” label.
- **Dependencies/integration:** KIO desktop virtual location.
- **Risks:** Very old revision; low impact due tiny scope.
- **Study notes:** Minimal catalog, mostly static naming.

### `sources/desktop/plasma-workspace/po/nb/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager UI, config, actions, and plasmoid QML.
- **Important symbols/config:** history behavior (`MaxClipItems`, sync/selection policies), automatic action popup, regex-based actions/commands, QR-code and edit flows.
- **Dependencies/integration:** Clipboard history model, action matcher/executor, shortcuts, tray/plasmoid UI.
- **Risks:** Complex behavior semantics (selection vs clipboard vs history) can be misinterpreted if wording is imprecise.
- **Study notes:** Rich example of policy-heavy UX + command automation features in Plasma.

### `sources/desktop/plasma-workspace/po/nb/krdb.po`
- **Purpose:** Localization for `krdb` generated header comments.
- **Important symbols/config:** template line “created by KDE Plasma, %1”.
- **Dependencies/integration:** X resource/database update tooling.
- **Risks:** Minimal; mostly informational output.
- **Study notes:** Tiny utility-facing catalog.

### `sources/desktop/plasma-workspace/po/nb/krunner.po`
- **Purpose:** Localization for KRunner app/CLI and main search UI.
- **Important symbols/config:** command-line flags (`-c`, background, replace, plugin filtering/listing), query placeholders, “recent queries”, configure/pin actions.
- **Dependencies/integration:** KRunner plugin system, QML front-end, launcher invocation paths.
- **Risks:** Plugin-only search messaging must remain clear to avoid “missing results” confusion.
- **Study notes:** Good for mapping KRunner CLI and UI behavior together.

### `sources/desktop/plasma-workspace/po/nb/ksecretprompter.po`
- **Purpose:** Localization for secret/wallet password prompt service.
- **Important symbols/config:** unlock/create wallet window titles and authentication labels; replace-instance CLI flag.
- **Dependencies/integration:** KWallet unlock/create flows and central prompt service.
- **Risks:** Security prompts must preserve resource placeholders and intent clarity.
- **Study notes:** Small but security-critical dialog text set.

### `sources/desktop/plasma-workspace/po/nb/ksmserver.po`
- **Purpose:** Localization for session manager startup/logout/session-restore diagnostics.
- **Important symbols/config:** startup access checks, session exit status, restore/remote/locked options, resource-exhaustion notifications.
- **Dependencies/integration:** Plasma session lifecycle, XSMP/X11 session protocol, app restore constraints.
- **Risks:** Failure notifications and recovery hints are high impact during boot/session restore incidents.
- **Study notes:** Key source for understanding Plasma session-manager guardrails and failure reporting.

