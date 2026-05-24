# Research: sources/desktop/plasma-workspace/po/da/kded_devicenotifications.po

Source group: `group-012748-f29e8dcda572`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/da/freespacenotifier.po`
- **Purpose:** Danish localization for Plasma’s low-disk-space notifier and its settings UI.
- **Important symbols/config:** Strings tied to `freespacenotifier.cpp`, `module.cpp`, `freespacenotifier.kcfg` (`minimumSpace`, `minimumSpacePercentage`, `enableNotification`), and prefs UI.
- **Dependencies:** Depends on KDE i18n, KConfigXT keys, and runtime substitution placeholders (`%1`, `%2`, `%3`).
- **Integration role:** User-facing warnings, action buttons (“Open in Filelight”, file manager), and settings labels in storage-alert workflow.
- **Risks:** Minor wording/grammar issues in Danish and punctuation spacing; incorrect placeholder placement would break alert readability.
- **Study notes:** Verify `%`/MiB threshold semantics and that translations match current logic (AND condition messaging).

## `sources/desktop/plasma-workspace/po/da/kcm_autostart.po`
- **Purpose:** Danish translations for Autostart KCM (apps/scripts/systemd units at login/logout).
- **Important symbols/config:** Validation errors from `autostartmodel.cpp`; lifecycle/status labels in `unit.cpp`; extensive QML actions in `ui/main.qml`, `ui/entry.qml`.
- **Dependencies:** Systemd unit state model, journal/log retrieval, executable-file checks, KDE KCM/QML notification text.
- **Integration role:** Controls add/remove/start/stop UX, script selection dialogs, and post-restart status explanations.
- **Risks:** Some Danish strings appear awkward or inconsistent (e.g., “indgang”, “undlæse logs”); could reduce UX clarity.
- **Study notes:** Cross-check terminology consistency for “entry/item/script” and ensure status labels map exactly to unit states.

## `sources/desktop/plasma-workspace/po/da/kcm_colors.po`
- **Purpose:** Large Danish localization for color scheme management, editor, previews, and CLI apply tool.
- **Important symbols/config:** `colorssettings.kcfg` (`colorScheme`, `accentColor`, `accentColorFromWallpaper`), editor UI labels, `plasma-apply-colorscheme.cpp` CLI messages.
- **Dependencies:** KColorScheme editor components, color role taxonomy, accent-color pipeline, scheme install/import flow.
- **Integration role:** Covers both GUI KCM and command-line tooling; central to theme personalization.
- **Risks:** Very broad string surface; translation drift can create misleading color-role semantics. Typos exist (“accenfarven”, “farvetamet”).
- **Study notes:** Prioritize placeholder correctness and role naming parity (`active/inactive/neutral/negative`) across preview/editor/CLI messages.

## `sources/desktop/plasma-workspace/po/da/kcm_componentchooser.po`
- **Purpose:** Danish strings for default app chooser (browser, mail, terminal, PDF, map, etc.).
- **Important symbols/config:** Component chooser class prompts, MIME-association warnings, overlay actions (“Open All in %1”, “Force All…”).
- **Dependencies:** MIME database, app-desktop-file metadata, component chooser model.
- **Integration role:** Core “default applications” UX in System Settings; helps reconcile declared vs forced MIME support.
- **Risks:** One warning line appears semantically inverted in Danish (“ser ud til at understøtte …” vs “not support” source intent).
- **Study notes:** Audit critical warning sentences and action verbs to avoid dangerous default-association misunderstandings.

## `sources/desktop/plasma-workspace/po/da/kcm_cursortheme.po`
- **Purpose:** Danish localization for cursor theme KCM, install/remove flow, launch feedback, and apply CLI.
- **Important symbols/config:** `cursorthemesettings.kcfg` (`cursorTheme`, `cursorSize`), `launchfeedbacksettings.kcfg` timeouts, `plasma-apply-cursortheme.cpp` messages.
- **Dependencies:** Cursor theme archives, icon directory install path, available size probing, launch-feedback UI.
- **Integration role:** Bridges pointer visuals and launch-animation behavior; includes restart-needed guidance.
- **Risks:** Some typos/quote formatting issues (size message has malformed quote); usability impact if not cleaned.
- **Study notes:** Validate “available sizes” messaging and session-restart prompts for consistency with actual apply behavior.

## `sources/desktop/plasma-workspace/po/da/kcm_desktoptheme.po`
- **Purpose:** Danish strings for Plasma Style (desktop theme) install/apply/remove and CLI apply tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` (`Theme/name`), `kcm.cpp` install/remove status messages, `plasma-apply-desktoptheme.cpp`.
- **Dependencies:** Theme archive handling, theme discovery, KCM model, CLI listing/apply path.
- **Integration role:** User-facing Plasma style selection plus automation-friendly command-line setting.
- **Risks:** Minor linguistic issues (“Hvis alle temaerne…”); can confuse list/show operations.
- **Study notes:** Check active/non-removable theme tooltip language and file filter text for archive compatibility expectations.

## `sources/desktop/plasma-workspace/po/da/kcm_feedback.po`
- **Purpose:** Danish translation of user-feedback/privacy settings page.
- **Important symbols/config:** Main explanatory privacy text, centralized-disable warning, “View sent data”.
- **Dependencies:** KDE telemetry framework and policy toggles.
- **Integration role:** Communicates consent model and data transparency to users.
- **Risks:** Privacy wording must be precise; mistranslation could create trust/legal concerns.
- **Study notes:** Re-validate nuanced privacy claims against upstream behavior documentation.

## `sources/desktop/plasma-workspace/po/da/kcm_fonts.po`
- **Purpose:** Danish localization for font selection, anti-aliasing, hinting, subpixel, and forced DPI settings.
- **Important symbols/config:** `fontssettings.kcfg` font-role keys; `fontsaasettingsbase.kcfg` `forceFontDPI`; subpixel/hinting enums in `kxftconfig.cpp`.
- **Dependencies:** Fontconfig/X11 pipeline, global scaling UI integration, per-role font widgets.
- **Integration role:** Primary typography/accessibility control surface for Plasma.
- **Risks:** Technical tooltip text is dense; translation errors could push users into bad DPI/scaling combinations.
- **Study notes:** Verify terminology consistency for “font” vs “skrifttype/font”, and X11-specific caveats.

## `sources/desktop/plasma-workspace/po/da/kcm_icons.po`
- **Purpose:** Danish translations for icon theme selection/installation/removal.
- **Important symbols/config:** `iconssettingsbase.kcfg` (`Theme`), install progress messages from `main.cpp`, UI actions in `ui/main.qml`.
- **Dependencies:** Theme archive validation, icon theme inheritance/install subsystem.
- **Integration role:** Manages system-wide icon style presentation.
- **Risks:** Partial-install warning must stay clear; users need to understand “some themes installed” state.
- **Study notes:** Check consistency with other theme KCMs (desktop/cursor/sound) for shared wording patterns.

## `sources/desktop/plasma-workspace/po/da/kcm_lookandfeel.po`
- **Purpose:** Danish localization for Global Theme KCM, day/night auto-switching, snapshot/save-current-theme, and `lnftool`.
- **Important symbols/config:** `lookandfeelsettings.kcfg` (`lookAndFeelPackage`, light/dark alternates, automatic switching flags/idle interval); `tool/lnftool.cpp` options.
- **Dependencies:** Global theme package metadata, day-night cycle settings, layout application engine.
- **Integration role:** High-level orchestrator applying colors/icons/fonts/plasma style/layout bundles.
- **Risks:** High impact if wording around layout reset is unclear; destructive layout replacement warnings must be explicit.
- **Study notes:** Validate prompts around “apply what” options and automatic mode disabling behavior (`--apply` interaction).

## `sources/desktop/plasma-workspace/po/da/kcm_nightlight.po`
- **Purpose:** Danish strings for Night Light (blue light filter) quick configuration.
- **Important symbols/config:** Switching mode labels, temperature sliders (`%1 K`), day/night transition status text.
- **Dependencies:** Night color backend and day-night schedule source.
- **Integration role:** User-facing control for circadian color temperature changes.
- **Risks:** Terminology overlap (“night light” vs “night color”) can confuse migration users.
- **Study notes:** Ensure “Always on/off”, sunrise/sunset wording aligns with backend modes.

## `sources/desktop/plasma-workspace/po/da/kcm_nighttime.po`
- **Purpose:** Danish localization for shared day/night cycle configuration (used by Night Light, dynamic wallpapers, etc.).
- **Important symbols/config:** Mode selection (location vs custom times), sunrise/sunset fields, transition duration, GeoClue service explanations.
- **Dependencies:** Geolocation providers (GeoClue or alternative), map interaction UI (`WorldMap.qml`), sun-path calculations.
- **Integration role:** Central scheduling substrate for time-based desktop features.
- **Risks:** Polar-day/night fallback messaging must be accurate to avoid broken automation expectations.
- **Study notes:** Verify one apparent typo (“Sunrise” translated as “Solnedgang” in `SunPath.qml:57`).

## `sources/desktop/plasma-workspace/po/da/kcm_notifications.po`
- **Purpose:** Danish translation for notification behavior KCM (Do Not Disturb, popups, per-app event config).
- **Important symbols/config:** `Toggle do not disturb` action, popup position/timeouts, history/badges, per-event sound/popups.
- **Dependencies:** Plasma notifications widget, source/event models, task manager badge integration.
- **Integration role:** Core policy surface for notification visibility and interruption management.
- **Risks:** Some strings use “bekendtgørelser” (formal/odd) which may reduce natural UX comprehension.
- **Study notes:** Review consistency for “notifications/popups/history” terminology and mirrored/screen-share auto-DND conditions.

## `sources/desktop/plasma-workspace/po/da/kcm_regionandlang.po`
- **Purpose:** Danish localization for locale/language KCM (language order, formats, binary prefixes, geo/time/currency/measurements).
- **Important symbols/config:** Models: `binarydialectmodel`, `languagelistmodel`, `localelistmodel`, `optionsmodel`; helper errors from locale generation paths.
- **Dependencies:** `localectl`, `locale-gen`, distro-specific package installers (`check-language-support`), geolocation, locale data availability.
- **Integration role:** System locale orchestration with UI for per-category overrides and examples.
- **Risks:** High complexity; mistranslation in technical errors or default/inheritance labels can block troubleshooting.
- **Study notes:** Check multiple typos (“formart”, “lagringsfiler”) and ensure dialect examples (KiB/KB/kB) remain semantically exact.

## `sources/desktop/plasma-workspace/po/da/kcm_soundtheme.po`
- **Purpose:** Danish strings for sound theme KCM, install flow, previews, and notification sound enablement.
- **Important symbols/config:** Fallback “FreeDesktop” theme, archive validation/install status, per-sound preview messages.
- **Dependencies:** Freedesktop sound theme spec, archive extraction, audio playback backend.
- **Integration role:** Controls auditory feedback theme at desktop level.
- **Risks:** Failure messages should clearly distinguish “missing sound” vs playback error; this file does that but should stay precise.
- **Study notes:** Confirm archive extension filter and inheritance (“Based on:”) behavior in UI.

## `sources/desktop/plasma-workspace/po/da/kcm_style.po`
- **Purpose:** Danish localization for Qt application style KCM, icon/menu toolbar behavior, and GTK theme bridge.
- **Important symbols/config:** `stylesettings.kcfg` (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label styles), `gtkpage.cpp` archive validation.
- **Dependencies:** Qt style plugins, optional style config dialogs, GTK theme integration module.
- **Integration role:** Governs widget rendering style and toolbar/menu icon policies across apps.
- **Risks:** PO metadata is older (2024 revision) than many peers; likely drift risk against newer source strings.
- **Study notes:** Reconcile ellipsis conventions and GTK wording with other modules for consistency.

## `sources/desktop/plasma-workspace/po/da/kcm_users.po`
- **Purpose:** Danish localization for user account management KCM, password changes, avatars, and fingerprint enrollment.
- **Important symbols/config:** Fingerprint workflow states/errors (`fingerprintmodel.cpp`), user CRUD dialogs, account type constraints, wallet password prompt.
- **Dependencies:** Accounts backend, auth/polkit flows, fingerprint device stack, image processing for avatars.
- **Integration role:** Security- and identity-critical system settings module.
- **Risks:** Critical clarity needed for destructive actions (delete account/files) and admin demotion constraints; typo noise present but meaning mostly intact.
- **Study notes:** Verify enrollment instruction consistency (press vs swipe modes) and logged-in-user deletion edge-case messaging.

## `sources/desktop/plasma-workspace/po/da/kcminit.po`
- **Purpose:** Danish localization for `kcminit` startup module runner CLI.
- **Important symbols/config:** CLI description and options (`list startup modules`, `configuration module to run`).
- **Dependencies:** KCM infrastructure initialization during session start.
- **Integration role:** Boot-time application of control-module startup hooks.
- **Risks:** Very old translation metadata (2008) suggests potential mismatch with modern tone/style.
- **Study notes:** Low-volume file; easy candidate for normalization to current Danish terminology conventions.

## `sources/desktop/plasma-workspace/po/da/kded_devicenotifications.po`
- **Purpose:** Danish strings for KDED device connect/disconnect notifications (display + USB).
- **Important symbols/config:** Titles/body lines in `devicenotifications.cpp` for detected/removed events.
- **Dependencies:** Hardware event monitoring and Plasma notification service.
- **Integration role:** Immediate hardware-change feedback to user.
- **Risks:** Clear semantic bug in Danish: disconnect messages currently say “tilsluttet” in some entries.
- **Study notes:** Prioritize fixing connected/disconnected verb polarity for `%1` and generic USB messages.

## `sources/desktop/plasma-workspace/po/da/kded_donationmessage.po`
- **Purpose:** Danish localization for KDE donation reminder notification.
- **Important symbols/config:** Notification title/body and two action buttons (“Donate…”, “No Thanks”).
- **Dependencies:** KDED module scheduling and notification presentation.
- **Integration role:** Community funding prompt in desktop session.
- **Risks:** Minimal technical risk; copy tone should remain concise and non-coercive.
- **Study notes:** Keep CTA short as instructed by context comments.

## `sources/desktop/plasma-workspace/po/da/kded_geotimezoned.po`
- **Purpose:** Danish strings for geo-timezone daemon OSD/status/errors.
- **Important symbols/config:** Time zone change OSD, clock-change confirmation, refresh-in-progress and invalid-timezone errors.
- **Dependencies:** Geolocation + timezone resolver + system clock update mechanism.
- **Integration role:** Background adjustment of timezone with user-visible confirmation.
- **Risks:** Ambiguity in short OSD text could confuse if frequent timezone updates occur.
- **Study notes:** Validate short-form OSD wording against space constraints and ensure error messages remain actionable.

