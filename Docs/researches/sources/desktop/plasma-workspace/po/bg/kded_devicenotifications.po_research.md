# Research: sources/desktop/plasma-workspace/po/bg/kded_devicenotifications.po

Source group: `group-012714-8ff415d0eb46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/bg/freespacenotifier.po`
- **Purpose:** Bulgarian localization for low-disk-space notifier UI, config labels, and partition warning messages.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (from `.kcfg`), plus `%1/%2/%3` placeholders in partition warnings.
- **Dependencies:** KDE i18n (`kde-format`), strings referenced from `freespacenotifier.cpp`, `module.cpp`, `.ui`, `.kcfg`.
- **Integration role:** Supplies translated text for runtime notifications and the KCM preferences page.
- **Risks/study notes:** Validate placeholder ordering and punctuation in long warning strings; ensure MiB/% wording remains consistent with actual threshold logic (“and” condition in explanatory text).

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_autostart.po`
- **Purpose:** Localization of Autostart KCM covering app/script entries, systemd unit status/actions, log loading, and add/remove flows.
- **Important symbols/config:** File validation errors (`absolute url`, `exists`, `readable`), unit states (`Running`, `Failed`, etc.), login/logout script labels.
- **Dependencies:** C++ backend (`autostartmodel.cpp`, `unit.cpp`) + QML UI (`ui/main.qml`, `ui/entry.qml`), systemd/journal concepts exposed in strings.
- **Integration role:** User-facing language for managing autostart entries and runtime unit controls.
- **Risks/study notes:** Check terminology consistency for “entry/script/unit”; verify fuzzy/legacy phrasing around “Add New” and status wording remains natural in Bulgarian.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_colors.po`
- **Purpose:** Very large localization set for color scheme management/editor/CLI application.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; many semantic color roles (normal/active/negative/etc.); CLI messages for `plasma-apply-colorscheme`.
- **Dependencies:** KCM backend (`colors.cpp`), editor UI (`editor/*.ui`, `editor/*.cpp`), QML UI, command-line tool strings.
- **Integration role:** Covers install/remove/edit workflows, preview labels/tooltips, and accent-color behavior across Plasma.
- **Risks/study notes:** High placeholder density and repeated semantic terms make consistency drift likely; confirm “theme” vs “color scheme” translation usage and check long tooltip readability.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_componentchooser.po`
- **Purpose:** Localization for default-application selector (browser, mail, map, calendar, terminal, etc.).
- **Important symbols/config:** Category labels and “Open All in %1 / Force All…” actions; MIME support warning messaging.
- **Dependencies:** Component chooser C++ classes + QML overlay/main views.
- **Integration role:** Drives UX for default-handler assignment and MIME conflict explanation.
- **Risks/study notes:** Contains visible `fuzzy` marker and an empty Bulgarian translation for `Calendar:`; this likely yields fallback English in UI.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM and `plasma-apply-cursortheme` CLI, including launch feedback dialog text.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, timeout settings; CLI options for listing/applying theme and explicit size.
- **Dependencies:** Cursor KCM backend, launch-feedback config, QML delegate/main dialog, XCursor theme metadata.
- **Integration role:** User flow for installing/removing/selecting pointer themes and launch animations.
- **Risks/study notes:** Confirm distinction between “icon theme archive” vs pointer theme archive in translated errors; verify pluralized seconds forms in launch feedback.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_desktoptheme.po`
- **Purpose:** Localization of Plasma Style (desktop theme) selection/install/remove and CLI apply tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` key `name`; filters (all/light/dark/color-scheme-compatible).
- **Dependencies:** KCM backend (`kcm.cpp`), QML UI, `plasma-apply-desktoptheme.cpp`.
- **Integration role:** Text layer for Plasma style management.
- **Risks/study notes:** Some strings appear semantically mixed with cursor wording (“theme of the mouse cursor” in desktoptheme tool text), indicating likely source or translation mismatch worth QA.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_feedback.po`
- **Purpose:** Localization for user telemetry/feedback settings.
- **Important symbols/config:** Privacy explanation block, central-disable notice, “View sent data” labels.
- **Dependencies:** QML-only UI strings and KDE feedback framework integration.
- **Integration role:** Communicates consent model and privacy assurance in settings UI.
- **Risks/study notes:** Has fuzzy history and at least one currently empty translated string (`Read more about our privacy policy`), so incomplete localization likely.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_fonts.po`
- **Purpose:** Localization for font selection, anti-aliasing, hinting, subpixel rendering, and DPI force settings.
- **Important symbols/config:** Font role keys (`font`, `fixed`, `smallestReadableFont`, etc.), AA controls, subpixel modes (`RGB/BGR/Vertical`), hinting levels.
- **Dependencies:** `kxftconfig.cpp` mapping of render/hint modes + QML UI warnings/tooltips.
- **Integration role:** Provides explanatory and warning-heavy text for typography rendering controls.
- **Risks/study notes:** Many technical tooltips; ensure translation preserves cautionary meaning about DPI/global scale and doesn’t invert recommendations.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM installation/removal and progress reporting.
- **Important symbols/config:** `Theme` key in `iconssettingsbase.kcfg`; archive validation/install status strings.
- **Dependencies:** `main.cpp` install backend + QML UI.
- **Integration role:** User-visible status during icon theme import and selection.
- **Risks/study notes:** Check spacing and concatenation around “Installing %1 theme…”; ensure singular/plural semantics in partial-success warning are clear.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme management, day/night auto-switch, and snapshot/export of current appearance.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, `automaticLookAndFeel*` keys; `lnftool` CLI options.
- **Dependencies:** KCM QML modules (`DayNightLookAndFeel`, `StaticLookAndFeel`, snapshot dialog) + CLI tool.
- **Integration role:** Central orchestrator UI text for applying bundled appearance/layout settings.
- **Risks/study notes:** High-impact warning text about desktop layout replacement must remain explicit; verify destructive-action dialog phrasing.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_nightlight.po`
- **Purpose:** Localization for Night Light color-temperature mode and schedule controls.
- **Important symbols/config:** Switching modes (`Always off/on`, `Sunrise and sunset`), Kelvin labels `%1 K`, day/night temperature sliders.
- **Dependencies:** QML views (`main.qml`, `DayNightView.qml`) and backend schedule computation.
- **Integration role:** User guidance for circadian color-temperature behavior.
- **Risks/study notes:** Validate timeline phrasing (“begins… fully changed by…”) to avoid ambiguity in transition direction.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_nighttime.po`
- **Purpose:** Localization for shared day-night cycle settings used by time-based features (Night Light, dynamic wallpapers).
- **Important symbols/config:** Source of sunrise/sunset (device location vs custom), transition duration pluralization, latitude/longitude labels.
- **Dependencies:** QML pages (`WorldMap`, `SunPath`, `TimeField`) and geolocation services (GeoClue/GeoIP referenced in info text).
- **Integration role:** Common timing/location configuration layer consumed by multiple features.
- **Risks/study notes:** Privacy-related geolocation explanation must be precise; verify polar day/night fallback messages are user-comprehensible.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_notifications.po`
- **Purpose:** Localization for notification behavior, Do Not Disturb automation, per-app/per-event controls, popup placement/history/badges.
- **Important symbols/config:** DND auto-conditions (mirroring, screen sharing, fullscreen), popup timeout, critical/low-priority handling, event sound reset.
- **Dependencies:** `kcm.cpp`, `sourcesmodel.cpp`, and multiple QML pages (`ApplicationConfiguration`, `SourcesPage`, popup position dialog).
- **Integration role:** Full notification policy UI text for system and app scopes.
- **Risks/study notes:** Complex matrix of toggles can produce contradictory wording; confirm all option labels clearly indicate scope (global vs per-app vs per-event).

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_regionandlang.po`
- **Purpose:** Localization for language/locale/regional formats, including examples and locale generation workflow.
- **Important symbols/config:** Language inheritance/default semantics, binary dialects (IEC/JEDEC/SI), option groups (numbers/time/currency/etc.), system locale generation errors.
- **Dependencies:** Multiple C++ models (`optionsmodel`, `localelistmodel`, locale generators/helpers) + QML pages.
- **Integration role:** Core text for changing UI language and region format policy.
- **Risks/study notes:** Several newly introduced strings are empty (`This system does not include …`, translation-help link text); check untranslated gaps and technical command names formatting.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme selection/installation and preview.
- **Important symbols/config:** Built-in fallback theme name/description (`FreeDesktop`), install status messages, inheritance display (“Based on: %2”).
- **Dependencies:** `kcm_soundtheme.cpp` backend + QML UI for preview and file chooser.
- **Integration role:** Audio feedback customization surface in Plasma settings.
- **Risks/study notes:** One status line remains English (`Unable to download the sound theme archive: %1`), indicating partial translation; verify plural handling for installed themes.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_style.po`
- **Purpose:** Localization for Qt widget style KCM plus GTK theme integration.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes.
- **Dependencies:** C++ style backend (`kcmstyle.cpp`, `gtkpage.cpp`) + QML pages and style preview UI.
- **Integration role:** Controls application-style visuals and icon/text presentation behavior.
- **Risks/study notes:** Ensure translated toolbar-label mode names map clearly to visual outcomes; check archive validity error for GTK imports.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_users.po`
- **Purpose:** Localization for user account management (create/edit/delete), password changes, avatar handling, and fingerprint enrollment.
- **Important symbols/config:** Fingerprint enrollment feedback/error taxonomy, account type (`Standard`/`Administrator`), delete-with-files vs keep-files decisions.
- **Dependencies:** C++ models (`fingerprintmodel`, `user`, `usermodel`) + rich QML UI dialogs.
- **Integration role:** Security-sensitive identity management text.
- **Risks/study notes:** Many stateful warnings; verify no ambiguity in destructive dialogs and constraints (cannot delete self/change logged-in usernames).

## FILE: `sources/desktop/plasma-workspace/po/bg/kcm_wallpaper.po`
- **Purpose:** Minimal localization for wallpaper KCM shell UI.
- **Important symbols/config:** “Set for all screens”, wallpaper type selector, plugin acquisition action.
- **Dependencies:** QML main page and plugin framework references.
- **Integration role:** Entry-level labels around wallpaper provider selection.
- **Risks/study notes:** Small file but high-visibility terms; ensure consistent terminology with other display-related KCMs.

## FILE: `sources/desktop/plasma-workspace/po/bg/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initializer CLI/help text.
- **Important symbols/config:** Program identity (`KCMInit`), options for listing startup modules and running a specific module.
- **Dependencies:** `main.cpp` CLI parser/help output.
- **Integration role:** Mostly diagnostic/CLI-facing translation.
- **Risks/study notes:** Very old revision metadata (2008) vs recent POT date; likely stale and should be reviewed for modern terminology consistency.

## FILE: `sources/desktop/plasma-workspace/po/bg/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device hotplug notifications (display and USB connect/disconnect).
- **Important symbols/config:** Notification titles and fallback generic body text when `%1` device name unavailable.
- **Dependencies:** `devicenotifications.cpp`, Plasma notification service.
- **Integration role:** Runtime hardware event messaging.
- **Risks/study notes:** Short OSD-like texts should stay concise; verify punctuation and consistency between connected/disconnected variants.

## FILE: `sources/desktop/plasma-workspace/po/bg/kded_donationmessage.po`
- **Purpose:** Localization for periodic KDE donation prompt notification.
- **Important symbols/config:** Title/body plus two compact action buttons (“Donate…”, “No Thanks”).
- **Dependencies:** `donationmessage.cpp` and system notification UI.
- **Integration role:** Non-critical but recurring campaign messaging.
- **Risks/study notes:** Action labels are intentionally short; preserve brevity and clarity to avoid truncation in notification buttons.

## FILE: `sources/desktop/plasma-workspace/po/bg/kded_geotimezoned.po`
- **Purpose:** Localization for automatic timezone update daemon messages.
- **Important symbols/config:** OSD format for timezone/clock change (`%1`, `%2`), refresh-in-progress and invalid-timezone errors.
- **Dependencies:** `geotimezonemodule.cpp`, geolocation/timezone backend, OSD/notification presentation.
- **Integration role:** Communicates automatic timezone adjustments and related failures.
- **Risks/study notes:** OSD strings marked “keep short”; ensure translations remain compact and placeholders stay in correct order.

