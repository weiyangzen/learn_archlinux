# Research: sources/desktop/plasma-workspace/po/ja/kded_devicenotifications.po

Source group: `group-012872-a3a59b03be1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ja/freespacenotifier.po`
- **Purpose:** Japanese localization for low-disk-space notifier (alerts, actions, config UI).
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; actions include “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies:** References `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and Qt UI (`freespacenotifier_prefs_base.ui`).
- **Integration role:** Feeds translated strings into Plasma’s free-space warning KDED/KCM path.
- **Risks:** Has `#, fuzzy` entries (percentage-related labels), so some Japanese text may be stale/inexact.
- **Study notes:** Threshold logic is clearly dual-condition (MiB and %), useful when tracing notifier trigger behavior.

### `sources/desktop/plasma-workspace/po/ja/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM covering apps/scripts/systemd unit management.
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; unit states in `unit.cpp` (`Running`, `Starting`, `Failed`, etc.); add flows for app/login/logout script in `ui/main.qml`.
- **Dependencies:** QML UI, systemd integration (`Start`/`Stop`, logs/journal), filesystem checks.
- **Integration role:** User-facing text for configuring per-user startup entries and controlling unit state.
- **Risks:** Several recent strings are fuzzy; state wording like “起動時/停止時” may be semantically off for “Starting/Stopping”.
- **Study notes:** Good file to map end-to-end between model validation, systemd state polling, and QML actions.

### `sources/desktop/plasma-workspace/po/ja/kcm_colors.po`
- **Purpose:** Localization for Colors KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`; extensive preview/editor terminology across `editor/*`.
- **Dependencies:** KConfig (`colorssettings.kcfg`), QML UI, color-scheme editor utility, CLI theme application path.
- **Integration role:** Central i18n layer for scheme install/edit/apply flows and accent-color UX.
- **Risks:** Multiple untranslated `msgstr ""` entries (notably newer CLI/help/status strings and some editor strings); could produce English fallbacks in Japanese UI.
- **Study notes:** Strong signal of ongoing feature expansion (accent/wallpaper-derived color + CLI behavior).

### `sources/desktop/plasma-workspace/po/ja/kcm_componentchooser.po`
- **Purpose:** Localization for default applications chooser (browser, mail, terminal, etc.).
- **Important symbols/config:** Component chooser classes per app type (`componentchooser*.cpp`), MIME detail overlay actions (`Open All in %1`, force-open, manual configure).
- **Dependencies:** MIME associations, app metadata, QML component overlay and category UI.
- **Integration role:** Text for setting system default handlers and surfacing MIME compatibility warnings.
- **Risks:** Fuzzy entries in warning/status area can weaken clarity when app does not support all MIME types.
- **Study notes:** Useful for studying Plasma’s distinction between advertised MIME support vs user-forced associations.

### `sources/desktop/plasma-workspace/po/ja/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM plus launch-feedback dialog and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch-feedback timeout keys; CLI list/apply/size options.
- **Dependencies:** Theme archive install path, pointer size negotiation, QML settings UI, Plasma session restart behavior.
- **Integration role:** User/CLI interface for pointer appearance and app-launch animation feedback.
- **Risks:** Several untranslated CLI/help strings and fuzzy pointer terminology migration (“cursor”→“pointer”).
- **Study notes:** Good reference for how KCM + standalone CLI are kept semantically aligned.

### `sources/desktop/plasma-workspace/po/ja/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`name`), install/remove error messages, filters (all/light/dark/color-scheme compatible).
- **Dependencies:** Theme package install/remove backend, QML picker/editor UI, `plasma-apply-desktoptheme`.
- **Integration role:** Provides Japanese UX for style browsing, installation, and activation.
- **Risks:** Untranslated CLI/status/tooltips leave mixed-language experience.
- **Study notes:** Tracks same operational pattern as colors/icons/cursor KCMs (install-from-file + GHNS + remove constraints).

### `sources/desktop/plasma-workspace/po/ja/kcm_feedback.po`
- **Purpose:** Localization for User Feedback KCM (telemetry consent/info display).
- **Important symbols/config:** Central disable notice, privacy explanation, sent-data viewer labels.
- **Dependencies:** QML-only strings here; ties to telemetry backend/policy page.
- **Integration role:** Communicates transparency and consent framing in Japanese.
- **Risks:** A short untranslated label (`Plasma`) indicates minor incompleteness but low functional impact.
- **Study notes:** Messaging emphasizes anonymity and data boundaries; useful for policy-text auditing.

### `sources/desktop/plasma-workspace/po/ja/kcm_fonts.po`
- **Purpose:** Localization for Fonts KCM (font selection, anti-aliasing, subpixel, hinting, DPI).
- **Important symbols/config:** Font role keys (`font`, `fixed`, `menuFont`, etc.), X11 DPI forcing (`forceFontDPI`), subpixel/hinting enumerations.
- **Dependencies:** Qt/QML UI, fontconfig-like rendering settings, display scaling interaction.
- **Integration role:** User text for rendering pipeline settings and guardrails (too small/too large fonts).
- **Risks:** Header metadata is older than POT (revision date mismatch), likely missing newest strings.
- **Study notes:** Strong usability warnings embedded; valuable for understanding Plasma’s preferred scaling strategy vs DPI forcing.

### `sources/desktop/plasma-workspace/po/ja/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM and archive installation flow.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), install progress/status messages, deletion constraints.
- **Dependencies:** Theme extraction/validation backend, QML theme browser.
- **Integration role:** Provides Japanese strings for icon theme management in System Settings.
- **Risks:** Fuzzy/empty entries around delete tooltips can cause inconsistent phrasing.
- **Study notes:** Mirrors common KDE theme KCM lifecycle (validate archive → install → optional remove).

### `sources/desktop/plasma-workspace/po/ja/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM, including day/night automatic switching and snapshot/save-current-theme flow.
- **Important symbols/config:** `lookAndFeelPackage`, alternate light/dark package keys, auto-switch and idle interval keys; `lnftool` CLI options.
- **Dependencies:** Theme packages, day/night cycle config, desktop layout reset logic, QML multi-step dialogs.
- **Integration role:** High-level orchestrator UI text spanning appearance + layout application.
- **Risks:** Many new snapshot-related strings untranslated; fuzzy entries for alternate package labels.
- **Study notes:** Critical file for understanding “global theme” scope boundaries (appearance-only vs layout-destructive apply).

### `sources/desktop/plasma-workspace/po/ja/kcm_nightlight.po`
- **Purpose:** Localization for Night Light KCM (blue light filter schedule and temperatures).
- **Important symbols/config:** Switching modes (`Always off/on`, `Sunrise and sunset`), day/night Kelvin sliders.
- **Dependencies:** QML + day/night timing provider.
- **Integration role:** User-facing control over color temperature behavior.
- **Risks:** Low; appears mostly complete.
- **Study notes:** Complements `kcm_nighttime.po`; this file handles effect tuning, not location/cycle definition.

### `sources/desktop/plasma-workspace/po/ja/kcm_nighttime.po`
- **Purpose:** Localization for shared day/night cycle settings used by Night Light and dynamic wallpapers.
- **Important symbols/config:** Source of sunrise/sunset timing (device location vs custom), transition duration, manual lat/long, GeoClue/GeoIP disclosure.
- **Dependencies:** Geolocation services (`GeoClue2` or provider `%1`), map UI (`WorldMap.qml`), sunrise/sunset calculation logic.
- **Integration role:** Cross-feature time model for other KCMs/features.
- **Risks:** Privacy-sensitive copy must stay precise; mistranslation here could mislead users on location handling.
- **Study notes:** Includes polar day/night edge-case strings, indicating robust astronomical edge handling.

### `sources/desktop/plasma-workspace/po/ja/kcm_notifications.po`
- **Purpose:** Localization for notifications KCM (global behavior + per-app/per-event controls).
- **Important symbols/config:** DND toggle/auto rules, popup location/timeout, history/badges, app-specific event config and sound selection.
- **Dependencies:** Notifications plasmoid presence, source model grouping, QML config pages.
- **Integration role:** Main UX surface for notification policy and event routing.
- **Risks:** Mostly complete; potential semantic confusion if DND terms vary (“マナーモード” vs other modules).
- **Study notes:** Useful for mapping feature flags (critical override, low priority handling, progress job popups).

### `sources/desktop/plasma-workspace/po/ja/kcm_regionandlang.po`
- **Purpose:** Localization for Region & Language KCM including locale categories and language support generation.
- **Important symbols/config:** Option categories (`Language`, `Numbers`, `Time`, etc.), binary dialect model (IEC/JEDEC/SI), locale-gen workflow errors, Ubuntu-specific package helper.
- **Dependencies:** `localectl`, `locale-gen`, distro helpers (`check-language-support`), Geo/locale datasets, QML selection UI.
- **Integration role:** Complex locale orchestration layer with privileged operations and distro variance.
- **Risks:** Some placeholders still empty (name/address example tokens), and many operational error strings require high translation accuracy.
- **Study notes:** Rich source for backend capability detection and fallback behavior across distros.

### `sources/desktop/plasma-workspace/po/ja/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM (select/install/preview notification sounds).
- **Important symbols/config:** Freedesktop fallback theme metadata, archive validation/install statuses, preview controls and failure messages.
- **Dependencies:** Sound theme archive handling, playback preview backend, QML chooser UI.
- **Integration role:** User text for system-wide notification audio theme management.
- **Risks:** One untranslated status string (“Unable to create a temporary file.”).
- **Study notes:** Distinguishes per-sound preview from theme-level demo preview.

### `sources/desktop/plasma-workspace/po/ja/kcm_style.po`
- **Purpose:** Localization for application style KCM including icon/menu label effects and GTK theme integration.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label policies; GTK archive install/preview/get-new flows.
- **Dependencies:** Qt widget style backend, GTK theme bridge, QML dialogs.
- **Integration role:** Bridges Qt and GTK visual consistency settings.
- **Risks:** Older revision date vs newer POT suggests lag and possible missing strings.
- **Study notes:** Important when tracing mixed-toolkit appearance behavior in Plasma sessions.

### `sources/desktop/plasma-workspace/po/ja/kcm_users.po`
- **Purpose:** Localization for Users KCM (account details, avatar, passwords, fingerprint enrollment).
- **Important symbols/config:** Fingerprint state/error strings, user create/delete flows, admin/standard type restrictions, KWallet password follow-up dialog.
- **Dependencies:** Account backend permissions, fingerprint device/service, image crop/resize pipeline, QML multipage dialogs.
- **Integration role:** Core account-management UX for local users.
- **Risks:** Several fuzzy/untranslated new UI strings (avatar options, deletion dialogs, placeholders) may leave mixed-language dialogs.
- **Study notes:** Contains nuanced safety constraints (cannot remove last admin semantics, logged-in user deletion caveats).

### `sources/desktop/plasma-workspace/po/ja/kcm_wallpaper.po`
- **Purpose:** Localization for wallpaper KCM shell (title, set-all-screens, wallpaper type, plugin acquisition).
- **Important symbols/config:** Minimal but key controls in `ui/main.qml`.
- **Dependencies:** Wallpaper plugin ecosystem (`Get New Plugins…`).
- **Integration role:** Entry-level strings for wallpaper configuration UI.
- **Risks:** Small surface area; low localization risk.
- **Study notes:** This PO seems intentionally narrow; most provider-specific text likely lives in separate plugin POs.

### `sources/desktop/plasma-workspace/po/ja/kcminit.po`
- **Purpose:** Localization for `kcminit` utility (startup-time KCM initialization runner).
- **Important symbols/config:** CLI descriptions: list startup modules, run a specific module.
- **Dependencies:** KCM startup initialization framework.
- **Integration role:** Mostly developer/admin-facing command-line text.
- **Risks:** Very old translation vintage (2007) with modern POT; likely stale for newer messages.
- **Study notes:** Good indicator of legacy components still retained in workspace tooling.

### `sources/desktop/plasma-workspace/po/ja/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device notifications (display/USB connect-disconnect).
- **Important symbols/config:** Notification titles and bodies for display and USB events.
- **Dependencies:** Device event monitoring backend, Plasma notification service.
- **Integration role:** User-visible hotplug notifications.
- **Risks:** Many `msgstr` are empty (major untranslated coverage), so Japanese users likely see English here.
- **Study notes:** High-priority localization gap due to frequent runtime visibility.

### `sources/desktop/plasma-workspace/po/ja/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation reminder notification.
- **Important symbols/config:** Notification title/body + action buttons (`Donate…`, `No Thanks`).
- **Dependencies:** KDED module generating periodic donation prompts.
- **Integration role:** Non-core but user-facing campaign messaging.
- **Risks:** One fuzzy action label; minor but visible CTA text.
- **Study notes:** Short file; easy win for translation quality cleanup.

### `sources/desktop/plasma-workspace/po/ja/kfontinst.po`
- **Purpose:** Large localization surface for font installation/management stack (KCM, KIO slave, viewer, printer, duplicate scanner, backend jobs).
- **Important symbols/config:** Install scope (`Personal`/`System`), enable/disable/move/delete flows, group management, font metadata categories, Unicode block/script names.
- **Dependencies:** Font backend daemon, KIO fonts protocol, fontconfig/Fc engine, Qt/KDE UI, printing and preview subsystems.
- **Integration role:** Canonical text layer for Plasma font management tools and associated helper apps.
- **Risks:** Older translation snapshot vs recent POT; some fuzzy lines and potential terminology drift in modern UI.
- **Study notes:** Critical file for researching end-to-end operational/error handling in KDE font tooling.

### `sources/desktop/plasma-workspace/po/ja/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO virtual directory.
- **Important symbols/config:** Root labels (“Applications”, “Programs”) and unknown-folder error.
- **Dependencies:** KIO slave for desktop app menu hierarchy.
- **Integration role:** Affects file dialogs/browsers accessing application pseudo-filesystem.
- **Risks:** Very old revision; likely incomplete for modern additions.
- **Study notes:** Minimal but foundational for legacy KIO namespace UX.

### `sources/desktop/plasma-workspace/po/ja/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO virtual directory naming.
- **Important symbols/config:** “Desktop Folder” string.
- **Dependencies:** KIO desktop protocol handler.
- **Integration role:** Labeling in file manager/dialog contexts.
- **Risks:** Small file, low functional risk; stale revision age still worth tracking.
- **Study notes:** Tiny PO; changes likely rare unless protocol behavior expands.

