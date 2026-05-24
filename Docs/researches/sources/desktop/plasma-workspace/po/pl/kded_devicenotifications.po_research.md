# Research: sources/desktop/plasma-workspace/po/pl/kded_devicenotifications.po

Source group: `group-012937-b97b71d79e54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/pl/freespacenotifier.po`
- **Purpose:** Polish localization for Plasma’s low-disk-space notifier UI, settings, and warning messages.
- **Important symbols/config:** Strings map to `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier.kcfg`, and prefs UI (`minimumSpace`, `minimumSpacePercentage`, `enableNotification`).
- **Dependencies/integration:** Integrates with KDE notifications and settings UI; references Filelight and file manager actions.
- **Risks:** Logic text says warning triggers when both MiB and percentage thresholds are crossed; translation must stay consistent with actual boolean logic in code.
- **Study notes:** Contains obsolete historical messages (`#~`), useful for behavior-history tracing.

## `sources/desktop/plasma-workspace/po/pl/kcm_autostart.po`
- **Purpose:** Polish localization for Autostart KCM (apps/scripts/systemd units at login/logout/pre-start).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; runtime/status/log strings in `unit.cpp`; UI flow in `ui/main.qml` and `ui/entry.qml`.
- **Dependencies/integration:** Strong systemd integration (start/stop/status/journal), plus script executability checks.
- **Risks:** A few translated phrases are stylistically awkward or inconsistent (e.g., capitalization, “sam się” phrasing), which can reduce clarity.
- **Study notes:** Obsolete entries show migration from older widget-based UI to newer QML/systemd-oriented model.

## `sources/desktop/plasma-workspace/po/pl/kcm_colors.po`
- **Purpose:** Localization for Colors KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorssettings.kcfg` (`colorScheme`, `accentColor`, `accentColorFromWallpaper`), editor dialogs (`scmeditor*`), and many preview labels/tooltips.
- **Dependencies/integration:** KCM + standalone editor + CLI tooling; interacts with wallpapers/accent-color pipeline and theme storage.
- **Risks:** Very large surface area; translation drift can break terminology consistency across KCM/editor/CLI.
- **Study notes:** Includes extensive inactive/obsolete strings; indicates long-term feature evolution (accent handling, upload/download paths, legacy KDE3 import messaging).

## `sources/desktop/plasma-workspace/po/pl/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser across categories (browser, mail, PDF, terminal, etc.).
- **Important symbols/config:** Component chooser classes (`componentchooser*.cpp`) and MIME-association conflict UI (`ComponentOverlay.qml`, `main.qml`).
- **Dependencies/integration:** MIME default handling, per-category app selection, and manual override path.
- **Risks:** One string appears semantically inverted in Polish (“can also open” vs translated “cannot open”), worth verification.
- **Study notes:** Clear distinction between “advertised support” and forced associations is preserved in source; translation correctness here is high impact.

## `sources/desktop/plasma-workspace/po/pl/kcm_cursortheme.po`
- **Purpose:** Localization for cursor theme KCM, launch feedback dialog, and `plasma-apply-cursortheme` CLI.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg` timeouts, install/remove/overwrite flows.
- **Dependencies/integration:** Icon-theme archive handling, xcursor size reporting, Plasma session restart guidance.
- **Risks:** Some strings say “icon theme archive” in cursor context; could confuse users if mirrored from shared code.
- **Study notes:** Includes explicit session-restart caveats; this is an integration-sensitive area across running apps and session components.

## `sources/desktop/plasma-workspace/po/pl/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme` CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`Theme.name`), install/remove status, filters (all/light/dark/color-scheme-compatible), edit/remove tooltips.
- **Dependencies/integration:** Theme package install/removal, active-theme protection, and session-level apply behavior.
- **Risks:** Minor grammar issues in several strings; low technical risk but visible UX quality impact.
- **Study notes:** Old strings show prior “desktop theme details” workflows and richer per-item customization history.

## `sources/desktop/plasma-workspace/po/pl/kcm_feedback.po`
- **Purpose:** Localization for User Feedback KCM (telemetry consent/explanation and sent-data view).
- **Important symbols/config:** Central-disable warning, privacy-policy link, data preview labels.
- **Dependencies/integration:** KDE telemetry framework and distro-level policy enforcement.
- **Risks:** Privacy wording must remain precise; any mistranslation can create trust/legal friction.
- **Study notes:** Compact file; mostly policy/UX text, not deep runtime branching.

## `sources/desktop/plasma-workspace/po/pl/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font roles, anti-aliasing, hinting, subpixel rendering, DPI).
- **Important symbols/config:** `fontssettings.kcfg` font-role keys, `fontsaasettingsbase.kcfg` DPI forcing, `kxftconfig.cpp` enum labels.
- **Dependencies/integration:** Qt/KDE font stack and platform-specific behavior (explicit X11 DPI mention).
- **Risks:** Warnings about small/large/display fonts and DPI are behavior-critical; mistranslation can drive bad user choices.
- **Study notes:** Strong educational tooltip content; this file carries both config labels and decision guidance.

## `sources/desktop/plasma-workspace/po/pl/kcm_icons.po`
- **Purpose:** Localization for Icons KCM (icon theme selection/install/remove).
- **Important symbols/config:** `iconssettingsbase.kcfg` current theme key, archive validation/install progress strings, delete protections.
- **Dependencies/integration:** Theme archive unpack/install pipeline and system/user theme boundaries.
- **Risks:** Partial-install success message is important for diagnostics; should stay explicit.
- **Study notes:** Obsolete block documents older per-context icon-size settings that may have moved elsewhere.

## `sources/desktop/plasma-workspace/po/pl/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool` CLI.
- **Important symbols/config:** `lookandfeelsettings.kcfg` (active package, day/night alternates, automatic switching/idle interval), selective-apply options in QML.
- **Dependencies/integration:** Cross-KCM orchestration (colors, style, icons, cursors, fonts, layout, splash, etc.), plus day/night timing integration.
- **Risks:** Applying desktop layout is destructive (resets panels/widgets); warning text is critical.
- **Study notes:** Includes snapshot/save-current-theme workflow and permanent deletion confirmations.

## `sources/desktop/plasma-workspace/po/pl/kcm_nightlight.po`
- **Purpose:** Localization for Night Light (blue-light filter) KCM.
- **Important symbols/config:** Switching modes (off/on/sunrise-sunset), day/night color temperature sliders in Kelvin, transition status sentences.
- **Dependencies/integration:** Hooks into day/night cycle configuration and color temperature backend.
- **Risks:** Time/temperature wording must stay unambiguous; this affects user trust in scheduled behavior.
- **Study notes:** Obsolete entries indicate prior richer location/time controls moved to separate nighttime module.

## `sources/desktop/plasma-workspace/po/pl/kcm_nighttime.po`
- **Purpose:** Localization for shared day/night cycle configuration (sunrise/sunset source, location, transitions).
- **Important symbols/config:** Manual vs automatic location, lat/long fields, transition duration, polar-day/night failure messages.
- **Dependencies/integration:** GeoClue2/location service, map UI (`WorldMap.qml`), consumers like Night Light and dynamic wallpapers.
- **Risks:** Location/privacy explanatory text must remain accurate; polar-condition error messages are edge-case critical.
- **Study notes:** Acts as foundational scheduling KCM reused by multiple time-based features.

## `sources/desktop/plasma-workspace/po/pl/kcm_notifications.po`
- **Purpose:** Localization for notifications KCM (system + per-app/event behavior).
- **Important symbols/config:** Do Not Disturb triggers, popup placement/timeout, history/badges/progress, event-level sound/popup toggles.
- **Dependencies/integration:** Plasma notification widget presence/provider checks, shortcut integration, per-source model.
- **Risks:** If provider is not Plasma, warnings must be clear; otherwise users debug wrong component.
- **Study notes:** Good separation between global policy and app/event overrides; key for support troubleshooting.

## `sources/desktop/plasma-workspace/po/pl/kcm_regionandlang.po`
- **Purpose:** Localization for Region & Language KCM, locale generation, and format category overrides.
- **Important symbols/config:** Locale models, binary dialect options (IEC/JEDEC/SI), language ordering, helper errors (`locale-gen`, `localectl`, Ubuntu language packages).
- **Dependencies/integration:** System locale tooling and privileged helper (`localegenhelper`), distro-specific package workflows.
- **Risks:** This is high-impact configuration text; errors/actions must be exact to prevent broken locale setups.
- **Study notes:** Includes extensive example-data strings for address/name/phone formatting previews; useful for testing locale rendering.

## `sources/desktop/plasma-workspace/po/pl/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM (theme install/select/preview, notification sound enablement).
- **Important symbols/config:** Fallback “FreeDesktop” theme labels, archive validation/install statuses, preview actions and missing-sound diagnostics.
- **Dependencies/integration:** Sound theme inheritance and runtime preview pipeline.
- **Risks:** Preview error messages are core for diagnosing broken/missing sound assets.
- **Study notes:** Plural-aware install success string confirms multi-theme archives are supported.

## `sources/desktop/plasma-workspace/po/pl/kcm_style.po`
- **Purpose:** Localization for application style KCM, toolbar/icon behavior, and GTK theme bridge page.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icons on buttons/menus, toolbar text modes), GTK archive install strings.
- **Dependencies/integration:** Qt widget style backend + GNOME/GTK theme synchronization UI.
- **Risks:** PO revision is older than POT window, so untranslated/new-string drift is possible.
- **Study notes:** Contains both modern QML settings popups and legacy preview UI text.

## `sources/desktop/plasma-workspace/po/pl/kcm_users.po`
- **Purpose:** Localization for Users KCM (account management, password/avatar, fingerprint enrollment).
- **Important symbols/config:** Fingerprint enrollment/error state machine (`fingerprintmodel.cpp`), user CRUD flows (`CreateUser.qml`, `UserDetailsPage.qml`), wallet-password prompt.
- **Dependencies/integration:** Auth/permissions backend, biometric devices, KWallet, image crop/resize pipeline.
- **Risks:** Safety-critical wording around deleting logged-in users and admin-account constraints must remain exact.
- **Study notes:** Strong UX guidance and fallback handling; broad integration surface (security, identity, filesystem).

## `sources/desktop/plasma-workspace/po/pl/kcm_wallpaper.po`
- **Purpose:** Localization for wallpaper KCM shell (title, per-screen apply toggle, wallpaper type, plugin acquisition).
- **Important symbols/config:** Core controls are in `ui/main.qml`; limited string scope indicates plugin-driven functionality.
- **Dependencies/integration:** Wallpaper plugin ecosystem (“Get New Plugins”).
- **Risks:** Minimal text surface; primary risk is consistency with wider wallpaper module terminology.
- **Study notes:** New/compact module footprint in this PO snapshot.

## `sources/desktop/plasma-workspace/po/pl/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initializer tool for control modules.
- **Important symbols/config:** CLI description/options (`list startup modules`, `module to run`), translator metadata.
- **Dependencies/integration:** Session startup path invoking KCM initialization hooks.
- **Risks:** Very old PO revision (2008) vs recent POT date suggests potential stale coverage/style.
- **Study notes:** Small but foundational boot-time utility text.

## `sources/desktop/plasma-workspace/po/pl/kded_devicenotifications.po`
- **Purpose:** Localization for device connect/disconnect notifications (display and USB) from KDED module.
- **Important symbols/config:** Notification titles and generic/specific body variants (`%1 has been connected/disconnected`).
- **Dependencies/integration:** Hardware event detection + Plasma notification delivery.
- **Risks:** Timing/frequency of hardware events can spam users; concise wording is important.
- **Study notes:** Recent wording prefers “connected/disconnected” semantics over older “plugged in/went away”.

## `sources/desktop/plasma-workspace/po/pl/kded_donationmessage.po`
- **Purpose:** Localization for periodic KDE donation prompt notification.
- **Important symbols/config:** Notification title/body and two compact actions (“Donate…”, “No Thanks”).
- **Dependencies/integration:** KDED notification module and browser/link action handling.
- **Risks:** CTA text length and tone directly affect usability and acceptance.
- **Study notes:** Intentionally minimal, action-oriented copy.

## `sources/desktop/plasma-workspace/po/pl/kded_geotimezoned.po`
- **Purpose:** Localization for automatic geolocation-based timezone daemon notifications and status/errors.
- **Important symbols/config:** OSD messages for timezone/clock changes, refresh-in-progress, invalid timezone result.
- **Dependencies/integration:** Geolocation + timezone resolution + clock update path.
- **Risks:** Timezone/clock change messaging must be short and precise to avoid user confusion.
- **Study notes:** Includes explicit guard against concurrent refresh operations.

