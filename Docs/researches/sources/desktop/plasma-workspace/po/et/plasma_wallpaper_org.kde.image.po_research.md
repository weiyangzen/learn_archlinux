# Research: sources/desktop/plasma-workspace/po/et/plasma_wallpaper_org.kde.image.po

Source group: `group-012793-d193f2672ac4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE 1: [sources/desktop/plasma-workspace/po/et/plasma_wallpaper_org.kde.image.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/et/plasma_wallpaper_org.kde.image.po)
- **Purpose:** Estonian localization catalog for Plasma’s image wallpaper stack: wallpaper picker/config QML, slideshow UI, `plasma-apply-wallpaperimage` CLI messages, and file-manager “Set as Wallpaper” actions.
- **Important symbols/configuration:** PO header metadata (`POT-Creation-Date: 2026-02-06`, old `PO-Revision-Date: 2020-01-15`), `Plural-Forms: nplurals=2; plural=n != 1;`, heavy use of `msgctxt` for UI semantics, many `#, fuzzy` flags, and many empty `msgstr` entries for newer features (dynamic wallpaper switching, day/night config, new action labels).
- **Dependencies:** Consumed by KDE i18n/KI18n at runtime from strings emitted by QML files under `imagepackage/` + `slideshowpackage/` and C++ sources (`plasma-apply-wallpaperimage.cpp`, `plugin/imagebackend.cpp`, `wallpaperfileitemaction.cpp`).
- **Integration role:** Directly affects core desktop wallpaper UX (adding/selecting images, slideshow timing/folder flows, fill modes, runtime errors/success messages for wallpaper application).
- **Risks:** Translation drift is high (2026 template vs 2020 PO); fuzzy/outdated entries can produce wrong wording; empty translations fall back to English; CLI/error strings with `%1` placeholders are user-visible and easy to break if edited incorrectly.
- **Study notes:** Prioritize fuzzy + empty strings tied to new dynamic wallpaper behavior and action labels; verify context-specific fragments (“part of a sentence”) and placeholder integrity.

### FILE 2: [sources/desktop/plasma-workspace/po/et/plasmashell.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/et/plasmashell.po)
- **Purpose:** Estonian localization for main Plasma Shell UI and runtime messaging: startup/CLI options, desktop/panel actions, OSD notifications, edit mode, preview banners, and shell-level shortcuts.
- **Important symbols/configuration:** Header shows major staleness (`POT-Creation-Date: 2026-05-19` vs `PO-Revision-Date: 2020-10-08`); strings include version-label variants (`Dev/Alpha/Beta/RC`), action labels, and short OSD text constraints (“keep short” contexts).
- **Dependencies:** Used by C++/QML shell components (`desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.) via KDE translation system.
- **Integration role:** Impacts the most visible shell surfaces: desktop banners, bug-report prompts, panel configuration toggles, device/power/mute OSD status, and keyboard-activated shell actions.
- **Risks:** Many untranslated new strings and fuzzy entries can degrade UX consistency; short OSD strings are space-constrained (bad translations can truncate); placeholder-bearing strings (`%1`, `%2`) and technical warnings (NVIDIA/X11 performance) require accuracy.
- **Study notes:** Audit untranslated 6.x-era additions first (preview banner, edit mode, power profiles, panel warnings); preserve brevity requirements and `%`/placeholder formatting exactly.

### FILE 3: [sources/desktop/plasma-workspace/po/et/plasmashellprivateplugin.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/et/plasmashellprivateplugin.po)
- **Purpose:** Estonian localization for Plasma Shell private plugin surfaces: calendar widgets, battery naming, widget explorer taxonomy/install flows, session/lock settings, and timezone selector UI.
- **Important symbols/configuration:** `POT-Creation-Date: 2026-04-24` with old `PO-Revision-Date: 2020-10-08`; includes kcfg-backed setting labels (`kscreenlockersettings.kcfg`), many category names in `widgetexplorer.cpp`, and compatibility error templates with Plasma version placeholders.
- **Dependencies:** Bound to mixed QML/C++ modules (`calendar/qml/*`, `shellprivate/*`, `timezoneselector/TimezoneSelector.qml`, `sessionsprivate/*`) through KDE i18n loading.
- **Integration role:** Supports secondary but frequent workflows: panel calendar interaction, widget discovery/install, session creation, lock timeout semantics, timezone picking.
- **Risks:** Large untranslated surface; at least one fuzzy mistranslation is clearly incorrect (`"Fun and Games"` mapped to translator name), indicating potential semantic corruption; placeholder-rich compatibility messages are easy to mistranslate.
- **Study notes:** Triage by user impact: widget explorer filters/install errors, timezone labels/accessibility text, calendar navigation controls, and battery default naming.

### FILE 4: [sources/desktop/plasma-workspace/po/et/soliduiserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/po/et/soliduiserver.po)
- **Purpose:** Estonian localization for Solid UI server prompts related to device access/authentication.
- **Important symbols/configuration:** Very old PO metadata (`PO-Revision-Date: 2008-11-26`) versus newer template date (`POT-Creation-Date: 2025-11-17`); currently active string is the password-required prompt with `%1` device placeholder.
- **Dependencies:** Used by `soliduiserver.cpp` prompt path when a device requires credentials.
- **Integration role:** Appears in security-sensitive mount/access flows; wording quality directly affects user trust and action correctness.
- **Risks:** Extreme staleness suggests missing coverage for any newly added messages; legacy obsolete autorun/autoopen warnings show past behavior changes and possible future reintroduction gaps.
- **Study notes:** Validate placeholder quoting and clarity for authentication messaging; if this component gains new strings, localization debt will surface immediately due to age of this catalog.

