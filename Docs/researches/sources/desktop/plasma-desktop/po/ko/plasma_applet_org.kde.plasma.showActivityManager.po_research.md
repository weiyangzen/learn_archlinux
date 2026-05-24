# Research: sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012142-52e3578b56a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ko/kcm_touchscreen.po`
- **Purpose:** Korean localization for the Touchscreen KCM (device enablement and display targeting).
- **Important symbols/config:** `kcmtouchscreen.cpp` labels (`Automatic`, display geometry format `%1 - (%2,%3 %4×%5)`), `ui/main.qml` placeholders and form labels.
- **Dependencies:** Tied to touchscreen device enumeration and display mapping UI in Plasma System Settings.
- **Integration role:** Supplies translated UI text for touchscreen setup flow.
- **Risks / study notes:** Small catalog but includes technical placeholder formatting; verify `%1..%5` ordering and context-sensitive strings like “Target display”.

### `sources/desktop/plasma-desktop/po/ko/kcm_workspace.po`
- **Purpose:** Localization for Workspace behavior settings (clicking, scrolling, drag/drop, tablet mode, OSD/tooltips).
- **Important symbols/config:** Many `ui/main.qml` controls plus `workspaceoptions_*.kcfg` keys (`singleClick`, `dndBehavior`, `smoothScroll`, `doubleClickInterval`, `tabletMode`, `primarySelection`, OSD/tooltips flags).
- **Dependencies:** Plasma UI + KConfig-backed settings across KDE globals, KWin, and Plasma settings groups.
- **Integration role:** User-facing text for global interaction behavior and reboot-required notice for middle-click paste.
- **Risks / study notes:** Dense and high-impact semantics; ensure phrasing stays consistent with opposite options (single vs double click, auto/always/never tablet mode).

### `sources/desktop/plasma-desktop/po/ko/kcmkclock.po`
- **Purpose:** Korean strings for Date & Time KCM.
- **Important symbols/config:** `dateandtime.ui`, `dtime.cpp` explanatory text, error messages in `main.cpp` for NTP/time/timezone failures.
- **Dependencies:** System time services, privilege escalation/root policy, timezone handling.
- **Integration role:** Communicates critical system-level actions and failure states.
- **Risks / study notes:** `PO-Revision-Date` (2024) is older than `POT-Creation-Date` (2026), so untranslated/new upstream strings are likely.

### `sources/desktop/plasma-desktop/po/ko/kcmmouse.po`
- **Purpose:** Localization for pointer-device KCM (mouse/trackball behavior and extra buttons).
- **Important symbols/config:** Backend error strings (`kcm.cpp`, `kwin_wl_backend.cpp`), main controls in `ui/main.qml`, binding workflow in `ui/bindings.qml`.
- **Dependencies:** Backend selection (notably KWin/Wayland path), runtime device hotplug/disconnect events, input stack capabilities.
- **Integration role:** Exposes device tuning and fallback/error messaging.
- **Risks / study notes:** Many edge-case errors and action prompts; correctness matters for recovery guidance. Contains large obsolete history (`#~`) useful for feature evolution study.

### `sources/desktop/plasma-desktop/po/ko/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced QtQuick rendering settings used by Plasma.
- **Important symbols/config:** Scene graph backend (`Automatic/OpenGL/Software/Vulkan`), render loop (`Automatic/Basic/Threaded`), force GL core profile.
- **Dependencies:** QtQuick renderer/runtime GPU stack; warnings about desktop breakage.
- **Integration role:** Expert-only tuning UI text.
- **Risks / study notes:** High-risk settings; warning text is core UX safety guard. PO appears older than template (2024 vs 2025).

### `sources/desktop/plasma-desktop/po/ko/knetattach.po`
- **Purpose:** Translation for Network Folder Wizard (WebDAV/SSH/FTP/SMB attach flow).
- **Important symbols/config:** `knetattach.cpp` protocol-specific instructions, connection/save actions, `knetattach.ui` wizard fields (`server`, `port`, `protocol`, `folder`, encryption).
- **Dependencies:** KIO network protocols and credential/path input handling.
- **Integration role:** Guides users through creating reusable remote folder entries.
- **Risks / study notes:** PO is notably old (2022) vs POT (2025); protocol wording and branding may lag.

### `sources/desktop/plasma-desktop/po/ko/org.kde.plasma.emojier.po`
- **Purpose:** Korean localization for Emoji Selector applet/app.
- **Important symbols/config:** Search, history clear, skin tone variants, copy actions, category names (`emojicategory.cpp`).
- **Dependencies:** QML UI pages (`CategoryPage.qml`, `Emojier.qml`) and emoji metadata/categories.
- **Integration role:** Provides clipboard-oriented emoji picking UX in Plasma.
- **Risks / study notes:** Contains `fuzzy` markers; verify potentially uncertain translations (`Search`, `Skin tone: %1`).

### `sources/desktop/plasma-desktop/po/ko/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for SDDM login theme shipped with plasma-desktop.
- **Important symbols/config:** Login fields/buttons, power/session actions, caps lock warning, virtual keyboard/session layout selectors.
- **Dependencies:** SDDM QML theme runtime, authentication/session management hooks.
- **Integration role:** User-visible strings during pre-session authentication.
- **Risks / study notes:** Security-sensitive surface (login failures/prompts); wording clarity is important.

### `sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Translation for Desktop containment/folder view applet and its configuration.
- **Important symbols/config:** Config pages (`Location/Icons/Filter`), folder view actions/context menu, sorting/arrangement/view mode, preview plugin dialogs.
- **Dependencies:** QML desktop containment UI + folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`) and filesystem/KIO semantics.
- **Integration role:** Core desktop icon/folder behavior and contextual actions.
- **Risks / study notes:** Very broad surface; maintain consistency between config UI labels and runtime context-menu equivalents.

### `sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel applet edit overlay.
- **Important symbols/config:** Remove/configure/show alternatives, spacer width/flexible size, panel config entry point text.
- **Dependencies:** Panel edit mode and widget management UI.
- **Integration role:** Minimal but central editing affordances for panel components.
- **Risks / study notes:** Small file; terminology should match broader panel settings vocabulary.

### `sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Keyboard layout applet config localization.
- **Important symbols/config:** Display style options, “No flag available”, shortcut to open `kcm_keyboard`.
- **Dependencies:** Keyboard layout subsystem and layout indicator rendering (flag/label style).
- **Integration role:** Controls how current layout is represented in panel.
- **Risks / study notes:** Contains `fuzzy` old entry around label/flag behavior; check for unresolved upstream UI changes.

### `sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker application launcher.
- **Important symbols/config:** Favorites actions, activity scoping, app display modes, category visibility, search options, dark-mode preference.
- **Dependencies:** QML launcher UI, activity manager, search plugins, app metadata/history.
- **Integration role:** Main start-menu style launcher for app/file access.
- **Risks / study notes:** One untranslated-looking entry (`Reset to default icon` empty `msgstr`) should be audited.

### `sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher.
- **Important symbols/config:** Icon/label customization, app display/sorting, sidebar behavior, favorites/grid/list toggles, power/session button set.
- **Dependencies:** Kickoff QML structure (`Header/Footer/Pages/Delegates`), search plugins, user settings integration.
- **Integration role:** Primary launcher variant with richer navigation model than Kicker.
- **Risks / study notes:** Large UX surface with many conditional hints; keep sentence fragments coherent across radio/checkbox combinations.

### `sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet.
- **Important symbols/config:** IM list orientation, custom font selection, panel icon scaling mode, context menu actions (`Configure`, `Reload Config`, `Exit Input Method`).
- **Dependencies:** Input method frameworks and panel embedding behavior.
- **Integration role:** Frontend control surface for IM switching/status.
- **Risks / study notes:** Includes legacy unrelated obsolete strings in `#~`; active catalog itself is focused.

### `sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager.
- **Important symbols/config:** Layout options, text display modes, current desktop/activity selection behavior, context menu actions (add/remove/configure desktops/activities).
- **Dependencies:** KWin virtual desktops + Activities model and pager rendering.
- **Integration role:** Navigation UI across desktops/activities.
- **Risks / study notes:** Pluralized window-count tooltip strings require strict placeholder correctness.

### `sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Translation for “Show Activity Manager” applet.
- **Important symbols/config:** Icon style options (current vs generic activity icon), title visibility, tooltip text.
- **Dependencies:** Activities subsystem and applet config UI.
- **Integration role:** Lightweight launcher/status entry for activity management.
- **Risks / study notes:** Small file; ensure consistency with activity terms used in pager/shell.

### `sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for Show Desktop / Minimize All applet.
- **Important symbols/config:** Toggle between minimize-all and restore; “peek at desktop” mode and corresponding tooltip descriptions.
- **Dependencies:** Window management actions exposed by Plasma/KWin.
- **Integration role:** Quick desktop reveal/recovery workflow.
- **Risks / study notes:** Action verbs are stateful opposites; translation must preserve directionality.

### `sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Translation for Task Manager applet (tasks, grouping, context menu, media controls).
- **Important symbols/config:** Extensive `ConfigAppearance.qml`/`ConfigBehavior.qml` options, context menu window actions, activity/desktop pinning, tooltip/media volume controls.
- **Dependencies:** KWin window model, activities/desktops, MPRIS/media controls, recent files/places backend.
- **Integration role:** Central multitasking surface in panel.
- **Risks / study notes:** Very high complexity; many conditional sentence fragments and accessibility strings. Regression risk if terms diverge between config and runtime menus.

### `sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget.
- **Important symbols/config:** State strings (`Emptying…`, item counts), context menu (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** Trash KIO backend/status updates.
- **Integration role:** Simple status/action widget for trash management.
- **Risks / study notes:** Minor typo likely in Korean translation of “Emptying…” (“바우는 중…”) worth QA review.

### `sources/desktop/plasma-desktop/po/ko/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Translation for Window List applet.
- **Important symbols/config:** Active app display mode, open-on-hover delay, window filters (desktop/activity/screen/minimized), sorting modes.
- **Dependencies:** Window model (KWin) and panel/desktop placement context.
- **Integration role:** Alternate task-switching/list widget.
- **Risks / study notes:** Includes different behavior constraints by panel orientation and desktop placement; hints must stay accurate.

### `sources/desktop/plasma-desktop/po/ko/plasma_runner_keys.po`
- **Purpose:** Localization for KRunner “keys” runner (shortcut lookup).
- **Important symbols/config:** Usage tip pattern `:q:`, action/app label format `%1 - %2`.
- **Dependencies:** KRunner plugin architecture and shortcut metadata.
- **Integration role:** Command/search UX for discovering keyboard shortcuts.
- **Risks / study notes:** Small but format-sensitive; placeholder punctuation impacts readability.

### `sources/desktop/plasma-desktop/po/ko/plasma_runner_kwin.po`
- **Purpose:** Translation for KRunner command opening KWin debug console.
- **Important symbols/config:** Command title + description.
- **Dependencies:** KRunner + KWin debug console availability.
- **Integration role:** Developer/debug entrypoint via launcher.
- **Risks / study notes:** Very stale PO revision (2016) against 2025 template suggests possible drift.

### `sources/desktop/plasma-desktop/po/ko/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for runner commands opening Plasma/KWin interactive consoles (with optional script path).
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, `... :q:`), action descriptions.
- **Dependencies:** KRunner + scripting/interactive console components for Plasma and KWin.
- **Integration role:** Power-user/dev scripting entrypoint.
- **Risks / study notes:** Also stale (2012 revision); highest chance of untranslated or outdated semantics.

### `sources/desktop/plasma-desktop/po/ko/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major localization file for Plasma shell desktop, panel configuration, widget explorer, lock screen, activity manager, and edit mode UX.
- **Important symbols/config:** Large QML surface under `contents/` (configuration dialogs, panel settings, lockscreen, explorer); many action labels and accessibility strings.
- **Dependencies:** Plasma shell core, activities, panel/layout management, widget infrastructure, lockscreen auth/media.
- **Integration role:** Primary string catalog for desktop shell interaction and configuration.
- **Risks / study notes:** Extremely broad/high-impact; consistency and accessibility phrasing are critical. Includes many deprecated strings useful for historical behavior mapping.

### `sources/desktop/plasma-desktop/po/ko/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry point.
- **Important symbols/config:** “Configure Panel…” action label and accessible description.
- **Dependencies:** Panel toolbox QML.
- **Integration role:** Minimal bridge into panel configuration UI.
- **Risks / study notes:** Tiny file; alignment with other “Open Panel configuration UI” strings should be maintained.

### `sources/desktop/plasma-desktop/po/ko/plasmaactivitymanager.po`
- **Purpose:** Localization for activity manager time-based recency labels and activity switching actions.
- **Important symbols/config:** Relative-time plural forms (months/days/hours/minutes), “Walk through activities” actions.
- **Dependencies:** Activity usage statistics model (`sortedactivitiesmodel.cpp`) and switcher backend.
- **Integration role:** Supports recency grouping and keyboard/activity navigation UX.
- **Risks / study notes:** Old revision (2016) vs newer POT; recency phrase naturalness and plural handling should be revalidated.

