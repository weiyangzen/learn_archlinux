# Research: sources/desktop/plasma-workspace/po/ca@valencia/kded_devicenotifications.po

Source group: `group-012740-dcbce73e09db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/freespacenotifier.po`
- **Purpose:** Catalan (Valencian) localization for Plasma’s low-disk-space notifier UI, actions, config labels, and warning messages.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; action labels from `freespacenotifier.cpp`; partition-specific warning templates from `module.cpp`.
- **Dependencies/integration:** Bound to KDE i18n (`kde-format`), KCM UI (`.ui`), and runtime notifier/module strings with `%1/%2/%3` placeholders.
- **Risks:** Placeholder/order mistakes can break runtime messages; wording around root/home/partition must remain semantically distinct; threshold explanation must match actual AND logic in code.
- **Study notes:** Good compact map of notifier flow: configure thresholds -> detect low space -> offer Filelight/File Manager actions.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units), including add/remove flows, status, and logs.
- **Important symbols/config:** Validation errors from `autostartmodel.cpp`; unit states (`Running`, `Failed`, etc.) in `unit.cpp`; QML actions for login/logout/pre-start scripts and Start/Stop.
- **Dependencies/integration:** Integrates with systemd unit management, journal/log loading, executable-bit checks, and autostart categories.
- **Risks:** Ambiguous Start/Stop phrasing can confuse active vs inactive unit control; file executability warnings are safety-critical UX hints.
- **Study notes:** Shows mixed model: desktop autostart entries + live systemd state introspection.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM, color scheme editor, and CLI apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; many editor labels for color roles/effects; CLI outcomes in `plasma-apply-colorscheme.cpp`.
- **Dependencies/integration:** Ties together KCM UI, editor dialogs, KConfig, and command-line theme application; includes install/download/import pipeline strings.
- **Risks:** Extremely placeholder/context heavy (`%1`, role labels, preview contexts); mistranslation can mis-map color roles and hurt accessibility tuning.
- **Study notes:** Key file for understanding Plasma’s color role taxonomy (View/Window/Button/Selection/Tooltip/etc.) and accent-color policy options.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_componentchooser.po`
- **Purpose:** Localization for default-application chooser across internet, multimedia, documents, utilities, and map handlers.
- **Important symbols/config:** Per-component prompts (`Select default browser`, etc.); MIME support warning/override actions in `ComponentOverlay.qml`.
- **Dependencies/integration:** Works with MIME associations, application model, and manual override routes.
- **Risks:** “Force open” vs “Open all” wording must clearly separate supported vs forced MIME reassignment.
- **Study notes:** Reveals UX design: choose defaults, inspect MIME compatibility gaps, then mass-apply or force bindings.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_cursortheme.po`
- **Purpose:** Localization for cursor theme KCM, cursor apply CLI, and launch-feedback subdialog.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, plus launch feedback timeout keys; install/overwrite flow messages; CLI size fallback and theme listing.
- **Dependencies/integration:** Integrates with theme archive handling, current-session application, and Plasma restart requirements.
- **Risks:** Restart-required messaging is critical; archive validity/overwrite prompts prevent destructive theme replacement confusion.
- **Study notes:** Useful for tracing split responsibility: theme selection vs launch animation behavior in same KCM area.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme` CLI.
- **Important symbols/config:** `desktopthemesettings.kcfg` key `name`; install/remove/failure status strings; filters (all/light/dark/compatible).
- **Dependencies/integration:** Theme package management + session theme application + UI management (edit/remove/install/get-new).
- **Risks:** Active/system-installed deletion guards must remain explicit; failed install vs failed remove states should stay distinguishable.
- **Study notes:** Clear parallel with icon/cursor/color KCM patterns, but focused on Plasma style packages.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_feedback.po`
- **Purpose:** Localization for KDE telemetry/user-feedback consent and data preview UI.
- **Important symbols/config:** Central disable notice, privacy explanation, “view sent data” and component-level (“Plasma”) toggles.
- **Dependencies/integration:** Integrates with centralized policy control and user-feedback backend exposure.
- **Risks:** Privacy wording precision is high-stakes; mistranslation can alter consent understanding.
- **Study notes:** Small file but policy-sensitive; wording quality matters more than breadth.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_fonts.po`
- **Purpose:** Localization for font KCM (font families, anti-aliasing, subpixel, hinting, DPI, warnings).
- **Important symbols/config:** `fontssettings.kcfg` roles (`font`, `fixed`, `menuFont`, etc.), `forceFontDPI`; rendering mode enums from `kxftconfig.cpp`.
- **Dependencies/integration:** Connected to font rendering stack (X11 DPI option, anti-aliasing/hinting/subpixel) and global scaling guidance.
- **Risks:** Technical tooltip mistranslation can cause misconfiguration; minimum/maximum font-size warnings affect usability.
- **Study notes:** Good source for user-facing explanations of typography/rendering tradeoffs.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM install/remove/select workflow.
- **Important symbols/config:** `Theme` key in `iconssettingsbase.kcfg`; archive validation/install progress/failure strings.
- **Dependencies/integration:** Archive install pipeline + theme list UI + deletion constraints for active/system themes.
- **Risks:** Partial-install warning is important (archive may install “mostly”); delete guards avoid breaking active/system themes.
- **Study notes:** Minimal but complete lifecycle coverage: fetch/install/select/remove.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM, day/night auto-switching, snapshot/export of current setup, and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switching/idle interval keys; apply/list/reset-layout CLI options.
- **Dependencies/integration:** Orchestrates multiple subsettings (colors/icons/fonts/layout/window buttons/etc.) and optional time/idle automation.
- **Risks:** “Apply layout” destructive warning is critical; ambiguity here can cause unexpected panel/widget loss.
- **Study notes:** Central integration point for appearance stack; strings expose exactly which settings a global theme can override.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_nightlight.po`
- **Purpose:** Localization for Night Light color-temperature controls and switching schedule modes.
- **Important symbols/config:** Modes (`Always off/on`, `Sunrise and sunset`), day/night temperature sliders in Kelvin, transition status text.
- **Dependencies/integration:** Uses day/night timing configuration entry point and runtime transition messaging.
- **Risks:** Inverted warm/cool labels or schedule wording can mislead users about eye-comfort behavior.
- **Study notes:** Compact feature surface; mostly timing model + temperature endpoints.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_nighttime.po`
- **Purpose:** Localization for shared day-night cycle settings used by Night Light/dynamic wallpaper and similar time-based features.
- **Important symbols/config:** Location-based vs custom sunrise/sunset modes; manual lat/long; transition duration; GeoClue2/GeoIP explanatory texts.
- **Dependencies/integration:** Integrates geolocation service policy, map picker UI, and polar-day/polar-night edge-case handling.
- **Risks:** Privacy/service text must be accurate; polar edge-case warnings are critical for correctness in extreme latitudes.
- **Study notes:** Important cross-module scheduler backend UI, not only a Night Light adjunct.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_notifications.po`
- **Purpose:** Localization for Notification KCM: global behavior, per-app event config, DND automation, popup placement/timing.
- **Important symbols/config:** DND triggers (mirroring/screen-share/fullscreen), critical/low-priority visibility, history/badges/progress-job options.
- **Dependencies/integration:** Depends on notification plasmoid/provider, source model grouping, per-event sound selection/reset.
- **Risks:** Policy toggles are easy to misread; confusion between popup/history/DND visibility can cause missed alerts.
- **Study notes:** Richest notification-policy surface; useful for understanding precedence rules and provider diagnostics.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_regionandlang.po`
- **Purpose:** Localization for language/locale KCM (language order, per-category locale formats, package generation/install support).
- **Important symbols/config:** Locale option categories (numbers/time/currency/measurements/etc.); binary dialect models (IEC/JEDEC/SI); locale-gen/localectl errors.
- **Dependencies/integration:** Integrates system locale tools (`localectl`, `locale-gen`), distro-specific helpers (`check-language-support`), and restart/apply flow.
- **Risks:** Locale generation/auth errors must remain precise; wrong category labels could misconfigure regional formats.
- **Study notes:** Key file for platform integration constraints and distro variance handling.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM, install workflow, previewing theme sounds, and notification-sound enablement.
- **Important symbols/config:** Built-in fallback theme “FreeDesktop”; archive open/validity/install status; per-sound preview error messages.
- **Dependencies/integration:** Connects theme inheritance info, preview playback, and notification sound toggle.
- **Risks:** Preview/error texts must identify missing sounds vs playback failures clearly.
- **Study notes:** Modern KCM with concise feature set: choose theme + test sounds + install archives.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_style.po`
- **Purpose:** Localization for application style KCM (Qt style, toolbar/icon display rules, GTK theme bridging).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label style keys; GTK theme install/preview messages.
- **Dependencies/integration:** Integrates Qt widget style config and GTK theming compatibility page.
- **Risks:** Invalid archive/error string (`%1 is not a valid GTK Theme archive`) appears to have a spacing issue in translation (`%1no`), potential UI glitch.
- **Study notes:** Reveals cross-toolkit appearance bridge and style-specific config dialog loading path.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_users.po`
- **Purpose:** Localization for user management KCM: account creation/edit/delete, avatar handling, password changes, fingerprint enrollment/auth.
- **Important symbols/config:** Fingerprint guidance/error states (`fingerprintmodel.cpp`); admin/standard account restrictions; delete-user safety dialogs; KWallet prompt.
- **Dependencies/integration:** Ties into account backend permissions, biometric devices, image crop/resize pipeline, and session-state constraints.
- **Risks:** High-impact wording around deletion/privilege changes; biometric instructions must be exact to avoid enrollment failures.
- **Study notes:** Broad operational surface; includes many safeguard messages indicating privileged and stateful actions.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcm_wallpaper.po`
- **Purpose:** Localization for wallpaper KCM shell UI.
- **Important symbols/config:** Window title, “set for all screens,” wallpaper type selector, “Get New Plugins…”.
- **Dependencies/integration:** Hooks into wallpaper plugin ecosystem and multi-screen application mode.
- **Risks:** Small file; main risk is ambiguity between per-screen vs all-screens scope.
- **Study notes:** Very early/lean module text footprint, likely delegating detail to wallpaper plugins.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kcminit.po`
- **Purpose:** Localization for `kcminit` startup tool CLI/help.
- **Important symbols/config:** Startup module listing and targeted module-run options from `main.cpp`.
- **Dependencies/integration:** Used in session startup initialization path for control modules.
- **Risks:** **Staleness risk:** PO revision is old (2015) while POT is newer; untranslated/new strings likely in future diffs.
- **Study notes:** Tiny operational CLI catalog; useful for startup diagnostics.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kded_devicenotifications.po`
- **Purpose:** Localization for kded device notifications (display and USB connect/disconnect).
- **Important symbols/config:** Notification titles (`Display Detected/Removed`, `USB Device Detected/Removed`) and generic/device-named body texts.
- **Dependencies/integration:** Integrates hardware event detection with Plasma notification system.
- **Risks:** Title/body consistency matters for rapid user comprehension of hotplug events.
- **Study notes:** Focused event-notification layer with minimal but clear coverage.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kded_donationmessage.po`
- **Purpose:** Localization for periodic KDE donation notification.
- **Important symbols/config:** Title, short call-to-action body, two action buttons (`Donate…`, `No Thanks`).
- **Dependencies/integration:** kded notification module dispatching system notification actions.
- **Risks:** CTA brevity constraints are explicit; mistranslation can reduce clarity/actionability.
- **Study notes:** Short, campaign-style messaging with strict UI length sensitivity.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kded_geotimezoned.po`
- **Purpose:** Localization for geolocation-based timezone daemon status/errors and OSD messages.
- **Important symbols/config:** OSD strings for timezone/clock change; refresh-in-progress and invalid timezone errors.
- **Dependencies/integration:** Connects geolocation/timezone resolution backend to user-visible feedback.
- **Risks:** Timezone-change messaging must stay short and precise; invalid-tz errors aid diagnosing geolocation/provider issues.
- **Study notes:** Small but operationally important for automatic timezone trust.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kfontinst.po`
- **Purpose:** Large localization catalog for Font Installer/Viewer/Printer/KCM backend and KIO font operations.
- **Important symbols/config:** Install location choice (personal/system), duplicate scanner, enable/disable/move/delete flows, backend error taxonomy, Unicode preview blocks/scripts.
- **Dependencies/integration:** Deep integration with fontconfig, KIO, backend daemon, preview engines, printing, and group management.
- **Risks:** Very high placeholder/context density; mistranslating destructive prompts or backend errors can cause data loss/confusing recovery paths.
- **Study notes:** Core reference for end-to-end font management UX and failure modes in Plasma.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO slave labels/errors.
- **Important symbols/config:** Root labels (`Applications`, `Programs`) and unknown-folder error.
- **Dependencies/integration:** Integrates virtual applications directory browsing in KIO.
- **Risks:** **Staleness risk:** old revision (2008) vs newer POT suggests likely missing modern strings.
- **Study notes:** Very small legacy catalog; useful as indicator of long-lived KIO virtual path naming.

## FILE: `sources/desktop/plasma-workspace/po/ca@valencia/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO slave naming.
- **Important symbols/config:** Single visible label: `Desktop Folder`.
- **Dependencies/integration:** KIO virtual desktop-folder endpoint.
- **Risks:** **Staleness risk:** old revision (2017) and tiny scope; easy to overlook if new strings are introduced.
- **Study notes:** Minimal catalog, mostly naming surface only.

