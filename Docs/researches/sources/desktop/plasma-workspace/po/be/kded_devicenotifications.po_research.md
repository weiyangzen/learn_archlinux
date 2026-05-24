# Research: sources/desktop/plasma-workspace/po/be/kded_devicenotifications.po

Source group: `group-012710-1f38167e5bfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/be/freespacenotifier.po`
- **Purpose:** Belarusian localization for low-disk-space notifier UI and settings.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; actions like “Open in Filelight/File Manager”, “Configure Warning”.
- **Dependencies/integration:** Tied to `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and prefs `.ui`; formats `%1/%2/%3` for partition + free space.
- **Risks:** Several `#, fuzzy` entries and some empty `msgstr` values; new percentage-based warning text may be partially stale.
- **Study notes:** Verify threshold semantics (“MiB and percentage” conjunction) and placeholder ordering in notification strings.

### `sources/desktop/plasma-workspace/po/be/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; unit states (`Running/Starting/Failed`); add-menu actions for Application/Login/Logout scripts.
- **Dependencies/integration:** QML UI (`ui/main.qml`, `ui/entry.qml`) + backend (`unit.cpp`) with journald/systemd status and logs.
- **Risks:** Multiple `fuzzy` accessibility labels; potential drift between visible text and accessibility strings.
- **Study notes:** Check consistency of “Add New” wording and script execution requirements (executable bit prompts).

### `sources/desktop/plasma-workspace/po/be/kcm_colors.po`
- **Purpose:** Localization for color scheme management, editor, and CLI apply tool.
- **Important symbols/config:** `colorssettings.kcfg` (`colorScheme`, `accentColor`, `accentColorFromWallpaper`); many editor labels; `plasma-apply-colorscheme` CLI messages.
- **Dependencies/integration:** Integrates KCM UI/QML, scheme editor dialogs, and command-line theme application.
- **Risks:** Many untranslated/new strings (empty `msgstr`) and some fuzzy entries; high surface area for regressions.
- **Study notes:** Prioritize coverage for new delete-tooltip states and frame/outline contrast controls.

### `sources/desktop/plasma-workspace/po/be/kcm_componentchooser.po`
- **Purpose:** Localization for default-application selection by category (Internet/Multimedia/Documents/Utilities/Map).
- **Important symbols/config:** Component chooser modules (browser, calendar, email, terminal, etc.); MIME compatibility warning/override overlay.
- **Dependencies/integration:** Backend component chooser classes + QML (`ComponentOverlay.qml`, `main.qml`), MIME association workflows.
- **Risks:** Some fuzzy/missing strings (notably newer calendar labels).
- **Study notes:** Validate terminology for “force open” vs standard association changes.

### `sources/desktop/plasma-workspace/po/be/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM and apply tool, including launch feedback settings.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeouts; `plasma-apply-cursortheme` options (list/apply/size).
- **Dependencies/integration:** Pointer theme install/remove flows, session restart notice, and launch animation UI.
- **Risks:** Ongoing “cursor”→“pointer” terminology migration has many fuzzy strings; inconsistency likely.
- **Study notes:** Confirm all user-facing terms consistently use “pointer” in Belarusian.

### `sources/desktop/plasma-workspace/po/be/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) selection/install/remove and CLI apply.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), filters (`All/Light/Dark/Color scheme compatible`), “Follows color scheme”.
- **Dependencies/integration:** KCM backend install/remove + `plasma-apply-desktoptheme`.
- **Risks:** Some new delete-tooltip strings are untranslated/fuzzy.
- **Study notes:** Check distinction between “theme” vs “Plasma style” in all labels.

### `sources/desktop/plasma-workspace/po/be/kcm_feedback.po`
- **Purpose:** Localization for KDE telemetry/user-feedback preferences.
- **Important symbols/config:** Central-disable warning; privacy explanation text; “View sent data”.
- **Dependencies/integration:** QML-only settings page for telemetry level and privacy guidance.
- **Risks:** Main explanatory paragraph changed; fuzzy state indicates possible mismatch with current privacy wording.
- **Study notes:** Re-check policy-link flow split between body text and separate “Read more” label.

### `sources/desktop/plasma-workspace/po/be/kcm_fonts.po`
- **Purpose:** Localization for font roles and rendering controls.
- **Important symbols/config:** Font roles (`General`, `Fixed`, `Small`, etc.), anti-aliasing, subpixel mode, hinting, forced DPI (`X11`).
- **Dependencies/integration:** QML UI + `kxftconfig.cpp` rendering enums and warnings about scaling/display fonts.
- **Risks:** Some new warnings are fuzzy/untranslated; unit wording may be inconsistent (`pt` rendering).
- **Study notes:** Validate technical terms (hinting/subpixel/DPI) and safety warnings around tiny/huge fonts.

### `sources/desktop/plasma-workspace/po/be/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM install/select/remove.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), archive install statuses, delete constraints (active/system themes).
- **Dependencies/integration:** Backend installer + QML list/actions.
- **Risks:** New delete tooltip strings partially untranslated/fuzzy.
- **Study notes:** Ensure archive file filter wording matches supported formats.

### `sources/desktop/plasma-workspace/po/be/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic day/night + idle interval; snapshot/save-current-theme UI.
- **Dependencies/integration:** Applies multi-domain settings (colors, icons, fonts, layout, etc.) from one package.
- **Risks:** Large number of new strings are fuzzy or empty (day/night controls, snapshot dialog, selectors).
- **Study notes:** High-priority file for completeness due broad user impact and many new features.

### `sources/desktop/plasma-workspace/po/be/kcm_nightlight.po`
- **Purpose:** Localization for Night Light mode and color-temperature controls.
- **Important symbols/config:** Switching modes (`Always off/on`, `Sunrise and sunset`), day/night Kelvin sliders, transition info text.
- **Dependencies/integration:** QML UI for schedule selection + temperature tuning.
- **Risks:** Several fuzzy/new strings; mode names recently changed.
- **Study notes:** Verify wording clarity for “day light temperature” vs “night light temperature”.

### `sources/desktop/plasma-workspace/po/be/kcm_notifications.po`
- **Purpose:** Localization for notification behavior (global + per-app/per-event).
- **Important symbols/config:** DND toggles/conditions, popup placement & timeout, history/badges/progress display, sound selection/reset.
- **Dependencies/integration:** KCM backend + `SourcesPage` app/service event configuration.
- **Risks:** Some renamed action labels are fuzzy; possible confusion between system vs app config entry points.
- **Study notes:** Confirm consistency of “Do Not Disturb” phrasing across global and per-app contexts.

### `sources/desktop/plasma-workspace/po/be/kcm_regionandlang.po`
- **Purpose:** Localization for language/locale/regional formats and locale generation workflow.
- **Important symbols/config:** Binary dialect models (IEC/JEDEC/Metric), locale categories (numbers/time/currency/etc.), helper error messages (`localectl`, `locale-gen`, package install).
- **Dependencies/integration:** UI models + distro-specific generators (Ubuntu path, glibc tooling) and privileged helper.
- **Risks:** Some fuzzy updates around wording/format placeholders; backend error messages include multi-arg expansions.
- **Study notes:** Verify all `%1/%2` messages and technical terms stay precise for troubleshooting.

### `sources/desktop/plasma-workspace/po/be/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme selection/installation and preview.
- **Important symbols/config:** Fallback theme (`FreeDesktop`), install status messages, preview controls, archive format chooser.
- **Dependencies/integration:** KCM backend installer + QML preview actions tied to notification sounds.
- **Risks:** Many key strings currently untranslated (empty `msgstr`), including status and file dialog text.
- **Study notes:** High-priority localization gap; missing translations affect core usability.

### `sources/desktop/plasma-workspace/po/be/kcm_style.po`
- **Purpose:** Localization for Qt widget style, icon/menu display options, toolbar label policy, and GTK theme integration.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes; GTK archive import.
- **Dependencies/integration:** Style backend + QML popup pages (`EffectSettingsPopup`, `GtkStylePage`).
- **Risks:** Mostly stable; minor risk from archive validation wording and style-config load errors.
- **Study notes:** Check consistency of “toolbar label” terminology vs UI mode names.

### `sources/desktop/plasma-workspace/po/be/kcm_users.po`
- **Purpose:** Localization for user management, password changes, avatars, and fingerprint enrollment.
- **Important symbols/config:** Fingerprint feedback/error states, account type constraints, deletion flows (including logged-in-user edge cases), KWallet prompt.
- **Dependencies/integration:** QML user pages + backend user save/crop/resize operations.
- **Risks:** Some new safety/tooltip strings are untranslated/fuzzy; sensitive flows (delete/change username) depend on clear wording.
- **Study notes:** Validate biometric instruction text (press vs swipe) and destructive-action dialogs carefully.

### `sources/desktop/plasma-workspace/po/be/kcminit.po`
- **Purpose:** Localization for `KCMInit` startup-initialization CLI.
- **Important symbols/config:** “List modules run at startup”, “Configuration module to run”.
- **Dependencies/integration:** Startup path for Control Modules initialization.
- **Risks:** Low; minimal string surface.
- **Study notes:** Confirm naming consistency for module/startup terminology.

### `sources/desktop/plasma-workspace/po/be/kded_devicenotifications.po`
- **Purpose:** Localization for device connect/disconnect notifications (display + USB).
- **Important symbols/config:** Titles (“Display Detected/Removed”, “USB Device Detected/Removed”) and per-device `%1` body messages.
- **Dependencies/integration:** `kded` device notification daemon events.
- **Risks:** Several fuzzy updates due wording shift from “plugged/unplugged” to “connected/disconnected”.
- **Study notes:** Ensure terminology matches modern hotplug messaging and avoids ambiguity.

### `sources/desktop/plasma-workspace/po/be/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation reminder notification.
- **Important symbols/config:** Title/body CTA and short action buttons (“Donate…”, “No Thanks”).
- **Dependencies/integration:** `kded` periodic donation-message module.
- **Risks:** CTA string is fuzzy; punctuation/ellipsis changed.
- **Study notes:** Keep CTA concise and action-oriented to fit notification button space.

