# Research: sources/desktop/plasma-workspace/po/ka/kded_devicenotifications.po

Source group: `group-012874-8af55524e59d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

_Notes are inferred from Georgian `.po` localization entries and referenced source paths only (no full C++/QML bodies shown)._

## `sources/desktop/plasma-workspace/po/ka/freespacenotifier.po`
- **Purpose:** Localization for low-disk-space notifier UI and alerts.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`freespacenotifier.kcfg`); actions: open Filelight, open file manager, configure warning.
- **Dependencies/integration:** Integrates with notifier module (`module.cpp`), settings UI (`*_prefs_base.ui`), optional Filelight tool.
- **Risks/study notes:** Placeholder-heavy alert strings (`%1/%2/%3`, MiB, %); translation uses “folder” wording where source says partition/root/home, worth QA for semantic drift.

## `sources/desktop/plasma-workspace/po/ka/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM managing apps/scripts/systemd units.
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (absolute URL/existence/readability); unit states in `unit.cpp` (Running/Failed/etc.); add-menu flows in `ui/main.qml`.
- **Dependencies/integration:** Systemd units + journal log viewing, QML UI, login/logout/pre-startup script management.
- **Risks/study notes:** Many contextual labels (`Start/Stop`, status, accessibility text) and execution prerequisites (file must be executable) require precise translation consistency.

## `sources/desktop/plasma-workspace/po/ka/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM, color scheme editor, and CLI apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper` (`colorssettings.kcfg`); install/import errors in `colors.cpp`; CLI behavior in `plasma-apply-colorscheme.cpp`.
- **Dependencies/integration:** Works with `.colors` files, theme install paths, editor dialogs (`scmeditor*`), preview widgets, accent-color modes (scheme/wallpaper/custom).
- **Risks/study notes:** Very large context surface; many token-like preview strings (`a`, `i`, `!`, `+`) and warnings (contrast <15%) are easy to mistranslate; high regression risk in UI semantics.

## `sources/desktop/plasma-workspace/po/ka/kcm_componentchooser.po`
- **Purpose:** Localization for default-application/component chooser.
- **Important symbols/config:** Per-component chooser classes (browser, mail, terminal, pdf, etc.); overlay actions to reassign/force MIME handling.
- **Dependencies/integration:** MIME association system, app desktop metadata, QML “details” overlay.
- **Risks/study notes:** Distinction between “supports MIME” vs “force anyway” is critical; misuse can lead to broken file-open expectations.

## `sources/desktop/plasma-workspace/po/ka/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM and launch-feedback settings.
- **Important symbols/config:** `cursorTheme`, `cursorSize` (`cursorthemesettings.kcfg`), launch feedback timeouts (`launchfeedbacksettings.kcfg`), CLI `plasma-apply-cursortheme`.
- **Dependencies/integration:** Theme archive install/remove, available cursor sizes from XCursor, session-level apply flow.
- **Risks/study notes:** Multiple restart-required messages; overwrite prompts and size fallback messaging must preserve exact behavior.

## `sources/desktop/plasma-workspace/po/ka/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) selection/install/remove and CLI apply.
- **Important symbols/config:** Current style name (`desktopthemesettings.kcfg`), install/remove status strings, `plasma-apply-desktoptheme` list/apply flows.
- **Dependencies/integration:** Theme package import (`zip/tar.*`), QML filtering (all/light/dark/compatible).
- **Risks/study notes:** Active/system-installed theme deletion constraints are important safety UX; preserve strong wording.

## `sources/desktop/plasma-workspace/po/ka/kcm_feedback.po`
- **Purpose:** Localization for telemetry/user-feedback consent UI.
- **Important symbols/config:** Central-disable notice, privacy explanation, data-preview labels.
- **Dependencies/integration:** Hooks into Plasma feedback framework and policy/distributor controls.
- **Risks/study notes:** Privacy/legal phrasing must remain accurate and non-ambiguous.

## `sources/desktop/plasma-workspace/po/ka/kcm_fonts.po`
- **Purpose:** Localization for system font, anti-aliasing, hinting, subpixel, DPI settings.
- **Important symbols/config:** Font role keys in `fontssettings.kcfg`; forced DPI (`fontsaasettingsbase.kcfg`); subpixel/hinting enums in `kxftconfig.cpp`.
- **Dependencies/integration:** X11 DPI override, Qt/QML font pickers, global scale cross-linking.
- **Risks/study notes:** Warnings about tiny/huge/display fonts and DPI conflicts are behavior-critical; translation clarity directly affects usability.

## `sources/desktop/plasma-workspace/po/ka/kcm_icons.po`
- **Purpose:** Localization for icon theme selection/install/remove.
- **Important symbols/config:** Current icon theme key (`iconssettingsbase.kcfg`), archive validation/install progress in `main.cpp`.
- **Dependencies/integration:** Icon theme archive extraction, “Get New” flow, active/system delete protections.
- **Risks/study notes:** Partial-install warning text indicates non-atomic behavior; should remain explicit to users.

## `sources/desktop/plasma-workspace/po/ka/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switching/time+idle keys (`lookandfeelsettings.kcfg`); `lnftool` list/apply/reset flags.
- **Dependencies/integration:** Applies multiple subsystems (colors, style, icons, cursors, fonts, layouts), day/night scheduling UI.
- **Risks/study notes:** Desktop layout application is destructive (replaces panels/widgets/layout); warning text is a critical safeguard.

## `sources/desktop/plasma-workspace/po/ka/kcm_nightlight.po`
- **Purpose:** Localization for blue-light filter (Night Light) runtime controls.
- **Important symbols/config:** Mode selector (off/on/sunrise-sunset), day/night temperature sliders in Kelvin, transition status text.
- **Dependencies/integration:** Tied to shared day-night timing configuration; QML slider/UI controls.
- **Risks/study notes:** “Cool (no filter)” vs “Warm” semantics must remain clear to avoid inverse settings.

## `sources/desktop/plasma-workspace/po/ka/kcm_nighttime.po`
- **Purpose:** Localization for shared day/night cycle service (used by Night Light, dynamic wallpapers).
- **Important symbols/config:** Timing mode (location-based/custom), sunrise/sunset fields, transition duration, auto/manual location, lat/long.
- **Dependencies/integration:** Geolocation providers (GeoClue/GeoIP), map picker (`WorldMap.qml`), sun path visualization.
- **Risks/study notes:** Polar day/night edge-case warnings are important; user guidance for fallback to custom times is explicit and should remain so.

## `sources/desktop/plasma-workspace/po/ka/kcm_notifications.po`
- **Purpose:** Localization for global/app-specific notification behavior.
- **Important symbols/config:** DND toggling and auto-enable conditions, popup location/timeout, history, badges, per-event sound/popup controls.
- **Dependencies/integration:** Notification plasmoid availability, app/system source model, event-level capabilities.
- **Risks/study notes:** Clear differentiation of critical/low-priority handling and DND exceptions is essential to avoid missed alerts.

## `sources/desktop/plasma-workspace/po/ka/kcm_regionandlang.po`
- **Purpose:** Localization for language, locale formats, regional conventions, and locale generation/install workflows.
- **Important symbols/config:** Option domains (language, numbers, time, currency, measurements, paper, address, phone, storage units); binary dialect models (IEC/JEDEC/SI); locale helper errors.
- **Dependencies/integration:** `localectl`, `locale-gen`, Ubuntu `check-language-support`, privileged helper (`localegenhelper`), language package install.
- **Risks/study notes:** Distro-specific paths/tools and privilege failures are common failure points; many sample-format strings are structural and must not be “over-translated”.

## `sources/desktop/plasma-workspace/po/ka/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme selection/install and preview.
- **Important symbols/config:** Freedesktop fallback theme labels, notification-sound enable toggle, inheritance display (“Based on”), preview actions/errors.
- **Dependencies/integration:** Sound theme archive formats, per-sound preview playback.
- **Risks/study notes:** Missing-sound fallback/error messages are key for troubleshooting theme completeness.

## `sources/desktop/plasma-workspace/po/ka/kcm_style.po`
- **Purpose:** Localization for Qt widget style KCM plus GTK theme bridge.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes (`stylesettings.kcfg`); GTK archive validation in `gtkpage.cpp`.
- **Dependencies/integration:** Qt style plugins, GTK theme import, style-specific config dialogs.
- **Risks/study notes:** Failure strings around style apply/load are operationally important; keep exact style-name placeholder behavior.

## `sources/desktop/plasma-workspace/po/ka/kcm_users.po`
- **Purpose:** Localization for user account management, passwords, avatars, account type, deletion, and fingerprint enrollment.
- **Important symbols/config:** Fingerprint flow/status/errors (`fingerprintmodel.cpp`), create/delete user dialogs, KWallet password sync prompt, avatar image/file handling errors.
- **Dependencies/integration:** System account backend + permissions, fingerprint device stack, KWallet, image crop/resize pipeline.
- **Risks/study notes:** Security-sensitive wording (admin downgrade constraints, logged-in user deletion caveats, password mismatch) must remain precise.

## `sources/desktop/plasma-workspace/po/ka/kcm_wallpaper.po`
- **Purpose:** Localization for wallpaper KCM shell.
- **Important symbols/config:** Wallpaper title, “set for all screens”, wallpaper type selector, “Get New Plugins”.
- **Dependencies/integration:** Wallpaper plugin architecture and per-screen application logic.
- **Risks/study notes:** Minimal string surface here; core behavior likely implemented in plugin backends not shown.

## `sources/desktop/plasma-workspace/po/ka/kcminit.po`
- **Purpose:** Localization for `KCMInit` startup-initialization CLI.
- **Important symbols/config:** Module listing and explicit module-run arguments in `main.cpp`.
- **Dependencies/integration:** Plasma startup path, control-module initialization sequencing.
- **Risks/study notes:** Old PO revision date vs newer POT suggests potential lag in newly added strings.

## `sources/desktop/plasma-workspace/po/ka/kded_devicenotifications.po`
- **Purpose:** Localization for device connection/disconnection notifications daemon.
- **Important symbols/config:** Display and USB detected/removed notification titles and bodies; generic vs named-device variants.
- **Dependencies/integration:** KDED device event monitoring and notification framework.
- **Risks/study notes:** Event wording should distinguish connect/disconnect clearly to avoid false user interpretation.

## `sources/desktop/plasma-workspace/po/ka/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation reminder notification.
- **Important symbols/config:** Notification title/body and two compact actions (“Donate…”, “No Thanks”).
- **Dependencies/integration:** KDED notification scheduling logic.
- **Risks/study notes:** CTA brevity is intentional; translation should stay short to fit notification action buttons.

## `sources/desktop/plasma-workspace/po/ka/kded_geotimezoned.po`
- **Purpose:** Localization for geolocation-driven timezone daemon messages.
- **Important symbols/config:** OSD on timezone/clock change, refresh-in-progress warning, invalid timezone error.
- **Dependencies/integration:** Geolocation/timezone resolver + system clock update path.
- **Risks/study notes:** Short OSD phrasing is required; accuracy of `%1/%2` placeholders is crucial for user trust in automatic time changes.

