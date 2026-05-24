# Research: sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-011941-986b70893b35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/ar/kcm_touchpad.po`
- Purpose: Arabic localization for Touchpad KCM (device errors, controls, gestures, scrolling, tapping).
- Important symbols/configuration: Strong use of `msgctxt`; placeholders like `%1`; Arabic plurals (`nplurals=6`); many obsolete `#~` legacy strings.
- Dependencies/integration: References `kcm.cpp`, X11/Wayland backends, and `ui/main.qml`; used by KDE i18n lookup at runtime.
- Risks: Technical strings about click semantics/latency can mistranslate behavior; old obsolete translations may hide terminology drift.
- Study notes: Compare active vs `#~` blocks to track feature migration from older Synaptics-era UI to newer libinput-style UI.

### FILE: `sources/desktop/plasma-desktop/po/ar/kcm_touchscreen.po`
- Purpose: Arabic strings for Touchscreen KCM (device selection, enable toggle, target display mapping).
- Important symbols/configuration: Format string `%1 - (%2,%3 %4×%5)` requires strict placeholder order.
- Dependencies/integration: `kcmtouchscreen.cpp` and `ui/main.qml`.
- Risks: Mapping text (“Target display”) is user-critical; any ambiguity can misconfigure input/display pairing.
- Study notes: Small catalog, good candidate for quick terminology consistency checks with touchpad/tablet mode strings.

### FILE: `sources/desktop/plasma-desktop/po/ar/kcm_workspace.po`
- Purpose: Arabic localization for general workspace behavior KCM (click policy, scrolling, drag/drop, tablet mode, middle-click paste).
- Important symbols/configuration: Includes `.kcfg`-derived labels for `kdeglobals`, `kwin`, and plasma settings; pluralized `ms`.
- Dependencies/integration: `ui/main.qml` plus KConfig-backed options (`workspaceoptions_*.kcfg`).
- Risks: Contains settings requiring restart and Wayland-specific primary selection behavior; mistranslation can mislead about scope/effect.
- Study notes: Verify consistency between UI text and `.kcfg` labels/tooltips since both appear in same catalog.

### FILE: `sources/desktop/plasma-desktop/po/ar/kcmkclock.po`
- Purpose: Arabic strings for Date & Time KCM.
- Important symbols/configuration: Mix of UI (`dateandtime.ui`) and C++ help/error messages; privilege/root-related explanatory text.
- Dependencies/integration: `dtime.cpp`, `main.cpp`, Qt UI forms.
- Risks: `PO-Revision-Date` (2024) is older than `POT-Creation-Date` (2026-05-18), so new English strings may be untranslated/fallback.
- Study notes: Recheck auth/error messaging accuracy (“Unable to set timezone/NTP settings”) because these are high-impact user actions.

### FILE: `sources/desktop/plasma-desktop/po/ar/kcmmouse.po`
- Purpose: Arabic localization for Mouse KCM (pointer behavior and extra button bindings).
- Important symbols/configuration: Backend failure messages, binding workflow strings, acceleration/scrolling controls.
- Dependencies/integration: `kcm.cpp`, Wayland backend (`kwin_wl_backend.cpp`), `ui/main.qml`, `ui/bindings.qml`.
- Risks: Similar wording to touchpad module can cause cross-device terminology confusion if inconsistent.
- Study notes: Align “middle-click emulation” and acceleration phrasing with touchpad translations for coherent input UX.

### FILE: `sources/desktop/plasma-desktop/po/ar/kcmqtquicksettings.po`
- Purpose: Arabic localization for low-level Plasma QtQuick rendering settings KCM.
- Important symbols/configuration: Backend options (`Automatic`, `OpenGL`, `Software`, `Vulkan`), render loop modes, force core profile.
- Dependencies/integration: `kcmqtquicksettingswidget.ui`.
- Risks: Warning text indicates settings can break desktop; mistranslation increases misconfiguration risk.
- Study notes: `PO-Revision-Date` (2024) vs POT 2025 suggests possible drift; validate any newly added backend names/options.

### FILE: `sources/desktop/plasma-desktop/po/ar/knetattach.po`
- Purpose: Arabic localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB).
- Important symbols/configuration: Wizard page labels, protocol-specific guidance, save/connect actions.
- Dependencies/integration: `knetattach.cpp`, `knetattach.ui`, `main.cpp`.
- Risks: Very stale (`PO-Revision-Date` 2012 vs POT 2025); high chance of missing/old terminology.
- Study notes: Prioritize refresh; network setup text must be precise for server/user/port/path fields.

### FILE: `sources/desktop/plasma-desktop/po/ar/org.kde.plasma.emojier.po`
- Purpose: Arabic localization for Emoji Selector app/applet.
- Important symbols/configuration: Skin tone variants, history actions, copy actions, category names, `%1` interpolation.
- Dependencies/integration: `app/emojier.cpp`, QML pages, `emojicategory.cpp`.
- Risks: Mixed emoji + text labels require UI width-aware phrasing; skin-tone variant wording should stay culturally neutral and consistent.
- Study notes: Good modern catalog (2026 revision); mostly active and current terminology.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma-desktop-sddm-theme.po`
- Purpose: Arabic strings for Plasma SDDM login theme.
- Important symbols/configuration: Authentication placeholders, session/power actions, caps lock warning, virtual keyboard.
- Dependencies/integration: Theme QML files (`Main.qml`, `Login.qml`, etc.).
- Risks: Login-screen clarity is critical; ambiguity in “Other…”/session/power actions impacts accessibility and recovery.
- Study notes: Check consistency with session/power wording used in Kickoff/Kicker.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.desktopcontainment.po`
- Purpose: Arabic localization for desktop containment/folder view applet and config UI.
- Important symbols/configuration: Sorting, arrangement, previews, location modes, context-menu actions from folder model.
- Dependencies/integration: QML config/ui and C++ folder plugin (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- Risks: Very broad surface area; mistranslation can affect file operations (trash, restore, show target).
- Study notes: Large obsolete block indicates long feature evolution; focus on active strings tied to file management actions.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.panel.po`
- Purpose: Arabic strings for panel applet edit overlay.
- Important symbols/configuration: Widget remove/configure/alternatives, spacer width/flexible size, panel edit entry.
- Dependencies/integration: `ConfigOverlay.qml`, `main.qml`.
- Risks: Short catalog but high visibility in panel editing flow; action labels must be unambiguous.
- Study notes: Ensure punctuation style matches other applet config dialogs.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.plasma.keyboardlayout.po`
- Purpose: Arabic localization for keyboard layout indicator applet configuration.
- Important symbols/configuration: Display style, “No flag available”, layouts button.
- Dependencies/integration: `qml/config*.qml`, links to keyboard KCM via “Configure…”.
- Risks: Includes obsolete fuzzy history; keep active “label vs flag” semantics clear for accessibility.
- Study notes: Small file; easy to keep synchronized with upstream UI tweaks.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.plasma.kicker.po`
- Purpose: Arabic strings for Kicker launcher applet (classic menu/dashboard style).
- Important symbols/configuration: Favorites actions, category visibility, search behavior, dark-mode preference, new-app badges.
- Dependencies/integration: QML representations and shared `code/tools.js`.
- Risks: Overlap with Kickoff vocabulary can diverge; keep “recent/often used” terms stable across launchers.
- Study notes: Recent revision (2026) suggests active maintenance; compare with kickoff for consistency gaps.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.plasma.kickoff.po`
- Purpose: Arabic localization for Kickoff application launcher.
- Important symbols/configuration: Icon/text label config, category/sidebar behavior, favorites/app grids/lists, leave/power/session controls.
- Dependencies/integration: Extensive QML set (`ConfigGeneral.qml`, delegates, header/footer, places page).
- Risks: Dense configuration language; directional terms (left/right) and hover behavior must remain precise.
- Study notes: Verify consistency with SDDM and workspace wording for power/session actions.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.plasma.kimpanel.po`
- Purpose: Arabic localization for input method panel applet.
- Important symbols/configuration: IM list orientation, custom font selection, panel icon sizing, context menu controls.
- Dependencies/integration: QML config and menus.
- Risks: “Hide %1” and runtime IM names rely on placeholder correctness; font info `%1 %2 pt` must remain intact.
- Study notes: Contains old unrelated obsolete strings, but active set is compact and focused.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.plasma.pager.po`
- Purpose: Arabic strings for virtual desktop/activity pager applet.
- Important symbols/configuration: Layout/text display modes, current desktop/activity selection behavior, overflow plural tooltips.
- Dependencies/integration: QML config and runtime pager UI; integrates with activity manager and virtual desktop management.
- Risks: Complex pluralization and “activity vs desktop” context can confuse if wording is not strict.
- Study notes: Validate tooltip plural forms because they expose many count-based branches.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.plasma.showActivityManager.po`
- Purpose: Arabic localization for “Show Activity Manager” applet.
- Important symbols/configuration: Generic/current icon choice, optional title display, activity tooltip.
- Dependencies/integration: QML config and launcher action.
- Risks: Small file, but activity terminology must match pager/task manager activity wording.
- Study notes: Straightforward; good anchor glossary for “activity” strings.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.plasma.showdesktop.po`
- Purpose: Arabic strings for Show Desktop applet (minimize-all and peek behaviors).
- Important symbols/configuration: Two controller modes (`MinimizeAllController`, `PeekController`) with action+tooltip pairs.
- Dependencies/integration: QML controller files and applet main UI.
- Risks: Semantic distinction between temporary peek and full minimize/restore must stay clear.
- Study notes: Accessibility label for active indicator is present; check for natural phrasing in screen readers.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.plasma.taskmanager.po`
- Purpose: Arabic localization for task manager applet (appearance, grouping, behavior, context menus, media controls).
- Important symbols/configuration: Very large option surface; many `%1` placeholders, plurals, and action menus.
- Dependencies/integration: Backend C++ (`backend.cpp`) + many QML files (`ConfigAppearance`, `ConfigBehavior`, tooltips, context menu).
- Risks: High regression risk due breadth; subtle behavior labels (grouping/sorting/filtering) can mislead users if imprecise.
- Study notes: Treat as key glossary source for window-management verbs used across plasma applets.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.plasma.trash.po`
- Purpose: Arabic localization for Trash applet.
- Important symbols/configuration: Item count plurals, emptying status, open/empty/settings actions.
- Dependencies/integration: `main.qml`.
- Risks: `PO-Revision-Date` (2025-05) older than POT (2025-11) indicates possible untranslated additions.
- Study notes: Verb/noun distinction for “Empty” is historically tricky; ensure context-specific translation stays correct.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_applet_org.kde.plasma.windowlist.po`
- Purpose: Arabic localization for Window List applet.
- Important symbols/configuration: Active app display mode, hover-open delay with `ms` plural, filtering/sorting criteria.
- Dependencies/integration: `ConfigGeneral.qml`, `main.qml`.
- Risks: Vertical panel constraints and desktop widget caveats are important usability notes; mistranslation can confuse supported modes.
- Study notes: Keep filtering/sorting terminology aligned with task manager and pager.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_runner_keys.po`
- Purpose: Arabic strings for KRunner “keys” runner (shortcut search).
- Important symbols/configuration: Usage tip with `:q:` token; `%1 - %2` label format.
- Dependencies/integration: `keysrunner.cpp`.
- Risks: Runner query syntax (`:q:`) must remain literal; translation should not alter token semantics.
- Study notes: Very small, low maintenance, but query help text is functionally important.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_runner_kwin.po`
- Purpose: Arabic localization for KRunner action to open KWin debug console.
- Important symbols/configuration: Two short command/description strings.
- Dependencies/integration: `kwin-runner.cpp`.
- Risks: Stale (`PO-Revision-Date` 2017 vs POT 2025); likely missing newer strings if added upstream.
- Study notes: Candidate for modernization of terminology around “debug console”.

### FILE: `sources/desktop/plasma-desktop/po/ar/plasma_runner_plasma-desktop.po`
- Purpose: Arabic strings for Plasma desktop runner keywords (`desktop console`, `wm console`).
- Important symbols/configuration: KRunner keywords and `:q:` variants; descriptions for opening interactive consoles with script path.
- Dependencies/integration: `plasma-desktop-runner.cpp`.
- Risks: Old revision (2021 vs POT 2025) and keyword translations can affect discoverability/usability of runner commands.
- Study notes: Validate whether translated keywords should remain English for command predictability in Arabic locale.

