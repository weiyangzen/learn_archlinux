# Research: sources/desktop/plasma-desktop/po/th/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012331-064b9308befd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/th/plasma_applet_org.kde.desktopcontainment.po`

- **Purpose:** Thai localization for Plasma Desktop Containment / Folder View widget (config pages, desktop context actions, folder plugin menus, notifications).
- **Important symbols/configuration:**  
  - Header shows `POT-Creation-Date: 2026-03-19` but `PO-Revision-Date: 2010-07-07` (very stale translation base).  
  - Extensive `msgctxt` usage (`@title:group`, `@option:check`, `@action:inmenu`, etc.) to disambiguate UI text.  
  - References span QML config/UI (`ConfigLocation.qml`, `ConfigIcons.qml`, `ConfigFilter.qml`, `FolderView.qml`) and C++ backend (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Dependencies:** KDE i18n/PO pipeline, Plasma QML UI files, folder plugin C++ action providers, notification text rendering with placeholders (`%1`, `%2`).
- **Integration role:** Provides Thai strings for desktop icon arrangement/filter/location settings, context menus, trash/file actions, and warning notifications.
- **Risks:** Many `fuzzy` and empty `msgstr` entries imply mixed Thai/English UI; stale wording vs modern Plasma UX; placeholder-rich notification strings are error-prone if mistranslated.
- **Study notes:** Highest-impact review targets are untranslated action labels and tooltips in desktop context menus and config dialogs; then validate old/fuzzy strings in sorting/arrangement terminology.

## `sources/desktop/plasma-desktop/po/th/plasma_applet_org.kde.plasma.pager.po`

- **Purpose:** Thai localization for Pager applet (virtual desktop/activity miniatures and navigation behavior).
- **Important symbols/configuration:**  
  - `POT-Creation-Date: 2026-04-15`, `PO-Revision-Date: 2010-02-11`.  
  - Core config blocks in `qml/configGeneral.qml`: layout, text display mode, behavior when selecting current desktop/activity, wrap-around navigation.  
  - Runtime tooltips/menu actions in `qml/main.qml` for switching desktops/activities and managing virtual desktops.
- **Dependencies:** Plasma Pager QML, activity/virtual-desktop subsystems, plural handling for window-count tooltips.
- **Integration role:** Localizes both settings UI and interactive pager runtime text (tooltips, context menu actions).
- **Risks:** Numerous untranslated strings; fuzzy legacy mappings; activity vs virtual desktop terminology consistency may drift.
- **Study notes:** Verify consistency of “activity” and “virtual desktop” terms first; then prioritize menu actions and count-based tooltips.

## `sources/desktop/plasma-desktop/po/th/plasma_applet_org.kde.plasma.showdesktop.po`

- **Purpose:** Thai localization for Show Desktop / Minimize All applet, including peek mode.
- **Important symbols/configuration:**  
  - `POT-Creation-Date: 2026-01-08`, `PO-Revision-Date: 2008-12-03` (very old).  
  - Key runtime strings in `MinimizeAllController.qml`, `PeekController.qml`, `main.qml` accessibility label.
- **Dependencies:** Applet controllers for minimize/restore and peek behavior; accessibility labeling.
- **Integration role:** Provides button labels and explanatory tooltips for desktop reveal behavior.
- **Risks:** Most current strings are untranslated; old naming may not match current UX (“Show Desktop” vs “Peek” semantics).
- **Study notes:** Prioritize translating action/tooltips for the two controller modes and the accessibility indicator text.

## `sources/desktop/plasma-desktop/po/th/plasma_applet_org.kde.plasma.taskmanager.po`

- **Purpose:** Thai localization for Task Manager applet (configuration, task tooltips, context menus, backend-recents labels, media controls).
- **Important symbols/configuration:**  
  - `POT-Creation-Date: 2026-04-15`, `PO-Revision-Date: 2010-12-17`.  
  - Coverage includes C++ backend (`backend.cpp`) and many QML surfaces (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`).  
  - Heavy use of contextual labels and sentence-completion contexts; many `%1` substitutions and plural forms.
- **Dependencies:** Plasma task model/backend, recent files/places data, media session controls, desktop/activity integration, tooltip preview/compositor behavior.
- **Integration role:** Central locale file for nearly all task manager visible text across settings and runtime interactions.
- **Risks:** High untranslated volume; fuzzy entries in critical controls; placeholder/grammar issues can break clarity in dynamic strings; very broad surface area increases regression risk.
- **Study notes:** Triage by user frequency: context menu core actions, hover tooltip actions, then behavior settings. Validate placeholder strings (`%1`, `%1%`) and plural messages first.

## `sources/desktop/plasma-desktop/po/th/plasma_applet_org.kde.plasma.trash.po`

- **Purpose:** Thai localization for Trash widget status and menu actions.
- **Important symbols/configuration:**  
  - `POT-Creation-Date: 2025-11-27`, `PO-Revision-Date: 2010-02-11`.  
  - Main runtime strings in `main.qml`: states (`Emptying…`, item counts, `Empty`) and actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** Plasma trash widget state updates, pluralized item count.
- **Integration role:** Localizes concise but frequently seen panel/desktop trash interactions.
- **Risks:** Several fuzzy entries; untranslated “Trash Settings…”; state/action ambiguity around “Empty” if context ignored.
- **Study notes:** Ensure noun vs verb distinction remains clear in Thai for `Empty` state vs action.

## `sources/desktop/plasma-desktop/po/th/plasma_applet_org.kde.plasma.windowlist.po`

- **Purpose:** Thai localization for Window List widget (active app display mode, hover-open behavior, filtering/sorting of windows).
- **Important symbols/configuration:**  
  - `POT-Creation-Date: 2026-04-15`, `PO-Revision-Date: 2010-02-11`.  
  - Config surface in `ConfigGeneral.qml` includes hover delay (`%1 ms`), filtering (desktop/activity/screen/minimized), and sort modes.  
  - Runtime placeholder string in `main.qml`: “No open windows”.
- **Dependencies:** Window list model, panel orientation logic, activity/desktop/screen filters.
- **Integration role:** Provides Thai strings for both configuration UI and empty/runtime states.
- **Risks:** Most strings currently untranslated; orientation/desktop-specific usage tips could become confusing if partially localized.
- **Study notes:** Prioritize config labels and sort/filter options, since they carry most behavioral meaning.

## `sources/desktop/plasma-desktop/po/th/plasma_runner_plasma-desktop.po`

- **Purpose:** Thai localization for Plasma desktop KRunner runner commands related to interactive consoles.
- **Important symbols/configuration:**  
  - `POT-Creation-Date: 2025-11-17`, `PO-Revision-Date: 2010-02-11`.  
  - Key command keywords: `desktop console`, `wm console`, plus `:q:` forms; descriptive action strings (“Open Plasma desktop interactive console”, “Open KWin interactive console”).
- **Dependencies:** KRunner keyword matching and runner action descriptions from `plasma-desktop-runner.cpp`.
- **Integration role:** Controls discoverability and localized command/help text for opening Plasma/KWin scripting consoles.
- **Risks:** Fuzzy keyword translation can affect command discoverability/consistency; untranslated KWin-related strings likely show English fallback.
- **Study notes:** Treat keyword entries as high sensitivity; verify whether localization of trigger keywords is expected and keep canonical terms recognizable.

