# Research: sources/desktop/plasma-workspace/po/uk/kcm_componentchooser.po

Source group: `group-013075-a068eae94c9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/uk/freespacenotifier.po`
- **Purpose**: Ukrainian localization for Plasma’s low-disk-space notifier and its settings UI.
- **Important symbols/config**: Strings tied to `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier.kcfg`, and `freespacenotifier_prefs_base.ui`; key config concepts are `minimumSpace`, `minimumSpacePercentage`, `enableNotification`.
- **Dependencies**: KDE i18n pipeline (`kde-format`), KConfig (`.kcfg`), Qt Designer UI text bindings.
- **Integration role**: Supplies user-facing text for warnings, actions (“Open in Filelight/File Manager”), and preferences panel.
- **Risks**: Placeholder integrity (`%1`, `%2`, `%3`) must remain exact; notification wording impacts severity perception.
- **Study notes**: Confirms dual-threshold behavior (MiB and percent) and action-oriented notification UX.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_autostart.po`
- **Purpose**: Localization for the Autostart KCM (applications/scripts/systemd unit status/log controls).
- **Important symbols/config**: Validation errors in `autostartmodel.cpp`; runtime state labels in `unit.cpp`; major UX in `ui/main.qml` and `ui/entry.qml` (Add New flows, Start/Stop, logs, categories).
- **Dependencies**: Systemd unit control/status, journald log access, executable-bit checks for login/logout scripts, QML UI.
- **Integration role**: Bridges backend autostart model/unit state to configurable Plasma settings UI.
- **Risks**: Mis-translation of action/state pairs (“Start/Stop”, “Running/Failed”) can cause operational mistakes; logs/error wording must stay unambiguous.
- **Study notes**: Indicates migration toward systemd-aware autostart management with per-entry status and logs.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_colors.po`
- **Purpose**: Localization for Color Scheme KCM, color scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config**: `colorssettings.kcfg` keys (`colorScheme`, `accentColor`, wallpaper-derived accent); many editor UI labels for color roles/effects; CLI error/success/listing messages.
- **Dependencies**: KDE color-scheme file format (`*.colors`), KCM + standalone editor, accent-color pipeline, file/network install paths.
- **Integration role**: Central text layer across interactive KCM, editor dialogs, and command-line tooling.
- **Risks**: Heavy terminology density (active/inactive/neutral/etc.) increases consistency burden; malformed punctuation already visible in one string (`..`), suggesting QA need.
- **Study notes**: Strong evidence of shared code between KCM and editor plus expanded accent-color/wallpaper behavior.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_componentchooser.po`
- **Purpose**: Localization for default-application selection KCM (browser, mail, calendar, file manager, terminal, media apps, map, etc.).
- **Important symbols/config**: Component chooser classes per app category; `ui/ComponentOverlay.qml` for MIME-association details and reassignment actions.
- **Dependencies**: MIME association infrastructure, desktop entries, KDE default-app service mapping.
- **Integration role**: User-facing layer for selecting defaults and resolving MIME mismatches per component.
- **Risks**: Ambiguous wording around “force/open all” can affect file-association behavior; category labels must map cleanly to backend services.
- **Study notes**: Overlay workflow exposes both advertised and non-advertised MIME support, showing cautious UX around app capability claims.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_cursortheme.po`
- **Purpose**: Localization for cursor theme selection/installation and launch-feedback settings.
- **Important symbols/config**: `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg` timeouts, `plasma-apply-cursortheme` CLI options/status.
- **Dependencies**: Xcursor theme archives, Plasma session restart semantics, QML controls, launch feedback subsystem.
- **Integration role**: Connects theme install/remove/apply workflows with cursor-size and launch-animation preferences.
- **Risks**: Restart-required messaging is critical for user trust; archive-validation strings must clearly differentiate bad file vs install failure.
- **Study notes**: Combines two adjacent domains (pointer theming + launch feedback) in one KCM surface.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_desktoptheme.po`
- **Purpose**: Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config**: `desktopthemesettings.kcfg` (`Theme/name`), install/remove status in `kcm.cpp`, CLI apply/list messages.
- **Dependencies**: Plasma theme packages, file-based install, QML filtering (all/light/dark/color-scheme-compatible).
- **Integration role**: User and CLI entry points for selecting, installing, deleting Plasma visual styles.
- **Risks**: Deletion constraints (active/system themes) must stay explicit; apply/list messages depend on exact `%1/%2` placeholder fidelity.
- **Study notes**: Theme filter taxonomy indicates compatibility-aware theming workflow.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_feedback.po`
- **Purpose**: Localization for User Feedback KCM (telemetry disclosure/controls).
- **Important symbols/config**: Central disable warning, privacy explanation, links to privacy policy, sent-data viewing labels.
- **Dependencies**: KDE feedback framework and distributor-level policy toggles.
- **Integration role**: Transparency and consent layer for telemetry in Plasma settings.
- **Risks**: Privacy/legal phrasing must be precise; mistranslation could misstate anonymity guarantees.
- **Study notes**: Minimal but policy-sensitive surface; emphasis on optional, anonymous contribution.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_fonts.po`
- **Purpose**: Localization for system font configuration KCM, including anti-aliasing/hinting/subpixel and DPI.
- **Important symbols/config**: `fontssettings.kcfg` font roles; `fontsaasettingsbase.kcfg` DPI forcing; `kxftconfig.cpp` option enums; extensive guidance/warnings in QML.
- **Dependencies**: Fontconfig/Xft-like rendering concepts, X11 DPI behavior, global scaling linkage.
- **Integration role**: Main UI text for selecting font families/sizes and rendering strategy, with safety guidance.
- **Risks**: Technical nuance is high; wrong terminology for rendering modes (RGB/BGR, hinting levels) can misconfigure display quality.
- **Study notes**: Strong UX bias toward global scaling over extreme font-size/DPI tweaks; includes guardrails for too-small fonts.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_icons.po`
- **Purpose**: Localization for icon theme KCM (install/select/remove).
- **Important symbols/config**: `iconssettingsbase.kcfg` (`Theme`), install pipeline messages in `main.cpp`, delete restrictions and file dialog labels in QML.
- **Dependencies**: Icon theme archives, KDE icon theme loader, online “Get New” integration.
- **Integration role**: Provides all user-visible status for icon-theme lifecycle operations.
- **Risks**: One message mentions cursor theme archive in icon module context, suggesting potential upstream string/copy mismatch to monitor.
- **Study notes**: Streamlined modern surface focused on theme package management rather than legacy per-size/effect controls.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_lookandfeel.po`
- **Purpose**: Localization for Global Theme KCM and `lnftool` CLI.
- **Important symbols/config**: `lookandfeelsettings.kcfg` (active LNF package, light/dark alternates, automatic switching, idle interval); QML for snapshot/save theme, apply options, day/night behavior.
- **Dependencies**: Global theme packages, day/night timing subsystem, optional idle-based switching, layout reset behavior.
- **Integration role**: Orchestrates multi-domain appearance application (colors/icons/fonts/plasma style/layout/etc.) from one theme package.
- **Risks**: High-impact actions (desktop layout reset) require crystal-clear warnings; automatic-mode flags in CLI can surprise if misunderstood.
- **Study notes**: Richest theming control surface here, including user-created snapshot themes and selective-apply UI.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_nightlight.po`
- **Purpose**: Localization for Night Light KCM (blue light filter, schedule mode, day/night temperatures).
- **Important symbols/config**: Mode selector strings (“Always off/on”, “Sunrise and sunset”), temperature sliders with Kelvin labels, transition status text.
- **Dependencies**: Shared day/night scheduling infrastructure, display color-temperature control backend.
- **Integration role**: User-facing controls for activation policy and warmth levels.
- **Risks**: Time/transition phrasing errors can cause user misunderstanding of when filtering starts/ends.
- **Study notes**: Current UI appears simplified around shared timing settings, with many legacy location/manual-time strings removed.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_nighttime.po`
- **Purpose**: Localization for centralized Day/Night cycle settings used by time-based features.
- **Important symbols/config**: Choice between location-based sunrise/sunset and custom times; transition duration; automatic/manual location; map controls; polar day/night fallback messages.
- **Dependencies**: GeoClue2 (or alternate provider), GeoIP fallback, map UI, sunrise/sunset calculation.
- **Integration role**: Shared timing source for Night Light and dynamic wallpapers (and likely other temporal behaviors).
- **Risks**: Privacy-sensitive location disclosure text must remain accurate; polar-condition messaging is edge-case critical.
- **Study notes**: This KCM decouples geotime configuration from individual features, improving consistency.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_notifications.po`
- **Purpose**: Localization for Notifications KCM (global behavior + per-application event controls).
- **Important symbols/config**: Do Not Disturb toggles/automation conditions, popup placement/timing, history/badges/progress job settings, per-event sound/popup controls.
- **Dependencies**: Plasma notification service/widget presence, shortcut system, screen sharing/mirroring state signals, app event metadata.
- **Integration role**: Primary governance UI for notification visibility, urgency policy, and app-level overrides.
- **Risks**: Policy wording (critical vs low-priority behavior, DND exceptions) must be exact to avoid unexpected interruptions or missed alerts.
- **Study notes**: Split navigation (“System” vs “Applications”) and detailed event-level controls suggest mature notification policy model.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_regionandlang.po`
- **Purpose**: Localization for Region & Language KCM, locale generation, and format-domain overrides.
- **Important symbols/config**: Models for language/locales/options; binary unit dialects (IEC/JEDEC/SI); locale generation helper errors (`localectl`, `locale-gen`, `/etc/locale.gen`, Ubuntu `check-language-support`).
- **Dependencies**: System locale tooling, package manager integration for language support, privileged helper for locale generation.
- **Integration role**: Coordinates language order, per-category regional formats, and backend locale provisioning.
- **Risks**: Very high operational risk if helper/error strings are unclear (can block locale setup); technical naming must remain consistent across models/UI.
- **Study notes**: Cross-distro branching is explicit; includes robust examples for address/name/phone formatting and data-size dialect education.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_soundtheme.po`
- **Purpose**: Localization for sound theme KCM (select/install/preview notification sounds).
- **Important symbols/config**: Fallback `FreeDesktop` theme naming, archive install status flow, per-sound preview and demo preview actions.
- **Dependencies**: Sound theme archives, notification sound playback backend, inheritance metadata (`Based on: %2`).
- **Integration role**: Manages audible notification theme selection and verification via previews.
- **Risks**: Preview failure messages should remain diagnostic; pluralization correctness matters for multi-theme install outcomes.
- **Study notes**: Practical UX includes immediate preview and explicit inheritance visibility.

## FILE: `sources/desktop/plasma-workspace/po/uk/kcm_style.po`
- **Purpose**: Localization for application widget style KCM, icon/menu toolbar display options, and GTK style integration.
- **Important symbols/config**: `stylesettings.kcfg` (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes); style apply/config errors; GTK theme archive install and preview labels.
- **Dependencies**: Qt widget styles, KDE toolbar/icon behavior settings, GTK theme bridge.
- **Integration role**: Controls cross-toolkit visual consistency at app-widget level and fine-tunes toolbar/icon text presentation.
- **Risks**: Confusion between Plasma style/global theme/app style domains is possible; error messages for failed style apply are crucial.
- **Study notes**: Scope is focused on application-level styling, with GTK interoperability as a secondary page.

