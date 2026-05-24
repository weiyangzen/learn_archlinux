# Research: sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012016-2e62a1e4fbcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Greek localization for the Plasma Input Method Panel applet (`kimpanel`) UI, config pages, and context menu.
- **Important symbols/config:** `msgctxt` is heavily used for UI semantics (labels, tooltips, menu actions); `Plural-Forms: nplurals=2; plural=n != 1;`; many entries marked `fuzzy`; one active untranslated entry (`"%1 %2 pt"` has empty `msgstr`).
- **Dependencies:** QML sources (`ActionMenu.qml`, `ConfigAppearance.qml`, `ContextMenu.qml`, `main.qml`), KDE i18n pipeline (`kde-format`, Lokalize metadata).
- **Integration role:** Supplies Greek strings for IM panel appearance settings (font, orientation, icon sizing) and runtime actions (show/hide/configure/reload/exit IM).
- **Risks:** `fuzzy` markers and empty translation can cause inconsistent Greek UI quality or fallback to source language.
- **Study notes:** Review changed wording (`Choose Font…`, context-rich labels) and validate old obsolete strings are no longer referenced.

## `sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Greek localization for the Pager applet (virtual desktops/activities overview and switching).
- **Important symbols/config:** pluralized tooltip strings (`…and %1 other window(s)`, `%1 Window(s)`), many contextual labels for config behavior, many `fuzzy` entries.
- **Dependencies:** QML files `configGeneral.qml` and `main.qml`; KDE plural handling and context disambiguation.
- **Integration role:** Localizes Pager settings (layout, text display, selection behavior) and context menu actions for activity/desktop management.
- **Risks:** Fuzzy translations around new context phrases may reduce clarity; activity vs desktop wording must stay precise.
- **Study notes:** Verify grammar consistency for “activity” vs “virtual desktop” and plural forms in tooltips.

## `sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Greek localization for the “Show Activity Manager” applet and its appearance options.
- **Important symbols/config:** simple config surface (`Icon`, `Title` options), tooltip/action strings, several `fuzzy` markers.
- **Dependencies:** `config.qml`, `ConfigAppearance.qml`, `main.qml` in the applet.
- **Integration role:** Provides Greek text for displaying current activity icon/name and launching Activity Manager.
- **Risks:** Mostly low complexity, but fuzzy entries may leave subtle phrasing mismatches in tooltips.
- **Study notes:** Confirm terminology consistency with Pager and shell-level activity manager strings.

## `sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Greek localization for the Show Desktop applet, including minimize-all and peek modes.
- **Important symbols/config:** separate controller string sets (`MinimizeAllController.qml`, `PeekController.qml`), accessible label in `main.qml`, a few `fuzzy` entries.
- **Dependencies:** QML controllers and tooltip/action contexts.
- **Integration role:** Localizes user-facing mode toggles and explanatory subtitles for desktop reveal behavior.
- **Risks:** Behavioral nuance (“restore”, “peek”, “temporarily move windows away”) can be mistranslated if not carefully reviewed.
- **Study notes:** Check that “Restore Windows” and “Stop Peeking” wording matches actual state transitions.

## `sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large Greek localization file for Task Manager applet UI, config, menus, media controls, and backend labels.
- **Important symbols/config:** extensive `msgctxt` use across C++ (`backend.cpp`) and many QML files; pluralized messaging; numerous new strings and many `fuzzy` entries; some untranslated active entries (empty `msgstr`), e.g., new options/help texts.
- **Dependencies:** `backend.cpp`, `ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`, audio/media integration surfaces.
- **Integration role:** Central translation layer for task grouping/sorting/filtering, panel behavior, media controls, window actions, and accessibility/usagetips.
- **Risks:** High churn and breadth increase regression risk; empty or fuzzy strings likely produce mixed Greek/English UI; terminology consistency (tasks/windows/desktops/activities) is critical.
- **Study notes:** Prioritize QA on new features: scrolling behavior modes, volume control actions, “Hide from Screencast”, titlebar/frame toggle, and horizontal-position sorting.

## `sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Greek localization for the Trash widget status and context menu.
- **Important symbols/config:** status states include new “Emptying…” string (`fuzzy`), plural item count (`One item`/`%1 items`), actions `Open`, `Empty`, `Trash Settings…`.
- **Dependencies:** `main.qml` only, standard plural forms.
- **Integration role:** Provides concise runtime status text and actions for trash operations.
- **Risks:** Ambiguity between adjective/verb forms of “Empty” can affect UX clarity in status vs action contexts.
- **Study notes:** Validate that “Emptying…” translation is progressive-state wording, not static empty-state wording.

## `sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Greek localization for Window List applet config and main placeholder/window title strings.
- **Important symbols/config:** many newly added config options (active app display mode, hover-open delay, filtering/sorting) with several empty `msgstr` entries; some `fuzzy` updates.
- **Dependencies:** `ConfigGeneral.qml`, `main.qml`.
- **Integration role:** Localizes filtering/sorting and display behavior for open windows list in panel/desktop contexts.
- **Risks:** Multiple untranslated active strings mean partial English UI in Greek locale.
- **Study notes:** Focus review on new sort modes and hover delay accessibility text (`%1 ms`, spinbox label).

## `sources/desktop/plasma-desktop/po/el/plasma_runner_kwin.po`
- **Purpose:** Greek localization for KRunner plugin that opens KWin debug console.
- **Important symbols/config:** two strings tied to `kwin-runner.cpp` (action label + description).
- **Dependencies:** KRunner plugin backend (`kwin-runner.cpp`), KDE i18n.
- **Integration role:** Enables Greek discoverability/help text for debugging command in launcher.
- **Risks:** Minimal; small file with straightforward semantics.
- **Study notes:** Ensure “debug console” terminology aligns with other runner/console translations.

## `sources/desktop/plasma-desktop/po/el/plasma_runner_plasma-desktop.po`
- **Purpose:** Greek localization for Plasma desktop/KWin interactive console runner keywords and descriptions.
- **Important symbols/config:** keyword translations (`desktop console`, `wm console`, `:q:` patterns) plus action descriptions and action labels.
- **Dependencies:** `plasma-desktop-runner.cpp`, KRunner query parsing behavior.
- **Integration role:** Localizes both discoverable keywords and explanatory text for script-path based console launch.
- **Risks:** Translating keywords can affect command discoverability if users expect English tokens; mixed translated/untranslated `wm console` variant appears in one entry.
- **Study notes:** Verify intended policy for localizing trigger keywords vs keeping canonical English aliases.

## `sources/desktop/plasma-desktop/po/el/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major Greek localization for Plasma shell desktop: activity manager, widget explorer, applet config dialogs, panel configuration, lock screen, edit mode.
- **Important symbols/config:** very broad QML coverage; extensive `msgctxt`; many `fuzzy` entries and several empty translations in active strings (new accessibility and settings labels).
- **Dependencies:** large set of QML modules under `contents/` (`activitymanager`, `configuration`, `explorer`, `lockscreen`, `views`).
- **Integration role:** Core locale layer for shell UX, including panel/desktops management, widget lifecycle, accessibility labels, and lock screen controls.
- **Risks:** High impact file; untranslated/fuzzy strings can fragment UX across critical system surfaces. Accessibility text accuracy is especially sensitive.
- **Study notes:** Prioritize QA for panel configuration workflow, widget uninstall flows, and lock screen option phrasing; confirm consistency of “Activities/Desktops/Panels” terminology.

## `sources/desktop/plasma-desktop/po/el/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Greek localization for panel toolbox accessibility strings.
- **Important symbols/config:** only two strings in `contents/ui/main.qml` (`Configure Panel…` name + description), both marked `fuzzy`.
- **Dependencies:** panel toolbox QML UI.
- **Integration role:** Supplies accessible name/description for opening panel configuration UI.
- **Risks:** Small scope but accessibility regression risk if wording is unclear or stale.
- **Study notes:** Confirm capitalization/style of “UI” and consistency with panel settings terminology elsewhere.

## `sources/desktop/plasma-desktop/po/el/plasmaactivitymanager.po`
- **Purpose:** Greek localization for Plasma Activity Manager backend relative-time labels and activity switching actions.
- **Important symbols/config:** pluralized time-distance strings (`month/day/hour/minute ago`) in `sortedactivitiesmodel.cpp`; action labels in `switcherbackend.cpp`.
- **Dependencies:** C++ backend models and switcher logic.
- **Integration role:** Provides human-readable recency categories and switcher action names in Greek.
- **Risks:** File is old (`PO-Revision-Date: 2016`) vs newer POT date, suggesting likely missing newer strings and stale wording.
- **Study notes:** High-priority modernization candidate: re-sync with current POT and revalidate plural grammar and recency phrasing.

