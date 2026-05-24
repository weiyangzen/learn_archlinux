# Research: sources/desktop/plasma-workspace/po/hu/kded_devicenotifications.po

Source group: `group-012829-aee0cacf11a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/hu/freespacenotifier.po`
- **Purpose:** Hungarian localization for Plasma free-space notifier UI, settings labels, and warning notifications.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (from `freespacenotifier.kcfg`); actions like “Open in Filelight/File Manager”.
- **Dependencies:** Tied to `freespacenotifier.cpp`, `module.cpp`, `.kcfg`, and Qt `.ui` forms.
- **Integration role:** Supplies hu strings for low-disk warnings in Plasma workspace notifications and config module.
- **Risks:** Old obsolete strings indicate behavior changes over time; warning phrasing must stay precise for `%1/%2/%3` placeholders.
- **Study notes:** Verify placeholder ordering and threshold semantics match current notifier logic.

### `sources/desktop/plasma-workspace/po/hu/kcm_autostart.po`
- **Purpose:** Hungarian translation for the Autostart KCM (apps/scripts/systemd units).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp`; runtime states in `unit.cpp` (`Running`, `Failed`, etc.); categories (`Applications`, `Login/Logout Scripts`).
- **Dependencies:** QML UI (`ui/main.qml`, `ui/entry.qml`), systemd unit control, journal/log loading.
- **Integration role:** Localizes user control of startup entries and per-entry status/log actions.
- **Risks:** A few wording/typo issues in hu strings (e.g., “autimatikusan”); executable-file warnings are critical for usability.
- **Study notes:** Recheck fuzzy/legacy migrations from old “Add…” UX to newer menu structure.

### `sources/desktop/plasma-workspace/po/hu/kcm_colors.po`
- **Purpose:** Hungarian localization for color-scheme KCM, color editor, and `plasma-apply-colorscheme`.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`; editor sections (`Options`, `Colors`, `Disabled`); CLI success/error strings.
- **Dependencies:** KConfig XT (`colorssettings.kcfg`), many Qt Designer `.ui` files, QML UI, CLI helper.
- **Integration role:** Covers both GUI theme editing and command-line theme application flows.
- **Risks:** Several new strings are empty/untranslated and fuzzy; large surface area increases drift risk.
- **Study notes:** Prioritize untranslated/fuzzy entries (delete-tooltip flow, frame/outline contrast texts, read-only scheme error).

### `sources/desktop/plasma-workspace/po/hu/kcm_componentchooser.po`
- **Purpose:** Hungarian localization for default-app picker (browser, mail, calendar, map, etc.).
- **Important symbols/config:** Component chooser categories and overlay actions (`Open All in %1`, `Force All to Open in %1`).
- **Dependencies:** Component chooser C++ backends plus QML overlay/main page.
- **Integration role:** Localizes MIME-association and default-handler UI in System Settings.
- **Risks:** Calendar label is blank in one place; some strings are fuzzy and may mislead accessibility text.
- **Study notes:** Validate consistency of app category labels vs MIME warning messages.

### `sources/desktop/plasma-workspace/po/hu/kcm_cursortheme.po`
- **Purpose:** Hungarian translation for pointer theme KCM and launch-feedback subdialog.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeout keys; CLI tool texts in `plasma-apply-cursortheme.cpp`.
- **Dependencies:** QML UI, KConfig, cursor theme archive installer path, xcursor size reporting.
- **Integration role:** Bridges UI + CLI for pointer theme selection, install/remove, and feedback animation settings.
- **Risks:** Ongoing terminology migration (“cursor”→“pointer”) leaves many fuzzy entries; mixed terms can confuse users.
- **Study notes:** Audit all pointer-related labels/tooltips for consistent terminology and restart requirements.

### `sources/desktop/plasma-workspace/po/hu/kcm_desktoptheme.po`
- **Purpose:** Hungarian localization for Plasma Style (desktop theme) management.
- **Important symbols/config:** `desktopthemesettings.kcfg` key `name`; install/remove/apply flow messages.
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, QML filters (`Light/Dark/Color scheme compatible`).
- **Integration role:** Localizes theme browsing, installation, deletion constraints, and CLI application feedback.
- **Risks:** Some new deletion-tooltip strings are untranslated; stale phrasing can affect destructive-action clarity.
- **Study notes:** Reconcile old “Plasma Style” wording with new “Plasma style” tooltip set.

### `sources/desktop/plasma-workspace/po/hu/kcm_feedback.po`
- **Purpose:** Hungarian translation for User Feedback privacy/telemetry settings.
- **Important symbols/config:** Central-disable notice, privacy explainer, “Read more” link text.
- **Dependencies:** QML page only (policy and telemetry level display).
- **Integration role:** User-facing trust messaging for telemetry controls.
- **Risks:** PO revision is much older than POT; new strings are blank/fuzzy, risking mixed-language privacy UI.
- **Study notes:** High-priority refresh because this page is policy-sensitive.

### `sources/desktop/plasma-workspace/po/hu/kcm_fonts.po`
- **Purpose:** Hungarian localization for Fonts KCM (font roles + anti-aliasing/hinting/subpixel/DPI).
- **Important symbols/config:** `fontssettings.kcfg` roles (`font`, `fixed`, `smallestReadableFont`, etc.); `forceFontDPI` on X11.
- **Dependencies:** `kxftconfig.cpp` enums, QML configuration UI with warnings/tooltips.
- **Integration role:** Localizes complex typography controls and safety guidance around scaling.
- **Risks:** Technical terminology quality is critical; mistranslation can cause misconfiguration (DPI vs scaling).
- **Study notes:** Check consistency of “global scale” vs “DPI force” guidance across warnings/tooltips.

### `sources/desktop/plasma-workspace/po/hu/kcm_icons.po`
- **Purpose:** Hungarian translation for icon theme KCM install/remove/select UI.
- **Important symbols/config:** Theme archive validation/install statuses; `iconssettingsbase.kcfg` current theme key.
- **Dependencies:** `main.cpp` installer logic and QML page actions/tooltips.
- **Integration role:** Enables hu UX for icon theme lifecycle management.
- **Risks:** New delete-tooltip constraint strings partly untranslated; older extensive obsolete block suggests major UI simplification.
- **Study notes:** Validate all destructive-action prompts and archive format wording.

### `sources/desktop/plasma-workspace/po/hu/kcm_lookandfeel.po`
- **Purpose:** Hungarian localization for Global Theme KCM + `lnftool` CLI.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switching and idle interval keys.
- **Dependencies:** QML pages (`DayNightLookAndFeel`, `StaticLookAndFeel`, snapshot dialog), CLI `tool/lnftool.cpp`.
- **Integration role:** Central aggregation layer for applying multi-component appearance presets.
- **Risks:** Multiple brand-new snapshot/save-theme strings are empty; this can break new-feature UX in hu locale.
- **Study notes:** Prioritize untranslated snapshot flow (`Save Current Theme`, preview image, confirm, duplicate-name error).

### `sources/desktop/plasma-workspace/po/hu/kcm_nightlight.po`
- **Purpose:** Hungarian translation for Night Light (blue-light filter) controls.
- **Important symbols/config:** Switching modes (`Always off/on`, `Sunrise and sunset`), day/night Kelvin sliders.
- **Dependencies:** QML (`main.qml`, `DayNightView.qml`) and shared daytime-cycle config integration.
- **Integration role:** Localizes temperature scheduling and explanatory messaging.
- **Risks:** One fuzzy item changed semantics (“Always on”) and must be checked carefully.
- **Study notes:** Verify mode labels map exactly to backend enum values to avoid inverted behavior.

### `sources/desktop/plasma-workspace/po/hu/kcm_nighttime.po`
- **Purpose:** Hungarian localization for shared day-night cycle settings (used by Night Light/dynamic wallpapers).
- **Important symbols/config:** Source of sunrise/sunset (`location` vs `custom times`), transition duration, manual lat/long.
- **Dependencies:** QML views (`WorldMap`, `SunPath`, `TimeField`), GeoClue/GeoIP privacy text.
- **Integration role:** Provides foundational schedule/location UI for time-based Plasma features.
- **Risks:** Geolocation/privacy wording must remain exact; polar-day/night edge-case texts are user-critical.
- **Study notes:** Cross-check consistency with `kcm_nightlight.po` messaging and units.

### `sources/desktop/plasma-workspace/po/hu/kcm_notifications.po`
- **Purpose:** Hungarian localization for notification behavior KCM (DND, popups, per-app events).
- **Important symbols/config:** `Toggle do not disturb`, popup placement/timeouts, history/badges/progress settings.
- **Dependencies:** C++ models + multiple QML pages (`SourcesPage`, `ApplicationConfiguration`, `PopupPositionDialog`).
- **Integration role:** Localizes both global notification policy and app-specific event configuration.
- **Risks:** Several fuzzy/new labels around “Configure for System/Applications” and timeout indicator may confuse navigation.
- **Study notes:** Validate terminology consistency for “Do Not Disturb” and “popup vs history” dimensions.

### `sources/desktop/plasma-workspace/po/hu/kcm_regionandlang.po`
- **Purpose:** Hungarian localization for Region & Language KCM, including locale generation/install flows.
- **Important symbols/config:** Locale categories (`Numbers`, `Time`, `Currency`, etc.), binary dialect models (IEC/JEDEC/SI), system-default states.
- **Dependencies:** Multiple C++ models (`optionsmodel`, `localelistmodel`, `localegenhelper`), QML advanced language page.
- **Integration role:** Localizes high-impact regional formatting and language package management UX.
- **Risks:** Several new placeholders/help strings are empty; fuzzy corrections in technical acronyms can affect clarity.
- **Study notes:** Re-verify package-install error paths and Ubuntu-specific helper messages for actionable diagnostics.

### `sources/desktop/plasma-workspace/po/hu/kcm_soundtheme.po`
- **Purpose:** Hungarian translation for sound theme selection/install and preview.
- **Important symbols/config:** Fallback theme metadata (“FreeDesktop”), install-from-file statuses, notification sounds toggle.
- **Dependencies:** `kcm_soundtheme.cpp` archive installer and QML preview controls.
- **Integration role:** Adds hu UX for theme inheritance display and per-sound preview feedback.
- **Risks:** Many status and dialog strings are currently untranslated; user will see English in key flows.
- **Study notes:** Fill missing translations for install errors/success pluralization and file chooser title/filter.

### `sources/desktop/plasma-workspace/po/hu/kcm_style.po`
- **Purpose:** Hungarian localization for application style KCM (Qt style, icon/menu visibility, GTK style page).
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label style keys.
- **Dependencies:** C++ style loader/apply logic, Qt preview UI, QML pages for icon/toolbar and GTK integration.
- **Integration role:** Localizes cross-toolkit appearance settings and style configuration dialogs.
- **Risks:** GTK archive validation messages are critical; failures need precise translation to reduce support burden.
- **Study notes:** Ensure style option labels match modern UI wording (“none/text beside/below icons”).

### `sources/desktop/plasma-workspace/po/hu/kcm_users.po`
- **Purpose:** Hungarian localization for user account management (profile, password, account type, fingerprint, deletion).
- **Important symbols/config:** Fingerprint enrollment error/status taxonomy; wallet password prompt; delete user with/without files flows.
- **Dependencies:** C++ backend models (`fingerprintmodel`, `user`, `usermodel`) plus many QML dialogs/pages.
- **Integration role:** Critical account-management localization with authentication and privilege implications.
- **Risks:** Security-sensitive wording (admin downgrade limits, logged-in deletion constraints) must be exact; some tooltips appear new/untranslated.
- **Study notes:** Prioritize QA for fingerprint guidance strings and destructive account actions.

### `sources/desktop/plasma-workspace/po/hu/kcm_wallpaper.po`
- **Purpose:** Hungarian localization for wallpaper KCM shell.
- **Important symbols/config:** Core controls: window title, “Set for all screens”, wallpaper type, plugin download.
- **Dependencies:** QML-only module entry page.
- **Integration role:** Minimal but central strings for wallpaper plugin-based configuration.
- **Risks:** Small file, but any mistranslation directly affects multi-monitor behavior comprehension.
- **Study notes:** Confirm “all screens” wording is unambiguous for per-output vs global setting.

### `sources/desktop/plasma-workspace/po/hu/kcminit.po`
- **Purpose:** Hungarian translation for `kcminit` startup-module initializer CLI.
- **Important symbols/config:** `--list`/module-run descriptions; tool identity text.
- **Dependencies:** `main.cpp` CLI parser/output.
- **Integration role:** Developer/admin-facing localization for startup control-module initialization.
- **Risks:** Very old PO revision (2008) vs recent POT; likely outdated coverage.
- **Study notes:** Check for missing newer options/messages beyond shown snippet.

### `sources/desktop/plasma-workspace/po/hu/kded_devicenotifications.po`
- **Purpose:** Hungarian localization for device connection/disconnection notifications (display + USB).
- **Important symbols/config:** Notification titles (`Display Detected/Removed`, `USB Device Detected/Removed`) and body variants with `%1`.
- **Dependencies:** KDED module `devicenotifications.cpp`.
- **Integration role:** Real-time hardware event messaging in Plasma notification system.
- **Risks:** Event verb consistency (“connected/disconnected/removed/went away”) matters for user interpretation.
- **Study notes:** Review fuzzy “USB Device Went Away” handling to avoid duplicate/ambiguous statuses.

### `sources/desktop/plasma-workspace/po/hu/kded_donationmessage.po`
- **Purpose:** Hungarian localization for KDE donation reminder notification.
- **Important symbols/config:** Notification title/body and two compact actions (“Donate…”, “No Thanks”).
- **Dependencies:** KDED module `donationmessage.cpp`.
- **Integration role:** Occasional system notification campaign messaging.
- **Risks:** Action text changed to ellipsis and is fuzzy; brevity requirement means wording quality is sensitive.
- **Study notes:** Validate CTA length and tone in notification button constraints.

### `sources/desktop/plasma-workspace/po/hu/kded_geotimezoned.po`
- **Purpose:** Hungarian localization for automatic time-zone update daemon messages.
- **Important symbols/config:** OSD strings for timezone/clock changes, refresh-in-progress, invalid timezone response.
- **Dependencies:** KDED `geotimezonemodule.cpp` and geolocation/timezone resolver backend.
- **Integration role:** User-visible confirmation/error surface for geolocation-based timezone switching.
- **Risks:** Short OSD strings must stay concise but clear; wrong wording can hide system-time changes.
- **Study notes:** Confirm `%1/%2` ordering in “Clock changed to %1 (%2)” matches locale time formatting.

