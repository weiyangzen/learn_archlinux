# Research: sources/desktop/plasma-workspace/po/ro/kded_devicenotifications.po

Source group: `group-012970-9a3d970dbfe4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ro/freespacenotifier.po`
- **Purpose:** Romanian localization for Plasma’s low-disk-space notifier and its settings UI.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` (`freespacenotifier.kcfg`); actions like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies (implied):** notifier backend (`freespacenotifier.cpp`, `module.cpp`), KConfig, Qt UI (`.ui`), optional Filelight integration.
- **Integration role:** User-facing text for threshold warnings on generic partition, root, and home paths.
- **Risks / study notes:** Threshold wording says warning triggers when both MiB and percent are below limits; verify logic in code matches this phrasing.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd-unit based startup items).
- **Important symbols/config:** File validation errors in `autostartmodel.cpp`; systemd unit states in `unit.cpp` (`Running`, `Starting`, `Failed`, etc.); UI categories: Applications, Login Scripts, Pre-startup Scripts, Logout Scripts.
- **Dependencies (implied):** QML UI, systemd DBus/journal access, executable-bit checks for scripts.
- **Integration role:** Controls how per-user startup entries are created, run, inspected, and removed.
- **Risks / study notes:** Distinction between “not autostarted yet” and runtime states is important; confirm UX for first boot after adding entries.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_colors.po`
- **Purpose:** Localization for color-scheme management KCM, color editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; editor tabs/options for inactive effects, tint, contrast, titlebar accenting.
- **Dependencies (implied):** KConfig, QML + Qt Widgets editor UIs, KNewStuff-style install flows, CLI tooling.
- **Integration role:** Core appearance pipeline for scheme selection, scheme editing, install/remove, accent-source selection.
- **Risks / study notes:** Many technical color-role strings; translation consistency must preserve role semantics (normal/active/inactive/visited/link/negative/etc.).

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_componentchooser.po`
- **Purpose:** Localization for default-app chooser (browser, mail, PDF, terminal, map, etc.).
- **Important symbols/config:** Component chooser classes per domain (`componentchooserbrowser`, `...email`, `...terminal`); MIME-type compatibility overlay with “Open All in %1” / force options.
- **Dependencies (implied):** MIME association backend, QML UI, app model/desktop entries.
- **Integration role:** Central default-application selection plus per-type association remediation.
- **Risks / study notes:** “App may not support all file types” warning is critical; verify fallback behavior when forcing unsupported MIME types.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_cursortheme.po`
- **Purpose:** Localization for cursor theme KCM and `plasma-apply-cursortheme` CLI, including launch-feedback dialog.
- **Important symbols/config:** `cursorTheme`, `cursorSize`; launch-feedback timeout settings; install/remove cursor themes; size fallback messaging.
- **Dependencies (implied):** XCursor theme metadata, KConfig, QML UI, archive install path (`icons` folder), session restart notice.
- **Integration role:** Pointer theme selection, sizing, and launch animation feedback controls.
- **Risks / study notes:** Multiple restart-related messages suggest partial live-apply behavior; test Wayland/X11 differences.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config:** `desktopthemesettings.kcfg` key `name`; filters (`All/Light/Dark/Color scheme compatible`); install/remove/edit actions.
- **Dependencies (implied):** theme package handling, QML UI, CLI apply tool.
- **Integration role:** Selects and applies Plasma visual shell style separately from global theme.
- **Risks / study notes:** Removal guards (active/system styles) are explicit; verify failure path reporting (`Removing theme failed: %1`).

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_feedback.po`
- **Purpose:** Localization for user telemetry consent/settings page.
- **Important symbols/config:** Central disable notice; privacy explanation; “View sent data”.
- **Dependencies (implied):** KDE user-feedback framework, QML UI.
- **Integration role:** Controls opt-in level and transparency for data collection.
- **Risks / study notes:** Legal/privacy text must remain precise; translator wording should avoid changing anonymity guarantees.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_fonts.po`
- **Purpose:** Localization for system font configuration KCM.
- **Important symbols/config:** Font role keys (`font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `activeFont`); anti-aliasing, subpixel mode, hinting, forced DPI (`forceFontDPI` on X11).
- **Dependencies (implied):** fontconfig/Xft integration, QML UI, scaling settings linkage.
- **Integration role:** Governs typography across Plasma + Qt apps and rendering quality behavior.
- **Risks / study notes:** Strong warnings around DPI misuse and tiny/huge fonts indicate UX safety checks; verify validation clamps (e.g., minimum 4pt).

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM.
- **Important symbols/config:** Current icon theme key (`Theme`), install-from-archive flow, progress messages for multi-theme archives.
- **Dependencies (implied):** icon theme parser/installer, QML UI.
- **Integration role:** System-wide icon theme selection and lifecycle.
- **Risks / study notes:** Partial-install message implies archive may contain multiple themes with mixed success; inspect installer transaction guarantees.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool` CLI.
- **Important symbols/config:** `lookAndFeelPackage`, alternate light/dark packages, `automaticLookAndFeel`, idle gating (`automaticLookAndFeelOnIdle`, interval); snapshot/save-current-theme flow.
- **Dependencies (implied):** global theme packages, QML UI, day/night scheduler integration, CLI.
- **Integration role:** High-level orchestration across colors/icons/fonts/plasma style/layout/task switcher/splash, etc.
- **Risks / study notes:** Applying desktop layout is destructive (replaces desktops/panels/widgets); ensure confirmation text stays explicit.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_nightlight.po`
- **Purpose:** Localization for Night Light (blue light filter) controls.
- **Important symbols/config:** Mode list (`Always off/on`, `Sunrise and sunset`), day/night temperature sliders (Kelvin), transition status text.
- **Dependencies (implied):** daytime scheduling backend, display color-temperature control.
- **Integration role:** User-level comfort feature tied to day/night cycle.
- **Risks / study notes:** Wording is now aligned to generic “blue light filter”; confirm UI uses consistent terminology across related KCMs.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_nighttime.po`
- **Purpose:** Localization for shared day/night cycle configuration used by time-based features.
- **Important symbols/config:** Source of sunrise/sunset times (auto location vs custom), sunrise/sunset times, transition duration, auto/manual location fields.
- **Dependencies (implied):** GeoClue2/geo provider, map widget (`WorldMap.qml`), solar calculation logic.
- **Integration role:** Upstream scheduler config consumed by Night Light and dynamic wallpapers.
- **Risks / study notes:** Explicit polar day/night error strings indicate edge-case handling; good area for regression tests.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_notifications.po`
- **Purpose:** Localization for notifications KCM (global + per-application).
- **Important symbols/config:** Do Not Disturb auto-triggers (mirroring, screen sharing, fullscreen app), popup location/timeout, history visibility, badges, per-event sound/popup toggles.
- **Dependencies (implied):** Plasma notification service/widget, application event models, shortcut handling.
- **Integration role:** Central policy layer for notification behavior and attention management.
- **Risks / study notes:** Messages detect non-Plasma notification providers; integration diagnostics are important for troubleshooting misrouted notifications.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_regionandlang.po`
- **Purpose:** Localization for language/locale/format-region KCM.
- **Important symbols/config:** Locale categories (`Language`, `Numbers`, `Time`, `Currency`, etc.), binary dialect model (IEC/JEDEC/Metric), generator/helper errors (`localectl`, `locale-gen`, `check-language-support`).
- **Dependencies (implied):** glibc locale tooling, distro-specific language package support, privileged helper for `/etc/locale.gen`, QML UI.
- **Integration role:** Controls session language and per-format locale behavior; coordinates package installation and locale generation.
- **Risks / study notes:** Strong distro/runtime branching; failure modes can leave partial setup. High-value target for integration tests on multiple distros.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme KCM.
- **Important symbols/config:** Fallback “FreeDesktop” theme metadata; install status messages; notification-sound enable switch; per-sound preview and demo preview.
- **Dependencies (implied):** sound theme spec/inheritance, archive reader, audio playback preview path.
- **Integration role:** Governs event sound set selection and quick validation via preview.
- **Risks / study notes:** Theme inheritance and missing-sound fallback messaging should match runtime lookup semantics.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_style.po`
- **Purpose:** Localization for Qt application style KCM, plus GTK style bridge page.
- **Important symbols/config:** `widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes; GTK archive install and preview.
- **Dependencies (implied):** Qt style plugins, optional style config dialogs, GTK theme integration layer.
- **Integration role:** Fine-grained widget/chrome styling and icon/text presentation defaults.
- **Risks / study notes:** Style-specific config dialogs can fail to load; fallback UX and error clarity matter.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_users.po`
- **Purpose:** Localization for user account management KCM.
- **Important symbols/config:** Create/edit/delete users, account type (Standard/Administrator), avatar workflows, password change + KWallet prompt, fingerprint enrollment flow and error handling.
- **Dependencies (implied):** account management backend (privileged ops), fingerprint service, image crop/resize helpers, QML dialogs.
- **Integration role:** Primary GUI for local user lifecycle and authentication-related profile setup.
- **Risks / study notes:** Many security-sensitive guardrails (self-delete/self-username-change, admin minimums, logged-in-user deletion behavior); verify policy enforcement not only UI messaging.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcm_wallpaper.po`
- **Purpose:** Localization for wallpaper KCM shell.
- **Important symbols/config:** Wallpaper type selector, “Set for all screens”, plugin acquisition.
- **Dependencies (implied):** wallpaper plugin architecture, multi-screen config handling.
- **Integration role:** Entry point for wallpaper provider selection/config.
- **Risks / study notes:** Very thin string surface here; behavior is mostly plugin-defined, so deeper study should inspect plugin-specific files.

## FILE: `sources/desktop/plasma-workspace/po/ro/kcminit.po`
- **Purpose:** Localization for `kcminit` startup utility.
- **Important symbols/config:** CLI options to list startup modules and run specified config modules.
- **Dependencies (implied):** KCM loading framework, session startup pipeline.
- **Integration role:** Executes control-module initialization on session start.
- **Risks / study notes:** PO appears old (`PO-Revision-Date` 2020 vs recent POT), so stale translations are possible.

## FILE: `sources/desktop/plasma-workspace/po/ro/kded_devicenotifications.po`
- **Purpose:** Localization for kded module notifying display/USB connect-disconnect events.
- **Important symbols/config:** Notification titles/bodies for display detected/removed and USB detected/removed; optional `%1` device name insertion.
- **Dependencies (implied):** kded device event listeners, notification service.
- **Integration role:** Lightweight hardware event UX feedback.
- **Risks / study notes:** Generic fallback (“A USB device…”) suggests sometimes no product name; verify formatting when `%1` missing.

## FILE: `sources/desktop/plasma-workspace/po/ro/kded_donationmessage.po`
- **Purpose:** Localization for periodic KDE donation prompt notification.
- **Important symbols/config:** Notification title/body and two CTA buttons (`Donate…`, `No Thanks`).
- **Dependencies (implied):** kded notification trigger logic + notification system.
- **Integration role:** Non-critical engagement message module.
- **Risks / study notes:** CTA brevity is explicitly requested; translation length can affect notification button layout.

## FILE: `sources/desktop/plasma-workspace/po/ro/kded_geotimezoned.po`
- **Purpose:** Localization for geo-based timezone daemon module.
- **Important symbols/config:** OSD strings for timezone and clock changes; errors for refresh-in-progress and invalid/missing timezone.
- **Dependencies (implied):** geolocation provider, timezone resolver, system clock/timezone APIs.
- **Integration role:** Automatically adjusts timezone and communicates changes to user.
- **Risks / study notes:** Incorrect geodata could shift both timezone and displayed time; study retry/rate-limit behavior around refresh.

