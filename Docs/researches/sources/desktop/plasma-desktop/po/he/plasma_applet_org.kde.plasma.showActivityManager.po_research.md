# Research: sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012073-f0d87ad29550`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/he/kcm_workspace.po`
- **Purpose:** Hebrew localization for the Workspace behavior KCM (clicking, scrolling, drag/drop, tablet mode, Plasma tooltips/OSD).
- **Important symbols/config:** References to `ui/main.qml` and KConfig entries in `workspaceoptions_*settings.kcfg` (`singleClick`, `dndBehavior`, `smoothScroll`, `doubleClickInterval`, `tabletMode`, `primarySelection`, etc.).
- **Dependencies/integration:** Tied to System Settings UI plus KWin/Plasma settings backends; translation contexts (`@option`, `@info`, `kde-kuit-format`) indicate accessibility and rich-text usage.
- **Risks:** Behavior-critical labels (“Move if on same device”, middle-click paste, tablet mode states) are easy to mistranslate and can invert user intent; pluralized `ms` forms must remain correct.
- **Study notes:** Contains many obsolete (`#~`) legacy strings, useful for migration history of UX wording.

### `sources/desktop/plasma-desktop/po/he/kcmkclock.po`
- **Purpose:** Hebrew strings for Date & Time KCM (date/time, timezone, NTP-related errors).
- **Important symbols/config:** UI references in `dateandtime.ui`, logic/errors in `dtime.cpp` and `main.cpp` (“Unable to set timezone”, “Unable to change NTP settings”).
- **Dependencies/integration:** Depends on privileged system time operations and NTP/timezone services; surfaced through System Settings.
- **Risks:** `PO-Revision-Date` (2025-08-06) is older than POT creation (2026-05-18), so untranslated/new strings are likely.
- **Study notes:** Includes extensive deprecated legacy text for old NTP utility workflow (`ntpdate`, `rdate`).

### `sources/desktop/plasma-desktop/po/he/kcmmouse.po`
- **Purpose:** Hebrew localization for Mouse KCM across device selection, acceleration, scrolling, and extra button bindings.
- **Important symbols/config:** Runtime/backend errors from `kcm.cpp` and `backends/kwin_wl/kwin_wl_backend.cpp`; UI in `ui/main.qml` and `ui/bindings.qml`.
- **Dependencies/integration:** Integrates with input backend selection (notably Wayland/KWin path) and per-device capability discovery.
- **Risks:** Error strings are operationally important (device disconnect/reconnect flows); mistranslation can misguide recovery steps.
- **Study notes:** Good source for current pointer-feature surface (middle-button emulation, scroll inversion, extra-button keybindings).

### `sources/desktop/plasma-desktop/po/he/kcmqtquicksettings.po`
- **Purpose:** Hebrew strings for advanced QtQuick rendering settings KCM.
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; options include Automatic/OpenGL/Software/Vulkan.
- **Dependencies/integration:** Impacts Plasma’s Qt Quick rendering pipeline and render loop behavior.
- **Risks:** Warning text explicitly says settings can break desktop; translation clarity here is safety-critical.
- **Study notes:** `PO-Revision-Date` (2024-12-02) is much older than POT (2025-11-17), so freshness risk is high.

### `sources/desktop/plasma-desktop/po/he/knetattach.po`
- **Purpose:** Hebrew localization for Network Folder Wizard (WebDAV/SSH/FISH/FTP/SMB attach flows).
- **Important symbols/config:** Wizard UI in `knetattach.ui`; protocol-specific guidance and connection failure messaging in `knetattach.cpp`.
- **Dependencies/integration:** Connects into KDE network KIO workflows and remote location bookmarking/icon creation.
- **Risks:** Protocol wording and parameter labels (`Server`, `Port`, `Folder`, encryption) must remain unambiguous to avoid failed mounts.
- **Study notes:** Shows older but still useful protocol taxonomy and setup sequence messaging.

### `sources/desktop/plasma-desktop/po/he/org.kde.plasma.emojier.po`
- **Purpose:** Hebrew localization for Emoji Selector applet/app.
- **Important symbols/config:** Search, history, skin tone selection, variant selection, copy actions; category names in `emojicategory.cpp`.
- **Dependencies/integration:** QML UI pages (`CategoryPage.qml`, `Emojier.qml`) plus clipboard action feedback.
- **Risks:** Mixed text+emoji labels (skin tone menu) require consistency; accessibility contexts need preservation.
- **Study notes:** Contains both user-visible and accessible/help contexts, useful for a11y review.

### `sources/desktop/plasma-desktop/po/he/plasma-desktop-sddm-theme.po`
- **Purpose:** Hebrew strings for Plasma SDDM login theme.
- **Important symbols/config:** Login fields/actions, power actions, caps lock warning, virtual keyboard, session/layout switchers.
- **Dependencies/integration:** Used in display manager (SDDM) QML theme (`Login.qml`, `Main.qml`, `SessionButton.qml`).
- **Risks:** Authentication/power action labels are high-impact; any ambiguity can lead to wrong action at login screen.
- **Study notes:** Good snapshot of login UX states and accessible naming.

### `sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet configuration and file-view interactions.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), file-type filters, sort/arrangement options, previews, typing behavior.
- **Dependencies/integration:** QML config + folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`).
- **Risks:** Very broad UI surface; inconsistent term choices across config and context menus can confuse users.
- **Study notes:** Includes performance advisory string for too many desktop files; useful for UX/perf diagnostics.

### `sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.panel.po`
- **Purpose:** Hebrew strings for panel applet edit overlay actions.
- **Important symbols/config:** Remove/configure/show alternatives, spacer width/flexible size, “Add Widgets…”.
- **Dependencies/integration:** Panel edit-mode QML (`ConfigOverlay.qml`, `main.qml`).
- **Risks:** Small file but high-frequency actions; wording precision matters for edit-mode discoverability.
- **Study notes:** Minimal, focused on panel widget manipulation.

### `sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout applet configuration.
- **Important symbols/config:** Display style options, “No flag available”, shortcut to open `kcm_keyboard`.
- **Dependencies/integration:** QML config pages (`configGeneral.qml`).
- **Risks:** New/short file; “flag vs code” display semantics should be translated carefully for RTL clarity.
- **Study notes:** Very compact, mostly config-only labels.

### `sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Hebrew strings for Kicker application menu widget.
- **Important symbols/config:** Favorites actions, activity targeting, category toggles (recent/often used), search options, dark mode preference.
- **Dependencies/integration:** `code/tools.js`, `ConfigGeneral.qml`, representation delegates (`DashboardRepresentation`, `ItemListDelegate`).
- **Risks:** Similar vocabulary to Kickoff; divergence can create cross-launcher inconsistency.
- **Study notes:** Includes newly-installed badge/a11y descriptions and category behavior controls.

### `sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Hebrew localization for Kickoff launcher widget.
- **Important symbols/config:** Launcher icon/menu label customization, app display mode, sidebar position, favorites/app layout, power/session buttons.
- **Dependencies/integration:** `tools.js`, `ConfigGeneral.qml`, `Header/Footer/Places/LeaveButtons` QML components.
- **Risks:** Dense config language and many mode-dependent strings (panel orientation, left/right sidebars) can be mistranslated.
- **Study notes:** POT newer than PO (2026-05-20 vs 2026-04-10), indicating possible untranslated delta.

### `sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input-method panel applet.
- **Important symbols/config:** Input method list orientation, custom font chooser, panel icon size behavior, context menu actions.
- **Dependencies/integration:** QML config and context menus; interacts with external IM framework process lifecycle (“Exit Input Method”).
- **Risks:** “Show/Hide %1” and reload/exit actions are operational; poor wording can disrupt IM usage.
- **Study notes:** Covers both appearance config and runtime control menu.

### `sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Hebrew strings for virtual desktop/activity pager widget.
- **Important symbols/config:** Layout modes, text display modes, wrap navigation, current desktop selection behavior, add/remove desktop actions.
- **Dependencies/integration:** Pager QML config and main UI; hooks to activity manager and virtual desktop config.
- **Risks:** Activity vs desktop dual wording is easy to blur; must preserve distinction.
- **Study notes:** Contains pluralized tooltip strings for window counts/minimized counts.

### `sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for applet that opens Activity Manager.
- **Important symbols/config:** Icon style toggle (current vs generic), title visibility, tooltip text showing current activity.
- **Dependencies/integration:** `qml/main.qml` and config page link to Activities configuration.
- **Risks:** Small scope; primary risk is inconsistent terminology with other activity-related applets.
- **Study notes:** Good canonical phrasing for “Show Activity Manager”.

### `sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Hebrew strings for Show Desktop/Minimize-All widget.
- **Important symbols/config:** Two controller modes: minimize/restore all windows and peek-at-desktop temporary mode.
- **Dependencies/integration:** `MinimizeAllController.qml`, `PeekController.qml`, accessible indicator in `main.qml`.
- **Risks:** Action toggles are opposite states; mistranslation can reverse user expectation.
- **Study notes:** Clean separation of persistent minimize vs temporary peek semantics.

### `sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large localization surface for Task Manager applet (appearance, behavior, context menus, media controls, grouping/sorting).
- **Important symbols/config:** Backend recents/place handling (`backend.cpp`), extensive behavior toggles in `ConfigBehavior.qml`, task/tooltips/context actions.
- **Dependencies/integration:** Integrates with windows, activities/desktops, media controls, places/recent files, panel behavior.
- **Risks:** Very high complexity; many sentence-fragment strings complete larger phrases, so grammar/context errors are likely if changed independently.
- **Study notes:** Strong source for task manager interaction model and accessibility text conventions.

### `sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash applet status and menu actions.
- **Important symbols/config:** Status states (`Emptying`, item count pluralization, `Empty`), menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies/integration:** Main QML applet with trash backend state.
- **Risks:** Plural forms are user-visible and frequent; must remain correct in Hebrew plural categories.
- **Study notes:** Compact file, mostly status/action labels.

### `sources/desktop/plasma-desktop/po/he/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Hebrew strings for Window List applet configuration and empty state.
- **Important symbols/config:** Active-app display modes, open-on-hover delay (`ms` pluralized), window filters and sort modes.
- **Dependencies/integration:** QML config and main window list display.
- **Risks:** Mode constraints (“only icons when panel vertical”, “not applicable on desktop”) are guidance-critical.
- **Study notes:** Useful comparison point with Task Manager filtering/sorting vocabulary.

### `sources/desktop/plasma-desktop/po/he/plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys/shortcuts” runner.
- **Important symbols/config:** Query description using `:q:` placeholder; `%1 - %2` action/app label pattern.
- **Dependencies/integration:** Runner module (`keysrunner.cpp`) consumed by KRunner search interface.
- **Risks:** Query help text should remain concise and accurate to avoid confusing runner discoverability.
- **Study notes:** Small but semantically important command description.

### `sources/desktop/plasma-desktop/po/he/plasma_runner_kwin.po`
- **Purpose:** Hebrew strings for KRunner command that opens KWin debug console.
- **Important symbols/config:** Action title and description in `kwin-runner.cpp`.
- **Dependencies/integration:** KRunner + KWin debugging tooling.
- **Risks:** Metadata appears older/generic (`SOME DESCRIPTIVE TITLE`, empty translator), suggesting maintenance debt.
- **Study notes:** Minimal command runner; easy target for translation metadata cleanup.

### `sources/desktop/plasma-desktop/po/he/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for Plasma Desktop/KWin interactive console runner keywords.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, forms with `:q:` script path), action labels for opening interactive consoles.
- **Dependencies/integration:** KRunner command dispatch to Plasma/KWin console tooling with file-path arguments.
- **Risks:** Keyword strings are functional entry points; translation choices can affect command discoverability and compatibility.
- **Study notes:** Good mapping of command aliases to destination console.

### `sources/desktop/plasma-desktop/po/he/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Core shell localization across activities UI, applet config dialogs, panel settings, widget explorer, lockscreen, edit mode.
- **Important symbols/config:** Very broad symbol set from `contents/...` QML: panel geometry/visibility/opacity/floating, shortcuts, add/remove widgets, lockscreen controls.
- **Dependencies/integration:** Central integration file spanning Plasma shell subsystems (desktop containment, panel management, widgets, lock screen, activities).
- **Risks:** Highest impact file; fragmented sentence pieces, accessibility labels, and mode-dependent text create high regression risk in localization edits.
- **Study notes:** Contains canonical terminology for major Plasma shell operations; useful baseline for consistency across applets.

### `sources/desktop/plasma-desktop/po/he/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox trigger to open panel configuration UI.
- **Important symbols/config:** Accessible name/description around “Configure Panel…”.
- **Dependencies/integration:** `contents/ui/main.qml` in panel toolbox package.
- **Risks:** Tiny file; mostly a11y text quality matters.
- **Study notes:** Complements panel edit/config wording in shell and panel applet files.

### `sources/desktop/plasma-desktop/po/he/plasmaactivitymanager.po`
- **Purpose:** Hebrew strings for activity usage recency model and activity switching actions.
- **Important symbols/config:** Relative-time pluralized labels in `sortedactivitiesmodel.cpp`; switch actions in `switcherbackend.cpp`.
- **Dependencies/integration:** Activity manager model feeds activity UI components and switcher shortcuts.
- **Risks:** Time-relative pluralization is nuanced in Hebrew; errors are visible in activity lists and recency grouping.
- **Study notes:** Good source for consistent “Used X ago” phrasing across activity-related UI.

