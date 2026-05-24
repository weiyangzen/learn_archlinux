# Research: sources/desktop/plasma-workspace/po/zh_CN/kded_devicenotifications.po

Source group: `group-013100-cc373f7b2a71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/freespacenotifier.po`
- **Purpose:** zh_CN localization for low-disk-space notifier UI, settings page, and warning notifications.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification` from `freespacenotifier.kcfg`; actions like “Open in Filelight/File Manager”, “Configure Warning…”.
- **Dependencies/integration:** Tied to `freespacenotifier.cpp`, `module.cpp`, `.ui` prefs form; integrates with notification system and storage tools.
- **Risks:** Threshold semantics (“MiB AND percentage”) can be misunderstood in translation; wording must stay consistent with actual trigger logic.
- **Study notes:** Cross-check runtime condition logic in `module.cpp` against translated explanatory sentence.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd units) and entry status/log UI.
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (absolute URL, exists, readable, file); unit lifecycle labels (`Running/Starting/Failed`).
- **Dependencies/integration:** QML UI (`ui/main.qml`, `ui/entry.qml`) + backend (`unit.cpp`) + systemd/journal interactions.
- **Risks:** Terminology mismatch between “start/stop”, “login/logout/pre-startup” can confuse behavior scope.
- **Study notes:** Verify translation consistency for “autostarted yet” vs actual “needs reboot to observe”.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM, color scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `accentColorFromWallpaper`, `lastUsedCustomAccentColor`; many preview labels/tooltips.
- **Dependencies/integration:** KCM UI + standalone editor (`editor/*`) + CLI tool for applying/listing schemes/accent colors.
- **Risks:** Very high string volume; high drift risk between editor semantics and translated labels; potential typo quality issues in long explanatory strings.
- **Study notes:** Prioritize checking option interactions: accent from wallpaper vs custom accent vs scheme accent.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_componentchooser.po`
- **Purpose:** Localization for default-app chooser across browser, mail, terminal, file manager, etc.
- **Important symbols/config:** Component chooser categories, “Other…”, MIME compatibility warnings, “Force All to Open in %1”.
- **Dependencies/integration:** Component backend classes (`componentchooser*`) + QML overlay/details for MIME mapping.
- **Risks:** “Force” actions are strong operations; translation must clearly differentiate normal vs forced association.
- **Study notes:** Audit MIME warning phrasing for user safety clarity.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM, launch feedback dialog, and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`, `cursorSize`, launch feedback timeout/animation options.
- **Dependencies/integration:** Theme install/remove flow + cursor theme apply CLI + launch feedback settings.
- **Risks:** Re-login requirement messaging appears in multiple places; inconsistent phrasing could imply immediate apply.
- **Study notes:** Validate archive/error strings against icon-theme vs pointer-theme wording (some shared backend language).

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and `plasma-apply-desktoptheme`.
- **Important symbols/config:** Current style name (`desktopthemesettings.kcfg`), install/remove restrictions, light/dark/theme compatibility filters.
- **Dependencies/integration:** KCM backend (`kcm.cpp`) + CLI apply/list.
- **Risks:** “Theme” vs “Plasma style” naming overlap can confuse users about scope (not global theme).
- **Study notes:** Keep terminology aligned with other KCMs (Look & Feel, Colors, Icons).

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_feedback.po`
- **Purpose:** Localization for KDE user feedback consent and data visibility UI.
- **Important symbols/config:** Central-disable message, privacy-policy prompt, “View sent data”.
- **Dependencies/integration:** Plasma feedback module UI only (no detailed backend strings here).
- **Risks:** Privacy language must be precise; mistranslation could create trust/compliance issues.
- **Study notes:** Re-review long privacy paragraph for strict semantic fidelity.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_fonts.po`
- **Purpose:** Localization for font settings KCM including anti-aliasing, hinting, subpixel rendering, DPI.
- **Important symbols/config:** `forceFontDPI`, general/fixed/small/toolbar/menu/title fonts; hinting/subpixel enums from `kxftconfig.cpp`.
- **Dependencies/integration:** QML UI + font rendering backend; links to global scaling workflow.
- **Risks:** Technical terms (hinting/subpixel/DPI) are easy to mistranslate; could drive harmful user config.
- **Study notes:** Validate warnings around tiny/huge fonts and DPI conflict advice.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM install/remove and theme chooser UI.
- **Important symbols/config:** Current icon theme (`Theme`), install progress and partial-success warning.
- **Dependencies/integration:** Backend `main.cpp` installer flow + QML listing/removal constraints.
- **Risks:** Partial installation warning should remain explicit to avoid false confidence.
- **Study notes:** Confirm “theme archive validity” wording matches accepted formats.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_lookandfeel.po`
- **Purpose:** Localization for global theme KCM, day/night switching, snapshot/save current theme, and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic switching and idle interval.
- **Dependencies/integration:** UI pages for apply scope (appearance vs layout), deletion, preview, theme capture; CLI apply/list/reset layout.
- **Risks:** Applying desktop layout is destructive; warning text must remain unambiguous.
- **Study notes:** Check consistency between “Global Theme” and individual setting scopes.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_nightlight.po`
- **Purpose:** Localization for Night Light color temperature and switching mode controls.
- **Important symbols/config:** Switching modes (always off/on/sunrise-sunset), day/night Kelvin sliders.
- **Dependencies/integration:** KCM UI tied to day-night cycle provider.
- **Risks:** “Cool (no filter)” vs “Warm” must map clearly to slider direction.
- **Study notes:** Verify transition explanation sentence placeholders `%1/%2` read naturally.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_nighttime.po`
- **Purpose:** Localization for shared day/night cycle settings (used by Night Light, dynamic wallpapers, etc.).
- **Important symbols/config:** Location-based vs custom sunrise/sunset; transition duration; GeoClue2 and GeoIP disclosure.
- **Dependencies/integration:** Multiple QML components (`SunPath`, `WorldMap`, `TimeField`) + location service abstraction.
- **Risks:** Privacy and geolocation text must be exact; one visible translation anomaly exists (`triangulation<application>%1...`).
- **Study notes:** High-priority QA for privacy paragraph and polar day/night fallback messages.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_notifications.po`
- **Purpose:** Localization for notification behavior KCM (DND, popup behavior, badges, per-app event settings).
- **Important symbols/config:** DND auto-enable triggers, popup timeout/position, critical/low priority visibility.
- **Dependencies/integration:** System notification widget presence checks, application-specific sources model/pages.
- **Risks:** DND condition strings are policy-like; ambiguity can cause missed alerts.
- **Study notes:** Verify distinction between “show popup”, “show in history”, and “show in DND mode”.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_regionandlang.po`
- **Purpose:** Localization for language/locale/format settings and locale generation flows.
- **Important symbols/config:** Language order, per-category locale overrides, binary dialects (IEC/JEDEC/SI), locale generation/install messages.
- **Dependencies/integration:** Multiple backend helpers (`localectl`, `locale-gen`, distro package support checks), rich QML workflows.
- **Risks:** High complexity and operational side effects; mistranslated warnings/errors can block recovery.
- **Study notes:** Recheck strings around unsupported languages, package-install failures, and system-default semantics.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme selection, installation, and preview.
- **Important symbols/config:** Notification sounds enable toggle; fallback `FreeDesktop` theme messaging.
- **Dependencies/integration:** Archive handling in backend + per-sound preview buttons in QML.
- **Risks:** Theme inheritance text (“Based on”) must stay clear for debugging missing sounds.
- **Study notes:** Ensure plural form for installed themes still reads well in Chinese (single plural form).

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_style.po`
- **Purpose:** Localization for Qt widget style KCM and GTK style bridge/config.
- **Important symbols/config:** `widgetStyle`, icons-on-buttons/menus, toolbar label style, GTK theme install/preview.
- **Dependencies/integration:** Qt style config + GTK page + style-specific config dialog handling.
- **Risks:** “Style” namespace overlaps with Plasma Style and Global Theme; user confusion likely if terminology drifts.
- **Study notes:** Keep “Application Style” wording consistent across KCMs.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_users.po`
- **Purpose:** Localization for user management KCM: account data, password, avatar, fingerprint enrollment, deletion.
- **Important symbols/config:** Fingerprint status/error prompts, admin/standard role constraints, wallet password follow-up.
- **Dependencies/integration:** Backend models (`fingerprintmodel`, `user`, `usermodel`) + many QML dialogs/pages.
- **Risks:** Security-sensitive wording (deletion, permissions, fingerprint limits) must be exact; avoid ambiguity.
- **Study notes:** Audit logged-in-user deletion warnings and self-modification restrictions.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcm_wallpaper.po`
- **Purpose:** Localization for wallpaper KCM shell (type selection, apply-to-all-screens, plugin acquisition).
- **Important symbols/config:** “Set for all screens”, wallpaper type, “Get New Plugins…”.
- **Dependencies/integration:** QML front-end likely delegates to wallpaper plugin ecosystem.
- **Risks:** Minimal strings; primary risk is plugin terminology consistency.
- **Study notes:** Cross-check with plugin manager language in other KCMs.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kcminit.po`
- **Purpose:** Localization for `kcminit` startup-initialization command-line utility.
- **Important symbols/config:** CLI options for listing and running startup modules.
- **Dependencies/integration:** Session startup path for control module initialization.
- **Risks:** Low volume; incorrect CLI descriptions affect diagnostics scripts/users.
- **Study notes:** Verify module/run wording aligns with actual CLI behavior.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kded_devicenotifications.po`
- **Purpose:** Localization for KDED device notifications (display and USB connect/disconnect).
- **Important symbols/config:** Notification titles/bodies for display and USB events; optional device name `%1`.
- **Dependencies/integration:** `devicenotifications.cpp` event monitor + system notification pipeline.
- **Risks:** Duplicate generic/specific messages should remain clearly distinguishable.
- **Study notes:** Check consistency of connected/disconnected tense wording.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation prompt notification module.
- **Important symbols/config:** Notification title/body and two actions (“Donate…”, “No Thanks”).
- **Dependencies/integration:** KDED module emits periodic system notification.
- **Risks:** CTA text should stay short and neutral as requested by source context.
- **Study notes:** Confirm action labels remain concise for notification button width.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kded_geotimezoned.po`
- **Purpose:** Localization for auto time-zone update daemon feedback.
- **Important symbols/config:** OSD strings for timezone and clock changes; refresh-in-progress and invalid-zone errors.
- **Dependencies/integration:** Geolocation/timezone backend + OSD notifications.
- **Risks:** Time/zone placeholders must remain unambiguous to avoid user alarm.
- **Study notes:** Validate “invalid time zone” wording for troubleshooting clarity.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kfontinst.po`
- **Purpose:** Localization for comprehensive font management stack (installer/viewer/printer/KCM/KIO backend).
- **Important symbols/config:** Personal vs system install paths, duplicate scan/remove, enable/disable/move/export groups, backend error taxonomy.
- **Dependencies/integration:** Apps (`Installer/Viewer/Printer`), KCM modules, KIO slave, fontconfig/daemon interactions.
- **Risks:** Very large operational surface; mistranslation in destructive actions (delete/move/disable) is high-impact.
- **Study notes:** Prioritize confirmation dialogs, backend error mapping, and font-group semantics.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO virtual folder.
- **Important symbols/config:** Root labels “Applications/Programs” and unknown-folder error.
- **Dependencies/integration:** KIO worker that exposes app entries as a virtual filesystem.
- **Risks:** Low complexity; only naming consistency matters.
- **Study notes:** Align “Programs” translation with desktop menu conventions.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/kio_desktop.po`
- **Purpose:** Localization for `desktop:/` KIO virtual folder label.
- **Important symbols/config:** Single “Desktop Folder” string.
- **Dependencies/integration:** KIO desktop protocol naming.
- **Risks:** Minimal.
- **Study notes:** Ensure label matches file manager terminology.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/klipper.po`
- **Purpose:** Localization for Klipper clipboard manager, history UI, action matching/commands, QR/barcode pages.
- **Important symbols/config:** History size/persistence, selection vs clipboard sync, auto action popup timeout, command output behavior.
- **Dependencies/integration:** C++ config/action dialogs + QML clipboard UI + regex-driven URL/action system.
- **Risks:** Conceptual complexity (selection vs clipboard) can confuse users if wording is loose; security angle for command actions.
- **Study notes:** Re-verify long explanatory tooltips and destructive history-clear/starred-item prompts.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/krdb.po`
- **Purpose:** Localization of KRDB-generated header comment text.
- **Important symbols/config:** File banner template with timestamp `%1`.
- **Dependencies/integration:** XRDB/resource database generation path.
- **Risks:** Negligible functional risk.
- **Study notes:** Keep comment wording stable for debugging provenance.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/krunner.po`
- **Purpose:** Localization for KRunner app shell, CLI options, search UI, pinned/recent query features.
- **Important symbols/config:** CLI flags (`-c`, background, replace, plugin filter/list), query placeholder strings.
- **Dependencies/integration:** `main.cpp`, `RunCommand.qml`, plugin ecosystem.
- **Risks:** CLI string accuracy matters for scripting and support docs.
- **Study notes:** Verify plugin-filter wording and “Show Usage Help” labels for accessibility clarity.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/ksecretprompter.po`
- **Purpose:** Localization for wallet secret prompt service (unlock/create wallet dialogs).
- **Important symbols/config:** Prompt titles, authentication/create messages, service metadata.
- **Dependencies/integration:** KWallet prompt daemon entrypoint and replacement-instance option.
- **Risks:** Security prompts must be unmistakable; wrong wording can induce unsafe consent behavior.
- **Study notes:** Validate “unlock” vs “create” flow text separation.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/ksmserver.po`
- **Purpose:** Localization for Plasma session manager startup/logout/session restoration diagnostics.
- **Important symbols/config:** Logout cancellation source, startup access checks, restore/remote/locked-mode flags.
- **Dependencies/integration:** `ksmserver` core (`main.cpp`, `logout.cpp`, `server.cpp`) and XSMP session management.
- **Risks:** Error strings are critical for diagnosing failed session startup/restoration.
- **Study notes:** Inspect resource-exhaustion notifications for app blame clarity.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/libkicker.po`
- **Purpose:** Localization for launcher/menu models (applications, favorites, recent usage, system actions).
- **Important symbols/config:** Action list commands (pin/add/edit/uninstall), models for apps/places/files/system entry labels.
- **Dependencies/integration:** `libkicker` backend consumed by app launcher widgets.
- **Risks:** “Forget”/“Hide” actions are behavior-sensitive; incorrect tone may imply deletion.
- **Study notes:** Keep “recent/often used” distinctions consistent across contexts.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/libkmpris.po`
- **Purpose:** Localization for global media control shortcut labels.
- **Important symbols/config:** Play/pause/next/previous/seek/volume shortcut names.
- **Dependencies/integration:** KDED MPRIS service registering global shortcut category and actions.
- **Risks:** Shortcut descriptions must be concise and distinct for keybinding UI.
- **Study notes:** Ensure seek durations (5s/30s) remain explicit.

### FILE: `sources/desktop/plasma-workspace/po/zh_CN/libkworkspace.po`
- **Purpose:** Localization for display manager/session descriptor strings.
- **Important symbols/config:** TTY/X login descriptions, session/location formatting `%1 (%2)`.
- **Dependencies/integration:** `kdisplaymanager.cpp` session listing for user switching/login management.
- **Risks:** Ambiguous location/session labels can confuse multi-seat/remote login states.
- **Study notes:** Validate “Unused” and remote-login strings against current display manager UX.

