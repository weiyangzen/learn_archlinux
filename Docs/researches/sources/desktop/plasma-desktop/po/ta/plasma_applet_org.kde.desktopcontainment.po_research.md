# Research: sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012326-cf74e16e05cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ta/kcm_plasmasearch.po`
- **Purpose:** Tamil localization for Plasma Search/KRunner KCM and KRunner plugin install/uninstall UX.
- **Important symbols/config:** Plugin lists (`Favorite Plugins`, `Available Plugins`), toolbar actions (`Configure KRunner`, `Get New Plugins`), plugininstaller status/errors, security confirmation dialogs, `install|uninstall` CLI help text.
- **Dependencies:** `plasmasearch/ui/main.qml`, `plasmasearch/kcm.h`, `plugininstaller/*` C++ classes (PackageKit/script/zypper flows).
- **Integration role:** User-facing text layer for plugin management and safety prompts across KRunner, launcher, overview.
- **Risks:** Security-critical wording must stay precise; mistranslation can weaken user warning intent. Contains many obsolete (`#~`) legacy strings that can confuse maintenance.
- **Study notes:** Compare script-risk and manual-uninstall warning consistency across all locales; verify imperative button texts remain unambiguous.

### `sources/desktop/plasma-desktop/po/ta/kcm_recentFiles.po`
- **Purpose:** Tamil strings for Recent Files / activity history retention KCM.
- **Important symbols/config:** `keepHistoryFor`, `whatToRemember`, allow/block app lists, “Forget last hour/day/everything”, pluralized month text.
- **Dependencies:** `kactivitymanagerd_plugins_settings.kcfg`, `kcm_recentFiles.cpp`, `ui/RecentFiles.ui`.
- **Integration role:** Bridges ActivityManager history policy to System Settings UI.
- **Risks:** One `#, fuzzy` entry (`Exclude applications not on the list`) suggests semantic drift from old “blacklist” wording.
- **Study notes:** Validate allowlist/blocklist semantics in runtime UI to prevent inverted behavior messaging.

### `sources/desktop/plasma-desktop/po/ta/kcm_smserver.po`
- **Purpose:** Tamil localization for session management (login restore/logout behavior) and firmware reboot options.
- **Important symbols/config:** `confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`; QML groups for General/Session Restore/Firmware.
- **Dependencies:** `smserversettings.kcfg`, `ui/main.qml`.
- **Integration role:** Text layer for desktop session persistence and reboot-to-firmware UX.
- **Risks:** Multiple similar firmware strings (UEFI vs generic firmware setup) plus fuzzy entries can cause inconsistent user understanding.
- **Study notes:** Check final product variant (UEFI wording vs generic firmware wording) and align all related strings.

### `sources/desktop/plasma-desktop/po/ta/kcm_solid_actions.po`
- **Purpose:** Tamil translations for Solid device action editor (device-condition-based actions).
- **Important symbols/config:** Predicate types (property match/conjunction/disjunction/interface match), action command placeholders (`%f`, `%d`, `%i`), parse/validation errors.
- **Dependencies:** `ActionEditor.*`, `SolidActions.*`, `PredicateItem.cpp`, `DesktopFileGenerator.cpp`.
- **Integration role:** Supports editing automations tied to hardware events and Solid device interfaces.
- **Risks:** POT is 2026 but PO revision is 2022; some strings are untranslated (empty `msgstr`), indicating stale localization coverage.
- **Study notes:** Prioritize filling empty generator/app-info strings and re-review command-placeholder explanations for technical accuracy.

### `sources/desktop/plasma-desktop/po/ta/kcm_splashscreen.po`
- **Purpose:** Tamil strings for splash screen theme selection KCM.
- **Important symbols/config:** “None”, no-splash description, active-theme deletion restrictions, preview/remove/get-new actions.
- **Dependencies:** `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- **Integration role:** User-visible management of Plasma startup theme behavior.
- **Risks:** Several `#, fuzzy` entries and one visible artifact (`... முடியவில்லை.U+`) indicate translation quality issues.
- **Study notes:** Clean fuzzy states and fix artifact corruption before release import.

### `sources/desktop/plasma-desktop/po/ta/kcm_tablet.po`
- **Purpose:** Tamil localization for graphics tablet KCM (display mapping, stylus/pad actions, calibration, tester).
- **Important symbols/config:** Orientation/mapping modes, action assignment types (keyboard/mouse/pen/scroll/disabled), pressure curve/range, calibration flow, tester event legend.
- **Dependencies:** `kcmtablet.cpp`, `inputsequence.cpp`, multiple QML views (`ActionDialog`, `DisplayTab`, `StylusTab`, `PadTab`, `Calibration`, `Tester`).
- **Integration role:** Core text for configuring tablet hardware behavior and diagnostics in Plasma.
- **Risks:** At least one untranslated active string (`Sync with mouse cursor` empty); large surface area increases regression risk.
- **Study notes:** Audit active untranslated/fuzzy entries and verify consistency between button labels and contextual help for mode/pressure/calibration.

### `sources/desktop/plasma-desktop/po/ta/kcm_touchpad.po`
- **Purpose:** Tamil localization for touchpad KCM across backend errors and interaction settings.
- **Important symbols/config:** Backend failure strings (Wayland/X11), enable/disable logic, acceleration, scroll modes, click/tap behaviors, typing suppression.
- **Dependencies:** Wayland/X11 backend C++ files, `kcm.cpp`, `ui/main.qml`.
- **Integration role:** Text layer for touchpad device management and gesture semantics.
- **Risks:** UX-critical distinctions (natural scroll, two-finger vs edge scrolling, integrated click regions) can be misread if wording drifts.
- **Study notes:** Because this file is actively maintained (2026), focus review on correctness of newly added options rather than legacy obsolete blocks.

### `sources/desktop/plasma-desktop/po/ta/kcm_touchscreen.po`
- **Purpose:** Tamil translations for touchscreen KCM device/display mapping.
- **Important symbols/config:** “Automatic” display target, no-device placeholder, device enabled state, target display selector.
- **Dependencies:** `kcmtouchscreen.cpp`, `ui/main.qml`.
- **Integration role:** Minimal but essential UI layer for selecting touchscreen-to-display routing.
- **Risks:** Small file but high clarity requirement; translator comment indicates uncertain context for `Enabled:`.
- **Study notes:** Verify `Enabled:` placement in final UI to ensure grammatical correctness in Tamil.

### `sources/desktop/plasma-desktop/po/ta/kcm_workspace.po`
- **Purpose:** Tamil localization for workspace behavior KCM (clicking, scrolling, drag/drop, tablet mode, Plasma OSD/tooltips).
- **Important symbols/config:** Restart-needed message for middle-click paste, `singleClick`, `dndBehavior`, `smoothScroll`, `doubleClickInterval`, `tabletMode`, `primarySelection`.
- **Dependencies:** `ui/main.qml`, `workspaceoptions_*settings.kcfg` (KDE globals, KWin, Plasma settings).
- **Integration role:** Cross-component behavior policy UI affecting file manager interaction and desktop shell behavior.
- **Risks:** Mixed scope (KWin + Plasma + global UI behavior) means translation inconsistency can create contradictory user expectations.
- **Study notes:** Cross-check terminology shared with mouse/touchpad KCMs (middle-click, scrolling, tablet mode) for consistency.

### `sources/desktop/plasma-desktop/po/ta/kcmkclock.po`
- **Purpose:** Tamil localization for Date & Time KCM (manual time/date/timezone and auto time sync messaging).
- **Important symbols/config:** Auto date/time checkbox, date picker help, timezone tab, NTP/timezone/current-time failure messages.
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`.
- **Integration role:** Frontend text for system time administration operations.
- **Risks:** Some guidance references root/admin model; may be technically outdated depending on current privilege flow.
- **Study notes:** Re-validate privilege/help text against present-day Polkit behavior in Plasma settings.

### `sources/desktop/plasma-desktop/po/ta/kcmmouse.po`
- **Purpose:** Tamil translations for mouse/trackball KCM, including extra button bindings.
- **Important symbols/config:** Backend load/save errors, device enable/swap/acceleration/scrolling settings, middle-button emulation, extra-button binding dialog flow.
- **Dependencies:** `kcm.cpp`, Wayland backend file, QML (`main.qml`, `bindings.qml`).
- **Integration role:** Input-device behavior and shortcut-binding UI text.
- **Risks:** Similar strings to touchpad module must remain semantically aligned; binding workflow prompts must be precise to avoid user confusion.
- **Study notes:** Run terminology diff against `kcm_touchpad.po` to keep shared concepts identical.

### `sources/desktop/plasma-desktop/po/ta/kcmqtquicksettings.po`
- **Purpose:** Tamil localization for advanced QtQuick rendering settings used by Plasma.
- **Important symbols/config:** `SceneGraphBackend`, `RenderLoop`, `ForceGlCoreProfile`; warning that wrong settings can break desktop.
- **Dependencies:** `kcmqtquicksettingswidget.ui`.
- **Integration role:** Expert-facing tuning UI for rendering backend/runtime loop selection.
- **Risks:** Multiple untranslated entries (`Open GL`, `Vulkan`, `GL Core Profile`) reduce localization completeness in a sensitive module.
- **Study notes:** Because module is high-risk by design, keep warning text strong and ensure all technical option names are intentionally localized or intentionally left as canonical terms.

### `sources/desktop/plasma-desktop/po/ta/knetattach.po`
- **Purpose:** Tamil strings for Network Folder Wizard (WebDAV/SSH/FTP/SMB attach).
- **Important symbols/config:** Protocol-specific setup instructions, save/connect actions, validation failure (“Unable to connect to server”), wizard labels for server/port/path/user/encryption.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`.
- **Integration role:** Guided creation of remote location entries in KDE file ecosystem.
- **Risks:** Older translation revision vs newer POT suggests potential drift; protocol terminology must remain exact.
- **Study notes:** Validate protocol-specific instruction templates for correctness and consistency across WebDAV/SSH/FTP/SMB modes.

### `sources/desktop/plasma-desktop/po/ta/org.kde.plasma.emojier.po`
- **Purpose:** Tamil localization for Emoji Selector applet/app.
- **Important symbols/config:** Search, recent history clear, skin tone menu/options, variant picker, copy character/description, category names.
- **Dependencies:** `app/emojier.cpp`, QML pages (`CategoryPage.qml`, `Emojier.qml`), `emojicategory.cpp`.
- **Integration role:** User interaction text for emoji discovery and clipboard copy flow.
- **Risks:** Fuzzy entries in search/skin-tone button text; tone labels translated as color words may not match inclusive terminology intent.
- **Study notes:** Re-review skin-tone vocabulary policy and ensure `%1` variant-label formatting remains natural.

### `sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Large Tamil localization for desktop containment/folder view applet configuration and context menus.
- **Important symbols/config:** Config tabs (`Location`, `Icons`, `Filter`), sort/arrangement controls, preview plugins dialog, folder warnings, file operations (open/trash/paste/properties), trash restore actions.
- **Dependencies:** Extensive QML (`package/contents/ui/*`, `config/*`) plus C++ folder plugin logic (`foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`).
- **Integration role:** Core desktop icon/folder interaction language across configuration, context menus, and notifications.
- **Risks:** Very broad surface area with many action labels; inconsistency can directly affect file-operation safety.
- **Study notes:** Prioritize QA on destructive actions (`Move to Trash`, `Empty Trash`, `Remove Trash Icon`) and sorting/arrangement terminology consistency between menu and settings dialog.

### `sources/desktop/plasma-desktop/po/ta/plasma_applet_org.kde.panel.po`
- **Purpose:** Tamil strings for panel containment edit overlay.
- **Important symbols/config:** Widget context menu (`Remove`, `Configure`, `Show Alternatives`), spacer width and flexible sizing, panel-edit entry description, add widgets action.
- **Dependencies:** `ConfigOverlay.qml`, `main.qml`.
- **Integration role:** Lightweight but central UX text for panel customization mode.
- **Risks:** Short file, but these are high-frequency edit actions; wording ambiguity can cause accidental removals or confusion.
- **Study notes:** Keep verb style aligned with desktop containment equivalents for coherent customization UX.

