# Research: sources/desktop/plasma-workspace/po/en_GB/kded_devicenotifications.po

Source group: `group-012770-6c1c850088fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/en_GB/freespacenotifier.po`
- **Purpose:** en_GB localization for low-disk-space notifier UI/actions and warning text.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; actions like “Open in Filelight”, “Configure Warning…”, and partition-specific warning strings in `module.cpp`.
- **Dependencies/integration:** Tied to `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and prefs `.ui`; surfaces in Plasma notifications and settings UI.
- **Risks:** Multiple `#, fuzzy` entries and an older `PO-Revision-Date` (2021) vs newer POT date suggest translation drift and possible wording mismatch.
- **Study notes:** Includes obsolete legacy strings (`#~`) showing migration from older notifier phrasing to newer partition-aware messages.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units at login/logout).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; runtime states in `unit.cpp` (`Running`, `Failed`, etc.); QML actions for add/start/stop/logs.
- **Dependencies/integration:** Integrates C++ model/backend + QML UI (`ui/main.qml`, `ui/entry.qml`) + systemd/journal interactions.
- **Risks:** Some `fuzzy` accessibility/action strings; if unresolved, UX/a11y text quality may regress.
- **Study notes:** Clear evolution from older widget-style UI (`#~` block) to modern QML/systemd-centric model.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_colors.po`
- **Purpose:** Localization for Colors KCM, color scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, custom accent persistence; many editor UI roles (“Normal Text”, “Hover Decoration”, etc.).
- **Dependencies/integration:** Spans KCM backend (`colors.cpp`), editor binaries/UI (`editor/*`), CLI apply tool, and QML front-end.
- **Risks:** Some `fuzzy`/empty new strings (e.g., deletion tooltips) may leave incomplete or inconsistent UX text.
- **Study notes:** Very broad string surface; good file for mapping color-role taxonomy and accent-color workflow end-to-end.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_componentchooser.po`
- **Purpose:** Localization for default application/component chooser (browser, mail, calendar, terminal, etc.).
- **Important symbols/config:** Component chooser classes per domain (`componentchooser*.cpp`), MIME mismatch warnings, “Open All in %1”/force-association actions.
- **Dependencies/integration:** Connects app model/backend with QML (`ComponentOverlay.qml`, `main.qml`) and MIME/default-app association flows.
- **Risks:** A few `fuzzy`/new strings (e.g., calendar label) indicate potential incomplete update coverage.
- **Study notes:** Obsolete block documents prior terminology (“Dialer”, legacy component chooser UI) useful for change tracking.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM, launch feedback dialog, and `plasma-apply-cursortheme` CLI.
- **Important symbols/config:** `cursorTheme`/`cursorSize` (now “pointer” terminology), install/remove flows, launch feedback timeout settings.
- **Dependencies/integration:** Backend install/apply code + QML UI (`Delegate.qml`, `LaunchFeedbackDialog.qml`, `main.qml`) + xcursor size reporting.
- **Risks:** Many `fuzzy` entries from cursor→pointer wording transition; inconsistent terminology can leak into UI.
- **Study notes:** Good example of project-wide terminology refactor reflected in localization metadata.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme` CLI.
- **Important symbols/config:** Current theme name in `desktopthemesettings.kcfg`; install/remove error/success states; filtering (`All/Light/Dark/Color scheme compatible`).
- **Dependencies/integration:** Backend theme management in `kcm.cpp` + QML listing/removal/install UI.
- **Risks:** Some `fuzzy` new tooltip strings for deletion constraints.
- **Study notes:** Modern file is lean compared to extensive legacy customization strings now obsolete (`#~`).

## `sources/desktop/plasma-workspace/po/en_GB/kcm_feedback.po`
- **Purpose:** Localization for User Feedback KCM text and consent messaging.
- **Important symbols/config:** Central-disable warning, anonymized-data explanation, link to privacy policy prompt.
- **Dependencies/integration:** Primarily QML (`ui/main.qml`) and KDE feedback framework settings exposure.
- **Risks:** `PO-Revision-Date` is older (2022) with current POT 2026; fuzzy/empty additions suggest lag.
- **Study notes:** Small file with policy-sensitive language; wording precision matters for trust/compliance perception.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font roles, AA/hinting/subpixel/DPI controls).
- **Important symbols/config:** Font role keys in `fontssettings.kcfg`; `forceFontDPI`; rendering enums from `kxftconfig.cpp`; warnings for extreme sizes/display fonts.
- **Dependencies/integration:** C++ rendering config backend + QML controls/tooltips.
- **Risks:** Several new strings are untranslated/fuzzy; guidance text is long and high-impact for usability.
- **Study notes:** Captures platform-specific caution (X11 DPI) and migration toward global scaling recommendations.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_icons.po`
- **Purpose:** Localization for icon theme selection/installation/removal KCM.
- **Important symbols/config:** `Theme` in `iconssettingsbase.kcfg`; archive install flow/status messages; deletion constraints in QML tooltips.
- **Dependencies/integration:** Backend install logic (`main.cpp`) + QML theme browser actions.
- **Risks:** Some new removal-related tooltips are fuzzy/untranslated; potential partial UX localization.
- **Study notes:** Older icon-size configuration strings are now obsolete (`#~`), indicating scope reduction to theme management.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool` CLI.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic day/night switching and idle-delay controls.
- **Dependencies/integration:** CLI tool (`tool/lnftool.cpp`) + rich QML flows (preview, apply subsets, snapshot current theme, deletion).
- **Risks:** Many new strings are fuzzy/empty; this file has fast-moving features (auto switching, snapshot) prone to translation lag.
- **Study notes:** Key integration hub across appearance subsystems (colors, icons, plasma style, pointers, fonts, layout).

## `sources/desktop/plasma-workspace/po/en_GB/kcm_nightlight.po`
- **Purpose:** Localization for Night Light (blue light filter) mode/timing/temperature UI.
- **Important symbols/config:** Switching modes (`Always off/on`, `Sunrise and sunset`), day/night Kelvin sliders, transition status text.
- **Dependencies/integration:** QML UI for mode selection and scheduling; likely tied to location/time backend externally (not in snippet).
- **Risks:** Multiple fuzzy strings around newly refined labels/modes.
- **Study notes:** Obsolete block shows major simplification from older manual-location/custom-time heavy UI.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_notifications.po`
- **Purpose:** Localization for notifications KCM (Do Not Disturb, popups, app/system-specific settings).
- **Important symbols/config:** DND auto triggers (mirroring, screen sharing, fullscreen), popup location/timeout, per-app event configuration and sounds.
- **Dependencies/integration:** C++ source model + QML pages (`ApplicationConfiguration`, `SourcesPage`, `PopupPositionDialog`).
- **Risks:** Several fuzzy strings in newly split “Configure for System/Applications” wording and timeout indicator label.
- **Study notes:** Strong signal of UX reorganization from older “Application Settings” flows.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_regionandlang.po`
- **Purpose:** Localization for Language & Regional Formats KCM, including locale generation/install messaging.
- **Important symbols/config:** Locale categories (`Language`, `Numbers`, `Time`, etc.), binary dialect options (IEC/JEDEC/SI), helper errors (`localectl`, `locale-gen`, package install).
- **Dependencies/integration:** Backend models/utilities (`*model.cpp`, `localegeneratorubuntu.cpp`, helper daemon) + QML advanced language/format pages.
- **Risks:** Fuzzy text in critical error messages and terminology (“single” typo fixes); distro-specific tooling errors must be clear.
- **Study notes:** High operational importance; includes explicit privilege/process-failure paths and post-change reboot/restart guidance.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM (theme selection, install, preview).
- **Important symbols/config:** Fallback theme metadata (`FreeDesktop`), archive validation/install status, “Enable notification sounds”.
- **Dependencies/integration:** C++ install/preview backend + QML preview and file picker UI.
- **Risks:** Many newly added status/UI strings are still empty in `msgstr`.
- **Study notes:** Newer module (2024 copyright) with likely ongoing translation fill-in.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_style.po`
- **Purpose:** Localization for application style KCM (Qt style + GTK style bridge + toolbar/icon display options).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label style keys; GTK archive import/validation errors.
- **Dependencies/integration:** C++ backend (`kcmstyle.cpp`, `gtkpage.cpp`) + QML config pages + preview UI form.
- **Risks:** Moderate fuzzy presence, especially around labels evolved from older terminology.
- **Study notes:** Legacy-heavy file; many historical UI/effects strings retained as obsolete references.

## `sources/desktop/plasma-workspace/po/en_GB/kcm_users.po`
- **Purpose:** Localization for Users KCM (account management, password, avatar, fingerprints).
- **Important symbols/config:** Fingerprint enrollment status/error strings, user CRUD actions, account-type safeguards, KWallet password sync prompt.
- **Dependencies/integration:** C++ user/fingerprint models + extensive QML dialogs/sheets/pages.
- **Risks:** Some new destructive-action dialogs/tooltips are fuzzy; these are high-sensitivity strings.
- **Study notes:** Rich operational and security messaging; includes constraints for logged-in users and admin-preservation logic.

## `sources/desktop/plasma-workspace/po/en_GB/kcminit.po`
- **Purpose:** Localization for `kcminit` startup module runner CLI.
- **Important symbols/config:** CLI descriptions for listing startup modules and selecting module to run.
- **Dependencies/integration:** Minimal; `main.cpp` command-line utility used during Plasma startup init phase.
- **Risks:** Very old translation revision date (2008) vs 2025 POT; likely stale but small surface area.
- **Study notes:** Useful anchor file for startup init pipeline terminology.

## `sources/desktop/plasma-workspace/po/en_GB/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device connect/disconnect notifications (display + USB).
- **Important symbols/config:** Notification titles (`Display Detected/Removed`, `USB Device Detected/Removed`) and generic/per-device body texts.
- **Dependencies/integration:** `devicenotifications.cpp` in daemon context; surfaces as system notifications.
- **Risks:** Several fuzzy updates from “plugged/unplugged” to “connected/disconnected”; inconsistency risk if not finalized.
- **Study notes:** Small but user-visible event text; good candidate for terminology consistency checks across hardware modules.

## `sources/desktop/plasma-workspace/po/en_GB/kded_donationmessage.po`
- **Purpose:** Localization for periodic KDE donation notification.
- **Important symbols/config:** Notification title/body and two short actions (`Donate…`, `No Thanks`).
- **Dependencies/integration:** KDED module `donationmessage.cpp` pushes system notification with call-to-action.
- **Risks:** One fuzzy CTA punctuation/ellipsis update; short-action strings are space-constrained and high-visibility.
- **Study notes:** Compact file; wording balance between clarity and non-intrusiveness is central.

