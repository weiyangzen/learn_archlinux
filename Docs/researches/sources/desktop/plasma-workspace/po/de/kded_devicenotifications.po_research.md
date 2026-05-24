# Research: sources/desktop/plasma-workspace/po/de/kded_devicenotifications.po

Source group: `group-012751-c62ac1c562e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/de/freespacenotifier.po`
- **Purpose:** German localization for the low-disk-space notifier module (`freespacenotifier`, `module.cpp`, prefs UI, `.kcfg`).
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; actions like “Open in Filelight/File Manager”, warning text with `%1/%2/%3`.
- **Dependencies:** KDE i18n (`kde-format`), runtime strings from C++/QML/UI/KConfigXT.
- **Integration role:** Supplies user-facing warning/config text for disk-space alerts in Plasma.
- **Risks:** Placeholder/order errors in `%`/MiB messages, inconsistent “Root/Home/Partition” terminology, old obsolete strings may confuse translators.
- **Study notes:** Validate plural/spacing around `%` and confirm warning logic text matches current threshold semantics.

### `sources/desktop/plasma-workspace/po/de/kcm_autostart.po`
- **Purpose:** German catalog for Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; unit states in `unit.cpp`; QML actions (“Add New”, login/logout scripts, logs refresh, start/stop).
- **Dependencies:** Plasma KCM UI (QML), systemd unit state/journal integration.
- **Integration role:** Localizes configuration and diagnostics for session autostart management.
- **Risks:** Mismatch between systemd semantics and translated status labels; accessibility context strings must remain precise.
- **Study notes:** Check consistency of script-type labels (“Login/Logout/Pre-startup”) and executable-file warnings.

### `sources/desktop/plasma-workspace/po/de/kcm_colors.po`
- **Purpose:** Large German localization set for Colors KCM + color-scheme editor + `plasma-apply-colorscheme`.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, disabled/inactive effects, CLI messaging for theme/apply/list.
- **Dependencies:** KConfigXT, Qt UI forms, QML, command-line helper tool.
- **Integration role:** Drives both GUI and CLI user messaging for color schemes/accent color workflows.
- **Risks:** High placeholder density and many context-bound color-role terms; terminology drift across “inactive/disabled/active”.
- **Study notes:** Prioritize context checks for role names and effect labels; verify translated warnings for low contrast/unsupported files.

### `sources/desktop/plasma-workspace/po/de/kcm_componentchooser.po`
- **Purpose:** German strings for default-app chooser KCM (browser, mail, file manager, etc.).
- **Important symbols/config:** Component chooser subclasses (`componentchooser*.cpp`), MIME association overlay actions (“Open All in %1”, force mapping).
- **Dependencies:** MIME association backend + QML pages.
- **Integration role:** User-facing defaults selection and MIME reassignment prompts.
- **Risks:** Action wording can imply stronger behavior than intended (“Force All”); category labels must stay distinct.
- **Study notes:** Verify consistency between “default app” and “file-type association” language.

### `sources/desktop/plasma-workspace/po/de/kcm_cursortheme.po`
- **Purpose:** German localization for cursor theme KCM, launch feedback dialog, and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeouts, install/remove/overwrite prompts.
- **Dependencies:** Cursor theme archive handling, KConfig, command-line apply tool.
- **Integration role:** Covers pointer theme management and related launch animation settings.
- **Risks:** “icon theme archive” wording appears in cursor context; could confuse users if source text remains mixed.
- **Study notes:** Check distinction between pointer theme vs icon theme terms and restart-required notices.

### `sources/desktop/plasma-workspace/po/de/kcm_desktoptheme.po`
- **Purpose:** German catalog for Plasma Style (desktop theme) KCM + `plasma-apply-desktoptheme`.
- **Important symbols/config:** Theme install/remove errors, filter modes (all/light/dark/color-scheme compatible), deletion constraints.
- **Dependencies:** Plasma package/theme infrastructure, CLI helper.
- **Integration role:** Localizes selection and lifecycle operations for Plasma styles.
- **Risks:** Similar terminology to “Global Theme” and “Color Scheme” can blur user mental model.
- **Study notes:** Keep “Plasma Style” vs “Theme” wording consistent across UI and CLI messages.

### `sources/desktop/plasma-workspace/po/de/kcm_feedback.po`
- **Purpose:** German strings for user-feedback/privacy KCM.
- **Important symbols/config:** Central-disable notice, privacy assurances, “View sent data”.
- **Dependencies:** KDE telemetry/user-feedback framework.
- **Integration role:** Communicates consent scope and transparency UX.
- **Risks:** Privacy wording is sensitive; translation ambiguity can create compliance/trust issues.
- **Study notes:** Re-check legal tone and anonymity claims against upstream policy text.

### `sources/desktop/plasma-workspace/po/de/kcm_fonts.po`
- **Purpose:** German localization for Fonts KCM (font roles, anti-aliasing, hinting, DPI forcing).
- **Important symbols/config:** `forceFontDPI` (X11), font role entries, subpixel/hinting enumerations, warnings about small/large fonts.
- **Dependencies:** Fontconfig/Xft behavior, QML UI, KConfigXT.
- **Integration role:** User guidance and setting labels for system font rendering.
- **Risks:** Technical tooltip text is dense; mistranslation may cause harmful DPI usage.
- **Study notes:** Verify platform caveats (X11-focused DPI forcing) and terminology for subpixel orders.

### `sources/desktop/plasma-workspace/po/de/kcm_icons.po`
- **Purpose:** German catalog for icon-theme KCM.
- **Important symbols/config:** Current icon theme entry, archive install/open errors, install progress text, remove restrictions.
- **Dependencies:** Icon theme archive parser/installer, QML.
- **Integration role:** Theme acquisition/selection/removal messaging.
- **Risks:** Partial-install warning must stay clear; users may assume all themes from archive are installed.
- **Study notes:** Review wording around “system-installed cannot delete” and multi-theme archive behavior.

### `sources/desktop/plasma-workspace/po/de/kcm_lookandfeel.po`
- **Purpose:** German localization for Global Theme KCM + `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, automatic day/night switching settings, snapshot/save-current-theme flow, apply scopes (layout vs appearance).
- **Dependencies:** Look-and-feel packages, day/night scheduler, CLI tool.
- **Integration role:** Central orchestration UI for applying multiple appearance subsystems at once.
- **Risks:** High-impact warnings (desktop layout reset) must be unmistakable; delete/apply dialogs are safety-critical.
- **Study notes:** Check clarity of “automatic mode” interactions and snapshot naming collision warning.

### `sources/desktop/plasma-workspace/po/de/kcm_nightlight.po`
- **Purpose:** German strings for Night Light KCM.
- **Important symbols/config:** Switching modes (always off/on/sunrise-sunset), day/night temperature sliders, transition status text.
- **Dependencies:** Night color backend and shared day/night timing.
- **Integration role:** Exposes blue-light filter behavior to end users.
- **Risks:** Ambiguous timing text can mislead users about transition windows.
- **Study notes:** Confirm consistency between “Cool/Warm” labels and Kelvin scale direction.

### `sources/desktop/plasma-workspace/po/de/kcm_nighttime.po`
- **Purpose:** German localization for shared day-night cycle/time-location KCM.
- **Important symbols/config:** Location vs custom times, sunrise/sunset, transition duration, GeoClue info, polar day/night edge-case messages, map controls.
- **Dependencies:** Geolocation service abstraction, map UI.
- **Integration role:** Provides base timing configuration used by Night Light/dynamic wallpaper/theme switching.
- **Risks:** Geolocation privacy text and polar-condition error messaging are user-trust sensitive.
- **Study notes:** Verify service-name fallback text (`%1`) and map interaction prompts for touch vs mouse.

### `sources/desktop/plasma-workspace/po/de/kcm_notifications.po`
- **Purpose:** German catalog for Notifications KCM (system + app-specific settings).
- **Important symbols/config:** Do Not Disturb toggles and auto-conditions, popup location/timeout, history/badges/progress controls, per-event sound/popups.
- **Dependencies:** Notification daemon/plasmoid presence, app event metadata model.
- **Integration role:** Governs notification behavior policy and app-level overrides.
- **Risks:** Misleading labels around DND exceptions/critical notifications can cause missed alerts.
- **Study notes:** Validate distinction between “show popup” vs “show in history” vs “show in DND”.

### `sources/desktop/plasma-workspace/po/de/kcm_regionandlang.po`
- **Purpose:** German localization for Region & Language KCM (locale, formats, language ordering, package generation helpers).
- **Important symbols/config:** Locale categories (numbers/time/currency/etc.), binary dialects (IEC/JEDEC/SI), locale-gen/check-language-support errors, restart/generation notices.
- **Dependencies:** `localectl`, `locale-gen`, distro-specific helpers (Ubuntu), geodata/locale models.
- **Integration role:** Bridges UI locale preferences to system locale generation and language support packages.
- **Risks:** Operational errors are privileged/system-level; unclear translation can block recovery.
- **Study notes:** Inspect technical errors and package-install failure text for actionable precision.

### `sources/desktop/plasma-workspace/po/de/kcm_soundtheme.po`
- **Purpose:** German strings for sound-theme KCM.
- **Important symbols/config:** Fallback “FreeDesktop” theme description, install/archive errors, notification sound enable, preview controls.
- **Dependencies:** Sound theme spec/inheritance, archive extraction, audio preview backend.
- **Integration role:** Lets users pick and test event sounds.
- **Risks:** Missing-sound messages (`%1` theme / `%2` sound) need clear attribution.
- **Study notes:** Confirm plural handling for multi-theme install success and fallback inheritance wording.

### `sources/desktop/plasma-workspace/po/de/kcm_style.po`
- **Purpose:** German localization for application style KCM (Qt style + GTK style integration + icon/toolbar options).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes; GTK theme archive validation.
- **Dependencies:** Qt style plugins, GTK theme handling bridge, QML config popups.
- **Integration role:** Controls visual widget style and related toolbar/icon presentation.
- **Risks:** “Configure style failed” paths are generic; limited diagnostics can frustrate troubleshooting.
- **Study notes:** Check consistency of toolbar label mode terms (“None/Text only/Beside/Below”).

### `sources/desktop/plasma-workspace/po/de/kcm_users.po`
- **Purpose:** German catalog for Users KCM (account management, passwords, avatars, fingerprints).
- **Important symbols/config:** Fingerprint enrollment states/errors, account type constraints, delete-user safety prompts, KWallet password sync prompt.
- **Dependencies:** User-management backend, auth/polkit, fingerprint device stack, image processing.
- **Integration role:** Frontend text for sensitive identity/security operations.
- **Risks:** Security-critical UX wording (delete user, admin downgrade, fingerprint limits) must be exact and non-ambiguous.
- **Study notes:** Verify all permission/error messages preserve causality and safe-next-step guidance.

### `sources/desktop/plasma-workspace/po/de/kcm_wallpaper.po`
- **Purpose:** German localization for Wallpaper KCM.
- **Important symbols/config:** Wallpaper page title, “set for all screens”, wallpaper type selector, plugin acquisition.
- **Dependencies:** Wallpaper plugin system.
- **Integration role:** Minimal UI shell text for wallpaper plugin-based configuration.
- **Risks:** Small catalog; regressions easy to miss due low string count.
- **Study notes:** Ensure terminology aligns with other appearance modules (“plugins” vs “modules”).

### `sources/desktop/plasma-workspace/po/de/kcminit.po`
- **Purpose:** German strings for `kcminit` startup helper CLI.
- **Important symbols/config:** Module listing/run arguments; startup initialization description.
- **Dependencies:** KDE Control Module startup pipeline.
- **Integration role:** Localizes CLI/help output for startup module initialization.
- **Risks:** Metadata is very old (`PO-Revision-Date: 2010`) relative to modern POT; potential stale language/style.
- **Study notes:** Candidate for maintenance refresh; compare with current source options for drift.

### `sources/desktop/plasma-workspace/po/de/kded_devicenotifications.po`
- **Purpose:** German catalog for KDED device notification daemon (display/USB connect-disconnect).
- **Important symbols/config:** Notification titles and body messages for detected/removed display/USB.
- **Dependencies:** Hardware event detection stack + Plasma notifications.
- **Integration role:** End-user hotplug feedback.
- **Risks:** Generic “USB device connected” fallback may hide useful device identity when `%1` unavailable.
- **Study notes:** Confirm event wording consistency between display and USB paths.

### `sources/desktop/plasma-workspace/po/de/kded_donationmessage.po`
- **Purpose:** German strings for periodic KDE donation notification.
- **Important symbols/config:** Notification title/body and two short actions (“Donate…”, “No Thanks”).
- **Dependencies:** KDED donation message plugin + notification system.
- **Integration role:** User-facing fundraising prompt within Plasma session.
- **Risks:** Action labels must remain concise to fit notification UI constraints.
- **Study notes:** Keep tone polite/non-coercive while preserving fundraising intent.

