# Research: sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012389-756e5d38cd3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/kcmmouse.po`
- Purpose: Traditional Chinese localization for the Pointer Device KCM (mouse/trackball settings), including runtime error messages and QML UI labels.
- Important symbols/configuration: Backend/device lifecycle strings from `kcm.cpp` and `backends/kwin_wl/kwin_wl_backend.cpp`; option labels for swap buttons, acceleration, scrolling, middle-button emulation, and extra-button bindings.
- Dependencies: Tied to source ids in C++ and QML (`ui/main.qml`, `ui/bindings.qml`); uses KDE i18n contexts (`msgctxt`) for disambiguation.
- Integration role: Supplies zh_TW text for System Settings mouse module under Plasma/KWin input stack.
- Risks: Large obsolete block indicates historical UI drift; some accelerators/wording may be legacy-influenced and need periodic consistency checks with current UX copy.
- Study notes: Good reference for pointer-feature surface area and user-facing error flow in the KCM.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/kcmqtquicksettings.po`
- Purpose: zh_TW translations for Plasma QtQuick rendering settings KCM.
- Important symbols/configuration: `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; warning banner about potentially breaking desktop rendering.
- Dependencies: `kcmqtquicksettingswidget.ui` widget texts map to KConfigXT-backed settings.
- Integration role: Localizes advanced graphics backend controls (Automatic/OpenGL/Software/Vulkan, Basic/Threaded loop).
- Risks: `PO-Revision-Date` (2024-12-02) lags `POT-Creation-Date` (2025-11-17), suggesting possible untranslated/new strings in broader file evolution.
- Study notes: Useful for identifying user-facing names of low-level Qt scenegraph tuning knobs.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/knetattach.po`
- Purpose: zh_TW localization for KNetAttach network folder wizard.
- Important symbols/configuration: Wizard page labels and protocol-specific guidance for WebDAV/SSH/FTP/SMB; actions `Save && Connect` and connection failure text.
- Dependencies: `knetattach.cpp`, `knetattach.ui`, `main.cpp`; depends on KDE network I/O stack behavior but only localizes UI strings.
- Integration role: Makes remote-folder mounting workflow understandable in Traditional Chinese.
- Risks: Very old revision date (2011) vs newer POT date (2025) indicates likely stale translation coverage/terminology; header has suspicious stray `dot tw>` line.
- Study notes: String set reveals protocol entry requirements (name/server/port/folder/user/encoding/encryption/icon).

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/org.kde.plasma.emojier.po`
- Purpose: zh_TW strings for Emoji Selector applet/app.
- Important symbols/configuration: Skin-tone menu variants, recent-history actions, copy actions, category names from `emojicategory.cpp`.
- Dependencies: QML UI (`CategoryPage.qml`, `Emojier.qml`) plus C++ app entrypoints.
- Integration role: Localizes emoji browsing/searching/copy workflow and accessibility text.
- Risks: Emoji + label pairs require careful sync with Unicode/category updates; short labels must remain concise for menu layout.
- Study notes: Good source for category taxonomy and UX states (no recents/no matches/select variant).

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma-desktop-sddm-theme.po`
- Purpose: zh_TW localization for Plasma SDDM login theme.
- Important symbols/configuration: Login placeholders/buttons, power/session actions, caps-lock warning, virtual keyboard and session/keyboard layout choosers.
- Dependencies: Theme QML files (`Main.qml`, `Login.qml`, `KeyboardButton.qml`, `SessionButton.qml`).
- Integration role: User-facing strings at display-manager login screen.
- Risks: Login context is high-visibility; terminology consistency with lockscreen/session actions matters.
- Study notes: Useful for mapping SDDM theme action model (sleep/restart/shutdown/other users).

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.desktopcontainment.po`
- Purpose: zh_TW localization for desktop containment/folder view applet configuration and actions.
- Important symbols/configuration: Location/Icons/Filter pages; sorting/arrangement/view mode/icon size/preview settings; folder model actions (refresh, trash ops, properties, show target).
- Dependencies: Extensive QML plus C++ plugin strings (`plugins/folder/foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- Integration role: Core desktop file-view behavior text and context menus.
- Risks: Very broad surface area and many obsolete strings increase regression risk during UI refactors; one translation (“Lock in place” -> “鎖定於書籤”) may warrant semantic review.
- Study notes: Central file for desktop-folder UX semantics and sort/filter vocabulary.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.panel.po`
- Purpose: zh_TW strings for panel applet container edit overlay.
- Important symbols/configuration: Widget item actions (`Remove`, `Configure`, `Show Alternatives`), spacer controls (`Spacer width`, `Flexible size`), panel edit entry.
- Dependencies: `ConfigOverlay.qml`, `main.qml`.
- Integration role: Localizes minimal but critical panel-editing interactions.
- Risks: Small file but high interaction frequency; accessibility phrasing should stay aligned with shell equivalents.
- Study notes: Acts as concise delta/localization layer for panel edit UX.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.plasma.keyboardlayout.po`
- Purpose: zh_TW localization for keyboard layout switcher applet config.
- Important symbols/configuration: Display style group, “No flag available”, “Layouts: Configure…”.
- Dependencies: `qml/config.qml`, `qml/configGeneral.qml`, and linked keyboard KCM.
- Integration role: Labels for layout indicator presentation and jump-to-configuration flow.
- Risks: Short-string UI means truncation/clarity tradeoffs are important.
- Study notes: Helps identify how applet exposes layout-vs-flag display modes.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.plasma.kicker.po`
- Purpose: zh_TW localization for Kicker app launcher variant.
- Important symbols/configuration: Favorites/actions (`Add/Remove`, activity scoping), menu representation, config toggles for sorting/categories/search/dark mode preference.
- Dependencies: QML and JS (`ConfigGeneral.qml`, `code/tools.js`, representations/delegates).
- Integration role: Localizes one launcher UX path and its settings model.
- Risks: Uses untranslated “New!” badge intentionally; consistency with Kickoff may require policy decision.
- Study notes: Compare with Kickoff file to track shared vs divergent launcher features.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.plasma.kickoff.po`
- Purpose: zh_TW localization for Kickoff application launcher.
- Important symbols/configuration: Icon/label customization, layout options (grid/list), sidebar position, power/session button sets, search plugin configuration.
- Dependencies: `ConfigGeneral.qml`, launcher pages/delegates, `code/tools.js`.
- Integration role: Main launcher UI localization across configuration and runtime states.
- Risks: Large option matrix; accessibility/help strings must stay synchronized with interaction behavior. “New!” badge intentionally kept English.
- Study notes: Rich reference for launcher IA and user-configurable behavior controls.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.plasma.kimpanel.po`
- Purpose: zh_TW localization for input method panel applet.
- Important symbols/configuration: Appearance config (orientation, custom font, panel icon size scaling), context actions (configure/reload/exit input method).
- Dependencies: QML (`ConfigAppearance.qml`, `ContextMenu.qml`, `ActionMenu.qml`, `main.qml`).
- Integration role: Localized control surface for IM framework integration in panel.
- Risks: Header contains stray `dot tw>` artifact; old obsolete emoji-related strings indicate past string reuse/refactoring.
- Study notes: Useful for understanding IM panel customization affordances in Plasma.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.plasma.pager.po`
- Purpose: zh_TW localization for virtual desktop/activity pager applet.
- Important symbols/configuration: Layout/text-display modes, wrap navigation, behavior when selecting current desktop/activity, tooltip/plural window counts, context actions for desktops/activities.
- Dependencies: `qml/configGeneral.qml`, `qml/main.qml`.
- Integration role: Localizes multi-desktop navigation widget and menu actions.
- Risks: Mixed activity/desktop wording requires precision; one string has double punctuation (“顯示活動管理員..”).
- Study notes: Good source for pager behavior model and how activity vs desktop modes are surfaced.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.plasma.showActivityManager.po`
- Purpose: zh_TW localization for “Show Activity Manager” applet.
- Important symbols/configuration: Icon mode choices (current vs generic), optional current activity title, tooltip/action copy.
- Dependencies: `qml/ConfigAppearance.qml`, `qml/main.qml`.
- Integration role: Minimal wrapper applet exposing activity-manager access.
- Risks: Small file but terminology must match broader activity-management strings.
- Study notes: Straightforward applet; useful baseline for activity naming conventions.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.plasma.showdesktop.po`
- Purpose: zh_TW localization for Show Desktop/Minimize All applet.
- Important symbols/configuration: Two behavior modes (minimize-all vs peek), active indicator accessible label, paired action/tooltip states.
- Dependencies: `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`.
- Integration role: Provides localized desktop-reveal controls on panel.
- Risks: State-dependent verbs (restore/minimize/peek/stop peeking) are easy to mismatch if logic changes.
- Study notes: Captures nuanced difference between temporary peek and persistent minimize-all behavior.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.plasma.taskmanager.po`
- Purpose: zh_TW localization for Task Manager applet (major feature set).
- Important symbols/configuration: Appearance/behavior config, grouping/sorting/mouse actions, context menu window-management commands, media controls, activity/desktop scoping, task tooltip metadata.
- Dependencies: C++ backend (`backend.cpp`) plus extensive QML (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`).
- Integration role: Core panel task workflow localization, including window ops and MPRIS/audio controls.
- Risks: Very large and interaction-heavy; terminology consistency and plural handling are critical. Some wording choices (e.g., “忘掉最近的…”) may feel unnatural.
- Study notes: Key file for understanding task model capabilities and exposed KWin window actions.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.plasma.trash.po`
- Purpose: zh_TW localization for Trash widget.
- Important symbols/configuration: Status states (`Emptying`, item counts, `Empty`), context actions (`Open`, `Empty`, settings).
- Dependencies: `main.qml`.
- Integration role: Simple but high-frequency desktop/panel utility localization.
- Risks: `PO-Revision-Date` predates newer POT date; could miss newer strings elsewhere in evolution.
- Study notes: Compact example of status+action i18n patterns with plural forms.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_applet_org.kde.plasma.windowlist.po`
- Purpose: zh_TW localization for Window List applet.
- Important symbols/configuration: Active app display mode (icon/name), hover-open delay in ms, filtering scope, sort modes, empty-state label.
- Dependencies: `ConfigGeneral.qml`, `main.qml`.
- Integration role: Localizes alternative window-switching widget behavior and configuration.
- Risks: Orientation-specific constraints (“only icons on vertical panel”) require accurate explanatory strings.
- Study notes: Good comparison point with Task Manager for simpler window aggregation UX.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_runner_keys.po`
- Purpose: zh_TW localization for KRunner “keys” runner.
- Important symbols/configuration: Usage tip explaining `:q:` query semantics; action-app composite label `%1 - %2`.
- Dependencies: `keysrunner.cpp`.
- Integration role: Localized discoverability/help for shortcut lookup in KRunner.
- Risks: `PO-Revision-Date` older than POT date suggests potential untranslated additions over time.
- Study notes: Tiny but useful for command grammar documentation in runner UI.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_runner_kwin.po`
- Purpose: zh_TW localization for KWin debug-console KRunner runner.
- Important symbols/configuration: Trigger action and runner description for opening KWin debug console.
- Dependencies: `kwin-runner.cpp`.
- Integration role: Enables localized KRunner entrypoint for WM debugging.
- Risks: Very old revision (2016) vs newer POT (2025) indicates maintenance lag.
- Study notes: Minimal command-style runner localization, useful for debugging command inventory.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_runner_plasma-desktop.po`
- Purpose: zh_TW localization for Plasma desktop/KWin interactive console runner.
- Important symbols/configuration: Keywords (`desktop console`, `wm console`, with `:q:` variants) and action descriptions for opening consoles with script paths.
- Dependencies: `plasma-desktop-runner.cpp`.
- Integration role: Localized scripting/debugging runner commands.
- Risks: Old translation (2012) and minor punctuation/wording roughness; header has stray `dot tw>` artifact.
- Study notes: Valuable for understanding legacy KRunner keyword-based command patterns.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_shell_org.kde.plasma.desktop.po`
- Purpose: Large zh_TW catalog for Plasma desktop shell UI (activities, widget explorer, panel/desktop config, lockscreen, error dialogs).
- Important symbols/configuration: Panel settings taxonomy (position/alignment/visibility/opacity/floating), widget management (`Get New`, uninstall workflow), lockscreen controls, configuration dialogs, accessibility strings.
- Dependencies: Broad QML surface under `contents/` across activity manager, configuration, explorer, lockscreen, and desktop views.
- Integration role: Primary localization backbone for core shell interactions and edit-mode UX.
- Risks: Extremely broad scope with many obsolete entries; consistency drift and untranslated regressions are likely if not continuously maintained.
- Study notes: Highest-value reference file for Plasma shell information architecture and user-facing vocabulary conventions.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasma_toolbox_org.kde.paneltoolbox.po`
- Purpose: zh_TW localization for panel toolbox entry point.
- Important symbols/configuration: Accessible name/description for “Configure Panel…” action.
- Dependencies: `contents/ui/main.qml`.
- Integration role: Localizes toolbox affordance that opens panel configuration UI.
- Risks: Very small file; any mismatch with shell phrasing is immediately noticeable.
- Study notes: Confirms shared wording for panel configuration entrypoints.

### FILE: `sources/desktop/plasma-desktop/po/zh_TW/plasmaactivitymanager.po`
- Purpose: zh_TW localization for activity manager backend/time-relative activity labels and activity switch actions.
- Important symbols/configuration: Relative-time strings (`Used %1 days/months/hours ago`) and switcher actions (`Walk through activities` + reverse).
- Dependencies: `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`.
- Integration role: Provides human-readable activity recency metadata and switching command labels.
- Risks: Old revision date (2016) vs newer POT (2025) implies possible stale terminology/coverage.
- Study notes: Useful for relative-time phrasing patterns and activity-switch action naming.

