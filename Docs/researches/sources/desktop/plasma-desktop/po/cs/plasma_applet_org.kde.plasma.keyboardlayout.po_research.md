# Research: sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.plasma.keyboardlayout.po

Source group: `group-011985-a45f0e9a2461`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/cs/kaccess.po`
- **Purpose:** Czech localization for the `kaccess` accessibility daemon UI/messages (AccessX state changes, confirmations, notifications).
- **Important symbols/config:** Strings map to `kaccess.cpp` and `main.cpp` for sticky/slow/bounce/mouse keys, lock-key announcements, gesture-triggered confirmations, and screen reader toggle shortcut/category.
- **Dependencies:** Integrates with KDE i18n (`kde-format`), accessibility gesture logic, and notification/dialog flows in `kaccess`.
- **Integration role:** User-facing text for runtime accessibility state transitions and consent dialogs.
- **Risks / study notes:** `PO-Revision-Date` (2018) is much older than `POT-Creation-Date` (2026), so untranslated/fuzzy drift risk is high; verify semantics of activation/deactivation phrasing.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_access.po`
- **Purpose:** Czech localization for Accessibility KCM (System Settings module).
- **Important symbols/config:** Covers `kcmaccess.cpp`, many `*.kcfg` entries, and QML pages for activation shortcuts, bell, keyboard filters, zoom/magnifier, screen reader (Orca), colorblind correction, invert, shake pointer.
- **Dependencies:** KCM backend + KWin effects/plugins + Orca + gsettings + notifications + Wayland-specific zoom gestures.
- **Integration role:** Text layer binding settings schema labels/tooltips to UI controls across multiple accessibility subsystems.
- **Risks / study notes:** Very broad scope; correctness of technical wording (e.g., modifier keys, gesture behavior, Wayland-only constraints) is critical for accessibility usability.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_activities.po`
- **Purpose:** Czech localization for Activities KCM.
- **Important symbols/config:** `activityconfig.cpp` and `ui/ActivityEditor.qml`, `ui/main.qml` strings for create/edit/delete activities, metadata, privacy/power options, and switching shortcut.
- **Dependencies:** KDE Activity Manager and QML UI.
- **Integration role:** User-facing workflow for activity lifecycle and per-activity behavior toggles.
- **Risks / study notes:** Small file, low complexity; ensure deletion confirmations and policy toggles remain precise.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_baloofile.po`
- **Purpose:** Czech localization for File Search / Baloo indexing KCM.
- **Important symbols/config:** `ui/main.qml` strings for pause/resume indexer, indexing scope (none/names/names+content), hidden files, include/exclude locations, progress, delete index data warning.
- **Dependencies:** Baloo indexer, KRunner/launcher integration, metadata presentation.
- **Integration role:** Communicates indexing tradeoffs and operational state to users.
- **Risks / study notes:** Data-loss/performance warning copy is important; verify clarity around irreversible index deletion and rebuild cost.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_desktoppaths.po`
- **Purpose:** Czech localization for default user folders/path mapping KCM.
- **Important symbols/config:** `ui/main.qml` labels/tooltips for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects and `UrlRequester.qml`.
- **Dependencies:** XDG user dirs semantics + file chooser component.
- **Integration role:** Defines UX text for default save/open location preferences.
- **Risks / study notes:** Mostly static labels; ensure consistent terminology for “default folder used for open/save”.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_device_automounter.po`
- **Purpose:** Czech localization for removable media automount KCM.
- **Important symbols/config:** Qt UI (`DeviceAutomounterKCM.ui`) explanatory text, `DeviceModel.cpp` states/filters/tooltips (login/attach/known devices/UDI).
- **Dependencies:** Solid device stack, automount policies, remembered-device logic.
- **Integration role:** Explains policy precedence and per-device override behavior.
- **Risks / study notes:** Long instructional strings are policy-dense; mistranslation can invert automount logic.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_gamecontroller.po`
- **Purpose:** Czech localization for game controller settings/test KCM.
- **Important symbols/config:** `device.cpp` enums (device/controller/connection types, button names), models for button/axis states, `ui/main.qml` diagnostics and policy toggle (“use as pointer/keyboard”).
- **Dependencies:** Input stack/controller discovery + Plasma session behavior.
- **Integration role:** Exposes device identity and live input state for non-game desktop integration.
- **Risks / study notes:** Terminology consistency for gamepad-specific controls matters; mixed brand/device terms should be validated.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_kded.po`
- **Purpose:** Czech localization for KDED background service manager KCM.
- **Important symbols/config:** `kcmkded.cpp` error paths for start/stop/notify; `ui/main.qml` status/information messages and filtering groups.
- **Dependencies:** `kded6` daemon lifecycle and DBus/service control.
- **Integration role:** User-visible control plane for startup and load-on-demand services.
- **Risks / study notes:** Error strings should preserve operation direction (start vs stop) and include actionable context.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_keyboard.po`
- **Purpose:** Czech localization for keyboard model/layout/options/switching KCM.
- **Important symbols/config:** `bindings.cpp`, `keyboardmodel.cpp`, preview tool (`tastenbrett`), extensive QML (`main`, `Switching`, dialogs) and pluralized shortcut counts.
- **Dependencies:** XKB layouts/options, global shortcuts, preview app integration.
- **Integration role:** Core language/layout switching UX and key-repeat/NumLock behavior.
- **Risks / study notes:** High complexity and heavy shortcut wording; ensure per-window/per-desktop scope semantics remain correct.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_keys.po`
- **Purpose:** Czech localization for global shortcuts KCM.
- **Important symbols/config:** `globalaccelmodel.cpp`, `kcm_keys.cpp` conflict resolution dialogs, `standardshortcutsmodel.cpp` categories, large QML UI for import/export/edit/add/remove shortcuts.
- **Dependencies:** Global shortcuts daemon/service, app/action metadata.
- **Integration role:** Text for shortcut management, conflict remediation, and scheme portability.
- **Risks / study notes:** Conflict dialogs are high-stakes; preserving who owns existing/new binding is essential.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_krunnersettings.po`
- **Purpose:** Czech localization for KRunner behavior settings KCM.
- **Important symbols/config:** `ui/main.qml` position, history mode, per-activity clear history menu, plugin section.
- **Dependencies:** KRunner history storage and activity scoping.
- **Integration role:** Governs launcher search UX defaults.
- **Risks / study notes:** Small module; ensure “suggestions vs auto-complete” distinction is preserved.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_landingpage.po`
- **Purpose:** Czech localization for System Settings landing page quick appearance/behavior controls.
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` keys (color scheme, single-click, auto look-and-feel, animation speed), QML for light/dark/automatic and navigation to more settings.
- **Dependencies:** KDE globals/look-and-feel packages and time-based theme switching.
- **Integration role:** Entry-point UX for high-frequency personalization options.
- **Risks / study notes:** Must stay aligned with workspace settings wording to avoid contradictory terms.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_plasmasearch.po`
- **Purpose:** Czech localization for Plasma Search plugin management KCM and plugin installer helper.
- **Important symbols/config:** Plugin favorite/enable UI, “Get New Plugins”, installer/uninstaller jobs, security confirmation dialogs for scripts/packages.
- **Dependencies:** KRunner/search plugin system, PackageKit/zypper/script execution pipeline.
- **Integration role:** Bridges search plugin discovery with install-time trust/safety messaging.
- **Risks / study notes:** Security warning text quality is critical; incorrect translation can reduce user caution.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_recentFiles.po`
- **Purpose:** Czech localization for activity history / recent files retention settings.
- **Important symbols/config:** `kactivitymanagerd_plugins_settings.kcfg` (retention months, remembered data, allow/block app lists), `kcm_recentFiles.cpp` clear-history presets and pluralized month labels.
- **Dependencies:** `kactivitymanagerd` resource scoring/history subsystem.
- **Integration role:** Controls data retention/privacy footprint.
- **Risks / study notes:** POT 2025 vs revision 2025; likely stable, but privacy-impact text should be reviewed for precision.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_smserver.po`
- **Purpose:** Czech localization for session management/logout behavior KCM.
- **Important symbols/config:** `smserversettings.kcfg` (confirm logout, login mode, excluded apps), QML for session restore modes and firmware setup-on-next-reboot options.
- **Dependencies:** Plasma session manager + firmware reboot request path.
- **Integration role:** Governs startup restore policy and leave/reboot UX.
- **Risks / study notes:** Excluded-apps syntax guidance is technical; clear delimiter examples are important.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_solid_actions.po`
- **Purpose:** Czech localization for Solid device action editor/manager.
- **Important symbols/config:** `ActionEditor.*`, predicate/match terminology, desktop-file generator metadata, action list controls.
- **Dependencies:** Solid device interfaces, rule predicates, desktop action files.
- **Integration role:** User-defined automations on device attach/state.
- **Risks / study notes:** Terminology (“conjunction/disjunction/property match”) is logic-heavy; mistranslation can mislead rule construction.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_splashscreen.po`
- **Purpose:** Czech localization for splash screen theme KCM.
- **Important symbols/config:** `kcm.cpp` deletion constraints, `splashscreensettings.kcfg`, main QML actions (get new/preview/remove).
- **Dependencies:** Splash theme metadata and preview runner.
- **Integration role:** Theme selection/removal feedback for startup visuals.
- **Risks / study notes:** Low complexity; ensure active/system-installed deletion restrictions remain explicit.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_tablet.po`
- **Purpose:** Czech localization for drawing tablet KCM.
- **Important symbols/config:** `kcmtablet.cpp` orientation/mapping modes, `inputsequence.cpp` action labels, extensive QML for pen/pad/dial/button mapping, calibration, tester logs, pressure curves.
- **Dependencies:** Tablet input backend, display mapping, calibration support, per-device capability detection.
- **Integration role:** Full tablet configuration surface (behavior + diagnostics).
- **Risks / study notes:** Very technical UI; translation consistency across “button/ring/dial/pen mode/mouse mode” is critical to avoid misconfiguration.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_touchpad.po`
- **Purpose:** Czech localization for touchpad KCM.
- **Important symbols/config:** Backend errors (`kwin_wayland`, `x11`), `kcm.cpp` load/save/device-hotplug states, QML options for acceleration, scrolling, click methods, tap-and-drag, gesture mappings.
- **Dependencies:** Input backends (Wayland/X11), per-device capabilities.
- **Integration role:** Primary touchpad behavior tuning and fallback/error communication.
- **Risks / study notes:** Many mutually exclusive options; wording must clearly distinguish right/middle-click emulation paths.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_touchscreen.po`
- **Purpose:** Czech localization for touchscreen mapping KCM.
- **Important symbols/config:** `kcmtouchscreen.cpp` automatic/manual target display labels, `ui/main.qml` enable state and device selector.
- **Dependencies:** Touchscreen discovery and display topology.
- **Integration role:** Minimal mapping/enable control.
- **Risks / study notes:** Small scope; correctness of “automatic” and target-display language is key.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcm_workspace.po`
- **Purpose:** Czech localization for workspace behavior options KCM.
- **Important symbols/config:** QML for tooltips/OSD, scrollbar click mode, smooth scrolling, single-vs-double click, middle-click paste, DnD behavior, tablet mode; multiple `*.kcfg` bindings to KDE/KWin/Plasma settings.
- **Dependencies:** KWin input settings + Plasma shell behavior + global UI conventions.
- **Integration role:** Cross-cutting defaults affecting file managers/widgets/system UX.
- **Risks / study notes:** Many settings overlap other modules (landing page, input KCMs); consistency across modules is important.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcmkclock.po`
- **Purpose:** Czech localization for Date & Time KCM (legacy Qt Widgets UI).
- **Important symbols/config:** `dateandtime.ui`, `dtime.cpp` help text, `main.cpp` errors for NTP/time/timezone operations.
- **Dependencies:** Privileged system time services and NTP tooling.
- **Integration role:** System-level date/time/timezone configuration messaging.
- **Risks / study notes:** `PO-Revision-Date` 2024 vs POT 2026 suggests potential untranslated additions; privilege/error wording should remain explicit.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcmmouse.po`
- **Purpose:** Czech localization for mouse KCM.
- **Important symbols/config:** backend/device lifecycle errors (`kcm.cpp`), bindings dialog for extra mouse buttons, main QML for pointer speed/accel/scrolling/middle-drag scroll.
- **Dependencies:** Input backend and keybinding capture for extra buttons.
- **Integration role:** Device-level mouse behavior and extra button mapping.
- **Risks / study notes:** Similar wording to touchpad module; keep terminology aligned to reduce user confusion.

## FILE: `sources/desktop/plasma-desktop/po/cs/kcmqtquicksettings.po`
- **Purpose:** Czech localization for QtQuick rendering debug/advanced settings KCM.
- **Important symbols/config:** UI options for scene graph backend (`Automatic/OpenGL/Software/Vulkan`), render loop (`Basic/Threaded`), GL core profile force.
- **Dependencies:** QtQuick rendering pipeline used by Plasma.
- **Integration role:** Expert-level override controls with explicit warning banner.
- **Risks / study notes:** Safety warning is important; mistranslation can encourage unsafe tweaking.

## FILE: `sources/desktop/plasma-desktop/po/cs/knetattach.po`
- **Purpose:** Czech localization for Network Folder Wizard (`knetattach`).
- **Important symbols/config:** Wizard pages for connection type (WebDAV/SSH/FTP/SMB/recent), server/path/user/port/protocol inputs, encryption, connect/save actions.
- **Dependencies:** KIO network protocols and connection persistence.
- **Integration role:** Guided creation of remote folder shortcuts/mount-like entries.
- **Risks / study notes:** Very old translation revision (2012) vs 2025 POT; stale terminology and missing newer strings are likely.

## FILE: `sources/desktop/plasma-desktop/po/cs/org.kde.plasma.emojier.po`
- **Purpose:** Czech localization for Emoji Selector app.
- **Important symbols/config:** app metadata, category pages, history clear, skin tone/variant selection, copy actions, passive notifications, emoji category names.
- **Dependencies:** Emoji data model + clipboard + QML category/navigation UI.
- **Integration role:** Emoji picking/search/history UX in Plasma.
- **Risks / study notes:** Tone/variant labels must be culturally clear and short; accessibility labels are well covered.

## FILE: `sources/desktop/plasma-desktop/po/cs/plasma-desktop-sddm-theme.po`
- **Purpose:** Czech localization for Plasma SDDM login theme.
- **Important symbols/config:** Login fields/buttons, power/session actions, Caps Lock status, virtual keyboard, session/layout pickers.
- **Dependencies:** SDDM greeter QML and power/session backend actions.
- **Integration role:** Pre-session authentication and system action UI text.
- **Risks / study notes:** Login failure/status strings are security-sensitive and must stay unambiguous.

## FILE: `sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Czech localization for desktop containment/folder view applet.
- **Important symbols/config:** Config pages (Location/Icons/Filter), folder view behaviors, context menu commands, sorting/layout/icon-size menus, trash/link actions, preview plugin dialog.
- **Dependencies:** Folder model, KIO/trash integration, desktop containment QML.
- **Integration role:** Core desktop icon/folder presentation and interaction text.
- **Risks / study notes:** Large feature surface; translation must stay consistent between config UI and runtime context menus.

## FILE: `sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.panel.po`
- **Purpose:** Czech localization for panel containment/app widget edit overlay.
- **Important symbols/config:** Overlay actions (remove/configure/alternatives), spacer width/flexible size, panel edit entry point, add widgets action.
- **Dependencies:** Plasma panel edit mode and widget host.
- **Integration role:** Minimal but critical panel customization affordances.
- **Risks / study notes:** Short labels; clarity and brevity matter for small-space UI.

## FILE: `sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Czech localization for keyboard layout indicator applet.
- **Important symbols/config:** Display style selection, fallback “No flag available”, link to `kcm_keyboard`.
- **Dependencies:** Keyboard layout service and panel applet config.
- **Integration role:** Quick status/config entry for active layouts.
- **Risks / study notes:** Tiny module; ensure placeholders remain very short.

## FILE: `sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Czech localization for classic Application Menu (`kicker`) applet.
- **Important symbols/config:** Favorite/activity actions (`tools.js`), config options for presentation, categories, search scope, dark mode preference, menu representation statuses, “New!” badges.
- **Dependencies:** App model, activity manager, search plugins, icon chooser.
- **Integration role:** One of the main launcher UIs in Plasma.
- **Risks / study notes:** Must align terminology with Kickoff/KRunner modules to avoid mixed launcher vocabulary.

## FILE: `sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Czech localization for Kickoff Application Launcher applet.
- **Important symbols/config:** Favorite/activity tools, icon/label customization, list/grid modes, sidebar behavior/position, power/session button sets, search/plugin config entry, “New!” badges.
- **Dependencies:** Plasma launcher models, search plugin config, session/power actions.
- **Integration role:** Primary launcher experience in many Plasma setups.
- **Risks / study notes:** High-visibility UI; ensure concise, consistent text in dense navigation contexts.

## FILE: `sources/desktop/plasma-desktop/po/cs/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Czech localization for input method panel applet.
- **Important symbols/config:** Appearance settings (orientation, custom font, panel icon size scaling), context menu actions (show/hide/configure/reload/exit IM), empty menu placeholder.
- **Dependencies:** Input method framework integration (e.g., Fcitx/IBus bridges) and panel applet host.
- **Integration role:** UI surface for IME status and control.
- **Risks / study notes:** Operational actions like “Exit Input Method” should remain unmistakable to prevent accidental IME shutdown.

