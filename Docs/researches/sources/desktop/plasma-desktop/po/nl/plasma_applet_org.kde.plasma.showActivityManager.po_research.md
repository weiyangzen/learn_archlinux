# Research: sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012161-e92d0340d8c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/nl/kcm_workspace.po`
- **Purpose:** Dutch localization for the Workspace KCM (general Plasma behavior settings).
- **Important symbols/config:** Strings map to `ui/main.qml` and `workspaceoptions_*.kcfg` keys like `singleClick`, `dndBehavior`, `smoothScroll`, `doubleClickInterval`, `tabletMode`, `primarySelection`, tooltip/OSD toggles.
- **Dependencies/integration:** Bridges UI text for Plasma workspace settings, KWin settings, and KDE globals config; includes restart-required messaging for middle-click paste on relevant stack.
- **Risks/study notes:** High UX impact if translations are ambiguous (single vs double click, drag/drop behavior); has many deprecated `#~` entries showing historical option churn worth cross-checking with current UI.

### `sources/desktop/plasma-desktop/po/nl/kcmkclock.po`
- **Purpose:** Dutch localization for Date & Time KCM.
- **Important symbols/config:** `dateandtime.ui`, `dtime.cpp`, `main.cpp` error/status strings for setting time, timezone, NTP.
- **Dependencies/integration:** Used by System Settings module that touches privileged system time/timezone operations.
- **Risks/study notes:** `PO-Revision-Date` (2024-04-26) is older than `POT-Creation-Date` (2026-05-18), suggesting potentially untranslated/new strings; privilege/error wording must stay precise.

### `sources/desktop/plasma-desktop/po/nl/kcmmouse.po`
- **Purpose:** Dutch localization for pointer device (mouse/trackball) KCM.
- **Important symbols/config:** Backend/load/save/disconnect errors in `kcm.cpp`, Wayland backend error in `kwin_wl_backend.cpp`, options in `ui/main.qml` and `ui/bindings.qml` (swap buttons, acceleration, scroll inversion, extra-button bindings).
- **Dependencies/integration:** Integrates KCM UI with device backends and runtime hotplug handling.
- **Risks/study notes:** Safety/behavior strings (e.g., middle-button drag interference, latency increase) must remain explicit; many legacy `#~` entries indicate significant past refactors.

### `sources/desktop/plasma-desktop/po/nl/kcmqtquicksettings.po`
- **Purpose:** Dutch localization for Plasma QtQuick rendering settings KCM.
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; warning text about desktop breakage.
- **Dependencies/integration:** Affects QtQuick rendering path choices (Automatic/OpenGL/Software/Vulkan, threaded/basic loop).
- **Risks/study notes:** `PO-Revision-Date` (2024-12-02) predates `POT` 2025-11-17; potentially stale translations in a high-risk settings page.

### `sources/desktop/plasma-desktop/po/nl/knetattach.po`
- **Purpose:** Dutch localization for Network Folder Wizard (`knetattach`).
- **Important symbols/config:** Protocol setup/help text for WebDAV/SSH/FTP/SMB and wizard field labels (`server`, `port`, `folder`, `encoding`, encryption).
- **Dependencies/integration:** Used by KDE network-location attachment wizard (`knetattach.cpp`, `knetattach.ui`, `main.cpp`).
- **Risks/study notes:** Very old revision date (2014) vs POT 2025 indicates likely drift; one FTP help string appears translated as “Secure Shell connection” (possible semantic mismatch).

### `sources/desktop/plasma-desktop/po/nl/org.kde.plasma.emojier.po`
- **Purpose:** Dutch localization for Emoji Selector applet/app.
- **Important symbols/config:** Category names, search/history actions, skin tone variants, “copy character/description,” recent/all pages.
- **Dependencies/integration:** QML UI (`CategoryPage.qml`, `Emojier.qml`) and category backend (`emojicategory.cpp`).
- **Risks/study notes:** Accessibility/action wording matters (copy feedback, variant picker); appears current (POT and PO revision aligned in 2026-05).

### `sources/desktop/plasma-desktop/po/nl/plasma-desktop-sddm-theme.po`
- **Purpose:** Dutch localization for Plasma SDDM login theme.
- **Important symbols/config:** Login placeholders/buttons, caps-lock warning, power actions, session/keyboard/virtual keyboard selectors.
- **Dependencies/integration:** SDDM QML theme files (`Main.qml`, `Login.qml`, `KeyboardButton.qml`, `SessionButton.qml`).
- **Risks/study notes:** Login/auth UX strings must be unambiguous; terms like “Sleep/Hibernate/Restart/Shut Down” should remain consistently distinct.

### `sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Dutch localization for desktop containment/folder view applet configuration and actions.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), sort/arrangement options, preview settings, desktop context actions from `foldermodel.cpp`.
- **Dependencies/integration:** QML config UI + C++ folder plugin model/menu layers.
- **Risks/study notes:** Large surface area with many interaction states; translation precision affects file operations (`Move to Trash`, `Restore`, `Show Target`) and could impact user safety.

### `sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.panel.po`
- **Purpose:** Dutch localization for generic panel applet shell interactions.
- **Important symbols/config:** Widget overlay actions (`Remove`, `Configure`, `Show Alternatives`), spacer controls, panel edit entrypoint.
- **Dependencies/integration:** `ConfigOverlay.qml`, panel main UI.
- **Risks/study notes:** Small file but high-frequency strings; must remain consistent with broader panel-edit vocabulary.

### `sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Dutch localization for keyboard layout indicator applet config.
- **Important symbols/config:** Display style options, missing-flag placeholder, “Configure…” jump to keyboard KCM.
- **Dependencies/integration:** `qml/config*.qml` and keyboard-layout applet settings.
- **Risks/study notes:** Concise labels are important due to limited panel space.

### `sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Dutch localization for Kicker application menu applet.
- **Important symbols/config:** Favorites/activity actions in `code/tools.js`, config controls for categories/search/appearance, “New!” badges, menu no-match status.
- **Dependencies/integration:** Kicker QML representations and menu behavior configuration.
- **Risks/study notes:** Behavioral labels (“flatten submenus”, sort mode, dark mode preference) can be misinterpreted if not precise; current PO appears up to date (2026-05).

### `sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Dutch localization for Kickoff launcher.
- **Important symbols/config:** Icon/label customization, sidebar position, favorites/apps view modes, power/session button sets, plugin configuration actions.
- **Dependencies/integration:** Kickoff QML (`ConfigGeneral.qml`, delegates/pages, footer/header).
- **Risks/study notes:** Many accessibility strings and UI hints; mismatches directly impact discoverability and keyboard/screen-reader flows.

### `sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Dutch localization for input method panel applet.
- **Important symbols/config:** Appearance settings (orientation, custom font, panel icon size), context menu actions (show/hide/configure/reload/exit IM).
- **Dependencies/integration:** QML config and runtime context menus for IM framework integration.
- **Risks/study notes:** Action phrasing should clearly distinguish applet UI actions vs input-method daemon actions.

### `sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Dutch localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Layout/text display choices, selection behavior for current desktop/activity, context menu actions to add/remove desktops and open config.
- **Dependencies/integration:** Pager QML with activity/virtual desktop management hooks.
- **Risks/study notes:** Terms “activity” vs “virtual desktop” must stay distinct; plural tooltip strings should be validated in UI for readability.

### `sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Dutch localization for “Show Activity Manager” applet.
- **Important symbols/config:** Icon/title display mode options and tooltip/action strings.
- **Dependencies/integration:** Minimal QML applet wrapping Activity Manager launch/config actions.
- **Risks/study notes:** Small file; consistency with other activity-related modules is key.

### `sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Dutch localization for Show Desktop/Peek applet.
- **Important symbols/config:** Toggle actions (`Minimize All`, `Restore`, `Peek`, `Stop Peeking`) and explanatory tooltips.
- **Dependencies/integration:** `MinimizeAllController.qml`, `PeekController.qml`, `main.qml`.
- **Risks/study notes:** Subtle semantics between minimize-all and peek must remain clear to prevent user confusion.

### `sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Dutch localization for Task Manager applet and task context menu.
- **Important symbols/config:** Extensive behavior config (grouping, sorting, scrolling behavior, filtering by desktop/activity/screen), media controls, pinning, window management actions.
- **Dependencies/integration:** C++ backend for recents/places + rich QML UI (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, tooltips).
- **Risks/study notes:** Largest/high-impact string surface; translation mistakes can affect destructive actions (`Close All`) and window-management commands. Strong candidate for focused QA.

### `sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Dutch localization for Trash applet.
- **Important symbols/config:** Status text (`Emptying`, item count, `Empty`) and menu actions (`Open`, `Empty`, settings).
- **Dependencies/integration:** `main.qml` widget state and actions.
- **Risks/study notes:** PO revision (2025-05) older than POT (2025-11); verify missing/new strings.

### `sources/desktop/plasma-desktop/po/nl/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Dutch localization for Window List applet.
- **Important symbols/config:** Active-app display mode, open-on-hover delay, filtering scope, sort modes, empty-state and desktop title string.
- **Dependencies/integration:** `ConfigGeneral.qml` + runtime `main.qml`.
- **Risks/study notes:** Option text overlaps with task manager concepts; keep terminology aligned to reduce user confusion.

### `sources/desktop/plasma-desktop/po/nl/plasma_runner_keys.po`
- **Purpose:** Dutch localization for KRunner shortcut-search plugin.
- **Important symbols/config:** Usage tip describing query behavior and label format `%1 - %2`.
- **Dependencies/integration:** `keysrunner.cpp` runner plugin in KRunner ecosystem.
- **Risks/study notes:** Query/help text should remain concise and technically accurate; PO revision predates POT by ~8 months.

### `sources/desktop/plasma-desktop/po/nl/plasma_runner_kwin.po`
- **Purpose:** Dutch localization for KRunner action opening KWin debug console.
- **Important symbols/config:** Trigger/action description strings in `kwin-runner.cpp`.
- **Dependencies/integration:** KRunner plugin that bridges to KWin debug tooling.
- **Risks/study notes:** Very old PO revision (2016) vs POT 2025 suggests likely stale metadata/coverage.

### `sources/desktop/plasma-desktop/po/nl/plasma_runner_plasma-desktop.po`
- **Purpose:** Dutch localization for runner commands opening Plasma/KWin interactive consoles.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, `:q:` variants) and command descriptions.
- **Dependencies/integration:** KRunner plugin (`plasma-desktop-runner.cpp`) for script-console launch.
- **Risks/study notes:** Very old PO revision (2012); high chance of outdated phrasing or missing modern strings.

### `sources/desktop/plasma-desktop/po/nl/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Dutch localization for core Plasma shell desktop/panel/lockscreen/configuration UI.
- **Important symbols/config:** Massive set across activity manager, widget explorer, applet config, panel settings, lock screen controls, edit mode, shortcuts, and accessibility labels.
- **Dependencies/integration:** Central shell QML modules (`contents/*`) and shared configuration workflows.
- **Risks/study notes:** Critical integration file with broad UX/security impact (lock screen actions, panel deletion, apply/discard prompts). Also includes typo risk (e.g., “Geen widgets gevondenS”).

### `sources/desktop/plasma-desktop/po/nl/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Dutch localization for panel toolbox entrypoint.
- **Important symbols/config:** Accessible name/description for “Configure Panel…” and panel config UI opening.
- **Dependencies/integration:** `contents/ui/main.qml` panel toolbox.
- **Risks/study notes:** Minimal file; accessibility strings should stay synchronized with panel config wording elsewhere.

### `sources/desktop/plasma-desktop/po/nl/plasmaactivitymanager.po`
- **Purpose:** Dutch localization for activity manager backend status and switching actions.
- **Important symbols/config:** Relative “Used X ago” buckets in `sortedactivitiesmodel.cpp`; activity walk actions in `switcherbackend.cpp`.
- **Dependencies/integration:** Activity ranking/history presentation and keyboard activity switching.
- **Risks/study notes:** Relative-time grammar/pluralization correctness is important; PO revision (2024-04) predates POT (2025-11), so check for newly added untranslated entries.

