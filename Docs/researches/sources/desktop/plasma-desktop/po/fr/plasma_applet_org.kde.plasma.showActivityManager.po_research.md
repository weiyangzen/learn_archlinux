# Research: sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012055-0a54c1d586cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/fr/kcm_touchpad.po`
- **Purpose:** French localization for the Touchpad KCM (settings module) across backend errors and QML UI labels/tooltips.
- **Important symbols/config:** Backend failure strings (`kwin_wayland`, `x11`), device hotplug/disconnect messages, many `msgctxt` accessibility/UI-context hints, and a large `#~` obsolete history block.
- **Dependencies:** C++ backend files (`kcm.cpp`, backend implementations) and `ui/main.qml`; KDE i18n tooling (`kde-format`, PO metadata).
- **Integration role:** Supplies runtime French text for touchpad configuration in System Settings.
- **Risks:** Very large obsolete block can hide drift; some French grammar/article issues in current strings may reduce UX quality.
- **Study notes:** Prioritize active (non-`#~`) entries; obsolete content documents feature evolution (synaptics-era options, old gestures).

## `sources/desktop/plasma-desktop/po/fr/kcm_touchscreen.po`
- **Purpose:** French localization for touchscreen KCM.
- **Important symbols/config:** Device state placeholders, target display labels, auto mode string formatting (`%1 - (%2,%3 %4×%5)`).
- **Dependencies:** `kcmtouchscreen.cpp`, `ui/main.qml`.
- **Integration role:** Text for touchscreen device enablement and display mapping UI.
- **Risks:** Format placeholders must stay exact; spacing/punctuation consistency around coordinates matters.
- **Study notes:** Small, focused catalog; easy candidate for consistency checks with touchpad/mouse device wording.

## `sources/desktop/plasma-desktop/po/fr/kcm_workspace.po`
- **Purpose:** French localization for Workspace behavior KCM (clicking, scrolling, tablet mode, Plasma tips/OSD).
- **Important symbols/config:** Strings tied to `.kcfg` entries (`singleClick`, `dndBehavior`, `smoothScroll`, `tabletMode`, `primarySelection`, OSD flags), restart-required notice for middle-click paste.
- **Dependencies:** `ui/main.qml`, `workspaceoptions_*.kcfg`.
- **Integration role:** Bridges persistent settings schema and user-facing controls.
- **Risks:** High impact mistranslations can invert behavior understanding (single/double click, drag-and-drop semantics).
- **Study notes:** Review KUIT shortcut markup correctness in drag-and-drop help text.

## `sources/desktop/plasma-desktop/po/fr/kcmkclock.po`
- **Purpose:** French localization for Date/Time KCM.
- **Important symbols/config:** NTP/timezone error strings, privilege explanation HTML, UI tab labels from `.ui`.
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`.
- **Integration role:** User-visible feedback for system clock/timezone operations and permission failures.
- **Risks:** `PO-Revision-Date` appears older than POT updates; untranslated/new strings likely.
- **Study notes:** Security/admin wording is important; keep root/admin distinction clear.

## `sources/desktop/plasma-desktop/po/fr/kcmmouse.po`
- **Purpose:** French localization for mouse/pointing-device KCM.
- **Important symbols/config:** Backend selection/load/save error states, extra-button binding workflow strings, pointer/scrolling controls.
- **Dependencies:** `kcm.cpp`, Wayland backend, `ui/main.qml`, `ui/bindings.qml`.
- **Integration role:** Localizes both basic pointer settings and advanced mouse-button-to-key binding UI.
- **Risks:** Ambiguous “device/dispositif/périphérique” terminology can confuse users across modules.
- **Study notes:** Compare terminology with touchpad KCM to reduce cross-module inconsistency.

## `sources/desktop/plasma-desktop/po/fr/kcmqtquicksettings.po`
- **Purpose:** French localization for Plasma QtQuick rendering settings KCM.
- **Important symbols/config:** Backend options (`Automatic`, `Open GL`, `Software`, `Vulkan`), render loop modes, “Force GL Core Profile” warning context.
- **Dependencies:** `kcmqtquicksettingswidget.ui`.
- **Integration role:** Exposes low-level rendering toggles that affect Plasma stability/performance.
- **Risks:** Warning text is critical; mistranslation can lead to unsafe user changes.
- **Study notes:** Keep terminology aligned with Qt/graphics docs (render backend vs render loop).

## `sources/desktop/plasma-desktop/po/fr/knetattach.po`
- **Purpose:** French localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** Protocol-specific instruction templates, connect/save actions, wizard page labels/fields.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`.
- **Integration role:** Guides creation of remote-folder entries and connection attempts.
- **Risks:** Protocol names and parameter instructions must remain precise; user setup errors are likely otherwise.
- **Study notes:** Good source for protocol vocabulary normalization across KDE network UIs.

## `sources/desktop/plasma-desktop/po/fr/org.kde.plasma.emojier.po`
- **Purpose:** French localization for Emoji Selector applet/app.
- **Important symbols/config:** Category names, skin-tone variant menu, copy actions, “Recent/All”, search and empty states.
- **Dependencies:** `app/emojier.cpp`, QML pages, `emojicategory.cpp`.
- **Integration role:** Supports emoji browsing/searching and clipboard actions.
- **Risks:** Some category translations are semantically odd (e.g., “Places” rendered as “emplacements/étiquettes”).
- **Study notes:** Check taxonomy against Unicode CLDR naming for French consistency.

## `sources/desktop/plasma-desktop/po/fr/plasma-desktop-sddm-theme.po`
- **Purpose:** French localization for Plasma SDDM login theme.
- **Important symbols/config:** Login fields/actions, power actions, keyboard/session chooser labels, caps-lock and login-failed status.
- **Dependencies:** Theme QML files (`Main.qml`, `Login.qml`, buttons).
- **Integration role:** User-facing text at display-manager login stage.
- **Risks:** Accessibility labels and authentication errors are high-visibility; mistranslation harms first-login UX.
- **Study notes:** Keep action wording short for constrained login UI layouts.

## `sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** French localization for Desktop containment/folder view applet configuration and file actions.
- **Important symbols/config:** Config pages (Location/Icons/Filter), folder view sorting/arrangement options, context menu actions, performance warning for too many desktop items.
- **Dependencies:** Many QML config files plus C++ folder plugin (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Integration role:** Central text layer for desktop icon view behavior and file management actions.
- **Risks:** Large surface area; inconsistent terms across QML/C++ strings can fragment UX.
- **Study notes:** Cross-check duplicated sort/alignment strings appearing in both config UI and context menus.

## `sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.panel.po`
- **Purpose:** French localization for panel containment editing overlay.
- **Important symbols/config:** Widget actions (remove/configure/alternatives), spacer width/flexible size, “Add Widgets” and panel config entrypoint.
- **Dependencies:** `ConfigOverlay.qml`, `main.qml`.
- **Integration role:** Text in panel edit mode interactions.
- **Risks:** Short labels must remain clear under icon-only or constrained panel UI.
- **Study notes:** Small file; easy to keep aligned with desktop containment wording for common actions.

## `sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** French localization for keyboard layout applet config.
- **Important symbols/config:** Display style selection, fallback “No flag available”, link to keyboard KCM.
- **Dependencies:** `qml/config*.qml`.
- **Integration role:** User choice for panel indicator style and quick entry to layout settings.
- **Risks:** “flag/label” translation ambiguity may confuse (political flag vs textual code).
- **Study notes:** Keep “layout/disposition” consistent with global keyboard settings module.

## `sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** French localization for Kicker app launcher widget.
- **Important symbols/config:** Favorites actions, activity scope actions, rich config options (sorting, categories, search extension, dark-mode preference), newly-installed badges.
- **Dependencies:** JS helper (`code/tools.js`), multiple QML views/config files.
- **Integration role:** Menu applet behavior and discoverability cues in app launcher.
- **Risks:** Many behavioral toggles; miswording can misconfigure search/privacy expectations.
- **Study notes:** Compare with Kickoff translations to avoid divergent wording for same concepts.

## `sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** French localization for Kickoff application launcher.
- **Important symbols/config:** Icon/label customization, sidebar behavior/layout, favorites/apps display modes, power/session button grouping, plugin configuration action.
- **Dependencies:** JS tools + many QML components (`ConfigGeneral`, delegates, footer/header/pages).
- **Integration role:** Main launcher UX text for navigation and settings.
- **Risks:** Dense configuration text with conditional UI states (vertical panel, touch mode) can be mistranslated.
- **Study notes:** Presence of many obsolete strings indicates iterative UX redesign; focus on active options only.

## `sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** French localization for Input Method Panel applet.
- **Important symbols/config:** IM list orientation, custom font selection, panel icon sizing modes, context menu actions (reload/exit/configure IM).
- **Dependencies:** QML files for appearance/config/context menu.
- **Integration role:** Supports multilingual input method UX and panel integration.
- **Risks:** Technical IM terminology must stay consistent with fcitx/ibus ecosystem language.
- **Study notes:** Verify “Scale with panel width/height” terms for clarity in vertical/horizontal panels.

## `sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** French localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Layout and text display modes, navigation wrap, actions for desktop/activity management, tooltip summaries of window counts.
- **Dependencies:** `qml/configGeneral.qml`, `qml/main.qml`.
- **Integration role:** Controls and labels for workspace switching surface.
- **Risks:** Activity vs virtual desktop terminology must be unambiguous.
- **Study notes:** Pluralized tooltip strings are key for accessibility and should be grammar-checked.

## `sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** French localization for activity manager launcher applet.
- **Important symbols/config:** Icon mode (current vs generic), title visibility, tooltip/help text.
- **Dependencies:** `qml/config.qml`, `qml/ConfigAppearance.qml`, `qml/main.qml`.
- **Integration role:** Entrypoint applet for activities with lightweight appearance options.
- **Risks:** Small file but high semantic dependence on “activity” concept.
- **Study notes:** Ensure consistency with pager and taskmanager activity phrasing.

## `sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** French localization for “Show Desktop” applet (minimize-all / peek).
- **Important symbols/config:** Two controller modes (`MinimizeAllController`, `PeekController`) with paired action+tooltip semantics.
- **Dependencies:** `main.qml`, controller QML files.
- **Integration role:** Window state toggling and temporary desktop reveal UX.
- **Risks:** Action polarity must be crystal clear (peek vs stop peeking, minimize vs restore).
- **Study notes:** Check accessibility label wording; current French string is somewhat awkward.

## `sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** French localization for Task Manager applet (very broad behavior surface).
- **Important symbols/config:** Grouping/sorting/filtering/middle-click/scrolling behaviors, audio controls, context menu window operations, desktop/activity pinning, tooltip metadata.
- **Dependencies:** C++ backend + extensive QML (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `Task`, `ToolTipInstance`).
- **Integration role:** Core panel workflow component for app/window management.
- **Risks:** Largest behavioral complexity in this group; mistranslations can cause direct workflow errors.
- **Study notes:** Validate consistency between config labels and runtime context-menu verbs; watch plural/placeholder correctness.

## `sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** French localization for Trash widget.
- **Important symbols/config:** Status states (emptying/count/empty), open/empty/settings actions.
- **Dependencies:** `main.qml`.
- **Integration role:** Minimal but frequently used desktop/panel utility text.
- **Risks:** “Empty” appears as status and verb; translation must preserve distinction where context differs.
- **Study notes:** Short file, low maintenance cost, but high visibility.

## `sources/desktop/plasma-desktop/po/fr/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** French localization for Window List applet.
- **Important symbols/config:** Active app display mode, hover-open delay with ms pluralization, window filtering/sorting controls, empty placeholder.
- **Dependencies:** `ConfigGeneral.qml`, `main.qml`.
- **Integration role:** Alternate compact window switcher/list behavior on panel or desktop.
- **Risks:** Vertical-panel constraints and “not applicable on desktop” hints must stay precise.
- **Study notes:** Compare sorting labels with taskmanager for shared semantics.

## `sources/desktop/plasma-desktop/po/fr/plasma_runner_keys.po`
- **Purpose:** French localization for KRunner “keys” runner (shortcut discovery).
- **Important symbols/config:** Usage tip string with query token `:q:`, action formatting `%1 - %2`.
- **Dependencies:** `keysrunner.cpp`.
- **Integration role:** Enables searching keyboard shortcuts via KRunner.
- **Risks:** Query-token wording could be misread; keep placeholder token literal.
- **Study notes:** Small modern file; good example of concise runner help text style.

## `sources/desktop/plasma-desktop/po/fr/plasma_runner_kwin.po`
- **Purpose:** French localization for KRunner entry opening KWin debug console.
- **Important symbols/config:** Command label and descriptive string.
- **Dependencies:** `kwin-runner.cpp`.
- **Integration role:** Developer/debug runner integration.
- **Risks:** Very old translation metadata (2016) vs newer POT date suggests potential staleness.
- **Study notes:** Verify if new runner strings were added since last revision.

## `sources/desktop/plasma-desktop/po/fr/plasma_runner_plasma-desktop.po`
- **Purpose:** French localization for runner opening Plasma/KWin interactive consoles (with optional script path).
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, `... :q:`), descriptions for script-path behavior.
- **Dependencies:** `plasma-desktop-runner.cpp`.
- **Integration role:** Developer-oriented command hooks in KRunner.
- **Risks:** Old metadata (2013) indicates likely drift; wording currently has minor semantic inconsistencies.
- **Study notes:** Check keyword translations carefully; some keyword entries may intentionally remain English for command discoverability.

