# Research: sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012075-e64abd9e55e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/hi/org.kde.plasma.emojier.po`
- **Purpose:** Hindi localization for the Emoji Selector app/UI (`app/emojier.cpp`, `CategoryPage.qml`, `Emojier.qml`, `emojicategory.cpp`).
- **Important symbols/config:** Rich use of `msgctxt` for accessibility/UI semantics (`@action`, `@title`, `@label`), plural rule `nplurals=2`.
- **Dependencies:** Tied to Emoji Selector C++ and QML string IDs; consumed by KDE i18n tooling (`kde-format`, Lokalize metadata).
- **Integration role:** Supplies runtime Hindi text for emoji search/history, skin-tone variants, copy actions, and category names.
- **Risks:** Many untranslated `msgstr ""` and `#, fuzzy` entries; `PO-Revision-Date` (2022) is far older than `POT-Creation-Date` (2026), so current UI likely mixes Hindi + English.
- **Study notes:** Prioritize untranslated accessibility/action strings and skin-tone menu entries; verify older “No recent Emojis” wording normalization to lowercase “emojis”.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma-desktop-sddm-theme.po`
- **Purpose:** Hindi translations for Plasma SDDM login theme QML.
- **Important symbols/config:** Login flow strings (`Username`, `Password`, `Log In`), power/session actions (`Sleep`, `Restart`, `Shut Down`), accessibility contexts.
- **Dependencies:** `Login.qml`, `Main.qml`, `KeyboardButton.qml`, `SessionButton.qml` in SDDM theme.
- **Integration role:** Directly affects login screen UX and accessibility labels.
- **Risks:** Almost all entries untranslated; localized login screen likely largely English.
- **Study notes:** High-visibility file; complete core auth/power strings first.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Hindi localization for desktop containment/folder view applet (desktop icons, sorting, location, previews, context menus).
- **Important symbols/config:** Very large surface across config QML and C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`); many context-qualified strings for sorting/layout/filters.
- **Dependencies:** Desktop containment package QML + folder plugin backend C++.
- **Integration role:** Central to desktop icon management UI, context menus, warnings, and file operations.
- **Risks:** Heavy `fuzzy`/empty coverage; `PO-Revision-Date` 2021 vs POT 2026 implies significant drift. Possible confusing terms in critical actions (trash, restore, remove).
- **Study notes:** Audit dangerous-action labels (`Empty Trash`, `Remove`, `Restore`) and new configuration terms introduced post-2021.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.panel.po`
- **Purpose:** Hindi strings for panel applet config overlay.
- **Important symbols/config:** Widget actions (`Remove`, `Configure…`, `Show Alternatives…`), spacer settings, panel-edit accessibility text.
- **Dependencies:** `ConfigOverlay.qml`, `main.qml`.
- **Integration role:** Used during panel edit mode and widget manipulation.
- **Risks:** Several entries still untranslated; accessibility text may remain English.
- **Study notes:** Small file, good candidate for quick completion with high UX impact in edit mode.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Hindi translation for keyboard layout applet configuration.
- **Important symbols/config:** Display style options, “No flag available”, “Layouts/Configure”.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`.
- **Integration role:** Controls keyboard layout widget settings display.
- **Risks:** Missing translations for key placeholders; language-team metadata inconsistent with language (`Sanskrit` team + `Language: hi`).
- **Study notes:** Verify terminology consistency for “layout/style/flag” across Plasma applets.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Hindi localization for Kicker application launcher.
- **Important symbols/config:** Favorites/actions, category visibility, sorting/search behavior, new-app badges, dark mode preference text.
- **Dependencies:** `code/tools.js`, multiple QML files (`ConfigGeneral`, representations, delegates).
- **Integration role:** Affects launcher configuration and runtime interaction text.
- **Risks:** Revision is 2021 while POT is 2026; new features (dark mode/new-app accessibility) largely untranslated.
- **Study notes:** Align with Kickoff terminology to avoid inconsistent launcher UX in Hindi.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Hindi localization for Kickoff launcher.
- **Important symbols/config:** Icon/label customization, sidebar behavior, favorites/app display modes, power/session button grouping, accessibility tooltips.
- **Dependencies:** `code/tools.js` and many QML components (`ConfigGeneral`, `Header`, `Footer`, delegates, pages).
- **Integration role:** End-user app launcher text and settings.
- **Risks:** Many modern accessibility/help strings untranslated; outdated revision date (2021) vs 2026 POT.
- **Study notes:** Prioritize actionable strings (search/configure/edit apps) and accessibility labels first.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Hindi localization for input method panel applet.
- **Important symbols/config:** Appearance settings (orientation, font, icon sizing), context menu actions (show/hide/reload/exit IM).
- **Dependencies:** QML files for action menu, context menu, and config UI.
- **Integration role:** IME panel usability and configuration text.
- **Risks:** Mostly untranslated, impacting multilingual users directly.
- **Study notes:** Confirm terminology with KDE IME conventions (“Input Method”, “Reload Config”, “Exit”).

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Hindi localization for virtual desktop/activity pager.
- **Important symbols/config:** Layout, text display modes, behavior on selecting current desktop/activity, context menu actions for desktop/activity management.
- **Dependencies:** `qml/configGeneral.qml`, `qml/main.qml`.
- **Integration role:** Workspace navigation UI and pager context menus.
- **Risks:** Mixed translated/untranslated strings, plus fuzzy legacy carryover.
- **Study notes:** Validate plural tooltip strings and menu actions affecting desktop creation/removal.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Hindi translation for “Show Activity Manager” applet.
- **Important symbols/config:** Appearance options (icon choice/title), tooltip/status text, config activities action.
- **Dependencies:** `qml/config.qml`, `qml/ConfigAppearance.qml`, `qml/main.qml`.
- **Integration role:** Small applet controlling quick access to activity manager.
- **Risks:** Multiple fuzzy entries; partial translation quality risk in tooltip phrasing.
- **Study notes:** Straightforward file; low effort to bring to full coverage.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Hindi localization for Show Desktop / Minimize All widget.
- **Important symbols/config:** Distinguishes “Restore Windows”, “Minimize All Windows”, and “Peek at Desktop” modes with tooltip subtitles.
- **Dependencies:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`.
- **Integration role:** Direct action feedback for desktop visibility controls.
- **Risks:** Some labels were fuzzy and may not clearly differentiate temporary peek vs minimize behavior.
- **Study notes:** Ensure wording communicates reversible vs temporary actions unambiguously.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Hindi localization for Task Manager applet (appearance, behavior, context menus, media controls, places/recent files, accessibility).
- **Important symbols/config:** Very broad option set (grouping/sorting/filtering/scroll actions/pinning/window ops), extensive `msgctxt` usage, pluralized notifications.
- **Dependencies:** C++ backend (`backend.cpp`) and many QML files (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `Task`, `ToolTipInstance`).
- **Integration role:** Core panel workflow for window/task management and media integration.
- **Risks:** Extremely outdated revision (2008) against 2026 POT; many empty strings and fuzzy entries create major Hindi UX gaps in critical window controls.
- **Study notes:** Treat as high-priority modernization; start with safety-critical window actions (`Close`, `Move`, `Fullscreen`, `Pin`) and behavior settings.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Hindi localization for Trash widget.
- **Important symbols/config:** Status states (`Emptying…`, item count pluralization, `Empty`), menu actions (`Open`, `Trash Settings…`).
- **Dependencies:** `main.qml`.
- **Integration role:** Desktop/panel trash status and actions.
- **Risks:** Some fuzzy markers persist despite generally compact scope; action/state ambiguity possible if untranslated.
- **Study notes:** Verify plural accuracy and consistency with folderview trash-related strings.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Hindi strings for window list applet configuration and empty state.
- **Important symbols/config:** Active-app display mode, hover-open delay (`ms` plural), window filters and sorting modes.
- **Dependencies:** `config.qml`, `ConfigGeneral.qml`, `main.qml`.
- **Integration role:** Governs compact window-switcher/list behavior on panel/desktop.
- **Risks:** Most strings untranslated; filtering/sorting options may appear English-only.
- **Study notes:** Check contextual distinctions between desktop/activity/screen filters.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_runner_kwin.po`
- **Purpose:** Hindi localization for KRunner entry to open KWin debug console.
- **Important symbols/config:** Action label + descriptive sentence in `kwin-runner.cpp`.
- **Dependencies:** KRunner plugin for KWin.
- **Integration role:** Developer/debug command discoverability via KRunner.
- **Risks:** Minimal; file is small and translated.
- **Study notes:** Keep technical term consistency (`KWin`, “debug console”) with related runner file.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_runner_plasma-desktop.po`
- **Purpose:** Hindi localization for Plasma desktop/KWin interactive console runner commands and keywords.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, variants with `:q:`) and action descriptions.
- **Dependencies:** `plasma-desktop-runner.cpp`.
- **Integration role:** Enables script-path-based console launch from KRunner.
- **Risks:** Keyword translation can affect command discoverability; should preserve expected trigger semantics.
- **Study notes:** Validate that translated keywords are intended (or whether English keywords should remain for compatibility).

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Large Hindi localization domain for Plasma shell desktop: activity manager, widget explorer, applet config dialogs, panel settings, lock screen, edit mode.
- **Important symbols/config:** Massive QML coverage; heavy accessibility contexts; configuration flows for panel geometry/visibility/opacity/floating; lockscreen/media controls.
- **Dependencies:** Many QML modules under `contents/` (activitymanager, configuration, explorer, lockscreen, views).
- **Integration role:** Primary shell UI language layer across desktop configuration and runtime shell surfaces.
- **Risks:** Predominantly untranslated currently; this can leave major shell surfaces English-only despite Hindi locale.
- **Study notes:** Prioritize lockscreen/auth/action strings, panel settings critical controls, and widget explorer actions for usability/safety.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Hindi strings for panel toolbox entry point.
- **Important symbols/config:** Accessible name/description for “Configure Panel…” action.
- **Dependencies:** `contents/ui/main.qml`.
- **Integration role:** Accessibility metadata for opening panel configuration UI.
- **Risks:** Contains typo in existing Hindi translation (“खालें” likely intended “खोलें”); fuzzy markers present.
- **Study notes:** Quick polish candidate with accessibility impact.

## FILE: `sources/desktop/plasma-desktop/po/hi/plasmaactivitymanager.po`
- **Purpose:** Hindi localization for activity manager backend time-based usage labels and switcher actions.
- **Important symbols/config:** Relative-time plural strings (months/days/hours/minutes), activity-switch actions.
- **Dependencies:** `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`.
- **Integration role:** Drives recency labels in activity switchers/history views and shortcut action names.
- **Risks:** All shown strings untranslated; recency UI likely English in Hindi locale.
- **Study notes:** Ensure natural Hindi relative-time grammar across singular/plural forms.

