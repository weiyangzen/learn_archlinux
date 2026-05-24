# Research: sources/desktop/plasma-desktop/po/az/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-011947-be04cdb7744b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `kcm_workspace.po`
- **Purpose:** Azerbaijani localization for Workspace Behavior KCM (`kcm_workspace`), covering Plasma UI behavior (tooltips, OSDs, scrolling, click mode, drag/drop, tablet mode).
- **Key symbols/config:** Strings map to `ui/main.qml` plus KConfig-backed entries in `workspaceoptions_kdeglobalssettings.kcfg`, `workspaceoptions_kwinsettings.kcfg`, and `workspaceoptions_plasmasettings.kcfg` (e.g., `singleClick`, `smoothScroll`, `doubleClickInterval`, `tabletMode`, `primarySelection`, `osdEnabled`).
- **Dependencies/integration:** Consumed by KDE i18n at runtime in System Settings and related Plasma behavior surfaces; tightly coupled to exact `msgctxt` semantics for split-sentence UI.
- **Risks:** Many entries are `fuzzy`/empty `msgstr`, so partial fallback to English is likely; PO revision date (2023) lags POT (2026), suggesting untranslated new features.
- **Study notes:** Track wording consistency for “Tablet Mode” migration (older “Touch Mode” strings remain in obsolete block); verify plural `%1 ms` handling.

## `kcmkclock.po`
- **Purpose:** Azerbaijani localization for Date & Time KCM (`kcmkclock`).
- **Key symbols/config:** UI from `dateandtime.ui`; operational/error messages in `dtime.cpp` and `main.cpp` (“Unable to set timezone/NTP/current time”).
- **Dependencies/integration:** Used by privileged date/time setting workflow; interacts with authentication/polkit paths surfaced through error strings.
- **Risks:** Old translation revision (2022) vs POT 2026; terminology may drift from current UI text and privilege model.
- **Study notes:** Check admin/root wording and NTP-related phrasing for modern timesync stack changes.

## `kcmmouse.po`
- **Purpose:** Azerbaijani localization for Mouse/Pointer KCM on modern backends.
- **Key symbols/config:** Backend and error strings in `kcm.cpp`, `kwin_wl_backend.cpp`; UI strings in `ui/main.qml` and `ui/bindings.qml` for acceleration, scrolling, handedness, extra buttons.
- **Dependencies/integration:** Bridges KCM frontend to device backend (notably Wayland/KWin path), including dynamic device connect/disconnect flows.
- **Risks:** Several `fuzzy` entries and blank translations; stale PO date (2022) may miss newer options (“Enable pointer acceleration”, middle-button drag scroll caveats).
- **Study notes:** Validate terminology consistency for “pointer” vs “cursor”; extra-button binding prompts require high clarity.

## `kcmqtquicksettings.po`
- **Purpose:** Localization for Plasma QtQuick rendering settings KCM.
- **Key symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; warning banner about desktop breakage risk.
- **Dependencies/integration:** Maps directly to low-level QtQuick rendering behavior used by Plasma shell.
- **Risks:** Safety warning must remain precise; mistranslation can encourage unsafe changes.
- **Study notes:** Confirm backend labels (“Open GL”, “Software”, “Vulkan”) and “Automatic” semantics stay consistent with upstream.

## `knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (`knetattach`) for WebDAV/SSH/FTP/SMB mounts.
- **Key symbols/config:** Protocol-specific setup instructions (`knetattach.cpp`), connection actions (“Save & Connect”), and wizard fields (`knetattach.ui`).
- **Dependencies/integration:** Integrated with KDE network places/workflow; strings shape first-time remote-folder UX.
- **Risks:** Security-critical phrasing around encryption/use of credentials can confuse users if imprecise.
- **Study notes:** Re-check protocol naming consistency (“Secure shell”, “WebFolder”, “Windows network drive”).

## `org.kde.plasma.emojier.po`
- **Purpose:** Localization for Plasma Emoji Selector app.
- **Key symbols/config:** Search/history actions, skin-tone/variant selectors, copy actions, category names (`emojicategory.cpp`), and notification feedback.
- **Dependencies/integration:** Used in standalone selector UI and clipboard workflow.
- **Risks:** Many newer strings still untranslated; mixed localized/non-localized emoji tone labels can create UX inconsistency.
- **Study notes:** Ensure accessibility contexts (`@action`, `@label`, `@title`) stay distinct; check “No recent emojis” vs “No matching emoji found” placeholders.

## `plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for Desktop containment (Folder View-style desktop) configuration and context menus.
- **Key symbols/config:** `ConfigLocation.qml`, `ConfigIcons.qml`, `ConfigFilter.qml`, folder model/context menu actions (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Dependencies/integration:** Core desktop surface integration: icon arrangement, sorting, previews, trash/link actions, and desktop interaction model.
- **Risks:** High string volume + many fuzzy entries; partial translation likely in frequently used desktop menus.
- **Study notes:** Pay attention to action-context distinctions (menu item vs tooltip vs checkbox labels) and link/trash safety messages.

## `plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel containment-specific edit overlay actions.
- **Key symbols/config:** Widget actions (`Remove`, `Configure`, `Show Alternatives`), spacer width/flexible sizing, panel edit mode affordances.
- **Dependencies/integration:** Appears in panel edit overlay and widget management on panels.
- **Risks:** Small file but high-visibility actions; mistranslations directly affect edit-mode usability.
- **Study notes:** Keep concise imperative style for destructive actions.

## `plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout applet configuration UI.
- **Key symbols/config:** Display style options, “No flag available”, shortcut to `kcm_keyboard` configuration.
- **Dependencies/integration:** Works with system keyboard layout configuration and panel indicator rendering.
- **Risks:** Old translation date; fuzzy entries on core labels may degrade settings discoverability.
- **Study notes:** Ensure “Layouts” and “Display style” wording aligns with keyboard KCM vocabulary.

## `plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Application Menu (Kicker) applet.
- **Key symbols/config:** Favorites/activity actions (`code/tools.js`), category visibility, sorting, search expansion, dark-mode preference, “New!” app badges.
- **Dependencies/integration:** Integrates app launcher UI, activity system, KMenuEdit entry point, and recent/often-used models.
- **Risks:** Frequent UX text + mixed fuzzy/new strings; badge/accessibility strings must remain short and precise.
- **Study notes:** Check consistency with Kickoff equivalents to avoid divergent launcher terminology.

## `plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher applet.
- **Key symbols/config:** Icon/label customization, sidebar position, favorites/apps display mode, leave/session buttons, search plugin config, “newly-installed” badges.
- **Dependencies/integration:** Connects to launcher model, search plugins, power/session actions, and KMenuEdit.
- **Risks:** Large option surface; mistranslating radio-group sentence fragments can produce ungrammatical UI.
- **Study notes:** Verify paired sentence-part contexts (`Part of a sentence...`) and accessibility text for icon-only controls.

## `plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for Input Method panel applet.
- **Key symbols/config:** IM list orientation, custom font chooser, panel icon sizing, context menu actions (show/hide/config/reload/exit IM).
- **Dependencies/integration:** Tied to IM framework runtime and panel widget presentation.
- **Risks:** Older revision (2021) vs 2026 POT; likely incomplete for current context labels.
- **Study notes:** Confirm translation accuracy for command-like IM actions to avoid accidental destructive use.

## `plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity Pager applet.
- **Key symbols/config:** Layout/text display modes, current desktop/activity click behavior, overflow tooltips, context-menu actions for desktop/activity management.
- **Dependencies/integration:** Uses virtual desktop and activities subsystems; appears in panel pager UI.
- **Risks:** Fuzzy entries in core labels may reduce clarity of desktop/activity distinctions.
- **Study notes:** Ensure “desktop” vs “activity” terms remain consistently separated throughout paired strings.

## `plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” applet.
- **Key symbols/config:** Appearance config (current vs generic icon, title visibility), tooltip text, open manager action, configure activities action.
- **Dependencies/integration:** Thin wrapper over activity manager invocation and current-activity status display.
- **Risks:** Small file, but tooltip/context accuracy is important for discoverability.
- **Study notes:** Keep concise phrasing; avoid ambiguity between “activity icon” and “activity name.”

## `plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for Show Desktop/Minimize All applet behaviors.
- **Key symbols/config:** Dual controller modes (`MinimizeAllController.qml`, `PeekController.qml`), action/tooltip states for restore/minimize/peek.
- **Dependencies/integration:** Interacts with window manager behavior and panel active indicators.
- **Risks:** If state labels are unclear, toggle behavior becomes confusing (“Peek” vs “Minimize All”).
- **Study notes:** Validate active-indicator accessibility label, currently appears newly added and possibly awkward.

## `plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (tasks, grouping, previews, context menus, media controls).
- **Key symbols/config:** Extensive behavior and appearance controls in `ConfigAppearance.qml`/`ConfigBehavior.qml`; task/menu operations in `ContextMenu.qml`; audio integration (`AudioStream.qml`, tooltip volume controls).
- **Dependencies/integration:** Deep integration with windows model, activities/desktops, media sessions, launchers, and panel behavior.
- **Risks:** Very large, many fuzzy entries, plus sentence-fragment contexts; high chance of inconsistent or broken phrasing in settings.
- **Study notes:** Prioritize review of new controls (scroll behavior modes, multi-row/column logic, screencast/titlebar actions).

## `plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget status and actions.
- **Key symbols/config:** Status states (“Emptying…”, item counts, empty), context menu actions (Open, Empty, Trash Settings).
- **Dependencies/integration:** Hooks into trash backend state and panel/desktop widget display.
- **Risks:** Old translation date; count/plural output and status tone need correctness.
- **Study notes:** Confirm singular/plural handling and “emptying” progressive state wording.

## `plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet configuration and empty-state UI.
- **Key symbols/config:** Active-app display mode, hover-open delay, filters (desktop/activity/screen/minimized), sort modes, placeholder text.
- **Dependencies/integration:** Tied to current window model and panel orientation constraints.
- **Risks:** Many new strings untranslated; vertical-panel applicability hints are important and easy to mistranslate.
- **Study notes:** Check listbox option clarity, especially multiple sort modes with similar wording.

## `plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner action opening KWin debug console.
- **Key symbols/config:** Trigger action text and description in `kwin-runner.cpp`.
- **Dependencies/integration:** Exposed via KRunner plugin infrastructure.
- **Risks:** Minimal file; accuracy matters because it targets debugging tooling.
- **Study notes:** Keep “debug console” terminology consistent with other runner files.

## `plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for KRunner commands that open Plasma/KWin interactive consoles (optionally with script path).
- **Key symbols/config:** Keywords (`desktop console`, `wm console`, variants with `:q:`), action descriptions, open-console actions.
- **Dependencies/integration:** KRunner keyword matching and script-path handoff to interactive consoles.
- **Risks:** Command keywords are functional interfaces; mistranslation may break discoverability or expected invocation.
- **Study notes:** Verify whether keywords should remain untranslated aliases for compatibility.

## `plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major shell-level localization for Plasma desktop, panel settings, widget explorer, lock screen, activity manager, and configuration dialogs.
- **Key symbols/config:** Broad QML surface including `PanelConfiguration.qml`, `WidgetExplorer.qml`, `AppletConfiguration.qml`, lock screen files, activity UI, edit mode controls.
- **Dependencies/integration:** Central integration layer across shell UX, plugins, panels, applets, activities, lockscreen auth/media, and accessibility metadata.
- **Risks:** Huge scope + many fuzzy/untranslated additions + old PO revision (2023) vs POT 2026; high probability of mixed-language UI in critical shell paths.
- **Study notes:** Prioritize review of newly introduced accessibility strings, panel sizing/floating semantics, lockscreen actions, and widget uninstall flows.

## `plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry point (“Configure Panel…”).
- **Key symbols/config:** Accessible name/description for opening panel configuration UI.
- **Dependencies/integration:** Appears in panel toolbox controls and accessibility tree.
- **Risks:** Small but UX-critical entry label; accessibility wording must be exact.
- **Study notes:** Keep terminology aligned with `Panel Settings` strings in shell PO.

## `plasmaactivitymanager.po`
- **Purpose:** Localization for activity recency labeling and activity switcher actions.
- **Key symbols/config:** Time-relative usage strings in `sortedactivitiesmodel.cpp`; switch actions in `switcherbackend.cpp`.
- **Dependencies/integration:** Used by activity manager models and activity switch UI/shortcuts.
- **Risks:** Relative-time pluralization must be grammatically correct; stale translation can cause awkward recency phrasing.
- **Study notes:** Validate plural forms for month/day/hour/minute and consistency with broader Plasma time-relative phrasing.

