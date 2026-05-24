# Research: sources/desktop/plasma-desktop/po/zh_TW/kcm_device_automounter.po

Source group: `group-012388-8419dc635a55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/zh_TW/kaccess.po`
- **Purpose:** Traditional Chinese localization for the `kaccess` runtime accessibility helper (AccessX toggles, modifier/lock-key feedback, confirmation dialogs).
- **Important symbols/config:** Message groups map to `kaccess.cpp` and `main.cpp` actions (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`, screen reader toggle, gesture confirmation text).
- **Dependencies:** KDE i18n pipeline (`kde-format`), AccessX keyboard features, Plasma notification/dialog stack.
- **Integration role:** User-facing text layer for live accessibility state changes and safety prompts when features are toggled by gestures/apps.
- **Risks:** `PO-Revision-Date` (2022-12-21) is much older than `POT-Creation-Date` (2026-05-09), so untranslated/aging phrasing risk; terminology consistency across modules can drift.
- **Study notes:** Check `%1..%4` substitution grammar in multi-feature activation/deactivation prompts and ensure modifier-key naming stays aligned with current UI.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_access.po`
- **Purpose:** zh_TW localization for the Accessibility KCM (keyboard filters, bell, zoom/magnifier, invert, screen reader, shake pointer, colorblindness correction).
- **Important symbols/config:** Extensive `.kcfg` keys (`StickyKeys`, `BounceKeys`, `Zoom`, `Magnifier`, `ShakeCursor`, etc.) plus QML pages (`ActivationShortcuts.qml`, `Bell.qml`, `ZoomMagnifier.qml`, etc.).
- **Dependencies:** KWin effects (invert/zoom/shake), Orca (`gsettings`, `orca --setup` strings), Plasma notifications, Wayland/X11 capability differences.
- **Integration role:** Central translation surface for accessibility settings UI and explanatory tooltips.
- **Risks:** Very broad domain increases terminology inconsistency risk; some strings encode platform constraints (“only on Wayland”) that must remain precise.
- **Study notes:** Validate consistency of “快捷鍵/捷徑”, button mnemonics `(&X)`, and old obsolete (`#~`) wording against current UX language.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activity, privacy/power behavior per activity).
- **Important symbols/config:** `ActivityEditor.qml`, `main.qml`, and `activityconfig.cpp` entries around activity name/description, usage tracking, auto-sleep/screen behavior, switching shortcut.
- **Dependencies:** Activity Manager service and QML UI.
- **Integration role:** Text for activity lifecycle operations and destructive confirmation.
- **Risks:** Activity/privacy semantics are subtle; mistranslation can mislead about telemetry/history behavior.
- **Study notes:** Confirm deletion wording and `%1` interpolation for activity names.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_baloofile.po`
- **Purpose:** Localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** Indexing modes (“Nothing”, “File names only”, “File names and contents”), hidden files toggle, include/exclude locations, pause/resume indexer, delete index data warning.
- **Dependencies:** Baloo indexer state, KRunner/launcher integration, metadata consumers in KDE apps.
- **Integration role:** Communicates indexing scope/performance/storage tradeoffs to users.
- **Risks:** High-impact warnings (data deletion/reindex cost) must remain exact; mistranslation could cause accidental data/index loss.
- **Study notes:** Audit status strings (`Indexed`/`Not indexed`) and `%1` size/progress substitutions for clarity.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user folder path configuration (Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** `ui/main.qml` labels/tooltips and `UrlRequester.qml` action text.
- **Dependencies:** XDG user dirs behavior and KDE path consumers.
- **Integration role:** Defines user-facing defaults for file dialogs and shell integration points.
- **Risks:** Folder-role wording ambiguity (e.g., templates/projects/public sharing context) can cause misconfiguration.
- **Study notes:** Keep noun consistency (`資料夾`) and ensure descriptions clearly distinguish open/save defaults vs visible desktop storage.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_device_automounter.po`
- **Purpose:** Localization for removable device automount policy KCM.
- **Important symbols/config:** `DeviceAutomounterKCM.ui` explanatory texts, `DeviceModel.cpp` columns/states (`On Login`, `On Attach`, remembered devices).
- **Dependencies:** Solid device discovery/mount stack; login/attach event handling.
- **Integration role:** Bridges global policy and per-device overrides in UI.
- **Risks:** “remembered vs unknown device” semantics are safety-critical; misunderstanding may expose media unexpectedly.
- **Study notes:** Re-check “Forget Device” and override explanations for conditional behavior precedence.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller settings/diagnostics KCM.
- **Important symbols/config:** Controller types/subtypes, button/axis labels, connection types, “Allow using as pointer and keyboard”.
- **Dependencies:** SDL-style joystick taxonomy, Plasma input routing, game vs non-game app behavior.
- **Integration role:** Enables user mapping/inspection and system-behavior warnings around sleep/lock.
- **Risks:** Hardware vocabulary translation consistency (shoulder/paddle/misc buttons) is hard and impacts usability.
- **Study notes:** Verify localized brand/type names and action labels match expected on-screen tester output.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_kded.po`
- **Purpose:** Localization for KDE background services manager KCM.
- **Important symbols/config:** Start/stop failure paths, kded6 status notices, service filtering (`All`, `Running`, `Not Running`), startup toggle actions.
- **Dependencies:** `kded6` daemon and DBus/service control paths.
- **Integration role:** User control plane for startup services and runtime service state.
- **Risks:** Error messages must preserve diagnostics (`%1` details); typo exists in source string (“saved changed”), translation may inherit awkwardness.
- **Study notes:** Ensure action text makes startup-enable vs runtime-start distinction explicit.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_keyboard.po`
- **Purpose:** Localization for keyboard hardware/layout/repeat/switching KCM.
- **Important symbols/config:** Layout switch actions (`bindings.cpp`), model strings, switching policy, shortcuts, spare layouts, repeat delay/rate, XKB option pages.
- **Dependencies:** XKB models/options, global shortcuts, tray indicator, preview tool (`tastenbrett`).
- **Integration role:** Core multilingual input setup and per-window/app layout behavior communication.
- **Risks:** High complexity and many similar terms (layout/variant/model/symbols) can confuse users if inconsistent.
- **Study notes:** Validate legacy X11 shortcut wording vs modern Wayland behavior notes.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_keys.po`
- **Purpose:** Localization for global shortcuts management KCM.
- **Important symbols/config:** Conflict resolution dialogs, import/export shortcut schemes (`*.kksrc`), add command/script workflow, categories (Applications/Commands/System Services/Common Actions).
- **Dependencies:** Global shortcuts daemon/service and command launcher model.
- **Integration role:** Primary UX for assigning, auditing, and sharing shortcut schemas.
- **Risks:** Conflict prompts and reassignment confirmations are high-impact; wrong app/action interpolation could mislead.
- **Study notes:** Review `%1..%5` placeholders in conflict dialogs and accessibility labels for edit/delete actions.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings KCM.
- **Important symbols/config:** Screen position (top/center), history mode (disabled/suggestions/autocomplete), clear-history scope (all activities/current activity), plugin configuration entrypoint.
- **Dependencies:** KRunner history store and activity-aware context.
- **Integration role:** Lightweight front-end to launcher search UX policy.
- **Risks:** History/privacy semantics must be unambiguous.
- **Study notes:** Ensure “建議” vs “自動完成” distinction remains clear.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing/quick-settings page.
- **Important symbols/config:** Theme mode (light/dark/automatic), global theme selectors, animation speed, single-click behavior, links to more appearance/behavior pages.
- **Dependencies:** KDE globals settings (`kcfg` entries for look-and-feel, animation, click mode).
- **Integration role:** First-touch UX for common personalization toggles.
- **Risks:** Cross-module consistency required because same options appear in dedicated KCMs.
- **Study notes:** Keep short labels concise; verify day/night automatic theme tooltip wording.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma search plugin management and plugin installation flow.
- **Important symbols/config:** Favorite/available plugin sections, configure KRunner, get new plugins, installer confirmation dialogs (script/package risk warnings), install/uninstall status.
- **Dependencies:** KRunner plugin framework, PackageKit/zypper/script installers.
- **Integration role:** Safety-critical UI boundary between plugin discovery and execution/install actions.
- **Risks:** Security warning clarity is essential; mistranslation could reduce caution on script execution.
- **Study notes:** Audit all risk-acceptance button texts and “View Script/Source Directory” prompts.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_recentFiles.po`
- **Purpose:** Localization for recent-files/activity-history retention KCM.
- **Important symbols/config:** retention windows (“Forever”, month count), forgetting ranges (last hour/day/everything), app include/exclude lists.
- **Dependencies:** `kactivitymanagerd` scoring/history plugin settings.
- **Integration role:** Privacy and history retention control surface.
- **Risks:** `PO-Revision-Date` (2024-10-19) predates 2025 POT; potential stale strings.
- **Study notes:** Confirm “Exclude applications not on the list” logic wording (allowlist vs blocklist semantics).

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, session restore, firmware reboot target).
- **Important symbols/config:** `smserversettings.kcfg` (`confirmLogout`, `loginMode`, `excludeApps`), QML text for restore policies and firmware-entry actions.
- **Dependencies:** Session manager, app launcher “Save Session” integration, firmware reboot request capability.
- **Integration role:** Controls login restoration behavior and reboot-to-UEFI flow communication.
- **Risks:** Restore-policy wording can cause unexpected app reopening; firmware options must be explicit to avoid accidental BIOS/UEFI entry.
- **Study notes:** Verify ignored-app identifier guidance (`desktop file id` vs executable on X11) remains technically accurate.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (legacy-style UI for device-triggered commands).
- **Important symbols/config:** Predicate editing (`Property Match`, conjunction/disjunction, interface match), command placeholders `%f/%d/%i`, add/edit/remove actions.
- **Dependencies:** Solid device interface classes, desktop-file/action infrastructure.
- **Integration role:** Defines and validates automations tied to hardware device conditions.
- **Risks:** `PO-Revision-Date` is old (2021) vs 2026 POT; likely translation drift. Command placeholder misunderstanding can break or misfire actions.
- **Study notes:** Re-validate terminology for predicate logic (“conjunction/disjunction”) and warning dialogs about invalid actions.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection KCM.
- **Important symbols/config:** `None` option semantics, preview/remove actions, uninstall restrictions (active/system-installed themes).
- **Dependencies:** KSplash theme loader/settings (`splashscreensettings.kcfg`).
- **Integration role:** User theme customization and safety checks around removable assets.
- **Risks:** Deletion constraints must be clearly communicated to avoid user confusion.
- **Study notes:** Confirm distinction between “no splash shown” and “theme removed”.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet configuration KCM (display mapping, stylus, pad buttons/rings/dials, calibration, tester).
- **Important symbols/config:** Orientation/mapping modes, action assignment dialog types (keyboard/mouse/pen/scroll/disabled), calibration workflow messaging, tester event logs.
- **Dependencies:** Tablet input backend, multi-screen geometry, app-defined button handling.
- **Integration role:** Full-featured tablet UX and diagnostics surface.
- **Risks:** Technical terms are dense; incorrect mapping/calibration text can cause unusable pointer behavior.
- **Study notes:** Review consistency between UI labels and runtime event legend (`X/Y/P/TX/TY`, `V120`) for troubleshooting.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_touchpad.po`
- **Purpose:** Localization for touchpad settings KCM (Wayland/X11 backends, gestures, click behavior, scrolling, acceleration).
- **Important symbols/config:** Backend error strings, device enable/disable policies, tap/drag options, right/middle-click emulation modes, scroll methods and speed.
- **Dependencies:** KWin Wayland backend and X11 backend (`xlibbackend.cpp`), pointer device detection.
- **Integration role:** Primary touchpad behavior control for laptops and external touchpads.
- **Risks:** Many mutually exclusive gesture options; ambiguous translations can make configuration hard and error-prone.
- **Study notes:** Keep “integrated click” vs “tap” semantics clear; re-check warnings about game interference and click latency implications.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen device/display mapping KCM.
- **Important symbols/config:** Device selector, enabled state, target display mapping, “Automatic” mode.
- **Dependencies:** Touchscreen device enumeration and display geometry mapping.
- **Integration role:** Simple routing layer for multi-display touch assignment.
- **Risks:** Minimal UI, so each label carries high clarity burden.
- **Study notes:** Confirm “Target display” wording is unambiguous in multi-monitor setups.

### `sources/desktop/plasma-desktop/po/zh_TW/kcm_workspace.po`
- **Purpose:** Localization for general workspace behavior KCM (tooltips/OSD, scrolling style, click mode, DnD policy, tablet mode).
- **Important symbols/config:** Mixed settings across `kdeglobals`, `kwinsettings`, and Plasma settings (`primarySelection`, `smoothScroll`, double-click interval, tablet mode auto/always/never).
- **Dependencies:** Plasma shell, KWin input options, file manager interaction conventions.
- **Integration role:** Cross-cutting UX policy hub affecting many applications/components.
- **Risks:** Cross-module duplication (single-click, smooth scroll, middle-click paste) can desync terminology and user expectations.
- **Study notes:** Check restart-required notice for middle-click paste and ensure drag/drop modifier help text stays accurate.

### `sources/desktop/plasma-desktop/po/zh_TW/kcmkclock.po`
- **Purpose:** Localization for date/time and timezone KCM.
- **Important symbols/config:** Auto date-time toggle, calendar/timezone tab labels, privileged operation error strings (`Unable to set current time/timezone/NTP settings`).
- **Dependencies:** System time services (NTP integration path), privilege escalation/root-required operations.
- **Integration role:** User-facing text for system clock/timezone configuration and failure reporting.
- **Risks:** `PO-Revision-Date` (2023-11-10) vs 2026 POT suggests outdated translations; admin/error guidance must remain precise.
- **Study notes:** Verify old legacy wording quality and modernize terminology around automatic time sync/NTP failures.

