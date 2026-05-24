# Research: sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012209-b9f6e054191e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/kcm_touchpad.po`
- **Purpose:** Brazilian Portuguese localization for the Touchpad KCM (device detection errors + full touchpad settings UI).
- **Important symbols/config:** Strings reference `kcm.cpp`, X11/Wayland backends, and `ui/main.qml`; includes option labels/tooltips for tapping, scrolling, click emulation, acceleration, handedness.
- **Dependencies/integration:** Consumed by KDE i18n (`kde-format`, `msgctxt`) and bound to runtime UI/error paths in touchpad backend modules.
- **Risks/study notes:** Very large set of obsolete (`#~`) legacy strings suggests historical feature churn; active strings look current (POT 2026-04), so review only untranslated/fuzzy deltas when rebasing.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/kcm_touchscreen.po`
- **Purpose:** pt_BR localization for Touchscreen KCM.
- **Important symbols/config:** Core terms: `"Automatic"`, device selector, enabled toggle, target display mapping, empty-state prompts.
- **Dependencies/integration:** Hooks to `kcmtouchscreen.cpp` + QML UI; depends on display topology and touchscreen enumeration.
- **Risks/study notes:** Small file and up-to-date revision; low maintenance risk, but wording consistency with other input KCMs should be checked.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/kcm_workspace.po`
- **Purpose:** Localization for workspace behavior settings (clicking, scrolling, drag/drop, tablet mode, OSD/tooltips).
- **Important symbols/config:** Maps to multiple `.kcfg` domains (`kdeglobals`, `kwinsettings`, `plasmasettings`) and QML groupings; includes restart-required notice for middle-click paste.
- **Dependencies/integration:** Integrates across Plasma shell + KWin + apps that honor shared settings.
- **Risks/study notes:** Semantics-heavy strings (behavioral toggles) can mistranslate easily; validate polarity (“enabled/disabled”, “single/double click”) during QA.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM (legacy QWidget UI + backend error messages).
- **Important symbols/config:** Includes NTP/timezone/set-time failure messages, privilege guidance (root/admin).
- **Dependencies/integration:** Coupled to system time services/polkit and timezone management.
- **Risks/study notes:** PO revision is old (2023) while POT is 2026-05; likely translation drift/missing newer strings.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/kcmmouse.po`
- **Purpose:** pt_BR translation for Mouse/pointing-device KCM.
- **Important symbols/config:** Backend selection errors, dynamic device connect/disconnect notices, extra-button key binding flow, pointer/scroll settings.
- **Dependencies/integration:** Uses Wayland backend (`kwin_wl_backend.cpp`) and QML forms; integrates with pointer hardware abstraction.
- **Risks/study notes:** Similar structure to touchpad KCM; cross-file terminology consistency (“pointer speed”, “acceleration”, “middle-click”) is important.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced QtQuick rendering settings used by Plasma.
- **Important symbols/config:** `SceneGraphBackend`, `RenderLoop`, GL Core Profile force toggle; explicit warning that settings can break desktop.
- **Dependencies/integration:** Affects Qt scene graph backend selection (OpenGL/Software/Vulkan).
- **Risks/study notes:** High-impact settings; translation clarity in warning text is critical to prevent unsafe changes.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB connection presets).
- **Important symbols/config:** Wizard page labels, protocol-specific setup guidance, connect/save actions, encryption toggle.
- **Dependencies/integration:** Bridges UI to KIO network protocols and remote folder entry creation.
- **Risks/study notes:** PO is stale (last revision 2016, POT 2025-11); likely outdated terminology and missing modern strings.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector applet/app.
- **Important symbols/config:** Category names, search/history controls, skin-tone variant selection, clipboard actions, empty states.
- **Dependencies/integration:** QML UI + emoji category backend; clipboard notifications integrated into Plasma UX.
- **Risks/study notes:** Uses emoji glyphs in translatable strings; ensure rendering-safe and avoid accidental glyph normalization.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme.
- **Important symbols/config:** Login placeholders/actions, power actions, caps-lock/login-failed status, session/layout chooser, virtual keyboard.
- **Dependencies/integration:** Used at display-manager stage (pre-session), not regular Plasma session runtime.
- **Risks/study notes:** Authentication/power labels must be unambiguous; mistakes are high-visibility and user-critical.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Translation for Desktop containment/folder view widget and its configuration.
- **Important symbols/config:** Location/icons/filter config pages; sorting, arrangement, previews, hover behavior, context menu actions.
- **Dependencies/integration:** Strong coupling with folder plugin (`foldermodel.cpp`, `viewpropertiesmenu.cpp`) and desktop shell actions.
- **Risks/study notes:** Very broad surface area; context (`msgctxt`) is essential to avoid collisions for repeated words like “Type”, “Date”, “Open”.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for generic Panel applet editing overlay.
- **Important symbols/config:** Widget context actions (remove/configure/alternatives), spacer width/flexible size.
- **Dependencies/integration:** Invoked in panel edit mode; interacts with panel layout engine.
- **Risks/study notes:** Small file, low risk; keep wording aligned with shell/paneltoolbox phrasing.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Translation for keyboard layout indicator applet configuration.
- **Important symbols/config:** Display style options, no-flag placeholder, jump to keyboard KCM.
- **Dependencies/integration:** Integrates with keyboard layout management and applet display modes.
- **Risks/study notes:** “No flag available” brevity constraint is explicit; keep short to avoid UI truncation.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker app launcher widget.
- **Important symbols/config:** Favorites management, activity scope, category display toggles, search behavior, dark-mode preference.
- **Dependencies/integration:** Uses JS tool helpers + QML representations; connects to app indexing/recent-usage systems.
- **Risks/study notes:** Similar but not identical semantics to Kickoff; avoid cross-widget string drift on shared concepts.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Translation for Kickoff launcher.
- **Important symbols/config:** Icon/label customization, app display modes, sidebar behavior, favorites/grid-list modes, power/session button composition.
- **Dependencies/integration:** QML-heavy launcher integrating search plugins, places, session actions.
- **Risks/study notes:** Many accessibility/tooltip strings; consistency with Kicker and system action labels is important.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet.
- **Important symbols/config:** IM list orientation, custom font selection, panel icon scaling, runtime context menu actions (reload/exit/configure).
- **Dependencies/integration:** Sits between Plasma panel UI and external input method frameworks.
- **Risks/study notes:** Operational actions like “Exit Input Method” are sensitive; clarity prevents accidental service termination.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Translation for virtual desktop/activity pager.
- **Important symbols/config:** Layout/text-display modes, wraparound navigation, behavior when selecting current desktop/activity, context actions to add/remove desktops.
- **Dependencies/integration:** Integrates with KWin virtual desktop and activity subsystems.
- **Risks/study notes:** Dual-mode wording (activity vs desktop) must stay context-correct to prevent UX confusion.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” applet.
- **Important symbols/config:** Icon mode (current/generic), optional title, tooltip and click hints.
- **Dependencies/integration:** Thin UI wrapper for activity manager entrypoint + activities KCM.
- **Risks/study notes:** Small file; main risk is terminology mismatch with other activity-related applets.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Translation for Show Desktop / Minimize All applet.
- **Important symbols/config:** Two modes reflected in strings: minimize/restore and “peek” behavior with explanatory subtitles.
- **Dependencies/integration:** Tied to window management actions and panel indicator accessibility labels.
- **Risks/study notes:** Distinguish temporary peek vs persistent minimize in wording; both behaviors coexist.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (appearance + behavior + window context menu).
- **Important symbols/config:** Extensive options for grouping/sorting/filtering, click/middle-click/wheel actions, audio controls, pinned state, window operations.
- **Dependencies/integration:** Integrates with KWin windows/desktops/activities, media control, recent files/places backend.
- **Risks/study notes:** Largest behavioral matrix in this batch; regression risk is semantic mistranslation of action outcomes.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Translation for Trash widget.
- **Important symbols/config:** Status states (emptying/count/empty) and context actions (open/empty/settings), including plural handling.
- **Dependencies/integration:** Connects to trash KIO backend and widget status updates.
- **Risks/study notes:** Straightforward; ensure singular/plural forms remain correct and concise.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List applet.
- **Important symbols/config:** Active-app display mode, hover-open delay, filtering by desktop/activity/screen/minimized state, sorting strategy.
- **Dependencies/integration:** Consumes window metadata from compositor/session and adapts to panel orientation.
- **Risks/study notes:** Orientation constraints (“vertical panel icon-only”) should remain clear to avoid false bug reports.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_runner_keys.po`
- **Purpose:** Translation for KRunner “keys” runner (shortcut lookup).
- **Important symbols/config:** Usage hint pattern with `:q:` query placeholder; match label format `%1 - %2`.
- **Dependencies/integration:** Integrated into KRunner plugin ecosystem.
- **Risks/study notes:** Keep query placeholder literal and untranslated punctuation semantics intact.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_runner_kwin.po`
- **Purpose:** Translation for KRunner action opening KWin debug console.
- **Important symbols/config:** Single command + description pair.
- **Dependencies/integration:** Bridges KRunner to KWin developer tooling.
- **Risks/study notes:** Very old PO revision (2016) against newer POT; likely needs freshness audit.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for runner commands opening Plasma/KWin interactive consoles.
- **Important symbols/config:** Keyword triggers (`desktop console`, `wm console`, `:q:` variants) and corresponding action descriptions.
- **Dependencies/integration:** KRunner command parsing with script-path argument dispatch.
- **Risks/study notes:** Command keywords are functional tokens; translation changes can break discoverability/compat expectations.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Core shell localization for desktop shell, panel configuration, widget explorer, lock screen, activity manager, and edit mode UI.
- **Important symbols/config:** Very broad QML surface: configuration dialogs, panel geometry/visibility/opacity/floating, widget install/uninstall, lockscreen controls, accessibility strings.
- **Dependencies/integration:** Central integration point across Plasma shell components, KCM entrypoints, widget ecosystem, and lockscreen/session actions.
- **Risks/study notes:** High-impact file; any semantic error propagates widely. Prioritize consistency, accessibility phrasing, and action polarity checks.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry (“Configure Panel…”).
- **Important symbols/config:** Accessible name/description for opening panel config UI.
- **Dependencies/integration:** Minor but user-visible bridge into panel settings.
- **Risks/study notes:** Keep exact alignment with panel configuration wording used elsewhere.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/plasmaactivitymanager.po`
- **Purpose:** Translation for activity manager time-relative labels and activity switch actions.
- **Important symbols/config:** Relative-time plural strings (minutes/hours/days/months/year) and navigation commands (forward/reverse walk through activities).
- **Dependencies/integration:** Used by activity sorting/switcher backend.
- **Risks/study notes:** Old translation baseline (2016) with newer POT; relative-time phrasing may need modernization and consistency with current UI style.

