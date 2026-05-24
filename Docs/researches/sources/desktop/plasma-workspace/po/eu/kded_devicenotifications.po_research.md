# Research: sources/desktop/plasma-workspace/po/eu/kded_devicenotifications.po

Source group: `group-012794-d2fd4c827d54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/eu/freespacenotifier.po`
- **Purpose:** Basque localization for low-disk-space notifier UI/actions and settings text.
- **Important symbols/config:** Strings tied to `freespacenotifier.cpp`, `.kcfg` keys (`minimumSpace`, `minimumSpacePercentage`, `enableNotification`), prefs UI labels, and notification bodies in `module.cpp`.
- **Dependencies:** KDE i18n catalog loading (`kde-format`), KConfigXT (`.kcfg`), UI forms (`.ui`), notifier module logic.
- **Integration role:** User-facing wording for warning thresholds, actions (“Open in Filelight/File Manager”), and settings page naming.
- **Risks:** Placeholder/percent formatting looks suspicious in some `msgstr` values (`(%%3)`, `(%%2)`), which may render incorrectly if not intended.
- **Study notes:** Includes obsolete legacy strings (`#~`), useful for feature/history tracking.

### `sources/desktop/plasma-workspace/po/eu/kcm_autostart.po`
- **Purpose:** Basque translations for Autostart KCM (apps/scripts/systemd units, logs, states, actions).
- **Important symbols/config:** Error strings from `autostartmodel.cpp`, unit state labels from `unit.cpp`, main/entry QML actions (Add New, Start/Stop, categories).
- **Dependencies:** Systemd/journal integration (implied by unit/log strings), QML UI, KDE notification/status patterns.
- **Integration role:** Covers validation, entry management, runtime status, and UX hints for startup/login/logout scripts.
- **Risks:** Very large obsolete block indicates significant UI evolution; must ensure active strings reflect current behavior.
- **Study notes:** Good source to map transition from older widget-based wording to newer QML/systemd-centric flow.

### `sources/desktop/plasma-workspace/po/eu/kcm_colors.po`
- **Purpose:** Basque localization for color scheme KCM, scheme editor, previews, and CLI apply tool.
- **Important symbols/config:** `colorssettings.kcfg` (`colorScheme`, `accentColor`, wallpaper-derived accent flags), editor dialogs/options/effects, `plasma-apply-colorscheme.cpp` CLI messages.
- **Dependencies:** KCM + editor components, QML/Qt Designer previews, file install/copy workflow, color parsing (SVG names/hex).
- **Integration role:** Central text layer for selecting, editing, installing, previewing, and applying color schemes/accent behavior.
- **Risks:** High string volume and many nuanced labels/tooltips increase consistency risk; this file also carries legacy/fuzzy remnants.
- **Study notes:** Strong cross-module coverage (GUI + CLI) makes it a key reference for color-related UX terminology.

### `sources/desktop/plasma-workspace/po/eu/kcm_componentchooser.po`
- **Purpose:** Basque localization for default-app/component chooser (browser, email, calendar, media, utilities, map, etc.).
- **Important symbols/config:** Component chooser class prompts, MIME-association overlay actions, category layout in `ui/main.qml`.
- **Dependencies:** MIME/app association logic, QML overlay interactions, per-component backend choosers.
- **Integration role:** Drives user decisions for default handlers and “force/open all in app” reassignment UX.
- **Risks:** Contains fuzzy/newly added calendar-related strings and at least one currently empty translation (`Calendar:`), so partial localization is likely.
- **Study notes:** Useful to inspect MIME-policy UX language and warnings around app capability mismatches.

### `sources/desktop/plasma-workspace/po/eu/kcm_cursortheme.po`
- **Purpose:** Basque localization for pointer theme KCM and pointer launch-feedback settings.
- **Important symbols/config:** `cursorthemesettings.kcfg` (theme name/size), install/remove flows, `plasma-apply-cursortheme.cpp` CLI texts, launch feedback dialog labels.
- **Dependencies:** Theme archive handling, pointer-size availability, QML delegate UI, Xcursor theme metadata.
- **Integration role:** Covers both selection/install lifecycle and session/runtime messaging (including restart requirements).
- **Risks:** Ongoing terminology migration (`cursor`→`pointer`) shows multiple fuzzy entries; potential mixed wording if unresolved.
- **Study notes:** Compare with `kcm_icons`/`kcm_desktoptheme` for shared install/remove message patterns.

### `sources/desktop/plasma-workspace/po/eu/kcm_desktoptheme.po`
- **Purpose:** Basque translations for Plasma Style (desktop theme) selection, install, removal, and CLI apply tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` current style name; KCM install/remove error states; `plasma-apply-desktoptheme.cpp` list/apply messages.
- **Dependencies:** Theme package downloader/extractor, QML filtering (all/light/dark/compatible), delete restrictions.
- **Integration role:** User-facing layer for Plasma style lifecycle and validation.
- **Risks:** Similar-looking “theme/style” terms across modules can cause terminology drift if not harmonized.
- **Study notes:** Legacy strings show older “Desktop Theme” UX scope broader than current streamlined style picker.

### `sources/desktop/plasma-workspace/po/eu/kcm_feedback.po`
- **Purpose:** Basque localization for Plasma User Feedback privacy/telemetry settings page.
- **Important symbols/config:** Central-disable notice, explanatory privacy text, “Read more” link label, sent-data view labels.
- **Dependencies:** KUserFeedback settings UI and policy link handling.
- **Integration role:** Communicates consent model and privacy boundaries.
- **Risks:** `PO-Revision-Date` is old (2022) versus 2026 template; contains fuzzy-marked updated text and newer empty/changed entries.
- **Study notes:** Needs refresh pass; privacy messaging accuracy is high-impact.

### `sources/desktop/plasma-workspace/po/eu/kcm_fonts.po`
- **Purpose:** Basque localization for font selection and rendering tuning KCM.
- **Important symbols/config:** `fontssettings.kcfg` roles (general/fixed/menu/title/etc.), AA/subpixel/hinting options, forced DPI behavior on X11.
- **Dependencies:** Qt font stack, X11 DPI path, global scaling UX links, renderer configuration backend.
- **Integration role:** Text for both simple font-role selection and advanced rendering controls.
- **Risks:** Technical wording is dense; mistranslating hinting/subpixel/tooltips can mislead users into bad configs.
- **Study notes:** Includes clear warnings pushing global scaling over oversized fonts; useful for UX intent analysis.

### `sources/desktop/plasma-workspace/po/eu/kcm_icons.po`
- **Purpose:** Basque localization for icon theme KCM (install/get/remove/select).
- **Important symbols/config:** `iconssettingsbase.kcfg` current theme key, archive validation/install progress strings, deletion tooltips.
- **Dependencies:** Theme archive processing, QML UI, icon theme metadata/system vs user distinction.
- **Integration role:** Handles icon-theme lifecycle and safety messaging.
- **Risks:** Obsolete section still large; active strings should be verified against current simplified KCM scope.
- **Study notes:** Installation status messaging parallels cursor/sound/theme modules.

### `sources/desktop/plasma-workspace/po/eu/kcm_lookandfeel.po`
- **Purpose:** Basque translations for Global Theme KCM, including day/night automatic switching and snapshot/export-like flow.
- **Important symbols/config:** `lookandfeelsettings.kcfg` primary/alternate package keys and automatic mode flags; `lnftool` CLI options; apply-scope UI (appearance/layout subsets).
- **Dependencies:** Global theme packages, layout reset mechanics, day/night scheduler integration, screenshot/preview selection.
- **Integration role:** Orchestrates multi-subsystem theming changes via a single UX.
- **Risks:** Some newer strings appear untranslated (e.g., `Pointers`), and high complexity raises mismatch risk between displayed apply scope and backend behavior.
- **Study notes:** Important bridge module; terminology must stay aligned with per-KCM modules (colors/icons/pointers/fonts/etc.).

### `sources/desktop/plasma-workspace/po/eu/kcm_nightlight.po`
- **Purpose:** Basque localization for Night Light temperature and switching-time controls.
- **Important symbols/config:** Mode selector (`Always off/on`, sunrise/sunset), day/night temperature sliders, status summary lines.
- **Dependencies:** Day-night schedule provider, color-temperature backend, QML sliders and labels.
- **Integration role:** User-visible controls for blue-light filtering behavior.
- **Risks:** Contains fuzzy-edited mode text (new “Always on”); semantic mistakes here directly affect user expectation.
- **Study notes:** Scope is now narrower than historical versions (many old location/custom-time strings moved out).

### `sources/desktop/plasma-workspace/po/eu/kcm_nighttime.po`
- **Purpose:** Basque localization for shared day/night cycle configuration (used by multiple time-based features).
- **Important symbols/config:** Source mode (device location vs custom times), sunrise/sunset labels, transition duration, geolocation/privacy explanatory text, map interaction hints.
- **Dependencies:** GeoClue/other location providers, world map widget, time-field editor, polar-day/night handling logic.
- **Integration role:** Central scheduler settings that downstream features (Night Light, dynamic wallpaper) can consume.
- **Risks:** Location/privacy text must remain accurate; edge-case messaging (polar regions) is critical for trust.
- **Study notes:** Good file for tracing new separation of generic day/night cycle from specific Night Light controls.

### `sources/desktop/plasma-workspace/po/eu/kcm_notifications.po`
- **Purpose:** Basque localization for system-wide and per-app notification settings.
- **Important symbols/config:** Do Not Disturb toggles/auto conditions, popup timing/location, history/badges/progress behaviors, per-event sound/popup configuration.
- **Dependencies:** Notification plasmoid availability, app/event source model, sound preview support, shortcut binding.
- **Integration role:** Governs policy and presentation of notifications across Plasma and apps.
- **Risks:** If wording around DND exceptions (critical/low priority) is ambiguous, behavior may be misconfigured.
- **Study notes:** Includes runtime detection text for non-Plasma notification providers, useful for desktop-integration diagnostics.

### `sources/desktop/plasma-workspace/po/eu/kcm_regionandlang.po`
- **Purpose:** Basque translations for language/locale and format preferences KCM.
- **Important symbols/config:** Language ordering/add/remove, per-category locale overrides (numbers/time/currency/etc.), binary unit dialects (IEC/JEDEC/SI), locale generation/install messages.
- **Dependencies:** `localectl`, locale-gen helpers, distro-specific package support (`check-language-support`), geodata and formatting libraries.
- **Integration role:** Core internationalization control plane for system/session formatting and language fallback behavior.
- **Risks:** Some new placeholder/help strings remain untranslated (e.g., “This system does not include …”); high impact for onboarding non-English users.
- **Study notes:** Rich diagnostic strings reveal failure modes across different distro stacks and libc assumptions.

### `sources/desktop/plasma-workspace/po/eu/kcm_soundtheme.po`
- **Purpose:** Basque localization for sound theme selection/install and notification sound enablement.
- **Important symbols/config:** Fallback “FreeDesktop” theme metadata, archive install status strings, preview controls and failure messages.
- **Dependencies:** Sound theme archive reader, preview playback backend, notification sound policy.
- **Integration role:** Provides user-facing control over auditory feedback set and per-theme preview.
- **Risks:** Several active strings are currently empty in `msgstr` (including key install/status/UI labels), indicating incomplete localization.
- **Study notes:** Newer module with likely ongoing translation catch-up.

### `sources/desktop/plasma-workspace/po/eu/kcm_style.po`
- **Purpose:** Basque localization for application widget style KCM, including icons/toolbars and GTK theme bridge.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, icons on buttons/menus, toolbar label modes), style config error handling, GTK theme install/select dialogs.
- **Dependencies:** Qt style plugins, optional per-style config dialogs, GTK theme integration layer.
- **Integration role:** Fine-grained application chrome/text/icon presentation settings.
- **Risks:** Cross-toolkit wording (Qt style vs GTK theme) can confuse users if not clearly distinct.
- **Study notes:** Useful for comparing KDE-native style controls vs GNOME/GTK compatibility controls.

### `sources/desktop/plasma-workspace/po/eu/kcm_users.po`
- **Purpose:** Basque localization for user management KCM (accounts, passwords, avatars, fingerprints).
- **Important symbols/config:** Fingerprint enrollment states/errors, account CRUD flows, admin/standard role constraints, wallet-password follow-up dialog.
- **Dependencies:** Account service backend, fingerprint device stack, image crop/resize helpers, privilege escalation path.
- **Integration role:** Security- and identity-critical user-facing administration surface.
- **Risks:** Complex conditional warnings (logged-in deletion, admin demotion constraints) must remain precise; mistranslation can cause destructive mistakes.
- **Study notes:** Strong operational/error-path coverage makes it valuable for behavior mapping and QA scenario design.

### `sources/desktop/plasma-workspace/po/eu/kcm_wallpaper.po`
- **Purpose:** Basque localization for wallpaper KCM.
- **Important symbols/config:** Core labels for title, “set for all screens,” wallpaper type selector, plugin acquisition action.
- **Dependencies:** Wallpaper plugin framework and multi-screen targeting UI.
- **Integration role:** Minimal but central text for wallpaper provider/type selection.
- **Risks:** Small file; low functional risk, but scope suggests this KCM delegates most UI to plugin-provided strings elsewhere.
- **Study notes:** New module with compact catalog footprint.

### `sources/desktop/plasma-workspace/po/eu/kcminit.po`
- **Purpose:** Basque localization for `kcminit` startup initializer CLI/help text.
- **Important symbols/config:** App identity/help, startup module listing and module argument descriptions.
- **Dependencies:** Startup-time control-module execution framework.
- **Integration role:** Primarily CLI/diagnostic output during initialization workflows.
- **Risks:** Very old translation metadata (`2014`) against newer template date; likely stale terminology.
- **Study notes:** Tiny catalog; good candidate for quick modernization pass.

### `sources/desktop/plasma-workspace/po/eu/kded_devicenotifications.po`
- **Purpose:** Basque strings for device connect/disconnect notifications (display and USB) from a KDED module.
- **Important symbols/config:** Notification titles/bodies for detected/removed display and USB device events.
- **Dependencies:** Hardware event detection (udev/display stack) and Plasma notification delivery.
- **Integration role:** Real-time system event messaging to users.
- **Risks:** Mostly straightforward; ensure `%1` device-name substitutions remain natural in Basque grammar.
- **Study notes:** Old “plugged in” variants remain in obsolete entries, showing wording standardization over time.

### `sources/desktop/plasma-workspace/po/eu/kded_donationmessage.po`
- **Purpose:** Basque localization for KDE donation reminder notification.
- **Important symbols/config:** Notification title/body and short action buttons (`Donate…`, `No Thanks`).
- **Dependencies:** KDED periodic messaging/notification subsystem.
- **Integration role:** Non-core but policy-sensitive engagement message.
- **Risks:** Button brevity requirement is explicit; truncation/UI fit should be verified in notification layouts.
- **Study notes:** Small, clean catalog with focused purpose.

### `sources/desktop/plasma-workspace/po/eu/kded_geotimezoned.po`
- **Purpose:** Basque localization for geolocation-based timezone daemon messages/OSD.
- **Important symbols/config:** OSD lines for timezone/clock changes, refresh-in-progress, invalid-timezone error.
- **Dependencies:** Geolocation provider, timezone resolver, system clock update pipeline.
- **Integration role:** User-visible feedback when automatic timezone adjustment occurs.
- **Risks:** Short OSD constraints make wording precision important; excessive length can harm readability.
- **Study notes:** Includes both success and operational error-state messages, helpful for runtime diagnostics.

