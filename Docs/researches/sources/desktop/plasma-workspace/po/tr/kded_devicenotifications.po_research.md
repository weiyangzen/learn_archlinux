# Research: sources/desktop/plasma-workspace/po/tr/kded_devicenotifications.po

Source group: `group-013057-bc125042fec8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/tr/freespacenotifier.po`
- **Purpose:** Turkish localization for Plasma free-space notifier (warnings, actions, and settings UI).
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; action labels like “Open in Filelight”.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, `.ui` and `.kcfg` files.
- **Integration role:** Supplies runtime strings for notification text and KCM preferences.
- **Risks:** Placeholder strings with `%1/%2/%3` and percent formatting are sensitive; mistranslation breaks notification clarity.
- **Study notes:** Good coverage of both absolute (MiB) and percentage thresholds; check zero-width character around `%` in some translated lines.

### `sources/desktop/plasma-workspace/po/tr/kcm_autostart.po`
- **Purpose:** Turkish strings for Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation/error lines in `autostartmodel.cpp`; unit states in `unit.cpp`; add/remove/start/stop actions in QML.
- **Dependencies:** `autostartmodel.cpp`, `unit.cpp`, `ui/main.qml`, `ui/entry.qml`.
- **Integration role:** Drives UI/UX messaging for entry lifecycle, logs, and script selection.
- **Risks:** Strong coupling to systemd/unit semantics; mistranslating start/stop/state labels can invert meaning.
- **Study notes:** Includes accessibility contexts (`@label`, `@action:button`), useful for QA of screen-reader labels.

### `sources/desktop/plasma-workspace/po/tr/kcm_colors.po`
- **Purpose:** Large localization set for color-scheme KCM, editor dialogs, CLI apply tool, and previews.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`; editor options/effects; `plasma-apply-colorscheme` CLI messages.
- **Dependencies:** `colors.cpp`, editor C++/UI files, `ui/main.qml`, `plasma-apply-colorscheme.cpp`.
- **Integration role:** Supports both interactive theme editing and command-line theme application messaging.
- **Risks:** Very high placeholder/context density; terms like “accent”, “tint”, “contrast” must stay consistent across modules.
- **Study notes:** Good contextual annotations (`msgctxt`) reduce ambiguity; obsolete entries indicate evolving UX/feature set.

### `sources/desktop/plasma-workspace/po/tr/kcm_componentchooser.po`
- **Purpose:** Localization for default-app/component chooser.
- **Important symbols/config:** Component category prompts (browser, mail, terminal, map, etc.); MIME-association detail/force actions.
- **Dependencies:** `components/componentchooser*.cpp`, `ui/main.qml`, `ui/ComponentOverlay.qml`.
- **Integration role:** User-facing language for selecting and overriding default app bindings.
- **Risks:** MIME warning text is nuanced; mistranslation can hide “forced association” implications.
- **Study notes:** Includes old/obsolete strings showing terminology shifts (e.g., “Dialer” wording changes).

### `sources/desktop/plasma-workspace/po/tr/kcm_cursortheme.po`
- **Purpose:** Turkish localization for cursor theme KCM and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeout settings.
- **Dependencies:** `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, launch-feedback QML, `xcursor` helper.
- **Integration role:** Covers install/remove/select theme flows plus runtime/session restart notices.
- **Risks:** Archive/install error clarity is important for troubleshooting; restart-required messaging must stay explicit.
- **Study notes:** Includes pluralized time strings and “available sizes” hint text tied to cursor package metadata.

### `sources/desktop/plasma-workspace/po/tr/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma style (desktop theme) selection, installation, removal, CLI application.
- **Important symbols/config:** `desktopthemesettings.kcfg` theme name; filter labels (all/light/dark/compatible).
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, `ui/main.qml`.
- **Integration role:** Supplies messaging for both KCM UI and CLI theme operations.
- **Risks:** “Theme vs style” terminology consistency is critical; deletion guard tooltips prevent destructive confusion.
- **Study notes:** Error strings are concise and operationally useful.

### `sources/desktop/plasma-workspace/po/tr/kcm_feedback.po`
- **Purpose:** Localization for Plasma User Feedback privacy/settings page.
- **Important symbols/config:** Central-disable notice, privacy explanation, “View sent data”.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Communicates telemetry opt-in and data transparency.
- **Risks:** Privacy text fidelity is high-stakes; any wording drift can change trust/legal interpretation.
- **Study notes:** Uses KUIT markup (`<nl/>`) for formatted explanatory text.

### `sources/desktop/plasma-workspace/po/tr/kcm_fonts.po`
- **Purpose:** Localization for font configuration KCM (families, AA, hinting, DPI, scaling guidance).
- **Important symbols/config:** `fontssettings.kcfg` families; `forceFontDPI`; subpixel/hinting options (`RGB/BGR`, `Full/Medium/Slight`).
- **Dependencies:** `kxftconfig.cpp`, `ui/main.qml`, `ui/FontWidget.qml`, `.kcfg`.
- **Integration role:** Critical UX guidance around readability/scaling and rendering pipeline choices.
- **Risks:** Technical tooltip content is dense; mistranslation can lead to poor rendering settings.
- **Study notes:** Strong warning text for extreme font sizes and DPI conflicts helps prevent misconfiguration.

### `sources/desktop/plasma-workspace/po/tr/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM.
- **Important symbols/config:** Theme install/open/remove states; active/system-installed deletion guards.
- **Dependencies:** `main.cpp`, `ui/main.qml`, `iconssettingsbase.kcfg`.
- **Integration role:** User messaging for icon theme lifecycle and progress.
- **Risks:** Archive validity/install-partial-success messages need clear distinction.
- **Study notes:** Straightforward file with minimal ambiguity.

### `sources/desktop/plasma-workspace/po/tr/kcm_lookandfeel.po`
- **Purpose:** Localization for global theme (Look and Feel) KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, default light/dark package IDs, automatic day/night and idle interval options.
- **Dependencies:** `lookandfeelsettings.kcfg`, `tool/lnftool.cpp`, extensive QML UI pages.
- **Integration role:** Orchestrates multi-component theming (colors, icons, fonts, layout, etc.) and selective apply behavior.
- **Risks:** High consequence actions (layout reset, permanent delete); warning accuracy is essential.
- **Study notes:** Rich option surface; good use of contextual labels for apply scopes.

### `sources/desktop/plasma-workspace/po/tr/kcm_nightlight.po`
- **Purpose:** Localization for Night Light color-temperature controls.
- **Important symbols/config:** Switching modes (off/on/sunrise-sunset), day/night temperature sliders in Kelvin.
- **Dependencies:** `ui/main.qml`, `ui/DayNightView.qml`.
- **Integration role:** Presents schedule/temperature behavior and transition summaries.
- **Risks:** Time phrasing must remain precise to avoid user misunderstanding of transition windows.
- **Study notes:** Contains many obsolete legacy strings, reflecting architecture split to dedicated nighttime module.

### `sources/desktop/plasma-workspace/po/tr/kcm_nighttime.po`
- **Purpose:** Localization for shared day/night cycle configuration (used by Night Light, dynamic wallpapers, etc.).
- **Important symbols/config:** Mode selection (location-based vs custom), sunrise/sunset, transition duration, GeoClue-based location.
- **Dependencies:** `ui/main.qml`, `ui/SunPath.qml`, `ui/WorldMap.qml`, `ui/TimeField.qml`.
- **Integration role:** Central scheduler for time-based desktop behaviors.
- **Risks:** Geolocation/privacy explanatory text must be accurate; polar-day/night edge-case messages are important.
- **Study notes:** Strong edge-case coverage and map interaction guidance.

### `sources/desktop/plasma-workspace/po/tr/kcm_notifications.po`
- **Purpose:** Localization for notifications KCM (global and per-application behavior).
- **Important symbols/config:** DND toggles/triggers, popup behavior, history/badges, event-level sound/popups.
- **Dependencies:** `kcm.cpp`, `sourcesmodel.cpp`, multiple QML pages (`ApplicationConfiguration`, `SourcesPage`, `PopupPositionDialog`).
- **Integration role:** Governs runtime notification policy and visibility UX.
- **Risks:** DND logic labels are policy-critical; ambiguous translation could cause missed alerts.
- **Study notes:** Good separation between system and app-level controls in strings.

### `sources/desktop/plasma-workspace/po/tr/kcm_regionandlang.po`
- **Purpose:** Localization for language/locale/format KCM with package generation and locale helper workflows.
- **Important symbols/config:** Language inheritance/defaults; binary dialect choices (IEC/JEDEC/SI); locale generation/install errors.
- **Dependencies:** many C++ models (`optionsmodel`, `localelistmodel`, `localegenhelper`, Ubuntu generator), QML pages.
- **Integration role:** Central regional formatting and language stack configuration.
- **Risks:** Very high complexity; wrong terminology can alter user locale behavior expectations.
- **Study notes:** Excellent contextual examples (address/name/units) useful for functional verification.

### `sources/desktop/plasma-workspace/po/tr/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM and sound preview/install flows.
- **Important symbols/config:** fallback theme (“FreeDesktop”), enable-notification-sounds toggle, preview actions.
- **Dependencies:** `kcm_soundtheme.cpp`, `ui/main.qml`.
- **Integration role:** Handles theme selection and validation/preview diagnostics.
- **Risks:** Plural success/error distinctions and “missing sound in theme” messages should remain explicit.
- **Study notes:** Uses inherited-theme display (“Based on”) which aids debugging theme chains.

### `sources/desktop/plasma-workspace/po/tr/kcm_style.po`
- **Purpose:** Localization for application style KCM (Qt style + GTK style integration + toolbar/icon behavior).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes.
- **Dependencies:** `kcmstyle.cpp`, `gtkpage.cpp`, `styleconfdialog.cpp`, QML pages, `.kcfg`.
- **Integration role:** Bridges Qt styling and GTK theme selection/install UI.
- **Risks:** Mislabeling toolbar label mode options can make visual preference controls confusing.
- **Study notes:** Includes preview widget strings from old `.ui` style preview.

### `sources/desktop/plasma-workspace/po/tr/kcm_users.po`
- **Purpose:** Localization for Users KCM (account details, password, avatars, fingerprint enrollment/auth).
- **Important symbols/config:** fingerprint status/error prompts; account type labels; delete-user safety prompts.
- **Dependencies:** `src/fingerprintmodel.cpp`, `src/user.cpp`, `src/usermodel.cpp`, many QML dialogs/pages.
- **Integration role:** Critical account-management UX and auth-related guidance.
- **Risks:** Security-sensitive text (deletion, password, auth limits) must be unambiguous.
- **Study notes:** Extensive finger-specific enrollment guidance indicates deep hardware-state mapping.

### `sources/desktop/plasma-workspace/po/tr/kcm_wallpaper.po`
- **Purpose:** Localization for wallpaper KCM shell UI.
- **Important symbols/config:** wallpaper type selector, “Set for all screens”, plugin acquisition.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Base strings for wallpaper plugin management interface.
- **Risks:** Small file but central action (“all screens”) should remain precise.
- **Study notes:** Minimal and clean, likely delegated plugin-specific text elsewhere.

### `sources/desktop/plasma-workspace/po/tr/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initializer CLI.
- **Important symbols/config:** module listing/startup-run options.
- **Dependencies:** `main.cpp`.
- **Integration role:** User-visible CLI descriptions for startup control-module init.
- **Risks:** Low; mostly command help text.
- **Study notes:** Translator metadata present but this is functionally a small operational file.

### `sources/desktop/plasma-workspace/po/tr/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device notifications (display/USB connect/disconnect).
- **Important symbols/config:** notification titles and generic/device-specific body strings.
- **Dependencies:** `devicenotifications.cpp`.
- **Integration role:** Runtime hotplug user alerts.
- **Risks:** Generic vs named-device wording must stay clear; avoid ambiguity in disconnect events.
- **Study notes:** Contains obsolete “plugged in/went away” variants showing terminology cleanup.

### `sources/desktop/plasma-workspace/po/tr/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation prompt notification.
- **Important symbols/config:** title/body plus short action buttons (“Donate…”, “No Thanks”).
- **Dependencies:** `donationmessage.cpp`.
- **Integration role:** Periodic fundraising notification UX.
- **Risks:** CTA brevity and tone matter; overly long translations harm notification ergonomics.
- **Study notes:** Strings explicitly request shortest possible button forms.

### `sources/desktop/plasma-workspace/po/tr/kded_geotimezoned.po`
- **Purpose:** Localization for geolocation-driven time zone daemon messaging.
- **Important symbols/config:** OSD “time zone changed”, “clock changed”, refresh/already-running, invalid timezone.
- **Dependencies:** `geotimezonemodule.cpp`.
- **Integration role:** Real-time user feedback for automatic timezone updates.
- **Risks:** Time/zone messaging is high-impact; errors should clearly indicate invalid source data vs transient state.
- **Study notes:** OSD brevity constraints are explicitly encoded in contexts.

### `sources/desktop/plasma-workspace/po/tr/kfontinst.po`
- **Purpose:** Extensive localization for KDE Font Installer ecosystem (viewer, printer, KCM, KIO backend, font engine metadata).
- **Important symbols/config:** install scope (personal/system), group management, enable/disable/move/delete workflows, Unicode preview blocks/scripts.
- **Dependencies:** many components (`apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/Fc*`, `viewpart/*`).
- **Integration role:** End-to-end font lifecycle management and diagnostics across GUI/CLI/backend.
- **Risks:** Very high due to volume and operation-critical confirmations; placeholder and HTML/KUIT integrity is essential.
- **Study notes:** Rich taxonomy/localization of Unicode blocks/scripts and font attributes; good target for automated placeholder/markup linting.

### `sources/desktop/plasma-workspace/po/tr/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO slave labels/errors.
- **Important symbols/config:** root labels (“Applications”, “Programs”), unknown folder message.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** Affects virtual filesystem browsing labels in file managers.
- **Risks:** Low; limited string set.
- **Study notes:** Small but user-visible in navigation contexts.

### `sources/desktop/plasma-workspace/po/tr/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO slave label.
- **Important symbols/config:** “Desktop Folder”.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Naming of desktop virtual location in file browsing.
- **Risks:** File appears old (`PO-Revision-Date: 2017`), so potential staleness compared to current POT.
- **Study notes:** Good candidate for freshness review against latest source strings.

