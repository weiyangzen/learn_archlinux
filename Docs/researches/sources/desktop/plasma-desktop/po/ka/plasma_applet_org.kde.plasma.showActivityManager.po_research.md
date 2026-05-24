# Research: sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012134-7368076b3721`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ka/kcm_touchpad.po`
- Purpose: Georgian localization for the Touchpad KCM (settings module) covering backend errors and full QML UI copy.
- Important symbols/config: Backend-facing error strings from `kcm.cpp`, `xlibbackend.cpp`, `kwinwaylandbackend.cpp`; many `msgctxt` UI hints; `%1` placeholders; plural rule `nplurals=2`.
- Dependencies: Touchpad KCM backend selection (X11/Wayland), QML UI (`ui/main.qml`), KDE i18n runtime.
- Integration role: User-facing text for device selection, gestures, click emulation, scrolling, acceleration, tap/drag behavior.
- Risks: Translation drift in old commented strings vs active UI; terminology consistency across mouse/touchpad modules; placeholder/context mismatch can break UX clarity.
- Study notes: Large historical tail (`#~`) shows feature evolution; active strings indicate current UI model is simplified and QML-first.

## FILE: `sources/desktop/plasma-desktop/po/ka/kcm_touchscreen.po`
- Purpose: Georgian localization for Touchscreen KCM.
- Important symbols/config: Device/display mapping strings, `"Automatic"`, model formatting `%1 - (%2,%3 %4×%5)`.
- Dependencies: `kcmtouchscreen.cpp`, `ui/main.qml`, display/device enumeration.
- Integration role: Controls touchscreen enablement and target display assignment.
- Risks: Coordinate/geometry format mistranslation could confuse mapping; short file means any bad string has high visible impact.
- Study notes: Minimal surface area; easy candidate for high-accuracy terminology pass.

## FILE: `sources/desktop/plasma-desktop/po/ka/kcm_workspace.po`
- Purpose: Georgian localization for Workspace behavior settings.
- Important symbols/config: Strings for scrolling, clicking model, drag/drop behavior, tablet mode, OSD/tooltips; references to `.kcfg` entries (`workspaceoptions_*`).
- Dependencies: QML UI plus KConfig-backed settings (`kdeglobals`, `kwinsettings`, `plasmasettings` groups).
- Integration role: Bridges desktop-wide interaction behavior to persisted settings.
- Risks: Mislabeling behavior toggles (single-click, middle-click paste, tablet mode) can cause high user confusion; restart-required warning must stay explicit.
- Study notes: Contains both UI strings and config-schema labels, useful for mapping UX controls to stored keys.

## FILE: `sources/desktop/plasma-desktop/po/ka/kcmkclock.po`
- Purpose: Georgian localization for Date & Time KCM.
- Important symbols/config: NTP/timezone error messages; root-privilege explanatory text; `dateandtime.ui` labels.
- Dependencies: KCM backend (`main.cpp`, `dtime.cpp`), privilege/polkit flow, timezone/NTP services.
- Integration role: Localized control plane for system clock operations.
- Risks: Old `PO-Revision-Date` (2023) vs newer POT suggests likely untranslated/new strings; security/admin wording must remain precise.
- Study notes: Includes substantial deprecated legacy copy, useful for historical behavior but not current UI.

## FILE: `sources/desktop/plasma-desktop/po/ka/kcmmouse.po`
- Purpose: Georgian localization for Mouse/pointing device KCM.
- Important symbols/config: Backend failure handling, device lifecycle notifications, extra-button binding workflow, pointer/scroll settings.
- Dependencies: Wayland backend (`kwin_wl_backend.cpp`), `kcm.cpp`, QML (`ui/main.qml`, `ui/bindings.qml`).
- Integration role: Main UX text for mouse features including additional button keybindings.
- Risks: Action prompts in binding flow must be unambiguous; mismatch with touchpad terminology can create inconsistency.
- Study notes: Modern UI strings are concise; older large deprecated block shows legacy X11-era tuning options removed from active UI.

## FILE: `sources/desktop/plasma-desktop/po/ka/kcmqtquicksettings.po`
- Purpose: Georgian localization for advanced Plasma QtQuick rendering settings.
- Important symbols/config: Scene graph backend choices (`Automatic`, `OpenGL`, `Software`, `Vulkan`), render loop, GL core profile force toggle.
- Dependencies: Qt Quick scenegraph/runtime behavior, KCM UI (`kcmqtquicksettingswidget.ui`).
- Integration role: Exposes risky rendering overrides for Plasma shell behavior.
- Risks: Warning text is safety-critical; mistranslation could encourage unsafe changes that destabilize desktop.
- Study notes: Small but high-impact module; review should prioritize technical correctness over style.

## FILE: `sources/desktop/plasma-desktop/po/ka/knetattach.po`
- Purpose: Georgian localization for network-folder attachment wizard.
- Important symbols/config: Protocol-specific guidance (WebDAV/SSH/FTP/SMB), connection/save actions, folder parameters (user/server/port/protocol/path/encryption).
- Dependencies: `knetattach.cpp`, wizard UI (`knetattach.ui`), KDE I/O/network backends.
- Integration role: Entry point for creating remote location shortcuts/mount-like access.
- Risks: Protocol naming and instructions must be exact; connection-failure copy should remain actionable.
- Study notes: Good source to trace user journey from protocol selection to persisted connection.

## FILE: `sources/desktop/plasma-desktop/po/ka/org.kde.plasma.emojier.po`
- Purpose: Georgian localization for Emoji Selector applet/app.
- Important symbols/config: Skin tone variants, recent/history actions, copy-character/description actions, category taxonomy labels.
- Dependencies: C++ app metadata (`emojier.cpp`, `emojicategory.cpp`) + QML pages.
- Integration role: Localized emoji browsing/search/copy UX across Plasma.
- Risks: Emoji + text combined labels must preserve meaning/accessibility; duplicate/ambiguous tone labels can harm discoverability.
- Study notes: Strong use of accessibility-oriented contexts (`@action`, `@label`, `@info`).

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma-desktop-sddm-theme.po`
- Purpose: Georgian localization for Plasma SDDM login theme.
- Important symbols/config: Login fields/buttons, session/power actions, caps lock and login-failure status, keyboard/session selectors.
- Dependencies: SDDM QML theme components (`Main.qml`, `Login.qml`, button QML files).
- Integration role: Login screen UX text before user session starts.
- Risks: Authentication labels and power actions are high-stakes; ambiguity can cause lockout or unintended shutdown/reboot.
- Study notes: Compact file; every string is user-critical and frequently seen.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.desktopcontainment.po`
- Purpose: Georgian localization for desktop containment/folder view applet configuration and menus.
- Important symbols/config: Location/icon/filter configuration, sort modes, view modes, preview plugin controls, context menu actions.
- Dependencies: QML config pages + folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`).
- Integration role: Core desktop icon/folder interaction layer in Plasma.
- Risks: Huge option surface; inconsistent terms for sort/arrangement/alignment can confuse users; trash/link actions must stay precise.
- Study notes: Rich mapping between UI controls and file-manager semantics; good anchor file for desktop behavior research.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.panel.po`
- Purpose: Georgian localization for panel applet editing overlay.
- Important symbols/config: Widget actions (`Remove`, `Configure`, `Show Alternatives`), spacer width/flexible size, panel edit entry.
- Dependencies: Panel QML (`main.qml`, `ConfigOverlay.qml`).
- Integration role: Text for panel customization workflow.
- Risks: Small file but editing actions are destructive; labels must clearly distinguish configure vs remove.
- Study notes: Narrow scope, primarily panel-edit UX.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.plasma.keyboardlayout.po`
- Purpose: Georgian localization for keyboard layout applet config.
- Important symbols/config: Display style selection, no-flag placeholder, shortcut to keyboard KCM.
- Dependencies: QML config (`configGeneral.qml`) and external `kcm_keyboard`.
- Integration role: Controls how current layout indicator is represented in panel.
- Risks: “No flag available” must remain short and clear in constrained panel UIs.
- Study notes: Tiny file with mostly presentation-level strings.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.plasma.kicker.po`
- Purpose: Georgian localization for Kicker application launcher widget.
- Important symbols/config: Favorites management, category visibility, sorting, search behavior, dark-mode preference, “New!” badges.
- Dependencies: JS helpers (`code/tools.js`) + multiple QML representations.
- Integration role: One of Plasma’s app-launching experiences with configurable menu behavior.
- Risks: Terminology overlap with Kickoff; inconsistencies may produce divergent UX between launchers.
- Study notes: Contains both config-time and runtime list/badge text.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.plasma.kickoff.po`
- Purpose: Georgian localization for Kickoff application launcher.
- Important symbols/config: Icon/label customization, list vs grid, sidebar position, favorites/apps layout, power/session buttons, search/plugin config.
- Dependencies: QML UI (`ConfigGeneral.qml`, delegates, pages), JS tools.
- Integration role: Primary launcher UX for many Plasma users.
- Risks: Dense settings matrix; wording must clearly differentiate similar toggles (favorites/apps, sidebar left/right).
- Study notes: Accessibility and tooltip contexts are extensive; useful for UI behavior mapping.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.plasma.kimpanel.po`
- Purpose: Georgian localization for input-method panel applet.
- Important symbols/config: Input method list orientation, custom font, panel icon size scaling, IM context menu actions.
- Dependencies: QML (`ConfigAppearance.qml`, `ContextMenu.qml`, main panel).
- Integration role: Frontend control text for IM frameworks (show/hide/reload/config/exit).
- Risks: Operational actions like “Exit Input Method” are sensitive; mistranslation can disrupt text input workflow.
- Study notes: Focuses on appearance + operational menu, not IM engine internals.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.plasma.pager.po`
- Purpose: Georgian localization for virtual desktop/activity pager widget.
- Important symbols/config: Layout mode, text display mode, current-desktop selection behavior, context menu for adding/removing desktops.
- Dependencies: Pager QML + activity/virtual desktop services.
- Integration role: Navigation layer between desktops/activities.
- Risks: Distinguishing “activity” vs “virtual desktop” is crucial; mistranslation can invert expected navigation behavior.
- Study notes: Includes pluralized tooltip summaries for window counts.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.plasma.showActivityManager.po`
- Purpose: Georgian localization for activity-manager launcher applet.
- Important symbols/config: Icon mode (current vs generic), title visibility, tooltip/action to open manager.
- Dependencies: QML config/main, activity subsystem.
- Integration role: Lightweight activity entry point in panel/desktop.
- Risks: Low string count, so each term strongly affects discoverability.
- Study notes: Complements pager/activity flows with minimal configuration.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.plasma.showdesktop.po`
- Purpose: Georgian localization for “Show Desktop” applet (minimize/peek behavior).
- Important symbols/config: Toggle labels for minimize-all vs restore; peek enter/exit actions and tooltips.
- Dependencies: QML controllers (`MinimizeAllController.qml`, `PeekController.qml`).
- Integration role: Fast window-state manipulation from panel.
- Risks: Opposite-state verbs must stay crystal clear to avoid disruptive actions.
- Study notes: Very concise stateful action wording.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.plasma.taskmanager.po`
- Purpose: Georgian localization for Task Manager applet (largest behavioral surface).
- Important symbols/config: Appearance/behavior settings, grouping/sorting policies, context menu window actions, media controls, activity/desktop pinning, badges/plurals.
- Dependencies: C++ backend (`backend.cpp`) + extensive QML (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, tooltips).
- Integration role: Central window/app lifecycle control in panel.
- Risks: High complexity and many conditional strings; incorrect phrasing can cause destructive mistakes (close/move/pin) or confusion in grouping logic.
- Study notes: Strong source for understanding Plasma task semantics and context-menu command model.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.plasma.trash.po`
- Purpose: Georgian localization for Trash widget.
- Important symbols/config: Status states (emptying, empty, item count), actions (open/empty/settings), plural forms.
- Dependencies: Trash applet QML and trash backend.
- Integration role: Quick trash status and actions from desktop/panel.
- Risks: Verb/noun ambiguity around “Empty”; plural accuracy important for status readability.
- Study notes: Simple, state-driven UI strings.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_applet_org.kde.plasma.windowlist.po`
- Purpose: Georgian localization for window-list applet.
- Important symbols/config: Active-app display mode, hover-open delay (`ms` pluralized), filtering by desktop/activity/screen/minimized, sort policies.
- Dependencies: QML config and runtime (`ConfigGeneral.qml`, `main.qml`).
- Integration role: Alternative task switching surface (list-centric).
- Risks: Delay/time-unit strings must stay precise; display-mode constraints (vertical panel/desktop) need clear messaging.
- Study notes: Good comparative file versus Task Manager behavior with smaller scope.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_runner_keys.po`
- Purpose: Georgian localization for KRunner “keys” runner (shortcut lookup).
- Important symbols/config: Usage tip with query token `:q:`, result formatting `%1 - %2`.
- Dependencies: `keysrunner.cpp`, KRunner plugin framework.
- Integration role: Lets users find shortcut names/descriptions quickly.
- Risks: Query syntax explanation must be exact; formatting placeholders are functional.
- Study notes: Very small, but syntax guidance is core value.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_runner_kwin.po`
- Purpose: Georgian localization for KRunner command opening KWin debug console.
- Important symbols/config: Action title + description.
- Dependencies: `kwin-runner.cpp`, KRunner, KWin debug console availability.
- Integration role: Developer/diagnostic entry point via launcher.
- Risks: Minimal; must not confuse with general user-facing settings.
- Study notes: Single-intent runner with straightforward copy.

## FILE: `sources/desktop/plasma-desktop/po/ka/plasma_runner_plasma-desktop.po`
- Purpose: Georgian localization for Plasma desktop/KWin interactive console runner commands.
- Important symbols/config: Keywords (`desktop console`, `wm console`, `:q:` forms), action labels, script-path descriptions.
- Dependencies: `plasma-desktop-runner.cpp`, KRunner, Plasma/KWin scripting consoles.
- Integration role: Command bridge from KRunner to interactive scripting/debug consoles.
- Risks: Keyword mistranslation can break discoverability; `:q:` token meaning must stay intact.
- Study notes: Useful for mapping runner query grammar to dev tooling entry points.

