# Research: sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-011991-2ae490d2381a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/da/kcmmouse.po`
- **Purpose:** Danish localization for Plasma’s pointer device KCM (mouse/trackball settings, backend/device errors, extra button bindings).
- **Important symbols/config:** Rich `msgctxt` usage for accessibility/UI roles; metadata shows `Plural-Forms: nplurals=2; plural=n != 1;`; multiple `#, fuzzy` and some empty `msgstr` entries (e.g., backend selection/device enable strings).
- **Dependencies:** Mirrors strings from `kcm.cpp`, Wayland backend (`kwin_wl_backend.cpp`), and QML (`ui/main.qml`, `ui/bindings.qml`).
- **Integration role:** Drives user-visible text in System Settings mouse module, including error flows and advanced interaction hints (latency warning, middle-click emulation).
- **Risks:** Untranslated/fuzzy strings can ship mixed-language UI; old obsolete blocks (`#~`) increase maintenance noise.
- **Study notes:** Context labels are detailed and useful for disambiguation; good candidate for targeted fuzzy cleanup.

### FILE: `sources/desktop/plasma-desktop/po/da/kcmqtquicksettings.po`
- **Purpose:** Danish strings for Plasma QtQuick rendering settings KCM.
- **Important symbols/config:** Backend options (`Automatic`, `Open GL`, `Software`, `Vulkan`), render loop options (`Basic`, `Threaded`), explicit warning text about desktop breakage.
- **Dependencies:** Bound to `.ui` form widgets (`kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`).
- **Integration role:** Localizes low-level graphics tuning UI exposed to advanced users.
- **Risks:** High-impact warning is marked fuzzy; mistranslation here can reduce safety clarity.
- **Study notes:** Small file, high semantic sensitivity due to graphics backend choices.

### FILE: `sources/desktop/plasma-desktop/po/da/knetattach.po`
- **Purpose:** Danish localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB attachment).
- **Important symbols/config:** Wizard page labels, protocol-specific instructions, connect/save actions, connection error text.
- **Dependencies:** C++ wizard logic (`knetattach.cpp`) + Qt UI (`knetattach.ui`).
- **Integration role:** User onboarding flow for remote mounts/network folder entries.
- **Risks:** Very old PO revision vs newer POT suggests likely untranslated drift; protocol wording consistency may lag current UX.
- **Study notes:** Contains practical procedural strings; verify terminology consistency for SMB/SSH/WebDAV.

### FILE: `sources/desktop/plasma-desktop/po/da/org.kde.plasma.emojier.po`
- **Purpose:** Danish strings for Emoji Selector app/applet.
- **Important symbols/config:** Search/history actions, skin tone variants, variant picker, clipboard feedback, category taxonomy.
- **Dependencies:** `app/emojier.cpp`, QML category pages, `emojicategory.cpp`.
- **Integration role:** Powers emoji browsing/selection UX, including accessibility labels and menu actions.
- **Risks:** Several empty/fuzzy entries (especially new skin-tone and variant strings) can cause partial English UI.
- **Study notes:** Good example of modern context-rich localization (`@action`, `@label`, `@title`).

### FILE: `sources/desktop/plasma-desktop/po/da/plasma-desktop-sddm-theme.po`
- **Purpose:** Danish localization for Plasma SDDM login theme.
- **Important symbols/config:** Login placeholders/actions, power actions (Sleep/Restart/Shut Down/Hibernate), session/layout selectors, status messages.
- **Dependencies:** Theme QML files (`Login.qml`, `Main.qml`, `KeyboardButton.qml`, `SessionButton.qml`).
- **Integration role:** Login-screen language layer impacting first-boot/auth UX.
- **Risks:** Empty translation for `Hibernate`; many fuzzy tags in high-visibility auth/power strings.
- **Study notes:** Accessibility-focused contexts are explicit; high-priority area for translation completeness.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Danish strings for desktop containment/folder view configuration and menus.
- **Important symbols/config:** Config groups (Location/Icons/Filter), sorting/arrangement/view modes, preview plugins, file operations, link-target warnings.
- **Dependencies:** Multiple QML config/overlay files + C++ folder model/menu classes.
- **Integration role:** Localizes core desktop icon/folder behavior and context menus.
- **Risks:** Large surface with many fuzzy entries and some empty new notifications/actions; regression risk in nuanced file-manager semantics.
- **Study notes:** Contains both settings and runtime file-operation language; prioritize link/trash/open-target strings for correctness.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.panel.po`
- **Purpose:** Danish strings for generic panel applet configuration overlay.
- **Important symbols/config:** Widget actions (`Remove`, `Configure…`, `Show Alternatives…`), spacer width/flex behavior, panel config access text.
- **Dependencies:** `ConfigOverlay.qml`, `main.qml`.
- **Integration role:** Shared panel-editing UX text.
- **Risks:** Mostly fuzzy-tagged short actions; minor but visible polish issues.
- **Study notes:** Small, high-frequency strings; low effort/high impact cleanup.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Danish localization for keyboard layout applet config.
- **Important symbols/config:** Display style, no-flag fallback, layouts configuration button.
- **Dependencies:** QML config files (`config.qml`, `configGeneral.qml`).
- **Integration role:** Applet settings language for layout indicator behavior.
- **Risks:** Low; file is recent and mostly complete.
- **Study notes:** Short file, clear contexts; likely stable.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Danish strings for Kicker application launcher.
- **Important symbols/config:** Favorites actions, activity pinning scope, category display options, sorting/search behavior, dark mode preference, “New!” badges.
- **Dependencies:** JS helpers (`code/tools.js`), multiple QML config and representation files.
- **Integration role:** Localizes launcher behavior/config and runtime UI statuses.
- **Risks:** Mix of fuzzy and empty recent strings (e.g., badges/accessibility text) may degrade new-feature discoverability.
- **Study notes:** Significant overlap with Kickoff semantics; good candidate for consistency audit across launchers.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Danish localization for Kickoff launcher.
- **Important symbols/config:** Icon/label customization, app list styles, sidebar behavior/position, search plugin config, power/session button grouping.
- **Dependencies:** `code/tools.js`, `ConfigGeneral.qml`, main/representation QML components.
- **Integration role:** Main start-menu UX language.
- **Risks:** Many fuzzy markers in structural settings and accessibility labels; can cause inconsistent guidance.
- **Study notes:** Includes richer help/tooltip text than Kicker; useful for terminology harmonization.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Danish localization for input method panel applet.
- **Important symbols/config:** Input method list orientation, custom font selection, panel icon sizing, context menu actions.
- **Dependencies:** QML config/context/main files.
- **Integration role:** IME control panel text for multilingual input workflows.
- **Risks:** Old revision date and many fuzzy entries imply potential lag vs current UI.
- **Study notes:** Includes some seemingly unrelated obsolete emoji strings in `#~` history, indicating catalog churn.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Danish strings for virtual desktop/activity pager applet.
- **Important symbols/config:** Layout mode, text display mode, wrap navigation, action semantics when selecting current desktop/activity, overflow tooltips/plurals.
- **Dependencies:** QML config + runtime pager UI.
- **Integration role:** Controls workspace navigation labels and context menu actions.
- **Risks:** Several fuzzy entries in accessibility/tooltips; pluralized window-count strings must remain grammatically correct.
- **Study notes:** Strong context tagging helps disambiguate activity vs virtual desktop variants.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Danish localization for “Show Activity Manager” applet.
- **Important symbols/config:** Appearance options (current/generic icon, title visibility), tooltip text, activity manager invocation.
- **Dependencies:** QML config and main applet files.
- **Integration role:** Minimal control applet for activity management entry point.
- **Risks:** Several fuzzy labels; small file but visible in panel tooltips.
- **Study notes:** Straightforward; easy to complete fully.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Danish strings for Show Desktop/Minimize All applet.
- **Important symbols/config:** Minimize-all vs restore actions, peek-at-desktop mode, tooltip subtitles, accessibility indicator label.
- **Dependencies:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`.
- **Integration role:** Window state control from panel.
- **Risks:** Minor wording quality issues in tooltip grammar (not a structural issue).
- **Study notes:** Recently updated; functionally complete.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Danish localization for Task Manager applet (one of the largest catalogs here).
- **Important symbols/config:** Appearance/behavior settings, grouping/sorting policies, wheel/middle-click actions, context menu window operations, media controls, activity/desktop scope filters.
- **Dependencies:** `backend.cpp` + many QML config/context/tooltip/task components.
- **Integration role:** Core panel task workflow, including window management and app media interaction.
- **Risks:** Very broad UI surface with mixed fuzzy/new strings (including new scroll behaviors and screencast-hiding action); high regression and inconsistency risk.
- **Study notes:** High-value file for QA due to complex action semantics and accessibility phrasing.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Danish localization for Trash widget.
- **Important symbols/config:** Status text (`Emptying…`, item count plural), menu actions (`Open`, `Empty`, settings).
- **Dependencies:** `main.qml`.
- **Integration role:** Small but frequently used desktop/panel utility.
- **Risks:** Low; concise and mostly complete.
- **Study notes:** Distinguishes noun/adjective/verb nuances for “Empty” in active vs obsolete strings.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Danish strings for Window List applet.
- **Important symbols/config:** Active app display mode (icon/name), hover-open delay with ms suffix/plurals, window filters (desktop/activity/screen/minimized), sort modes.
- **Dependencies:** `ConfigGeneral.qml`, `main.qml`.
- **Integration role:** Applet text for listing/switching open windows.
- **Risks:** Multiple untranslated empty `msgstr` fields in new options/sorts; likely partial English UI.
- **Study notes:** Newer feature set (hover delay/filter granularity) needs translation completion pass.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_runner_kwin.po`
- **Purpose:** Danish localization for KRunner entry that opens KWin debug console.
- **Important symbols/config:** Trigger/result text for “Open KWin debug console”.
- **Dependencies:** `kwin-runner.cpp`.
- **Integration role:** Developer/debug command exposure in KRunner.
- **Risks:** Old revision but tiny/stable scope; low risk.
- **Study notes:** Single-intent runner, easy maintenance.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_runner_plasma-desktop.po`
- **Purpose:** Danish localization for Plasma desktop/KWin interactive console runners.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, `:q:` variants) and help texts explaining script-path usage.
- **Dependencies:** `plasma-desktop-runner.cpp`.
- **Integration role:** Advanced runner commands for scripting/debugging.
- **Risks:** Very old translation; keyword localization can affect discoverability and expected command behavior.
- **Study notes:** Verify whether localized keywords should remain translated or align with common English command habits.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Danish localization for Plasma desktop shell itself (activities, widget explorer, panel config, lock screen, applet config dialogs).
- **Important symbols/config:** Extremely broad set: panel geometry/visibility/opacity/floating, widget install/uninstall flows, shortcuts/mouse actions, lock-screen controls/media, accessibility labels.
- **Dependencies:** Many QML modules under `contents/` plus shell configuration components.
- **Integration role:** Primary language layer for core shell UX and editing mode.
- **Risks:** Large and high-impact; fuzzy entries in critical dialog/help text can cause trust/usability issues. One tooltip text changed from “cannot be undone” to “can be undone,” so translation accuracy is safety-critical.
- **Study notes:** Central catalog for terminology consistency across Plasma; prioritize validation around destructive actions and accessibility strings.

### FILE: `sources/desktop/plasma-desktop/po/da/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Danish strings for panel toolbox entry point.
- **Important symbols/config:** Accessible name/description for opening panel configuration UI.
- **Dependencies:** `contents/ui/main.qml`.
- **Integration role:** Small accessibility-facing connector into panel settings.
- **Risks:** Low functional risk; wording precision matters for screen readers.
- **Study notes:** Very small and recent; effectively complete.

### FILE: `sources/desktop/plasma-desktop/po/da/plasmaactivitymanager.po`
- **Purpose:** Danish localization for activity manager backend time-relative labels and activity switching actions.
- **Important symbols/config:** Relative-time pluralization (`months/days/hours/minutes ago`), “Walk through activities” actions.
- **Dependencies:** `sortedactivitiesmodel.cpp`, `switcherbackend.cpp`.
- **Integration role:** Supports activity switcher/status narratives in recency-based lists.
- **Risks:** Old revision date; temporal phrasing quality affects readability and UX polish.
- **Study notes:** Plural forms are implemented; check modern phrasing consistency with newer activity-related catalogs.

