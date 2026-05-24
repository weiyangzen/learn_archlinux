# Research: sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012262-2e6ec650774e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/sl/kcm_workspace.po`
- **Purpose:** Slovenian localization for Workspace Behavior KCM (Plasma/scrolling/clicking/drag&drop/touch/tablet mode).
- **Important symbols/config:** `ui/main.qml` strings for behavior toggles; kcfg entries like `singleClick`, `dndBehavior`, `smoothScroll`, `doubleClickInterval`, `tabletMode`, `primarySelection`, `osdEnabled`.
- **Dependencies:** Referenced QML UI + `workspaceoptions_*.kcfg`; KDE i18n plural/context handling.
- **Integration role:** Supplies translated labels/tooltips for system settings and behavior hints shown to users.
- **Risks:** Large settings surface; mistranslation of action semantics (e.g., move/copy modifiers, tablet mode meaning) can cause user misconfiguration.
- **Study notes:** Check consistency of technical terms (`OSD`, `Shift/Ctrl`, “middle-click paste”) and obsolete `#~` history when auditing drift.

### `sources/desktop/plasma-desktop/po/sl/kcmkclock.po`
- **Purpose:** Slovenian strings for Date & Time KCM (time/date/timezone/NTP error paths).
- **Important symbols/config:** UI tab labels from `dateandtime.ui`; runtime errors from `main.cpp` (`Unable to set current time/timezone/NTP settings`), help text from `dtime.cpp`.
- **Dependencies:** Qt UI forms + C++ backend; privileged system time operations reflected in messages.
- **Integration role:** Localizes both normal configuration UI and failure messaging.
- **Risks:** `PO-Revision-Date` (2023) is older than `POT-Creation-Date` (2026), so likely missing newer source strings.
- **Study notes:** Prioritize gap check against POT and verify admin/root wording clarity.

### `sources/desktop/plasma-desktop/po/sl/kcmmouse.po`
- **Purpose:** Slovenian localization for Pointer Device (mouse/trackball) KCM.
- **Important symbols/config:** Backend/load/save errors in `kcm.cpp`; Wayland backend device info error; QML controls for acceleration, scrolling inversion, middle-button emulation, extra button bindings.
- **Dependencies:** Backend selection logic + QML pages (`ui/main.qml`, `ui/bindings.qml`).
- **Integration role:** Bridges low-level input-device state/errors to user-facing configuration text.
- **Risks:** Terminology accuracy is critical (`acceleration`, `latency`, `middle-click emulation`) to avoid behavior confusion.
- **Study notes:** Validate consistency between legacy `#~` terms and active strings to prevent mixed vocabulary.

### `sources/desktop/plasma-desktop/po/sl/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced Plasma QtQuick rendering settings KCM.
- **Important symbols/config:** `SceneGraphBackend` options (`Automatic`, `Open GL`, `Software`, `Vulkan`), `RenderLoop`, `ForceGlCoreProfile`; warning that settings can break desktop.
- **Dependencies:** `kcmqtquicksettingswidget.ui` and QtQuick renderer configuration keys.
- **Integration role:** Makes high-risk rendering controls understandable for Slovenian users.
- **Risks:** `PO-Revision-Date` (2024) < POT (2025); possible incompleteness; mistranslating warning text reduces safety.
- **Study notes:** Ensure backend names remain recognizable technical terms, not over-localized.

### `sources/desktop/plasma-desktop/po/sl/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB attach flow).
- **Important symbols/config:** Protocol-specific instructions, connection failure message, wizard field labels (`Server`, `Port`, `Folder`, encryption, icon creation).
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, wizard page sequencing.
- **Integration role:** Guides user input in multi-protocol remote-folder setup.
- **Risks:** Very old revision (2013) vs POT (2025) suggests stale/missing translations.
- **Study notes:** Verify protocol wording and whether newer workflow elements are untranslated.

### `sources/desktop/plasma-desktop/po/sl/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector app/applet.
- **Important symbols/config:** Search, recents/history clear, skin-tone variants, copy actions, category names from `emojicategory.cpp`.
- **Dependencies:** QML pages (`CategoryPage.qml`, `Emojier.qml`) + app metadata (`emojier.cpp`).
- **Integration role:** Enables fully localized emoji browsing, variant selection, and clipboard feedback.
- **Risks:** Iconographic strings + text pairings (tone labels) must stay semantically aligned.
- **Study notes:** Check category naming consistency with Unicode/KDE taxonomy.

### `sources/desktop/plasma-desktop/po/sl/plasma-desktop-sddm-theme.po`
- **Purpose:** Slovenian localization for Plasma SDDM login theme.
- **Important symbols/config:** Login fields/actions, power actions (`Sleep/Restart/Shut Down`), session/keyboard layout selectors, failure status.
- **Dependencies:** Theme QML (`Main.qml`, `Login.qml`, `KeyboardButton.qml`, `SessionButton.qml`).
- **Integration role:** Provides localized greeter UX at authentication boundary.
- **Risks:** Security/UX sensitivity: incorrect login or keyboard-layout wording can block access.
- **Study notes:** Recheck consistency between `Log in`/`Log In` variants and accessibility contexts.

### `sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view configuration and actions.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), sort/view controls, desktop context actions (`Refresh`, `Empty Trash`, `Show Target`, `Properties`), warnings about too many desktop files.
- **Dependencies:** QML config/views + folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Integration role:** Central translation layer for desktop file view behavior and context menus.
- **Risks:** Broad feature coverage; inconsistent sort/alignment terms can create UI ambiguity.
- **Study notes:** This file is high-value for regression checks after folder-view feature changes.

### `sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel applet edit overlay actions.
- **Important symbols/config:** `Remove`, `Configure…`, `Show Alternatives…`, spacer width/flexible size, accessible panel-edit description.
- **Dependencies:** `ConfigOverlay.qml`, `main.qml`.
- **Integration role:** Supplies edit-mode strings for panel widget manipulation.
- **Risks:** Small file but high interaction frequency; wording affects discoverability.
- **Study notes:** Keep terminology aligned with generic widget explorer/action labels elsewhere.

### `sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout indicator applet settings.
- **Important symbols/config:** Display style group, “No flag available”, layouts config button.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`, keyboard KCM entry point.
- **Integration role:** Localizes layout-indicator presentation choices.
- **Risks:** Short labels must remain compact; ambiguity between “layout” and “style” can confuse.
- **Study notes:** Confirm phrasing consistency with system keyboard settings module.

### `sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker application launcher applet.
- **Important symbols/config:** Favorites actions, activity pinning scope, menu display modes, recent/often-used categories, search scope, dark mode preference.
- **Dependencies:** JS actions (`code/tools.js`) + QML config/representations.
- **Integration role:** Defines launcher customization and navigation terminology.
- **Risks:** Feature overlap with Kickoff can diverge terminology if not synchronized.
- **Study notes:** Compare key labels with Kickoff PO to reduce UX inconsistency across launchers.

### `sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff application launcher.
- **Important symbols/config:** Icon and text label controls, app display format, compact list style, sidebar position, favorites/grid/list modes, power/session button set.
- **Dependencies:** `code/tools.js` + many QML components (`ConfigGeneral`, `Header`, `Footer`, delegates, places page).
- **Integration role:** Provides complete translated surface for modern start-menu workflow.
- **Risks:** High UI complexity and many accessibility strings; stale or inconsistent wording is easy to miss.
- **Study notes:** Validate active vs deprecated (`#~`) strings to track UI evolution.

### `sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet.
- **Important symbols/config:** Appearance config (orientation, custom font, panel icon size), context menu actions (`Configure Input Method`, `Reload Config`, `Exit Input Method`).
- **Dependencies:** QML components under `qml/`.
- **Integration role:** Exposes IM panel configuration and runtime controls in Slovenian.
- **Risks:** IM terminology precision matters for multilingual users.
- **Study notes:** Ensure “input method” terms match conventions used in other KDE localization files.

### `sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Layout and text display options, wrap navigation, current desktop/activity select behavior, context menu for desktop/activity management.
- **Dependencies:** Pager QML config/runtime files.
- **Integration role:** Translates workspace navigation controls and tooltips.
- **Risks:** Dual-mode wording (activity vs virtual desktop) can be mistranslated if context lost.
- **Study notes:** Pay attention to pluralized tooltip lists and contextual labels that switch by mode.

### `sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” applet.
- **Important symbols/config:** Icon mode choice (current/generic activity icon), optional title display, tooltip text.
- **Dependencies:** `qml/ConfigAppearance.qml`, `qml/main.qml`.
- **Integration role:** Minimal UI for exposing activity manager entry point.
- **Risks:** Small scope but activity terminology should match pager/shell files.
- **Study notes:** Cross-check consistency of “activity manager” phrasing system-wide.

### `sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for Show Desktop / Minimize All applet.
- **Important symbols/config:** Toggle actions (`Minimize All Windows`, `Restore Windows`, `Peek at Desktop`), related tooltip subtitles.
- **Dependencies:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`.
- **Integration role:** Localized quick desktop visibility control.
- **Risks:** Action polarity is easy to invert in translation; must clearly distinguish toggle states.
- **Study notes:** Validate tooltip/action pairing for active vs inactive states.

### `sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (appearance, behavior, context menu, media controls).
- **Important symbols/config:** Grouping/sorting/filtering options, click and scroll behavior, activity/desktop pinning/move actions, audio mute controls, tooltip metadata.
- **Dependencies:** `backend.cpp` + extensive QML (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `Task`, `ToolTipInstance`).
- **Integration role:** Major translation surface for window/task interaction.
- **Risks:** Very high complexity; mistakes can alter user understanding of window-management actions.
- **Study notes:** Prioritize terminology normalization (`group`, `pin`, `activity`, `desktop`) and accessibility strings.

### `sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget status and actions.
- **Important symbols/config:** Status states (`Emptying`, item count plural forms, `Empty`), menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** `main.qml`; KDE plural rules.
- **Integration role:** Translates common desktop trash interactions.
- **Risks:** Plural grammar correctness is key for Slovenian item-count status.
- **Study notes:** Check plural forms against runtime counts and older `#~` variant wording.

### `sources/desktop/plasma-desktop/po/sl/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet configuration and list view.
- **Important symbols/config:** Active-app display mode, hover-open delay with ms suffix/plurals, window filters, sorting strategies.
- **Dependencies:** `ConfigGeneral.qml`, `main.qml`.
- **Integration role:** Provides translated controls for alternative task/window switcher UX.
- **Risks:** Mode constraints (vertical panel / desktop placement) must be clearly communicated.
- **Study notes:** Verify consistency with task manager terminology for sorting/filtering terms.

### `sources/desktop/plasma-desktop/po/sl/plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys” runner (shortcut discovery).
- **Important symbols/config:** Usage tip query semantics (`:q:` placeholder), result label pattern `%1 - %2`.
- **Dependencies:** `keysrunner.cpp`; KRunner query/result formatting.
- **Integration role:** Enables localized shortcut search guidance in runner.
- **Risks:** Query-help wording must stay compact and accurate.
- **Study notes:** Ensure placeholder semantics remain understandable in Slovenian.

### `sources/desktop/plasma-desktop/po/sl/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner command opening KWin debug console.
- **Important symbols/config:** Action label and description text from `kwin-runner.cpp`.
- **Dependencies:** KRunner + KWin integration point.
- **Integration role:** Localizes developer/diagnostic runner action.
- **Risks:** Very old translation revision (2016) vs newer POT indicates potential staleness.
- **Study notes:** Confirm terminology for “debug console” aligns with current KWin UI.

### `sources/desktop/plasma-desktop/po/sl/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for runner keywords/actions opening Plasma/KWin interactive consoles.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, variants with `:q:`), action descriptions.
- **Dependencies:** `plasma-desktop-runner.cpp`; KRunner keyword matching.
- **Integration role:** Provides localized command discoverability for script-console workflows.
- **Risks:** Old revision (2013) likely lags current source strings/keyword expectations.
- **Study notes:** Re-validate keyword strategy; some keywords may intentionally stay English for command usability.

### `sources/desktop/plasma-desktop/po/sl/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Core Slovenian localization for Plasma desktop shell UI, edit mode, widget explorer, lock screen, activity manager, panel settings.
- **Important symbols/config:** Extensive QML coverage: applet config dialogs, panel position/visibility/opacity/floating, widget install/uninstall, lock-screen controls/messages, containment actions.
- **Dependencies:** Broad shell QML tree + plugin metadata/contexts.
- **Integration role:** Primary language layer for desktop shell interaction and configuration.
- **Risks:** Largest/highest-impact file; inconsistent terms here propagate across shell UX; many accessibility strings increase regression risk.
- **Study notes:** Treat as anchor glossary source for other Plasma PO files.

### `sources/desktop/plasma-desktop/po/sl/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry action.
- **Important symbols/config:** Accessible name/description for “Configure Panel…”.
- **Dependencies:** `contents/ui/main.qml`.
- **Integration role:** Localized gateway into panel configuration.
- **Risks:** Minimal scope; mismatch with main panel config wording can feel inconsistent.
- **Study notes:** Keep exact phrase parity with panel/shell configuration entry points.

### `sources/desktop/plasma-desktop/po/sl/plasmaactivitymanager.po`
- **Purpose:** Localization for activity manager backend time-relative labels and switch actions.
- **Important symbols/config:** Relative “used X ago” strings with pluralization (months/days/hours/minutes), cycle actions (`Walk through activities`).
- **Dependencies:** `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`; plural handling.
- **Integration role:** Provides human-readable recency metadata for activity lists/switchers.
- **Risks:** Relative-time grammar is easy to break; old PO revision (2023) vs POT (2025) may miss updates.
- **Study notes:** Validate plural categories carefully against Slovenian rules and runtime formatting.

