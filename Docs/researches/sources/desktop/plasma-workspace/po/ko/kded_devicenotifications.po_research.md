# Research: sources/desktop/plasma-workspace/po/ko/kded_devicenotifications.po

Source group: `group-012883-21bd6d01d655`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/ko/freespacenotifier.po`
- **Purpose:** Korean localization for low-disk-space notifier UI, settings, and alert text.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; actions like “Open in Filelight”, “Open in File Manager”.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, KConfig (`.kcfg`), prefs UI (`.ui`), Filelight/file manager integration.
- **Integration role:** Bridges storage-monitor backend messaging into Plasma notifications/KCM strings.
- **Risks:** Placeholder accuracy (`%1/%2/%3`) and unit wording (MiB/%); outdated obsolete messages can confuse translators.
- **Study notes:** Verify threshold logic and AND/OR semantics in backend code vs explanatory string.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_autostart.po`
- **Purpose:** Korean translations for Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** File validation errors in `autostartmodel.cpp`; runtime state labels from `unit.cpp`; QML actions for add/start/stop/remove.
- **Dependencies:** systemd unit state, journal log loading, QML UI pages, file executability checks.
- **Integration role:** User-facing control layer for login/logout/pre-start scripts and autostart apps.
- **Risks:** Distinguishing “not autostarted yet” vs failures; systemd status terms must stay semantically exact.
- **Study notes:** Inspect how per-entry status and logs are fetched (GetAll/journal path) and surfaced in UI.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_colors.po`
- **Purpose:** Localization for Colors KCM, color-scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`; many editor labels for color roles/effects.
- **Dependencies:** scheme install/copy flow, editor dialogs/UI files, command-line tool options, wallpaper accent extraction.
- **Integration role:** Central text layer for appearance pipeline (scheme selection/edit/install/apply).
- **Risks:** Very high string volume and role terminology complexity; mistranslation can invert semantics (active/inactive/negative/neutral).
- **Study notes:** Cross-check role names against actual color role enums and preview widgets.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_componentchooser.po`
- **Purpose:** Korean strings for Default Applications (component chooser) KCM.
- **Important symbols/config:** Per-category chooser labels (browser, mail, terminal, pdf, map, etc.); MIME support warning/override actions.
- **Dependencies:** Component chooser backend classes, MIME association model, QML overlay/details.
- **Integration role:** Maps user-selected default apps to MIME/protocol handling behavior.
- **Risks:** “Force open” and compatibility warnings are high-impact actions; wording must clearly communicate override behavior.
- **Study notes:** Review MIME capability detection logic to ensure warning text matches real capability checks.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM + launch feedback dialog + `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeouts, install/remove prompts, size fallback messages.
- **Dependencies:** icon/cursor archive install path, XCursor theme sizes, session restart requirements, QML config.
- **Integration role:** User control for pointer appearance and launch animation feedback.
- **Risks:** Terminology overlap (“icon theme archive” vs pointer theme) may confuse; restart-needed messaging must be consistent.
- **Study notes:** Validate size negotiation and fallback messaging against actual available-size list logic.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_desktoptheme.po`
- **Purpose:** Korean text for Plasma Style (desktop theme) KCM and CLI apply tool.
- **Important symbols/config:** current theme name (`desktopthemesettings.kcfg`), install/remove/apply/list flows.
- **Dependencies:** theme package handling, QML filters (all/light/dark/color-scheme compatible), `plasma-apply-desktoptheme`.
- **Integration role:** Controls Plasma shell visual theme separate from global look-and-feel.
- **Risks:** Deletion constraints (active/system themes) must remain explicit; install failure causes are generic.
- **Study notes:** Compare KCM install/remove errors with backend exception paths for better diagnosability.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_feedback.po`
- **Purpose:** Localization for user telemetry consent/overview page.
- **Important symbols/config:** central-disable notice, privacy explanation, “view sent data”.
- **Dependencies:** User Feedback framework and policy links; QML settings page.
- **Integration role:** Compliance/consent communication layer for telemetry.
- **Risks:** Privacy phrasing is sensitive; mistranslation can create trust/legal issues.
- **Study notes:** Check that policy link text and capability descriptions match actual data levels sent.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_fonts.po`
- **Purpose:** Korean translations for Fonts KCM (font roles, AA, hinting, subpixel, DPI).
- **Important symbols/config:** font role keys (`font`, `fixed`, `smallestReadableFont`, etc.), X11 DPI force option, AA exclusion ranges.
- **Dependencies:** `kxftconfig` rendering enums, QML controls/tooltips, display scaling integration hints.
- **Integration role:** Frontend text for core typography/rendering settings across Plasma apps.
- **Risks:** Technical tooltip accuracy is critical; wrong guidance can produce poor rendering or scale conflicts.
- **Study notes:** Validate platform-specific applicability (X11 vs Wayland) and deprecation of older options.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_icons.po`
- **Purpose:** Localization for icon theme selection/install/removal KCM.
- **Important symbols/config:** theme name setting (`iconssettingsbase.kcfg`), archive validation/install progress/remove restrictions.
- **Dependencies:** icon theme archive extraction, QML theme browser, KNewStuff “Get New…”.
- **Integration role:** Controls system icon theme for Plasma/Qt apps.
- **Risks:** Partial-install success message indicates non-atomic install behavior; user expectations may mismatch.
- **Study notes:** Inspect archive parsing to understand why partial install can occur and how rollback is handled.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_lookandfeel.po`
- **Purpose:** Korean strings for Global Theme KCM and `lnftool` CLI.
- **Important symbols/config:** `lookAndFeelPackage`, day/night auto-switch keys, idle-delay switching, snapshot/save-current-theme flow.
- **Dependencies:** multiple appearance subsystems (colors/icons/fonts/plasma style/layout), day-night scheduler, package tool.
- **Integration role:** Orchestrates bundled cross-KCM appearance application.
- **Risks:** Applying layout is destructive (replaces desktops/panels/widgets); wording must warn clearly.
- **Study notes:** Trace “choose what to apply” granularity and auto-mode interactions with manual apply.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_nightlight.po`
- **Purpose:** Localization for Night Light (blue-light filter) quick settings page.
- **Important symbols/config:** switching modes (always off/on/sunrise-sunset), day/night temperature sliders in Kelvin.
- **Dependencies:** Night Light backend schedule engine; optional external day/night cycle config.
- **Integration role:** User-facing temperature/schedule controls for color-shift behavior.
- **Risks:** “Cool (no filter)” and warm/cool semantics must stay precise to avoid reversed expectations.
- **Study notes:** Check transition-time messaging alignment with backend timestamps.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_nighttime.po`
- **Purpose:** Korean localization for shared day-night cycle configuration (used by Night Light/dynamic wallpapers).
- **Important symbols/config:** source mode (geo vs custom), sunrise/sunset times, transition duration, map/location controls.
- **Dependencies:** GeoClue2/location provider, world map component, sun-path calculation logic.
- **Integration role:** Central scheduler config consumed by time-based Plasma features.
- **Risks:** Polar day/night edge cases are explicit; robust UX depends on correct fallback to manual times.
- **Study notes:** Verify location permission flow and reliability/error states for sunrise/sunset computation.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_notifications.po`
- **Purpose:** Localization for notifications KCM (system/app-specific behavior, DND, popups, badges, sounds).
- **Important symbols/config:** DND auto-enable conditions, visibility rules by priority, popup timeout/location, per-app event controls.
- **Dependencies:** notification plasmoid presence, notification server provider checks, app/event model.
- **Integration role:** Governs Plasma notification policy and per-source overrides.
- **Risks:** Behavior matrix is complex (DND + priority + history + popup); translation ambiguity can misconfigure alerts.
- **Study notes:** Review precedence rules for global vs app-level settings and “show in DND” exceptions.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_regionandlang.po`
- **Purpose:** Korean strings for Region & Language KCM (language order, locale categories, examples, generation helpers).
- **Important symbols/config:** category model (Language/Numbers/Time/etc.), binary dialects (IEC/JEDEC/SI), locale generation/install messages.
- **Dependencies:** `localectl`, `locale-gen`, distro helpers (`check-language-support`), Geo/region models, QML language picker.
- **Integration role:** Central locale configuration and preview layer across system formatting behavior.
- **Risks:** Platform/distro-specific helper failures are common; incorrect messages can block language setup troubleshooting.
- **Study notes:** Map helper error strings to concrete backend commands and privilege paths.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM.
- **Important symbols/config:** notification sound enable toggle, theme install/validation, inheritance display (“Based on”).
- **Dependencies:** archive extraction, freedesktop fallback theme, sound preview playback.
- **Integration role:** Sets global event sound theme and supports per-theme preview.
- **Risks:** Missing-sound fallback behavior needs clear messaging; playback failure diagnostics are brief.
- **Study notes:** Inspect how inherited sound lookup resolves and how demo sound is selected.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_style.po`
- **Purpose:** Korean translations for Qt widget style KCM and GTK style bridge.
- **Important symbols/config:** `widgetStyle`, icons-on-buttons/menus, toolbar text mode (none/text/beside/below), style configure dialog errors.
- **Dependencies:** Qt style plugins, GTK theme archive installer, preview UI widgets.
- **Integration role:** Controls app widget styling and some cross-toolkit consistency options.
- **Risks:** Style plugin load/apply failures are user-visible; GTK/Qt terminology mismatch can confuse.
- **Study notes:** Confirm which options apply instantly vs app restart and per-toolkit scope boundaries.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_users.po`
- **Purpose:** Localization for Users KCM (account CRUD, passwords, avatars, fingerprint enrollment).
- **Important symbols/config:** account type (standard/admin), delete user/file retention paths, fingerprint enroll guidance/errors, KWallet password prompt.
- **Dependencies:** user management backend privileges, fingerprint device/driver stack, image crop/resize pipeline, KWallet integration.
- **Integration role:** Primary Plasma UI for local user profile and auth-adjacent settings.
- **Risks:** High-stakes actions (delete/change account type/password) require exact wording; logged-in-user edge cases are prominent.
- **Study notes:** Audit permission escalation and self-modification restrictions; verify fingerprint status mapping completeness.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcm_wallpaper.po`
- **Purpose:** Korean localization for Wallpaper KCM shell.
- **Important symbols/config:** wallpaper type selector, “set for all screens”, plugin discovery/install.
- **Dependencies:** wallpaper plugin framework, multi-screen assignment logic.
- **Integration role:** Entry point for wallpaper plugin selection/config in Plasma.
- **Risks:** Minimal strings suggest most complexity lives in plugin-provided UIs; consistency across plugins may vary.
- **Study notes:** Follow plugin API docs and concrete plugin UIs for full behavior coverage.

### FILE: `sources/desktop/plasma-workspace/po/ko/kcminit.po`
- **Purpose:** Localization for `kcminit` startup helper CLI.
- **Important symbols/config:** list startup modules, run specific module.
- **Dependencies:** Control Module startup hooks; command-line parser in `main.cpp`.
- **Integration role:** Runs KCM initialization during session startup.
- **Risks:** Very old translation revision (2008) vs recent POT date implies likely stale localization coverage.
- **Study notes:** Compare untranslated/new strings and check whether legacy wording still matches current behavior.

### FILE: `sources/desktop/plasma-workspace/po/ko/kded_devicenotifications.po`
- **Purpose:** Korean strings for KDED module notifying display/USB connect-disconnect events.
- **Important symbols/config:** titles/body for display detected/removed and USB detected/removed, optional device name interpolation.
- **Dependencies:** hardware event monitoring backend, notification service.
- **Integration role:** System daemon-to-user notification bridge for hotplug events.
- **Risks:** Event deduping and generic-vs-specific device naming can affect user clarity.
- **Study notes:** Inspect hotplug source (udev/solid path) and rate-limiting behavior.

### FILE: `sources/desktop/plasma-workspace/po/ko/kded_donationmessage.po`
- **Purpose:** Localization for periodic KDE donation prompt notification.
- **Important symbols/config:** notification title/body and actions (“Donate…”, “No Thanks”).
- **Dependencies:** KDED scheduling/trigger logic, notification action handling.
- **Integration role:** Non-functional but project-support messaging channel within desktop session.
- **Risks:** Tone/localization sensitivity; overly intrusive cadence can be perceived as spam.
- **Study notes:** Review trigger frequency, suppression state, and action telemetry/side effects.

### FILE: `sources/desktop/plasma-workspace/po/ko/kded_geotimezoned.po`
- **Purpose:** Korean strings for geo-based timezone daemon notifications/status.
- **Important symbols/config:** OSD for timezone change and resultant clock change; refresh-in-progress and invalid-timezone errors.
- **Dependencies:** geolocation provider + timezone resolver + system clock/timezone update path.
- **Integration role:** Keeps timezone aligned with location and communicates automatic adjustments.
- **Risks:** Automatic clock/timezone shifts can disrupt user workflows; error states must be explicit.
- **Study notes:** Check conflict handling with manual timezone settings and refresh throttling.

