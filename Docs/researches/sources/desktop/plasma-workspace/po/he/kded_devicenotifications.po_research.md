# Research: sources/desktop/plasma-workspace/po/he/kded_devicenotifications.po

Source group: `group-012817-933628748b52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/he/freespacenotifier.po`
- **Purpose:** Hebrew localization for Plasma free-space notifier UI, settings labels, and warning messages.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (from `freespacenotifier.kcfg`); actions like “Open in Filelight”, “Configure Warning…”.
- **Dependencies:** `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and `.ui` forms; runtime depends on notifier + file manager/Filelight integrations.
- **Integration role:** User-facing text for low disk warnings and settings panel in Plasma workspace.
- **Risks:** Visible typo in translation (“Flielight”); potential mistranslations in critical warnings could reduce user urgency/clarity.
- **Study notes:** Verify placeholder ordering (`%1/%2/%3`) and partition-specific wording consistency (root/home/general partition cases).

## `sources/desktop/plasma-workspace/po/he/kcm_autostart.po`
- **Purpose:** Hebrew strings for Session Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (absolute URL, exists/readable/file checks), unit states (`Running`, `Failed`, etc.), QML actions (`Add New`, `Login Script`, `Logout Script`).
- **Dependencies:** C++ backend model + unit/journal access, QML UI (`ui/main.qml`, `ui/entry.qml`), systemd integration.
- **Integration role:** Controls autostart entries and shows runtime status/logs.
- **Risks:** Ambiguous terminology between “session”, “login”, “pre-startup” may confuse users; log-loading failures are user-visible.
- **Study notes:** Track how per-entry status text maps to actual systemd states and whether translated action labels preserve directionality and accessibility context.

## `sources/desktop/plasma-workspace/po/he/kcm_colors.po`
- **Purpose:** Hebrew localization for color scheme KCM, color scheme editor, and CLI apply tool.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; many editor labels (view/selection/disabled effects); `plasma-apply-colorscheme` option/result messages.
- **Dependencies:** KCM backend (`colors.cpp`), editor components (`scmeditor*`), UI previews, CLI tool.
- **Integration role:** Central text layer for scheme install/edit/apply workflows, including accent-color behavior.
- **Risks:** Large surface area means high chance of terminology drift; mistranslating derived-color notes could mislead advanced users.
- **Study notes:** Prioritize validating technical terms (accent, tint, contrast, disabled effects) and command-line error texts.

## `sources/desktop/plasma-workspace/po/he/kcm_componentchooser.po`
- **Purpose:** Hebrew strings for default-application/component chooser KCM.
- **Important symbols/config:** Component-specific prompts (`browser`, `email`, `terminal`, `pdf`, `map`, etc.), MIME-association warning/detail overlay actions (`Open All in %1`, `Force All...`).
- **Dependencies:** Component chooser C++ classes + QML pages/overlay.
- **Integration role:** Presents and confirms default app selection across categories.
- **Risks:** Association warnings are nuanced; weak translation could hide compatibility caveats.
- **Study notes:** Check that “force” vs normal reassignment semantics remain clear in Hebrew.

## `sources/desktop/plasma-workspace/po/he/kcm_cursortheme.po`
- **Purpose:** Hebrew localization for cursor theme KCM and launch-feedback dialog.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeouts (`cursorTimeout`, `taskbarTimeout`), `plasma-apply-cursortheme` messages.
- **Dependencies:** Cursor theme installer/backend, QML theme list + Launch Feedback dialog, xcursor size metadata.
- **Integration role:** Manages pointer theme selection/install/removal and launch animation feedback.
- **Risks:** “icon theme archive” wording appears in cursor context (possibly inherited/error-prone); restart requirements must remain explicit.
- **Study notes:** Validate terminology consistency between “pointer theme”, “cursor theme”, and “icon theme” strings.

## `sources/desktop/plasma-workspace/po/he/kcm_desktoptheme.po`
- **Purpose:** Hebrew strings for Plasma Style (desktop theme) KCM and apply CLI tool.
- **Important symbols/config:** `desktopthemesettings.kcfg` `name`; install/remove status messages; `plasma-apply-desktoptheme` list/apply errors.
- **Dependencies:** KCM backend (`kcm.cpp`), QML list/filter/remove UI, CLI utility.
- **Integration role:** User-facing text for Plasma style discovery, install, apply, and delete constraints.
- **Risks:** Confusion between “theme”, “style”, and “Plasma style” can cause expectation mismatch.
- **Study notes:** Confirm filters (“Light/Dark/Color scheme compatible”) map correctly to backend classification.

## `sources/desktop/plasma-workspace/po/he/kcm_feedback.po`
- **Purpose:** Hebrew localization for Plasma User Feedback/privacy settings page.
- **Important symbols/config:** Central-disable warning; privacy explanation; “View sent data” and product selector (“Plasma”).
- **Dependencies:** Feedback telemetry framework + QML UI.
- **Integration role:** Communicates consent model and data transparency.
- **Risks:** Privacy wording accuracy is high-stakes; any over/understatement is sensitive.
- **Study notes:** Review tone for legal/ethical precision and readability.

## `sources/desktop/plasma-workspace/po/he/kcm_fonts.po`
- **Purpose:** Hebrew strings for fonts KCM (font roles, anti-aliasing, hinting, subpixel, DPI).
- **Important symbols/config:** Font role keys (`font`, `fixed`, `smallestReadableFont`, etc.), `forceFontDPI` on X11, rendering/hinting enums in `kxftconfig.cpp`.
- **Dependencies:** KCM backend + QML settings panels and tooltips.
- **Integration role:** Guides typography/rendering choices and scaling guidance.
- **Risks:** Technical tooltip mistranslation can lead to misconfiguration (especially forced DPI).
- **Study notes:** Validate orientation terms (vertical RGB/BGR) and ensure warnings about scaling vs DPI are clear.

## `sources/desktop/plasma-workspace/po/he/kcm_icons.po`
- **Purpose:** Hebrew localization for icon theme KCM.
- **Important symbols/config:** `Theme` key in `iconssettingsbase.kcfg`; install status/progress messages; deletion constraints for active/system themes.
- **Dependencies:** Installer backend (`main.cpp`) + QML theme browser.
- **Integration role:** Text for icon theme import/get-new/remove lifecycle.
- **Risks:** Partial-install warning is important; if softened, users may miss incomplete state.
- **Study notes:** Check consistency of “theme/style” terminology and archive file-type messaging.

## `sources/desktop/plasma-workspace/po/he/kcm_lookandfeel.po`
- **Purpose:** Hebrew strings for Global Theme (Look and Feel) KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, auto-switch flags (`automaticLookAndFeel*`), snapshot/save-current-theme workflow.
- **Dependencies:** KCM backend, QML pages (`DayNightLookAndFeel`, selectors, snapshot), CLI tool.
- **Integration role:** Orchestrates multi-domain theming (appearance + layout) and day/night switching logic.
- **Risks:** Applying desktop layout is destructive; warning text clarity is critical.
- **Study notes:** Inspect whether “apply” dialogs sufficiently distinguish appearance-only vs layout-reset actions.

## `sources/desktop/plasma-workspace/po/he/kcm_nightlight.po`
- **Purpose:** Hebrew localization for Night Light control surface.
- **Important symbols/config:** Mode list (`Always off/on`, `Sunrise and sunset`), day/night temperature sliders with Kelvin formatting, transition status sentences.
- **Dependencies:** QML UI and nighttime schedule subsystem.
- **Integration role:** Presents filter behavior and temperature controls.
- **Risks:** Ambiguous temperature labels could cause user misinterpretation of “cool/warm”.
- **Study notes:** Confirm mode names align with backend enum semantics.

## `sources/desktop/plasma-workspace/po/he/kcm_nighttime.po`
- **Purpose:** Hebrew strings for shared day/night cycle configuration (used by Night Light/dynamic wallpaper-like features).
- **Important symbols/config:** Sunrise/sunset source selection (device location/custom), transition duration, automatic/manual location controls, polar day/night failure notices.
- **Dependencies:** QML components (`SunPath`, `WorldMap`, `TimeField`) + location services (GeoClue2 or alternate provider).
- **Integration role:** Provides reusable temporal/geolocation configuration layer for time-based features.
- **Risks:** Geolocation privacy messaging and polar-edge-case explanations must be accurate.
- **Study notes:** Verify latitude/longitude terminology consistency and fallback behavior messaging.

## `sources/desktop/plasma-workspace/po/he/kcm_notifications.po`
- **Purpose:** Hebrew localization for notifications KCM (global and app-specific behavior).
- **Important symbols/config:** Do Not Disturb toggles/auto-triggers, popup location/timeout, history/badges/progress display, per-event sound/popup controls.
- **Dependencies:** Notification backend model (`sourcesmodel.cpp`, KCM C++) + QML pages/dialogs.
- **Integration role:** Defines user-visible policy controls for notification delivery and presentation.
- **Risks:** Settings are policy-heavy; mistranslation can invert user expectations (e.g., DND exceptions, low-priority popup behavior).
- **Study notes:** Verify phrasing around “show in DND” vs “show popup” to avoid contradictory interpretation.

## `sources/desktop/plasma-workspace/po/he/kcm_regionandlang.po`
- **Purpose:** Hebrew strings for language/locale/format settings KCM.
- **Important symbols/config:** Locale categories (language, numbers, time, currency, measurements, paper, address, name, phone, storage units); binary dialect choices (IEC/JEDEC/Metric); locale generation/install errors.
- **Dependencies:** Locale models/helpers (`localectl`, `locale-gen`, distro language-support tooling), QML pages for advanced language selection.
- **Integration role:** Core regionalization UI and system locale generation feedback.
- **Risks:** High complexity + many backend failure cases; incorrect technical wording can hinder recovery.
- **Study notes:** Recheck translations of IEC/JEDEC descriptions and permission/error paths for actionable clarity.

## `sources/desktop/plasma-workspace/po/he/kcm_soundtheme.po`
- **Purpose:** Hebrew localization for sound theme KCM.
- **Important symbols/config:** Fallback “FreeDesktop” theme description, install/archive validation statuses, notification-sound enable toggle, per-sound preview and missing-sound messages.
- **Dependencies:** Sound theme backend (`kcm_soundtheme.cpp`) + QML browser/preview controls.
- **Integration role:** User-facing text for selecting, installing, and auditioning system sound themes.
- **Risks:** Theme inheritance messaging (“Based on”) needs precision to explain fallback behavior.
- **Study notes:** Validate plural handling for installed themes and preview error paths.

## `sources/desktop/plasma-workspace/po/he/kcm_style.po`
- **Purpose:** Hebrew strings for application style KCM (Qt style + GTK style integration + icon/toolbar presentation).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label styles (`toolButtonStyle*`), GTK archive validation/install flow.
- **Dependencies:** Style backend (`kcmstyle.cpp`, `gtkpage.cpp`) + QML popup/pages.
- **Integration role:** Bridges UI style policy across Qt apps and GNOME/GTK app theme selection.
- **Risks:** Cross-toolkit theme terminology is easy to mistranslate; config-dialog loading failures are user-visible.
- **Study notes:** Confirm labels for toolbar text modes (“Below icon”, “Beside icons”) are unambiguous.

## `sources/desktop/plasma-workspace/po/he/kcm_users.po`
- **Purpose:** Hebrew localization for Users KCM (accounts, passwords, avatars, fingerprint enrollment).
- **Important symbols/config:** Fingerprint error/status set (`fingerprintmodel.cpp`), account type (`Standard`/`Administrator`), delete-user flows (keep/delete files), KWallet password follow-up dialog.
- **Dependencies:** User management backend (`user.cpp`, `usermodel.cpp`), fingerprint subsystem, QML multi-page workflows.
- **Integration role:** Main local account administration interface text.
- **Risks:** Security-critical messaging (admin downgrade constraints, password/fingerprint flows) must be exact.
- **Study notes:** Verify warnings for deleting logged-in users and self-modification restrictions remain explicit.

## `sources/desktop/plasma-workspace/po/he/kcm_wallpaper.po`
- **Purpose:** Hebrew strings for wallpaper KCM.
- **Important symbols/config:** “Set for all screens”, wallpaper type selector, plugin acquisition action.
- **Dependencies:** QML wallpaper module and plugin ecosystem.
- **Integration role:** Minimal but essential controls for wallpaper source/type scope.
- **Risks:** Sparse strings mean little redundancy; one mistranslation can affect key action discoverability.
- **Study notes:** Confirm “type” vs “plugin” wording supports user mental model.

## `sources/desktop/plasma-workspace/po/he/kcminit.po`
- **Purpose:** Hebrew localization for `kcminit` startup initializer CLI/help text.
- **Important symbols/config:** Program description, startup module listing option, module-to-run argument.
- **Dependencies:** `main.cpp` command-line parser and startup KCM invocation path.
- **Integration role:** Developer/admin-facing startup diagnostics and control.
- **Risks:** Mostly low runtime user impact; outdated translation metadata suggests possible drift.
- **Study notes:** Check if removed/obsolete message (“Module %1 not found”) still exists upstream.

## `sources/desktop/plasma-workspace/po/he/kded_devicenotifications.po`
- **Purpose:** Hebrew strings for KDED device notifications (display and USB connect/disconnect).
- **Important symbols/config:** Notification titles and body templates with optional device name `%1`.
- **Dependencies:** `devicenotifications.cpp` hardware event handlers, Plasma notification service.
- **Integration role:** Real-time hardware event UX surface.
- **Risks:** Generic fallback messages should remain clear when device name is unavailable.
- **Study notes:** Ensure tense consistency between connected/removed events for quick user parsing.

## `sources/desktop/plasma-workspace/po/he/kded_donationmessage.po`
- **Purpose:** Hebrew localization for KDE donation reminder notification.
- **Important symbols/config:** Title/body and two short actions (“Donate…”, “No Thanks”).
- **Dependencies:** `donationmessage.cpp` notifier scheduling/trigger logic.
- **Integration role:** Periodic fundraising prompt in system notifications.
- **Risks:** CTA brevity is intentional; overlong translation could hurt UI fit.
- **Study notes:** Keep action labels compact and neutral to match notification UX constraints.

## `sources/desktop/plasma-workspace/po/he/kded_geotimezoned.po`
- **Purpose:** Hebrew strings for geo-timezone daemon notifications and status/errors.
- **Important symbols/config:** OSD updates for timezone/clock changes, refresh-in-progress guard, invalid timezone error.
- **Dependencies:** `geotimezonemodule.cpp`, location/timezone resolution services.
- **Integration role:** Auto-timezone feedback channel for system time changes.
- **Risks:** Timezone/clock messages are operationally sensitive; ambiguity can look like clock drift/bug.
- **Study notes:** Validate short OSD phrasing remains readable with variable substitutions (`%1`, `%2`).

