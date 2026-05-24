# Research: sources/desktop/plasma-workspace/po/zh_TW/kded_devicenotifications.po

Source group: `group-013102-522d2c38f368`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/zh_TW/freespacenotifier.po`
- **Purpose:** zh_TW translations for low-disk-space notifier UI, settings, and runtime notifications.
- **Key symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; actions like “Open in Filelight/File Manager”, “Configure Warning”.
- **Dependencies/integration:** Binds strings used by `freespacenotifier.cpp`, `module.cpp`, `.ui` preferences; integrates with partition/home/root space checks.
- **Risks/study notes:** Placeholder correctness (`%1/%2/%3`, MiB, `%`) is critical; wording implies AND/OR threshold behavior and should be verified against code logic.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_autostart.po`
- **Purpose:** Translates Autostart KCM (apps/scripts/systemd-unit autostart management).
- **Key symbols/config:** Validation errors in `autostartmodel.cpp`; unit states in `unit.cpp`; QML actions for add/remove/start/stop/log refresh.
- **Dependencies/integration:** Tied to systemd unit control/status, journald log loading, login/logout/pre-start script flows.
- **Risks/study notes:** Many context-specific labels (`@label`, `@action`) and executable-file constraints; placeholder safety and state-label consistency matter.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_colors.po`
- **Purpose:** Full color-scheme KCM + editor + CLI (`plasma-apply-colorscheme`) localization.
- **Key symbols/config:** `colorScheme`, `accentColor`, wallpaper-derived accent toggles; extensive editor UI labels for color roles/effects.
- **Dependencies/integration:** Connected to KConfig (`.kcfg`), QML/Qt widgets, and command-line application of scheme/accent.
- **Risks/study notes:** Very high placeholder/markup density (`%1`, links, `%`, multiline notes); translation drift risk is high due to breadth and frequent UX changes.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_componentchooser.po`
- **Purpose:** Translates default-application chooser KCM (browser, mail, terminal, PDF, etc.).
- **Key symbols/config:** Component chooser categories and per-MIME reassignment/force-open UI in `ComponentOverlay.qml`.
- **Dependencies/integration:** Bridges desktop-file defaults and MIME associations; exposes mismatch warnings when app lacks declared MIME support.
- **Risks/study notes:** “Force” actions are behaviorally strong; must keep warning nuance and `%1/%2` MIME/app placeholders precise.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme management and launch-feedback settings.
- **Key symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeout/settings; CLI tool `plasma-apply-cursortheme`.
- **Dependencies/integration:** Integrates with cursor theme archives, session restart requirements, and optional launch animation behavior.
- **Risks/study notes:** “icon theme archive” wording appears in cursor context (source wording); ensure size-availability messaging remains clear.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_desktoptheme.po`
- **Purpose:** Translates Plasma Style (desktop theme) KCM and CLI apply tool.
- **Key symbols/config:** `desktopthemesettings.kcfg` (`name`), install/remove/apply status messages, theme filters (light/dark/compatible).
- **Dependencies/integration:** Works with package install/remove pipeline and session theme switching (`plasma-apply-desktoptheme`).
- **Risks/study notes:** Deletion constraints (active/system-installed) must stay unambiguous; `%1/%2` list/error placeholders are important.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_feedback.po`
- **Purpose:** User feedback/telemetry KCM translation (privacy explanation + data-level UI).
- **Key symbols/config:** Central-disable message, policy link text, “what will be sent” and “view sent data” labels.
- **Dependencies/integration:** UI likely backed by KDE feedback framework policy/state.
- **Risks/study notes:** Privacy wording is legally/sensitivity-critical; preserve anonymity assurances exactly.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_fonts.po`
- **Purpose:** System font KCM localization (font roles, antialiasing, hinting, subpixel, DPI).
- **Key symbols/config:** Font-role entries in `fontssettings.kcfg`; `forceFontDPI` in X11; UI warnings on tiny/huge/display fonts.
- **Dependencies/integration:** Integrates with fontconfig/Xft behavior and display scaling guidance.
- **Risks/study notes:** Technical terminology accuracy (`hinting`, subpixel layouts RGB/BGR, DPI warnings) directly affects user decisions.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_icons.po`
- **Purpose:** Icon theme KCM translation for install/get-new/remove flows.
- **Key symbols/config:** Current icon theme setting, archive validation/install messages, delete constraints.
- **Dependencies/integration:** Hooks into icon theme archive installer and QML theme list/deletion controls.
- **Risks/study notes:** Partial-install warning (“most themes installed”) is operationally important and should remain explicit.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_lookandfeel.po`
- **Purpose:** Global Theme KCM localization, including day/night switching and theme snapshot/save.
- **Key symbols/config:** `lookAndFeelPackage`, default light/dark alternates, automatic switching by time/idle; `lnftool` CLI options.
- **Dependencies/integration:** Orchestrates multiple appearance subsystems (colors, icons, fonts, layout, etc.) and potential desktop-layout reset.
- **Risks/study notes:** High-impact warnings about replacing panels/widgets/layout must remain unmistakable; deletion/apply confirmation text is safety-critical.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_nightlight.po`
- **Purpose:** Blue-light filter (Night Light) settings localization.
- **Key symbols/config:** Switching modes (always off/on, sunrise/sunset), day/night temperature sliders in Kelvin, transition summary text.
- **Dependencies/integration:** Uses shared day/night timing concepts and UI with `Configure…` flow.
- **Risks/study notes:** Time-dependent summary strings with `%1/%2` must read naturally; color-temperature “cool/warm” semantics should stay consistent.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_nighttime.po`
- **Purpose:** Shared day/night cycle configuration KCM (for Night Light, dynamic wallpapers, etc.).
- **Key symbols/config:** Source of sunrise/sunset times (location vs custom), transition duration, manual lat/long, sun-path messages.
- **Dependencies/integration:** Depends on geolocation services (notably GeoClue2) and map interaction (`WorldMap.qml`).
- **Risks/study notes:** Privacy/location disclosure text and polar-day/night fallback warnings are critical UX clarifications.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_notifications.po`
- **Purpose:** Notification KCM translation for system and per-app behavior.
- **Key symbols/config:** DND auto-enable conditions, popup behavior/location/timeout, history/badges/progress display, per-event sound/popup toggles.
- **Dependencies/integration:** Integrates with Plasma notifications widget, app/event source model, optional sound preview/file selection.
- **Risks/study notes:** If Plasma is not current notification provider, warning strings are key for troubleshooting; many toggles need precise oppositional wording.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_regionandlang.po`
- **Purpose:** Region/language KCM localization for language order and locale formats.
- **Key symbols/config:** Format categories (numbers/time/currency/etc.), binary dialect choices (IEC/JEDEC/SI), locale generation/install feedback.
- **Dependencies/integration:** Interacts with `localectl`, `locale-gen`, distro helpers (`check-language-support`), and package installation flows.
- **Risks/study notes:** Operational errors/authorization messages are important for supportability; placeholder-rich examples must keep structure intact.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_soundtheme.po`
- **Purpose:** Sound theme KCM localization (notification sound themes, preview, install).
- **Key symbols/config:** Fallback “FreeDesktop” theme naming/description; install status and invalid-archive handling.
- **Dependencies/integration:** Sound theme inheritance display (`Based on: %2`) and per-sound preview actions.
- **Risks/study notes:** Preview failure messages should remain diagnostic; plural handling is simple (`nplurals=1`) but still must preserve `%1/%2`.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_style.po`
- **Purpose:** Application style KCM translation, including icon/toolbar behavior and GTK style integration.
- **Key symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes; GTK theme install/preview strings.
- **Dependencies/integration:** Bridges Qt/KDE widget style settings and GNOME/GTK theme configuration.
- **Risks/study notes:** Style-config error messages are user-facing diagnostics; wording should clearly separate KDE style vs GTK style scopes.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_users.po`
- **Purpose:** User accounts KCM localization including password, avatar, account type, fingerprint enrollment.
- **Key symbols/config:** Fingerprint feedback/error strings, account creation/deletion flows, KWallet password sync prompt, logged-in-user restrictions.
- **Dependencies/integration:** Integrates with fingerprint backend, account management privileges, image crop/resize pipeline, and KWallet UX.
- **Risks/study notes:** Security-sensitive actions (delete user, admin demotion, password/fingerprint) require exact and unambiguous translation.

## `sources/desktop/plasma-workspace/po/zh_TW/kcm_wallpaper.po`
- **Purpose:** Wallpaper KCM translation (basic shell for wallpaper type/plugin selection).
- **Key symbols/config:** “Set for all screens”, wallpaper type selector, “Get New Plugins…”.
- **Dependencies/integration:** Connects wallpaper plugin architecture and multi-screen behavior.
- **Risks/study notes:** Small file, but wording for “all screens” is behavior-critical in multi-monitor setups.

## `sources/desktop/plasma-workspace/po/zh_TW/kcminit.po`
- **Purpose:** Translation for `KCMInit` utility that runs KCM startup initialization.
- **Key symbols/config:** CLI/help strings for listing startup modules and running specific module.
- **Dependencies/integration:** Startup-time control-module initialization path.
- **Risks/study notes:** File appears old (2008 revision) vs newer POT date; potential stale terminology risk.

## `sources/desktop/plasma-workspace/po/zh_TW/kded_devicenotifications.po`
- **Purpose:** KDED device notification daemon localization (display + USB connect/disconnect notices).
- **Key symbols/config:** Notification titles/messages for detected/removed displays and USB devices.
- **Dependencies/integration:** Consumed by `devicenotifications.cpp` runtime device events.
- **Risks/study notes:** Generic fallback vs named-device variants (`%1`) must remain coherent to avoid confusing hardware alerts.

## `sources/desktop/plasma-workspace/po/zh_TW/kded_donationmessage.po`
- **Purpose:** Donation reminder notification translation.
- **Key symbols/config:** Notification title/body and action buttons (“Donate…”, “No Thanks”).
- **Dependencies/integration:** KDED module emits periodic or policy-based donation prompts.
- **Risks/study notes:** CTA wording should stay concise per source comments; tone should remain respectful/non-coercive.

## `sources/desktop/plasma-workspace/po/zh_TW/kded_geotimezoned.po`
- **Purpose:** Geolocation-based timezone daemon message localization.
- **Key symbols/config:** OSD strings for timezone/clock updates and refresh-in-progress/error conditions.
- **Dependencies/integration:** Tied to geolocation-to-timezone resolution and system time update pipeline.
- **Risks/study notes:** OSD strings marked “keep short”; truncation risk on narrow displays if expanded too much.

## `sources/desktop/plasma-workspace/po/zh_TW/kfontinst.po`
- **Purpose:** Large localization set for KDE Font Installer/Viewer/Printer/KCM and KIO font backend.
- **Key symbols/config:** Install location choice (personal/system), duplicate scan/remove flows, enable/disable/move/export groups, backend error taxonomy.
- **Dependencies/integration:** Deep integration with fontconfig, KIO (`fonts:/`), backend daemon, print/view tools, group model, Unicode preview metadata.
- **Risks/study notes:** High complexity and many destructive operations; confirmation/error strings are critical for safe font management and recovery.

## `sources/desktop/plasma-workspace/po/zh_TW/kio_applications.po`
- **Purpose:** Translation for `applications:/` KIO worker labels and folder errors.
- **Key symbols/config:** Root labels “Applications/Programs”, unknown application folder error.
- **Dependencies/integration:** Used by KIO virtual filesystem browsing app entries.
- **Risks/study notes:** Very small and old translation set; ensure consistency with modern app-launcher terminology.

## `sources/desktop/plasma-workspace/po/zh_TW/kio_desktop.po`
- **Purpose:** Translation for `desktop:/` KIO worker root label.
- **Key symbols/config:** “Desktop Folder” string.
- **Dependencies/integration:** Virtual desktop-folder IO path naming.
- **Risks/study notes:** Minimal scope; low maintenance cost but potentially stale due old revision date.

