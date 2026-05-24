# Research: sources/desktop/plasma-workspace/po/el/kcm_componentchooser.po

Source group: `group-012767-13bb23d0c073`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-workspace/po/el/freespacenotifier.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/freespacenotifier.po)
- Purpose: Greek localization for low-disk-space notifier UI, actions, and warning text.
- Important symbols/configuration: `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; actions from `freespacenotifier.cpp` (`Open in Filelight`, file manager, configure warning); warning templates in `module.cpp` for root/home/partition-specific messages.
- Dependencies: Plasma notification system, KConfigXT (`.kcfg`), UI form `freespacenotifier_prefs_base.ui`, external tools like Filelight/file manager.
- Integration role: User-facing text layer for disk-threshold warnings and settings in Plasma workspace.
- Risks: Multiple `fuzzy` entries and some empty `msgstr` indicate partial/stale translation after upstream text changes (notably new percentage logic and revised warning phrasing).
- Study notes: Threshold logic appears conjunctive (“below MiB and below %”); verify this behavior in source when analyzing false-positive/false-negative notifications.

### [sources/desktop/plasma-workspace/po/el/kcm_autostart.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_autostart.po)
- Purpose: Localization for Autostart KCM (apps/scripts/systemd units).
- Important symbols/configuration: Validation errors in `autostartmodel.cpp` (absolute URL, existence, file/readability); runtime controls (`Start`/`Stop`) and status texts in `unit.cpp`; QML sections for Applications/Login/Pre-startup/Logout scripts.
- Dependencies: Systemd unit management, journal log retrieval, DBus call handling (`GetAll` errors), QML frontend.
- Integration role: Bridges session startup configuration and live systemd status/log visibility in System Settings.
- Risks: New accessibility strings include `fuzzy`/empty translations; potential UX inconsistency for assistive labels.
- Study notes: There is explicit executable-bit enforcement for login/logout scripts; this is a key functional guardrail.

### [sources/desktop/plasma-workspace/po/el/kcm_colors.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_colors.po)
- Purpose: Localization for color scheme selection/editor tooling plus CLI application helper.
- Important symbols/configuration: `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper-derived accent toggles); install/import failure states in `colors.cpp`; editor modules (`scmeditordialog`, `scmeditorcolors`, effects/options UIs); CLI strings from `plasma-apply-colorscheme.cpp` (apply/list/accent handling).
- Dependencies: Plasma theme/color infrastructure, KConfigXT, QML + QWidget editor UI, filesystem/network download paths.
- Integration role: Central text layer for global color appearance workflows (interactive KCM + command-line tooling).
- Risks: Several newly introduced strings are untranslated or `fuzzy` (e.g., delete constraints, frames/outlines section, warnings), increasing incomplete UI risk.
- Study notes: Distinct flows exist for scheme selection, scheme editing, and accent-color override; these are logically separate and worth mapping independently.

### [sources/desktop/plasma-workspace/po/el/kcm_componentchooser.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_componentchooser.po)
- Purpose: Localization for default application chooser (browser, mail, calendar, terminal, media apps, etc.).
- Important symbols/configuration: `componentchooser*.cpp` category-specific selectors; `ComponentOverlay.qml` MIME compatibility details and force-open actions; grouped categories in `ui/main.qml`.
- Dependencies: MIME association system, desktop file metadata, KCM QML frontend.
- Integration role: User-facing control for default app routing across protocols/file types.
- Risks: Some new strings are `fuzzy` or empty (notably calendar label and status/action text), so coverage is uneven.
- Study notes: Overlay distinguishes “declared support” vs “force anyway,” indicating deliberate handling of partial MIME compatibility.

### [sources/desktop/plasma-workspace/po/el/kcm_cursortheme.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_cursortheme.po)
- Purpose: Localization for pointer theme management and launch-feedback settings.
- Important symbols/configuration: `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize` now phrased as pointer); install/overwrite errors in `kcmcursortheme.cpp`; CLI apply/list/size in `plasma-apply-cursortheme.cpp`; launch feedback options in `LaunchFeedbackDialog.qml`.
- Dependencies: XCursor/icon theme archives, Plasma session reload semantics, launch feedback config groups.
- Integration role: Controls pointer appearance and startup animation feedback in workspace UX.
- Risks: Terminology migration from “cursor” to “pointer” has many `fuzzy` entries; inconsistent wording likely until translation cleanup.
- Study notes: Explicit restart requirement messaging suggests some changes are not hot-applied across all apps/components.

### [sources/desktop/plasma-workspace/po/el/kcm_desktoptheme.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_desktoptheme.po)
- Purpose: Localization for Plasma Style (desktop theme) selection/install/remove.
- Important symbols/configuration: `desktopthemesettings.kcfg` current style name; install/remove status and failures in `kcm.cpp`; CLI application in `plasma-apply-desktoptheme.cpp`; QML filters for theme type and delete constraints.
- Dependencies: Plasma style packages, archive install path, KCM + command-line tool.
- Integration role: Appearance-layer switcher for workspace visual style.
- Risks: Some newly added delete-tooltip strings remain untranslated; usability gaps likely in destructive-action guidance.
- Study notes: Removal and install use distinct failure channels; track both when debugging “theme not applied” vs “theme not removable.”

### [sources/desktop/plasma-workspace/po/el/kcm_feedback.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_feedback.po)
- Purpose: Localization for telemetry/user-feedback consent UI.
- Important symbols/configuration: Central-disable notice, anonymous-data explanation, privacy-policy prompt/link, “view sent data” controls in `ui/main.qml`.
- Dependencies: KDE feedback collection framework and policy toggles.
- Integration role: Consent/visibility layer for Plasma usage reporting.
- Risks: Main explanatory paragraph is marked `fuzzy`; policy text drift can create mistranslation risk in privacy-sensitive UI.
- Study notes: String split suggests privacy link moved into a separate label/action, so translators must preserve policy clarity across two elements.

### [sources/desktop/plasma-workspace/po/el/kcm_fonts.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_fonts.po)
- Purpose: Localization for global font roles and rendering behavior (AA, hinting, subpixel, DPI).
- Important symbols/configuration: `fontssettings.kcfg` font roles; `fontsaasettingsbase.kcfg` force DPI on X11; rendering options in `kxftconfig.cpp` (subpixel/hinting enums); guardrail/warning text in `ui/main.qml`.
- Dependencies: Fontconfig/Freetype/X11 DPI path, Plasma scaling settings integration, QML controls.
- Integration role: Core typography configuration for workspace and app UI consistency.
- Risks: Some new warnings and labels are untranslated/`fuzzy` (e.g., “Display” font warning path), reducing guidance quality.
- Study notes: UI strongly steers users toward global scaling rather than extreme font sizes; this is a design-policy signal worth preserving in docs.

### [sources/desktop/plasma-workspace/po/el/kcm_icons.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_icons.po)
- Purpose: Localization for icon theme selection and archive installation.
- Important symbols/configuration: `iconssettingsbase.kcfg` current theme; install/download/archive validation statuses in `main.cpp`; QML remove constraints and open-file dialog filters.
- Dependencies: Freedesktop icon theme spec, archive extraction/install tooling.
- Integration role: Global iconography theme layer for Plasma and KDE apps.
- Risks: Some new tooltip strings are `fuzzy` or empty; deletion constraints may be unclear in Greek UI.
- Study notes: Installer supports multi-theme archives and partial success messaging, implying non-trivial archive contents handling.

### [sources/desktop/plasma-workspace/po/el/kcm_lookandfeel.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_lookandfeel.po)
- Purpose: Localization for Global Theme orchestration, including day/night auto-switch and theme snapshot creation.
- Important symbols/configuration: `lookandfeelsettings.kcfg` (`lookAndFeelPackage`, light/dark alternates, automatic switching, idle interval); `lnftool.cpp` CLI flags (`--apply`, list, preserve automatic mode, reset layout); QML flows for deletion confirmation, selector, snapshot, apply-options scope.
- Dependencies: Plasma global theme packages, layout reset/apply pipeline, screenshot/preview asset handling.
- Integration role: Top-level appearance preset manager that coordinates colors, icons, fonts, plasma style, layouts, etc.
- Risks: Large number of untranslated new strings (day/night, snapshot, selectors) suggests incomplete localization of recent features.
- Study notes: “Apply layout” warning is destructive (resets desktops/panels/widgets); this is a critical operational caveat.

### [sources/desktop/plasma-workspace/po/el/kcm_nightlight.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_nightlight.po)
- Purpose: Localization for Night Light schedule and color-temperature controls.
- Important symbols/configuration: `Switching times` modes (`Always off`, `Always on`, `Sunrise and sunset`), day/night Kelvin sliders, transition status text in `DayNightView.qml`.
- Dependencies: Night color backend, time/location-based schedule logic, QML UI.
- Integration role: Eye-comfort display filter settings in Plasma.
- Risks: Some labels are marked `fuzzy`; context-sensitive phrasing (day/night transition messaging) must remain precise.
- Study notes: Legacy strings show prior support for manual location/custom times; current exposed mode set appears simplified in this snapshot.

### [sources/desktop/plasma-workspace/po/el/kcm_notifications.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_notifications.po)
- Purpose: Localization for global and app-specific notification behavior.
- Important symbols/configuration: DND toggle action in `kcm.cpp`; per-app event controls (popup/sound/history/badges) in `ApplicationConfiguration.qml`; global policies in `ui/main.qml` (auto-DND conditions, popup position/timeout, progress/badges).
- Dependencies: Plasma notification widget presence, app notification sources model, shortcut integration, possibly external provider detection.
- Integration role: Central policy control for interruption management and notification rendering.
- Risks: New navigation/action labels include `fuzzy`; if unresolved, split between “System” and “Applications” pages may be less clear.
- Study notes: Explicit warning when Plasma is not the notification provider is a key diagnostic UX feature.

### [sources/desktop/plasma-workspace/po/el/kcm_regionandlang.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_regionandlang.po)
- Purpose: Localization for language ordering and locale formatting categories (numbers/time/currency/etc.).
- Important symbols/configuration: Models for binary dialects (IEC/JEDEC/SI), locale option categories, helper errors from `glibclocaleconstructor`, `localegeneratorubuntu`, `localegenhelper`; UI for language reorder/add/remove and per-category overrides.
- Dependencies: System tools (`localectl`, `locale-gen`, Ubuntu `check-language-support`), privileged file edits (`/etc/locale.gen`), package installation pipeline.
- Integration role: Bridge between user locale preferences and OS-level locale generation/support packages.
- Risks: Some strings remain `fuzzy`/untranslated; helper paths are distro-specific and error-prone, so clear localized diagnostics are important.
- Study notes: Flow includes asynchronous generation state and reboot/login requirements; operational status messaging is part of core functionality, not just decoration.

### [sources/desktop/plasma-workspace/po/el/kcm_soundtheme.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/el/kcm_soundtheme.po)
- Purpose: Localization for sound theme selection, install, and preview.
- Important symbols/configuration: Built-in fallback theme metadata (`FreeDesktop`) in `kcm_soundtheme.cpp`; archive install/validation statuses; QML options for enabling notification sounds and previewing theme/demo sounds.
- Dependencies: Freedesktop sound theme hierarchy/inheritance, archive handling (`tar.*`, `zip`), notification audio playback backend.
- Integration role: Audio feedback layer for notifications/events in Plasma.
- Risks: Many new status/dialog strings are still empty in Greek (`msgstr ""`), creating visible untranslated UI in core install/chooser paths.
- Study notes: Theme inheritance display (`Based on: %2`) and missing-sound fallback messages expose runtime resolution behavior useful for debugging theme completeness.

