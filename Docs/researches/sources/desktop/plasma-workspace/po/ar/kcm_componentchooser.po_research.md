# Research: sources/desktop/plasma-workspace/po/ar/kcm_componentchooser.po

Source group: `group-012702-d8019f88f400`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ar/freespacenotifier.po`
- **Purpose:** Arabic localization for Plasma free-space notifier (warnings and actions when disk space is low).
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (from `freespacenotifier.kcfg`), plus UI labels from `freespacenotifier_prefs_base.ui`.
- **Dependencies:** Tied to `freespacenotifier.cpp`, `module.cpp`, KConfigXT, and notification/actions integration (`Open in Filelight`, `Open in File Manager`).
- **Integration role:** Supplies user-facing warning/action text for runtime notifier and settings module.
- **Risks/study notes:** Placeholder correctness (`%1/%2/%3`) and Arabic plural/percent rendering are critical; includes obsolete strings (`#~`) indicating historical behavior that should not be assumed current.

### `sources/desktop/plasma-workspace/po/ar/kcm_autostart.po`
- **Purpose:** Arabic localization for Autostart KCM (apps/scripts/unit management at login/logout).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; systemd state strings in `unit.cpp`; main UI actions in `ui/main.qml` and per-entry details in `ui/entry.qml`.
- **Dependencies:** Autostart model + QML frontend + systemd/journal integration (`Start/Stop`, logs, status).
- **Integration role:** Enables localized management of user autostart entries and systemd-backed status/log controls.
- **Risks/study notes:** High placeholder/context sensitivity (`%1` paths, status text); mixed technical terms (script/unit/log) can drift semantically if source changes.

### `sources/desktop/plasma-workspace/po/ar/kcm_colors.po`
- **Purpose:** Arabic localization for color-scheme KCM and color-scheme editor/CLI tool.
- **Important symbols/config:** `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper-derived accent options); `plasma-apply-colorscheme.cpp` CLI messages; extensive editor UI (`scmeditor*`, previews).
- **Dependencies:** KCM UI, editor subcomponents, color-scheme install/copy workflow, CLI application path.
- **Integration role:** Localizes both interactive system settings and command-line color scheme operations.
- **Risks/study notes:** Very large surface area; many nuanced color-role labels and tooltips require consistency; placeholder-heavy diagnostics/options can break clarity if mismatched.

### `sources/desktop/plasma-workspace/po/ar/kcm_componentchooser.po`
- **Purpose:** Arabic localization for default-application/component chooser.
- **Important symbols/config:** Component chooser classes per category (browser, email, terminal, PDF, maps, etc.); QML overlay for MIME association details and force reassignment.
- **Dependencies:** Application model + MIME association logic + categorized QML views.
- **Integration role:** Provides localized UX for setting and auditing default handlers across service categories.
- **Risks/study notes:** MIME-specific wording and “force open” semantics are sensitive; incorrect phrasing can mislead about association scope.

### `sources/desktop/plasma-workspace/po/ar/kcm_cursortheme.po`
- **Purpose:** Arabic localization for pointer theme KCM and launch-feedback dialog.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`); `launchfeedbacksettings.kcfg` timeouts; `plasma-apply-cursortheme.cpp` CLI text.
- **Dependencies:** Cursor theme installer/remover flow, xcursor theme sizes, Plasma session restart messaging, launch animation settings.
- **Integration role:** Localizes theme selection/install/remove and associated feedback/animation controls.
- **Risks/study notes:** Restart requirement and size fallback messaging must stay precise; archive validation/install errors are user-critical paths.

### `sources/desktop/plasma-workspace/po/ar/kcm_desktoptheme.po`
- **Purpose:** Arabic localization for Plasma Style (desktop theme) KCM and apply tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`Theme/name`), `plasma-apply-desktoptheme.cpp` list/apply messages, theme install/remove statuses.
- **Dependencies:** Theme package install/remove backend + QML filtering/UI actions.
- **Integration role:** User-visible localization for browsing, installing, applying, editing, and deleting Plasma styles.
- **Risks/study notes:** Theme-vs-style wording consistency matters; deletion constraints (active/system-installed) should remain unambiguous.

### `sources/desktop/plasma-workspace/po/ar/kcm_feedback.po`
- **Purpose:** Arabic localization for User Feedback KCM.
- **Important symbols/config:** Central-disable notice, privacy explanation, “view sent data”/policy links in `ui/main.qml`.
- **Dependencies:** Plasma feedback subsystem state and policy link rendering.
- **Integration role:** Communicates telemetry opt-in semantics and transparency information.
- **Risks/study notes:** Privacy wording is high-stakes; mistranslation can alter consent understanding.

### `sources/desktop/plasma-workspace/po/ar/kcm_fonts.po`
- **Purpose:** Arabic localization for Fonts KCM (font roles, antialiasing, hinting, DPI).
- **Important symbols/config:** `fontssettings.kcfg` font roles; `fontsaasettingsbase.kcfg` forced DPI on X11; `kxftconfig.cpp` subpixel/hinting enums.
- **Dependencies:** QML UI + font rendering backend options + display scaling guidance.
- **Integration role:** Localized control surface for typography defaults and rendering pipeline settings.
- **Risks/study notes:** Technical tooltip accuracy is essential; mixed units/abbreviations (`pt`, DPI, RGB/BGR) must remain exact.

### `sources/desktop/plasma-workspace/po/ar/kcm_icons.po`
- **Purpose:** Arabic localization for icon-theme KCM.
- **Important symbols/config:** `iconssettingsbase.kcfg` current theme; install workflow/status in `main.cpp`; QML actions for install/get/remove.
- **Dependencies:** Theme archive handling and system/user theme directories.
- **Integration role:** Localized icon-theme discovery, installation, and deletion UX.
- **Risks/study notes:** Partial-install warning string indicates non-atomic outcomes; users need clear failure/success distinctions.

### `sources/desktop/plasma-workspace/po/ar/kcm_lookandfeel.po`
- **Purpose:** Arabic localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookandfeelsettings.kcfg` current/alternate themes + automatic day/night switching and idle interval; rich QML flows (snapshot, apply scope, deletion confirm).
- **Dependencies:** Global-theme package metadata, appearance/layout application backend, day/night scheduling integration.
- **Integration role:** Central localization for full look-and-feel orchestration (colors, style, icons, cursors, layout, etc.).
- **Risks/study notes:** High-impact destructive warning (layout replacement) must be unmistakable; many toggles/options require strict terminology consistency.

### `sources/desktop/plasma-workspace/po/ar/kcm_nightlight.po`
- **Purpose:** Arabic localization for Night Light KCM (blue-light filter behavior).
- **Important symbols/config:** Switching mode options (`Always off/on`, `Sunrise and sunset`), day/night color temperature sliders (Kelvin), transition text.
- **Dependencies:** Night Light scheduling backend and QML controls.
- **Integration role:** Localized user control of color-temperature automation and intensity.
- **Risks/study notes:** Time/temperature phrasing must remain precise; ambiguity can cause wrong expectations about transition points.

### `sources/desktop/plasma-workspace/po/ar/kcm_nighttime.po`
- **Purpose:** Arabic localization for shared day/night cycle configuration module.
- **Important symbols/config:** Location-based vs custom times; sunrise/sunset labels; transition duration; GeoClue/location privacy text; manual lat/long and world-map prompts.
- **Dependencies:** Geolocation provider(s), map UI, sunrise/sunset computation.
- **Integration role:** Feeds common schedule settings used by time-based features (e.g., Night Light, dynamic wallpapers).
- **Risks/study notes:** Polar day/night edge-case messages are present and important; location/privacy explanatory text must stay accurate.

### `sources/desktop/plasma-workspace/po/ar/kcm_notifications.po`
- **Purpose:** Arabic localization for Notifications KCM (global behavior + per-app events).
- **Important symbols/config:** Do Not Disturb automation triggers, popup placement/timeouts, history/badges/progress settings, per-event sound/popup toggles.
- **Dependencies:** Notification daemon/widget presence, app source model, event configuration UI.
- **Integration role:** Localized controls for notification policy, visibility conditions, and app-specific overrides.
- **Risks/study notes:** Behavioral toggles are policy-heavy; mistranslation can invert user expectations (especially DND exceptions and popup/history settings).

### `sources/desktop/plasma-workspace/po/ar/kcm_regionandlang.po`
- **Purpose:** Arabic localization for Region & Language KCM (language order and locale formats).
- **Important symbols/config:** Models for language/locales/options (`optionsmodel.cpp` categories), binary dialect selection (IEC/JEDEC/Metric), locale generation/helper errors, restart/install states.
- **Dependencies:** `localectl`, `locale-gen`, package install helpers (Ubuntu path), geolanguage/font support workflow.
- **Integration role:** Localized front-end for system locale/language configuration and support-file generation lifecycle.
- **Risks/study notes:** This file contains many low-level diagnostics and distro-specific failure paths; clarity in command/error strings is vital for troubleshooting.

### `sources/desktop/plasma-workspace/po/ar/kcm_soundtheme.po`
- **Purpose:** Arabic localization for sound-theme KCM.
- **Important symbols/config:** Fallback `FreeDesktop` theme metadata; archive install statuses; “enable notification sounds” toggle; preview controls and missing-sound error.
- **Dependencies:** Sound theme metadata/inheritance, archive unpacking, preview playback subsystem.
- **Integration role:** Localized management of desktop sound themes and audible notification behavior.
- **Risks/study notes:** Pluralized install-success message and per-sound preview errors must remain accurate to avoid false confidence.

### `sources/desktop/plasma-workspace/po/ar/kcm_style.po`
- **Purpose:** Arabic localization for Application Style KCM (Qt widget style, GTK style bridge, toolbar/icon behavior).
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label policies); GTK archive validation (`gtkpage.cpp`); style configure/apply failures.
- **Dependencies:** Qt style plugins, optional GTK theming integration, QML settings popups/dialogs.
- **Integration role:** Localizes primary app-style selection plus cross-toolkit visual consistency controls.
- **Risks/study notes:** Style application failure messaging is critical; toolbar-label enum translations (`None/Text only/Beside/Below`) must map exactly to behavior.

