# Research: sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012107-279a774b024b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/is/kcmkclock.po`
- **Purpose:** Icelandic localization for the Date/Time KCM (`kcmkclock`).
- **Key symbols/config:** Strings tied to `dateandtime.ui`, `dtime.cpp`, `main.cpp`; includes automatic time, timezone, and error messages for NTP/time/timezone set failures.
- **Dependencies/integration:** Consumed by KDE i18n at runtime for the Plasma System Settings clock module.
- **Risks:** Old obsolete (`#~`) strings show historical behavior changes; permission/root wording must stay precise to avoid admin confusion.
- **Study notes:** Header indicates newer POT (2026-05-18) vs PO revision (2024-07-04), so untranslated drift is possible.

### `sources/desktop/plasma-desktop/po/is/kcmmouse.po`
- **Purpose:** Icelandic localization for pointer-device settings KCM (`kcmmouse`).
- **Key symbols/config:** Backend/device error paths (`kcm.cpp`, `kwin_wl_backend.cpp`), QML UI for extra button bindings, acceleration, scrolling, handedness, and device enablement.
- **Dependencies/integration:** Coupled to KWin Wayland backend and KCM UI logic; visible in Plasma System Settings.
- **Risks:** Many deprecated strings indicate major UX evolution; terminology consistency for input-device behavior is critical.
- **Study notes:** PO is relatively fresh (2026-02-02) and includes contemporary features like “press both for middle-click” latency warning.

### `sources/desktop/plasma-desktop/po/is/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced QtQuick rendering settings KCM.
- **Key symbols/config:** Scene graph backend options (`Automatic`, `OpenGL`, `Software`, `Vulkan`), render loop (`Basic`, `Threaded`), force GL core profile.
- **Dependencies/integration:** Directly maps to low-level Plasma/Qt rendering configuration keys (`kcfg_*` fields).
- **Risks:** Warning text is safety-critical; mistranslation can encourage risky changes that break desktop rendering.
- **Study notes:** Small, high-impact file; good candidate for strict wording review.

### `sources/desktop/plasma-desktop/po/is/knetattach.po`
- **Purpose:** Localization for KDE Network Folder Wizard (`knetattach`).
- **Key symbols/config:** Protocol-specific setup instructions (WebDAV, SSH/FISH, FTP, SMB), save/connect actions, connection failure text.
- **Dependencies/integration:** Used by wizard UI (`knetattach.ui`) and control code (`knetattach.cpp`, `main.cpp`).
- **Risks:** Protocol terms and server/path/port language must be unambiguous to prevent setup errors.
- **Study notes:** Mix of older origins and newer maintenance; verify consistency between protocol labels and explanatory text.

### `sources/desktop/plasma-desktop/po/is/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Plasma Emoji Selector app.
- **Key symbols/config:** Search, history clear, skin tone variants, copy character/description, recent/all views, category names.
- **Dependencies/integration:** QML-heavy UI (`CategoryPage.qml`, `Emojier.qml`) plus C++ category enum mapping.
- **Risks:** Contains `#, fuzzy` markers; potential stale/approximate translations in active strings.
- **Study notes:** Accessibility/action contexts are rich; context-aware translation quality matters for menu actions.

### `sources/desktop/plasma-desktop/po/is/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme.
- **Key symbols/config:** Username/password placeholders, login actions, power/session controls, caps-lock warning, virtual keyboard, layout/session selectors.
- **Dependencies/integration:** Used by SDDM QML theme (`Main.qml`, `Login.qml`, button components).
- **Risks:** Login/power action labels are security-sensitive; mistranslation can cause wrong shutdown/restart/sleep actions.
- **Study notes:** Compact but user-critical surface (pre-session).

### `sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet.
- **Key symbols/config:** Config pages (location/icons/filter), sorting/alignment/view modes, preview controls, context actions (refresh, trash, restore, properties), performance warning for crowded desktop.
- **Dependencies/integration:** Bridges QML config UI and C++ folder plugin/model (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Risks:** Very broad surface area; inconsistent terms across sorting/filtering menus can degrade usability.
- **Study notes:** Large legacy tail (`#~` entries) suggests long migration history; prioritize active strings over historical noise.

### `sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel applet editing overlay.
- **Key symbols/config:** Widget remove/configure/alternatives, spacer width, flexible sizing, panel edit entrypoint.
- **Dependencies/integration:** Used in panel edit mode QML (`ConfigOverlay.qml`, `main.qml`).
- **Risks:** Limited but high-visibility strings; accessibility descriptions should remain clear.
- **Study notes:** Minimal scope; easy to regression-test manually in panel edit mode.

### `sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout applet configuration.
- **Key symbols/config:** Display style options, “No flag available”, layouts section, open `kcm_keyboard`.
- **Dependencies/integration:** QML config for keyboard layout plasmoid.
- **Risks:** “No flag available” string should stay short and clear due to tight UI constraints.
- **Study notes:** Small file; mostly configuration UI labels.

### `sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker application launcher applet.
- **Key symbols/config:** Favorites/activity actions, category display toggles, search expansion, dark-mode preference, new-app badges, menu editing.
- **Dependencies/integration:** JS actions (`tools.js`) and QML config/representation components.
- **Risks:** One active untranslated entry (`"Reset to default icon"` has empty `msgstr`) indicates a current localization gap.
- **Study notes:** Closely parallels Kickoff but with different UI model; avoid cross-applet term drift.

### `sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher.
- **Key symbols/config:** Icon/label customization, app display styles, sorting/compact mode, sidebar behavior/position, favorites layout, power/session buttons, search plugins.
- **Dependencies/integration:** QML views/delegates/footer/header and JS action utilities.
- **Risks:** Dense settings vocabulary; inconsistent “favorites/list/grid/sidebar” terms can confuse users.
- **Study notes:** Good reference for modern launcher terminology in Icelandic.

### `sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet.
- **Key symbols/config:** IM list orientation, custom font selection, panel icon sizing mode, context menu actions (show/hide/config/reload/exit).
- **Dependencies/integration:** QML-only UI for IM panel frontend.
- **Risks:** Action verbs (reload/exit/hide) must be explicit to avoid disrupting input method sessions.
- **Study notes:** Small, operationally sensitive for CJK/IME users.

### `sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Key symbols/config:** Layout mode, text display mode, wrap navigation, current-desktop selection behavior, overflow tooltip pluralization.
- **Dependencies/integration:** QML pager UI with context actions to configure activities/desktops.
- **Risks:** Activity vs virtual desktop wording must stay distinct.
- **Study notes:** Includes pluralized tooltip inventory for windows; plural rules correctness is important.

### `sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” plasmoid.
- **Key symbols/config:** Icon mode (current vs generic), optional current activity title, tooltip/action text.
- **Dependencies/integration:** Small QML widget linked to activity manager entrypoint.
- **Risks:** Low technical risk; mostly UX wording clarity.
- **Study notes:** Good anchor file for activity-related terminology consistency.

### `sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop”/“Minimize All” widget.
- **Key symbols/config:** Toggle between minimize/restore, “peek at desktop” mode and subtitles, accessibility indicator text.
- **Dependencies/integration:** QML controllers for minimize-all vs peek behavior.
- **Risks:** Distinguishing temporary peek vs persistent minimize-all is important.
- **Study notes:** Contains fuzzy old entries in obsolete section; active strings look clean.

### `sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet and task context menus/tooltips.
- **Key symbols/config:** Appearance/behavior settings, grouping/sorting rules, scrolling behavior, activity/desktop pinning, media controls, volume/mute, recent places/files actions.
- **Dependencies/integration:** Mix of C++ backend and extensive QML UI/context menu logic.
- **Risks:** Very high surface area; subtle behavior options can be mistranslated if sentence-completion contexts are ignored.
- **Study notes:** One of the most complex localization files; prioritize context (`msgctxt`) fidelity in reviews.

### `sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash plasmoid.
- **Key symbols/config:** Status states (emptying/empty/item count), open/empty/settings menu actions.
- **Dependencies/integration:** QML widget status and menu handling.
- **Risks:** Count/plural state messaging should remain concise for compact panel display.
- **Study notes:** Small and stable; mostly straightforward operational labels.

### `sources/desktop/plasma-desktop/po/is/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet.
- **Key symbols/config:** Active app display mode (icon/name), hover-open delay, filtering by desktop/activity/screen/minimized, sorting modes.
- **Dependencies/integration:** QML config + window list main view.
- **Risks:** Conditional constraints (vertical panel/desktop placement) must read clearly to avoid user confusion.
- **Study notes:** Useful contrast with Task Manager: similar filters, simpler interaction model.

### `sources/desktop/plasma-desktop/po/is/plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys” runner.
- **Key symbols/config:** Usage-tip string for shortcut lookup by name/description; `%1 - %2` action/app formatting.
- **Dependencies/integration:** C++ runner plugin (`keysrunner.cpp`) in KRunner ecosystem.
- **Risks:** Query hint syntax (`:q:`) should be preserved exactly.
- **Study notes:** Tiny file; correctness of runner help text is primary.

### `sources/desktop/plasma-desktop/po/is/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner command that opens KWin debug console.
- **Key symbols/config:** Action label and explanatory text.
- **Dependencies/integration:** KRunner plugin invoking KWin debugging UI.
- **Risks:** Very low; mostly nomenclature accuracy (KWin/Plasma Window Manager).
- **Study notes:** Minimal maintenance burden.

### `sources/desktop/plasma-desktop/po/is/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for Plasma/KWin interactive console runner keywords.
- **Key symbols/config:** Keywords (`desktop console`, `wm console`, `:q:` variants), action descriptions, open console commands.
- **Dependencies/integration:** KRunner plugin for script-path-based console invocation.
- **Risks:** Old PO revision date (2022) vs newer POT implies potential untranslated or outdated terminology.
- **Study notes:** Verify keyword translations preserve expected trigger behavior.

### `sources/desktop/plasma-desktop/po/is/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Core localization for Plasma desktop shell UI (configuration, widget explorer, panel settings, lockscreen, activity manager).
- **Key symbols/config:** Extremely broad set: panel geometry/visibility/opacity/floating, widget install/uninstall flows, lockscreen controls, shortcuts, wallpaper/layout settings, error and accessibility strings.
- **Dependencies/integration:** Central shell QML modules and related configuration flows; affects most user-visible shell interactions.
- **Risks:** Highest integration risk due to breadth; inconsistent terminology can fragment UX across shell dialogs.
- **Study notes:** Large, central translation asset; prioritize consistency audits across repeated concepts (panel, activities, widgets, shortcuts).

### `sources/desktop/plasma-desktop/po/is/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entrypoint.
- **Key symbols/config:** “Configure Panel…” action plus accessibility description.
- **Dependencies/integration:** QML toolbox UI shown in panel edit affordances.
- **Risks:** Low; but accessibility text should remain action-oriented.
- **Study notes:** Very small, focused file.

### `sources/desktop/plasma-desktop/po/is/plasmaactivitymanager.po`
- **Purpose:** Localization for activity manager backend status strings and activity switching actions.
- **Key symbols/config:** Humanized relative-time labels (“Used X days/months ago”), walk-through activities forward/reverse.
- **Dependencies/integration:** C++ models/backends (`sortedactivitiesmodel.cpp`, `switcherbackend.cpp`) feeding activity UIs.
- **Risks:** Old PO revision (2022) may lag current source; relative-time plural logic is semantically sensitive.
- **Study notes:** Good target for plural/date phrasing QA, especially around month/day/hour/minute variants.

