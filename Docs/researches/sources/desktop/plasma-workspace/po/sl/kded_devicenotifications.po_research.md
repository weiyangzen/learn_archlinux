# Research: sources/desktop/plasma-workspace/po/sl/kded_devicenotifications.po

Source group: `group-013000-d30934546e6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/sl/freespacenotifier.po`
- **Purpose:** Slovenian localization for Plasma low-disk-space notifier UI, warnings, and settings text.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; actions like “Open in Filelight/File Manager”, “Configure Warning…”.
- **Dependencies implied by strings:** Filelight integration, file manager launch, KConfigXT (`.kcfg`), prefs UI (`freespacenotifier_prefs_base.ui`).
- **Integration role:** Feeds translated strings into notifier module and settings KCM at runtime via KDE i18n.
- **Risks / study notes:** Placeholder integrity (`%1/%2/%3`) and condition wording (“MiB and percentage”) must stay exact; old obsolete messages show behavior evolution worth checking in `module.cpp`.

### `sources/desktop/plasma-workspace/po/sl/kcm_autostart.po`
- **Purpose:** Slovenian translations for Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (absolute URL, exists, readable, file); unit states in `unit.cpp` (Running/Failed/etc.); QML actions for add/remove/start/stop and logs refresh.
- **Dependencies implied by strings:** systemd unit status/control, journal log access, executable bit checks for login/logout scripts.
- **Integration role:** Localizes both backend error reporting and QML frontend controls for session autostart management.
- **Risks / study notes:** Many accessibility/context markers (`@label`, `@action`) must remain semantically aligned; verify translations around “Not autostarted yet” and restart-dependent status messaging.

### `sources/desktop/plasma-workspace/po/sl/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; install/open/remove/edit scheme flows; disabled/inactive effects options.
- **Dependencies implied by strings:** KColorScheme editor UI, scheme file handling (`*.colors`), wallpaper-derived accent color path, CLI parsing of SVG color names/hex.
- **Integration role:** Supplies text for advanced color editing, preview widgets, and command-line application feedback.
- **Risks / study notes:** Very high placeholder density and terminology consistency risk (active/inactive/neutral/negative); check grammar around warnings and destructive prompts.

### `sources/desktop/plasma-workspace/po/sl/kcm_componentchooser.po`
- **Purpose:** Translates Default Applications KCM (browser, mail, terminal, media, map, etc.).
- **Important symbols/config:** Per-component chooser labels; overlay actions for MIME reassignment (“Open All in %1”, “Force All…”); warning when selected app lacks advertised MIME support.
- **Dependencies implied by strings:** MIME association handling, application model enumeration, QML overlay details page.
- **Integration role:** User-facing layer for selecting preferred handlers and optionally forcing MIME mappings.
- **Risks / study notes:** Critical to preserve distinction between “advertised support” vs “may still open”; placeholder `%1/%2` MIME/app combinations should be validated.

### `sources/desktop/plasma-workspace/po/sl/kcm_cursortheme.po`
- **Purpose:** Localization for cursor theme KCM, launch-feedback dialog, and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch-feedback timeouts; install/remove theme UX; CLI options for listing/applying theme and size override.
- **Dependencies implied by strings:** XCursor theme archives, Plasma session restart behavior, task manager launch feedback animation controls.
- **Integration role:** Connects pointer theme management and startup feedback configuration in one translated surface.
- **Risks / study notes:** Restart-required messaging appears in multiple places; confirm consistency of “theme applied but requires restart” path.

### `sources/desktop/plasma-workspace/po/sl/kcm_desktoptheme.po`
- **Purpose:** Slovenian strings for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config:** `desktopthemesettings.kcfg` key `name`; filtering themes (all/light/dark/color-scheme compatible); install/get/edit/remove.
- **Dependencies implied by strings:** theme archive installation, CLI theme lookup/apply/list.
- **Integration role:** Localizes both GUI and CLI workflows for setting Plasma style package.
- **Risks / study notes:** Deletion safeguards (active/system theme) are important UX safety text; watch formatting around quoted `%1`.

### `sources/desktop/plasma-workspace/po/sl/kcm_feedback.po`
- **Purpose:** Translation of User Feedback KCM explaining telemetry/privacy and data-level controls.
- **Important symbols/config:** Central-disable warning, privacy-policy link text, “view sent data” and component-level selector (“Plasma”).
- **Dependencies implied by strings:** KDE feedback framework and policy links rendered in QML.
- **Integration role:** Communicates consent model and what is sent.
- **Risks / study notes:** Privacy wording must remain precise and non-ambiguous; legal/expectation sensitivity is high.

### `sources/desktop/plasma-workspace/po/sl/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font roles, anti-aliasing, hinting, subpixel rendering, DPI).
- **Important symbols/config:** KCFG keys (`font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`, `forceFontDPI`); enumerations for hinting/subpixel modes.
- **Dependencies implied by strings:** X11-specific DPI forcing, rendering backend options, global scaling integration.
- **Integration role:** Provides translated labels/tooltips for typography/rendering controls affecting desktop-wide appearance.
- **Risks / study notes:** Technical tooltip content is dense; mistranslation can cause misconfiguration. Keep unit strings (`pt`, `%1 pt`) and lower-bound guard (“4pt”) exact.

### `sources/desktop/plasma-workspace/po/sl/kcm_icons.po`
- **Purpose:** Slovenian catalog for icon theme KCM installation/removal flows.
- **Important symbols/config:** Theme key `Theme` in `iconssettingsbase.kcfg`; install progress texts; deletion restrictions for active/system themes.
- **Dependencies implied by strings:** archive extraction of icon themes and QML selection UI.
- **Integration role:** User text for choosing and managing icon themes.
- **Risks / study notes:** Error text includes partial-success install case; ensure that nuance is retained for troubleshooting.

### `sources/desktop/plasma-workspace/po/sl/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM, day/night automatic switching, and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, `automaticLookAndFeel`, idle-delay settings; `lnftool` options (`--apply`, list, prevent disable auto mode, reset layout).
- **Dependencies implied by strings:** global theme packages, day/night scheduler, idle detection, optional desktop layout reset.
- **Integration role:** Orchestrates cross-KCM appearance bundles (colors/icons/fonts/plasma style/layout etc.) via translated confirmation and option text.
- **Risks / study notes:** Highest behavioral impact strings are layout-destructive warnings; keep them explicit. Verify consistency between “simple” and “more options” apply scopes.

### `sources/desktop/plasma-workspace/po/sl/kcm_nightlight.po`
- **Purpose:** Translation for Night Light KCM (blue light filter) basic schedule and temperature controls.
- **Important symbols/config:** Switching modes (always off/on/sunrise-sunset), day/night Kelvin sliders and labels.
- **Dependencies implied by strings:** day/night timing source, color temperature engine in display stack.
- **Integration role:** Frontend text for enabling and tuning warm/cool screen profile transitions.
- **Risks / study notes:** Time-transition phrases include two timestamps; placeholder order correctness is essential.

### `sources/desktop/plasma-workspace/po/sl/kcm_nighttime.po`
- **Purpose:** Localization for shared day/night cycle settings (used by Night Light, dynamic wallpapers, etc.).
- **Important symbols/config:** Mode selection (location-based vs custom times), sunrise/sunset times, transition duration, auto/manual location, latitude/longitude.
- **Dependencies implied by strings:** GeoClue2 or other location providers, map widget with zoom, solar event calculation.
- **Integration role:** Provides centralized cycle configuration consumed by other time-based features.
- **Risks / study notes:** Polar day/night failure messaging is important edge-case UX; keep distinctions between day/night/unreliable cases.

### `sources/desktop/plasma-workspace/po/sl/kcm_notifications.po`
- **Purpose:** Slovenian translations for Notifications KCM, including Do Not Disturb, popup behavior, per-app events.
- **Important symbols/config:** global toggles (DND triggers: mirroring, screen sharing, fullscreen), popup timeout/location, badges, job progress, per-event sound/popup/history.
- **Dependencies implied by strings:** notification plasmoid presence, app/service source model, sound preview, keyboard shortcut binding.
- **Integration role:** Central UI language for system-wide and app-specific notification policy.
- **Risks / study notes:** Many near-similar toggles can confuse if wording drifts; keep “show popup/history/badges” distinctions strict.

### `sources/desktop/plasma-workspace/po/sl/kcm_regionandlang.po`
- **Purpose:** Localization for Region & Language KCM (language priority, locales, formats, measurement/binary dialects).
- **Important symbols/config:** option groups (Language, Numbers, Time, Currency, Measurements, Paper Size, Address, Name, Phone, Data sizes); binary dialect models (IEC/JEDEC/SI); locale generation/install workflow messages.
- **Dependencies implied by strings:** `localectl`, `locale-gen`, distro helpers (`check-language-support`), privileged helper for `/etc/locale.gen`, possible package installation.
- **Integration role:** Translated UX for locale selection plus backend status/error reporting during generation and language support install.
- **Risks / study notes:** Operational errors are actionable; message precision matters. Also includes unsupported-language guidance and restart requirements.

### `sources/desktop/plasma-workspace/po/sl/kcm_soundtheme.po`
- **Purpose:** Translation for Sound Theme KCM (choose/install/preview notification sound themes).
- **Important symbols/config:** built-in fallback theme “FreeDesktop”; enable notification sounds toggle; inherited theme display; archive file filters and install result pluralization.
- **Dependencies implied by strings:** archive extraction, sound playback preview, freedesktop sound theme spec fallback.
- **Integration role:** User-facing layer for notification sound set management and validation feedback.
- **Risks / study notes:** Preview failure text `%1` should remain clear for diagnosis; plural forms for install success must stay grammatically correct.

### `sources/desktop/plasma-workspace/po/sl/kcm_style.po`
- **Purpose:** Localization for Application Style KCM (Qt widget style, icon/menu visibility, toolbar label style, GTK theme integration).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label configs; GTK theme archive validation and file picker filters.
- **Dependencies implied by strings:** Qt style plugins, GTK theme bridge page, optional style-specific config dialogs.
- **Integration role:** Translates both style selection and supplementary icon/toolbar/GTK controls.
- **Risks / study notes:** “Failed to apply selected style” is key runtime failure; keep style names and `%1` interpolation intact.

### `sources/desktop/plasma-workspace/po/sl/kcm_users.po`
- **Purpose:** Slovenian strings for Users KCM: account creation/editing, password changes, avatar, fingerprint enrollment, account deletion safeguards.
- **Important symbols/config:** fingerprint error/status taxonomy (`No device`, `Swipe too short`, `enrollment failed`, storage full, disconnected); account type (Standard/Administrator); delete-with/without-files logic; KWallet password follow-up prompt.
- **Dependencies implied by strings:** fingerprint device/daemon, privilege escalation for user changes, image crop/resize pipeline, KWallet integration.
- **Integration role:** Complete localized UX for local account lifecycle and authentication-factor management.
- **Risks / study notes:** High-stakes operations (delete user, privilege downgrade) rely on precise warning text; many conditional tooltips tied to logged-in state must stay unambiguous.

### `sources/desktop/plasma-workspace/po/sl/kcm_wallpaper.po`
- **Purpose:** Minimal catalog for Wallpaper KCM.
- **Important symbols/config:** “Set for all screens”, wallpaper type selector, plugin acquisition action.
- **Dependencies implied by strings:** wallpaper plugin system and per-screen application logic.
- **Integration role:** Base localization for wallpaper chooser shell UI.
- **Risks / study notes:** Small file but functionally important wording around multi-screen scope.

### `sources/desktop/plasma-workspace/po/sl/kcminit.po`
- **Purpose:** Translation for `kcminit` command-line startup initializer.
- **Important symbols/config:** CLI description, list-startup-modules option, “configuration module to run”.
- **Dependencies implied by strings:** startup execution of control modules/KCM initialization hooks.
- **Integration role:** Localizes utility help/output used mostly by developers/admins.
- **Risks / study notes:** Very old PO revision relative to POT date suggests potential stale terminology.

### `sources/desktop/plasma-workspace/po/sl/kded_devicenotifications.po`
- **Purpose:** Slovenian notifications for KDED device events (display/USB connect-disconnect).
- **Important symbols/config:** Titles and bodies for “Display Detected/Removed”, “USB Device Detected/Removed”, with optional device-name `%1`.
- **Dependencies implied by strings:** hardware event monitoring via KDED module.
- **Integration role:** User-visible runtime system notifications for plug/unplug events.
- **Risks / study notes:** Ensure neutral grammar when `%1` device name absent/present; actionability is low but clarity should be immediate.

### `sources/desktop/plasma-workspace/po/sl/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation reminder notification.
- **Important symbols/config:** notification title/body and short action buttons (“Donate…”, “No Thanks”).
- **Dependencies implied by strings:** KDED notification scheduling module.
- **Integration role:** Handles periodic fundraising message UX.
- **Risks / study notes:** Tone should stay polite and concise; button brevity requirement is explicitly documented in context.

### `sources/desktop/plasma-workspace/po/sl/kded_geotimezoned.po`
- **Purpose:** Translation for automatic time-zone update daemon messages.
- **Important symbols/config:** OSD messages for timezone/clock changes, refresh-in-progress guard, invalid timezone error.
- **Dependencies implied by strings:** geolocation-based timezone resolution and system clock update path.
- **Integration role:** Communicates background timezone corrections to users.
- **Risks / study notes:** `%1/%2` in short OSD strings must remain compact and accurate; avoid ambiguity between timezone name and time value.

