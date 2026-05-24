# Research: sources/desktop/plasma-workspace/po/cs/kded_devicenotifications.po

Source group: `group-012742-76b52e6cb460`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/cs/freespacenotifier.po`
- Purpose: Czech localization for low-disk-space notifier UI and messages.
- Important symbols/config: `minimumSpace` (MiB), `minimumSpacePercentage`, `enableNotification` in `freespacenotifier.kcfg`; actions like “Open in Filelight”.
- Dependencies: `freespacenotifier.cpp`, `module.cpp`, KConfigXT, Filelight/File Manager integration.
- Integration role: Drives notification text and settings labels for partition/root/home free-space alerts.
- Risks/study notes: Placeholder ordering (`%1/%2/%3`) must stay exact; threshold logic wording implies combined MiB + percentage condition.

## `sources/desktop/plasma-workspace/po/cs/kcm_autostart.po`
- Purpose: Localization for Autostart KCM (apps, login/logout/pre-start scripts, systemd units).
- Important symbols/config: Validation errors from `autostartmodel.cpp`; unit state labels in `unit.cpp`; QML actions for start/stop, logs, add/remove.
- Dependencies: systemd units, journal/log loading, executable-bit checks on scripts.
- Integration role: User-facing text for managing autostart entries and runtime state.
- Risks/study notes: Translation typo present (`"neexistuje.."` double period); many status strings are operational and should remain short/clear.

## `sources/desktop/plasma-workspace/po/cs/kcm_colors.po`
- Purpose: Localization for color-scheme KCM, color editor, and `plasma-apply-colorscheme` CLI.
- Important symbols/config: `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; extensive editor UI labels and effects.
- Dependencies: scheme install/download path handling, KColorScheme editor, QML previews, CLI argument parsing.
- Integration role: Covers both interactive settings UI and command-line theming workflows.
- Risks/study notes: Very high string surface area (easy to drift); watch placeholders and long explanatory tooltips; one message appears awkwardly duplicated in Czech (“...jako barevné schéma...”).

## `sources/desktop/plasma-workspace/po/cs/kcm_componentchooser.po`
- Purpose: Localization for default-application chooser (browser, mail, PDF, terminal, etc.).
- Important symbols/config: component chooser prompts per category; MIME compatibility warning/overlay actions (`Open All in %1`, `Force All...`).
- Dependencies: MIME association data and app capability metadata.
- Integration role: Frontend wording for selecting and validating default handlers.
- Risks/study notes: “Force” actions can have broad side effects; clear warning text quality is critical.

## `sources/desktop/plasma-workspace/po/cs/kcm_cursortheme.po`
- Purpose: Localization for pointer theme KCM and `plasma-apply-cursortheme`.
- Important symbols/config: `cursorTheme`, `cursorSize`; launch feedback options/timeouts; install/remove theme flows.
- Dependencies: theme archives in icon directories, XCursor sizes, Plasma session restart behavior.
- Integration role: User text for pointer theme selection, installation, deletion safety, and launch animations.
- Risks/study notes: Restart requirements appear in multiple paths; keep size fallback wording exact (`requested size -> using %2`).

## `sources/desktop/plasma-workspace/po/cs/kcm_desktoptheme.po`
- Purpose: Localization for Plasma Style (desktop theme) KCM and CLI apply tool.
- Important symbols/config: `desktopthemesettings.kcfg` `name`; theme install/remove/apply/list strings.
- Dependencies: package install from archives, current-session theme switching.
- Integration role: Central text for managing Plasma style packages.
- Risks/study notes: Remove guards (active/system-installed theme) are safety-critical and should stay unambiguous.

## `sources/desktop/plasma-workspace/po/cs/kcm_feedback.po`
- Purpose: Localization for User Feedback settings panel.
- Important symbols/config: central-disable warning, privacy explanation, “View sent data”.
- Dependencies: telemetry subsystem and distro policy hooks.
- Integration role: Consent/visibility language for optional anonymous usage reporting.
- Risks/study notes: Privacy wording is high-sensitivity; avoid ambiguity around anonymity guarantees.

## `sources/desktop/plasma-workspace/po/cs/kcm_fonts.po`
- Purpose: Localization for font selection, anti-aliasing, hinting, subpixel rendering, and DPI.
- Important symbols/config: font role keys (`font`, `fixed`, `menuFont`, etc.), `forceFontDPI`; subpixel/hinting enums from `kxftconfig.cpp`.
- Dependencies: font rendering stack (Fontconfig/X11), global scaling integration.
- Integration role: User guidance and controls for rendering quality and accessibility tradeoffs.
- Risks/study notes: Many warning/tooltips are behavior-critical (DPI conflicts, tiny/huge fonts); preserve technical precision.

## `sources/desktop/plasma-workspace/po/cs/kcm_icons.po`
- Purpose: Localization for icon-theme KCM.
- Important symbols/config: current theme key `Theme`; archive install flow and progress strings; remove safeguards.
- Dependencies: icon theme archive parsing/install backend.
- Integration role: User-facing status for installing/selecting/removing icon themes.
- Risks/study notes: Partial-install warning should remain clear (some themes installed even on error).

## `sources/desktop/plasma-workspace/po/cs/kcm_lookandfeel.po`
- Purpose: Localization for Global Theme management (apply, day/night switching, snapshot/export).
- Important symbols/config: `lookAndFeelPackage`, light/dark alternates, `automaticLookAndFeel`, idle interval options; `lnftool` CLI options.
- Dependencies: global theme packages, daytime cycle settings, layout reset/apply mechanisms.
- Integration role: Orchestrates multi-component theme application (appearance + layout).
- Risks/study notes: Applying desktop layout is destructive (explicit warning exists); ensure wording remains prominent.

## `sources/desktop/plasma-workspace/po/cs/kcm_nightlight.po`
- Purpose: Localization for Night Light (blue-light filter) KCM.
- Important symbols/config: switching mode list (always off/on/sunrise/sunset), day/night temperature sliders in Kelvin.
- Dependencies: day/night scheduling backend and display color-temperature support.
- Integration role: User controls for warm/cool transitions.
- Risks/study notes: Obvious translation typo in “Cool (no filter)” (`5Studená`); should be corrected.

## `sources/desktop/plasma-workspace/po/cs/kcm_nighttime.po`
- Purpose: Localization for shared day/night cycle configuration (used by Night Light, dynamic wallpapers, etc.).
- Important symbols/config: sunrise/sunset source selection, manual lat/long, transition duration, map UI labels.
- Dependencies: GeoClue2/GeoIP location providers, solar-time calculation backend.
- Integration role: Common scheduler configuration for time-based features.
- Risks/study notes: Privacy-sensitive location text; polar day/night error messaging is important for edge regions.

## `sources/desktop/plasma-workspace/po/cs/kcm_notifications.po`
- Purpose: Localization for notification settings (global + per-app/per-event).
- Important symbols/config: DND toggles/auto-rules, popup position/timeouts, history/badges/progress, event-level sound controls.
- Dependencies: Plasma notifications widget/provider, app notification metadata.
- Integration role: Governs visibility and behavior of all desktop notifications.
- Risks/study notes: Complex matrix of conditions can confuse users; maintain consistent terminology for DND/popup/history.

## `sources/desktop/plasma-workspace/po/cs/kcm_regionandlang.po`
- Purpose: Localization for language/locale and regional-format settings.
- Important symbols/config: locale categories (numbers/time/currency/etc.), binary dialect modes (IEC/JEDEC/SI), language ordering UI.
- Dependencies: `localectl`, `locale-gen`, distro-specific helpers (`check-language-support`), privileged file edits (`/etc/locale.gen`).
- Integration role: Bridges UI choices to OS locale generation and package installation.
- Risks/study notes: High operational risk (system files, auth, missing binaries); includes explicit unsupported-language and English-order warnings.

## `sources/desktop/plasma-workspace/po/cs/kcm_soundtheme.po`
- Purpose: Localization for sound-theme selection/install/preview.
- Important symbols/config: fallback theme (`FreeDesktop`), enable notification sounds toggle, preview controls and failure messages.
- Dependencies: theme archive extractor, inherited sound lookup chain.
- Integration role: Manages desktop event sound profile and preview UX.
- Risks/study notes: Preview error paths are common; pluralized install-success message must match count correctly.

## `sources/desktop/plasma-workspace/po/cs/kcm_style.po`
- Purpose: Localization for application style KCM, toolbar/icon presentation, GTK style integration.
- Important symbols/config: `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes.
- Dependencies: Qt style plugins, GTK theme archive install and preview path.
- Integration role: Controls core widget styling and GNOME/GTK theme bridge.
- Risks/study notes: Style apply/config-load failures are explicitly surfaced; keep those errors clear.

## `sources/desktop/plasma-workspace/po/cs/kcm_users.po`
- Purpose: Localization for user account management (details, passwords, avatars, fingerprints).
- Important symbols/config: create/delete user flows, admin/standard role text, fingerprint enrollment status/errors, wallet-password prompt.
- Dependencies: user/account backend, image processing, fingerprint stack, privilege/auth layers.
- Integration role: Primary user-admin UI text for account lifecycle operations.
- Risks/study notes: Destructive actions (delete account/files) and logged-in-user constraints are critical; fingerprint login explicitly not supported yet.

## `sources/desktop/plasma-workspace/po/cs/kcm_wallpaper.po`
- Purpose: Localization for wallpaper KCM.
- Important symbols/config: set-for-all-screens toggle, wallpaper type selector, plugin acquisition action.
- Dependencies: wallpaper plugin framework.
- Integration role: Minimal shell around wallpaper plugin selection.
- Risks/study notes: Small file; terminology consistency with other theme KCMs is the main concern.

## `sources/desktop/plasma-workspace/po/cs/kcminit.po`
- Purpose: Localization for `KCMInit` startup initializer CLI.
- Important symbols/config: list startup modules and run specific module options.
- Dependencies: session startup path and control-module initialization hooks.
- Integration role: Diagnostic/operational text for startup module init tool.
- Risks/study notes: Very old translation metadata (2008) vs newer POT date; likely stale.

## `sources/desktop/plasma-workspace/po/cs/kded_devicenotifications.po`
- Purpose: Localization for device connection/disconnection notifications daemon.
- Important symbols/config: titles/bodies for display and USB add/remove events, optional device-name interpolation `%1`.
- Dependencies: hardware event detection (USB/display) and notification service.
- Integration role: Real-time system feedback for hotplug events.
- Risks/study notes: Fallback generic text when device name unavailable is intentional; keep both paths natural.

## `sources/desktop/plasma-workspace/po/cs/kded_donationmessage.po`
- Purpose: Localization for KDE donation reminder notification.
- Important symbols/config: notification title/body and two short action labels.
- Dependencies: timed/triggered kded module + notification actions.
- Integration role: Non-functional messaging module for fundraising.
- Risks/study notes: Action labels must stay concise due notification button space constraints.

## `sources/desktop/plasma-workspace/po/cs/kded_geotimezoned.po`
- Purpose: Localization for auto time-zone update daemon.
- Important symbols/config: OSD messages for zone/clock change, refresh-in-progress, invalid zone errors.
- Dependencies: geolocation + timezone resolution backend, clock/timezone application.
- Integration role: User-visible confirmation and error feedback for automatic TZ changes.
- Risks/study notes: Short OSD strings are space-constrained; `%1/%2` semantics must remain exact.

## `sources/desktop/plasma-workspace/po/cs/kfontinst.po`
- Purpose: Large localization set for font installer/manager, viewer, printer, KIO font protocol.
- Important symbols/config: personal/system install choice, enable/disable/move/delete flows, duplicate scan, group management, unicode previews/blocks/scripts.
- Dependencies: Fontconfig engine, backend daemon, KIO worker, privilege escalation for system font ops.
- Integration role: End-to-end UX text for font lifecycle management across apps and KCM.
- Risks/study notes: High complexity and many destructive operations; strong dependence on precise error mapping and plural forms.

## `sources/desktop/plasma-workspace/po/cs/kio_applications.po`
- Purpose: Localization for `applications:/` KIO virtual folder.
- Important symbols/config: root labels (“Applications”/“Programs”) and unknown-folder error.
- Dependencies: KIO slave for app menu hierarchy.
- Integration role: File-manager-facing labels for application catalog.
- Risks/study notes: Old translation metadata suggests possible staleness.

## `sources/desktop/plasma-workspace/po/cs/kio_desktop.po`
- Purpose: Localization for `desktop:/` KIO virtual folder label.
- Important symbols/config: single main label “Desktop Folder”.
- Dependencies: desktop KIO worker.
- Integration role: Naming of virtual desktop location in file views.
- Risks/study notes: Very small, old PO revision; low functional risk.

## `sources/desktop/plasma-workspace/po/cs/klipper.po`
- Purpose: Localization for Klipper clipboard manager (history, actions, QR/barcode, command actions).
- Important symbols/config: extensive `klipper.kcfg` keys (history size, sync clipboards, image/text handling, action popup timing), regex action editor strings.
- Dependencies: clipboard/selection model, command execution, barcode generation, QML history UI.
- Integration role: Core UX for clipboard history and automation rules.
- Risks/study notes: Security/privacy implications are significant (running commands from clipboard, persistent history); tooltip/help clarity is crucial.

## `sources/desktop/plasma-workspace/po/cs/krdb.po`
- Purpose: Localization for `krdb` generated X resource header string.
- Important symbols/config: created-by comment template with timestamp `%1`.
- Dependencies: X resources export path.
- Integration role: Metadata text embedded in generated resource files.
- Risks/study notes: Minimal scope; mostly stable.

## `sources/desktop/plasma-workspace/po/cs/krunner.po`
- Purpose: Localization for KRunner shell and CLI options.
- Important symbols/config: flags for clipboard query/background/replace/plugin filtering/list; QML strings for search, recent queries, pin/configure.
- Dependencies: KRunner plugin framework and session UI.
- Integration role: User-facing text for launcher/search interface behavior.
- Risks/study notes: PO revision is older than POT (possible missing newer strings); plugin-id CLI output wording should remain technical.

