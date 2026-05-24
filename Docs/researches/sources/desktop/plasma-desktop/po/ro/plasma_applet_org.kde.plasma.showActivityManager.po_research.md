# Research: sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012231-f53cd259adb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ro/kcm_touchpad.po`
- **Purpose:** Romanian localization for the Touchpad KCM (device management + gesture/scroll/tap UI + backend error paths).
- **Important symbols/config:** Backend failures (`kwinwaylandbackend.cpp`, `xlibbackend.cpp`), KCM lifecycle errors (`kcm.cpp`), rich QML option labels/tooltips in `ui/main.qml` (acceleration, scrolling modes, tap-and-drag, click emulation).
- **Dependencies:** Tied to Wayland/X11 backends, KCM controller logic, and QML controls via `msgctxt` semantics.
- **Integration role:** User-facing text for touchpad behavior configuration and runtime device hotplug/disconnect messaging.
- **Risks / study notes:** Large obsolete (`#~`) block indicates significant historical UI churn; check terminology consistency (“tap”, “click mijlociu”, “natural scrolling”) and accelerator/tooltip clarity after upstream option changes.

## `sources/desktop/plasma-desktop/po/ro/kcm_touchscreen.po`
- **Purpose:** Romanian strings for Touchscreen KCM.
- **Important symbols/config:** “Automatic” mapping, display target formatting `%1 - (%2,%3 %4×%5)`, device enabled state, empty-state placeholders.
- **Dependencies:** `kcmtouchscreen.cpp` model formatting + `ui/main.qml` form labels.
- **Integration role:** Maps touchscreen devices to displays in multi-monitor setups.
- **Risks / study notes:** Small file but high impact on setup UX; verify placeholder/label brevity and coordinate-format readability.

## `sources/desktop/plasma-desktop/po/ro/kcm_workspace.po`
- **Purpose:** Localization for Workspace behavior KCM (clicking, scrolling, drag/drop, tablet mode, OSD/tooltips).
- **Important symbols/config:** QML groups for “Plasma/Scrolling/Clicking/Touch”; multiple `.kcfg` entries (`kdeglobals`, `kwinsettings`, `plasmasettings`) including `singleClick`, `smoothScroll`, `tabletMode`, `primarySelection`.
- **Dependencies:** QML frontend + KConfig-backed settings schemas.
- **Integration role:** Central UX behavior toggles that affect shell and app interaction patterns.
- **Risks / study notes:** Contains restart-required messaging for middle-click paste; ensure consistency between runtime messages and actual backend requirement on Wayland/X11.

## `sources/desktop/plasma-desktop/po/ro/kcmkclock.po`
- **Purpose:** Romanian translations for Date/Time KCM.
- **Important symbols/config:** UI tab labels, automatic time toggle, timezone tab, privilege-related help text, failure messages for NTP/timezone/time set operations.
- **Dependencies:** `.ui` forms (`dateandtime.ui`) + backend (`main.cpp`, `dtime.cpp`).
- **Integration role:** Presents privileged system time operations and explanatory guidance.
- **Risks / study notes:** `PO-Revision-Date` (2024) lags `POT-Creation-Date` (2026) → likely untranslated/new strings elsewhere; verify administrative wording and legacy root-centric phrasing.

## `sources/desktop/plasma-desktop/po/ro/kcmmouse.po`
- **Purpose:** Mouse/pointing-device KCM localization.
- **Important symbols/config:** Backend selection/load/save/default errors, extra-button binding workflow (`ui/bindings.qml`), pointer speed/acceleration/scroll controls in `ui/main.qml`.
- **Dependencies:** Wayland backend (`kwin_wl_backend.cpp`), KCM controller, QML forms.
- **Integration role:** User control of core pointing behavior and button-to-key mappings.
- **Risks / study notes:** Complex action phrasing for binding dialogs; verify consistency with touchpad KCM terminology to reduce cognitive mismatch.

## `sources/desktop/plasma-desktop/po/ro/kcmqtquicksettings.po`
- **Purpose:** Expert-level QtQuick rendering settings KCM localization.
- **Important symbols/config:** Warning banner, backend choices (`Automatic`, `OpenGL`, `Software`, `Vulkan`), render loop (`Basic`, `Threaded`), force core profile toggle.
- **Dependencies:** Qt Widgets `.ui` form bound to KConfig keys (`kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`).
- **Integration role:** Low-level rendering override for Plasma shell behavior/performance.
- **Risks / study notes:** Safety warning is critical; ensure no ambiguity that can encourage unsafe changes.

## `sources/desktop/plasma-desktop/po/ro/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** Protocol-specific instructions in `knetattach.cpp`, wizard labels/fields in `knetattach.ui`, connect/save actions.
- **Dependencies:** Qt Wizard UI + KIO network protocols.
- **Integration role:** Onboarding flow for remote locations into file manager ecosystem.
- **Risks / study notes:** HTML tag issue appears in Romanian strings (`<b>...<b>` not closed as `</b>`); worth checking markup correctness in translation.

## `sources/desktop/plasma-desktop/po/ro/org.kde.plasma.emojier.po`
- **Purpose:** Emoji Selector app localization.
- **Important symbols/config:** Search/history actions, skin tone variants, copy actions, category names from `emojicategory.cpp`, passive copy notifications.
- **Dependencies:** QML UI (`CategoryPage.qml`, `Emojier.qml`) + app metadata (`app/emojier.cpp`).
- **Integration role:** Emoji browsing/selection utility integrated with clipboard workflow.
- **Risks / study notes:** Keep tone labels short and consistent; ensure emoji+text mixed labels remain accessible/readable.

## `sources/desktop/plasma-desktop/po/ro/plasma-desktop-sddm-theme.po`
- **Purpose:** Romanian strings for Plasma SDDM login theme.
- **Important symbols/config:** Username/password placeholders, login buttons, power/session actions, keyboard/session chooser labels, caps lock/login failure statuses.
- **Dependencies:** SDDM QML files (`Main.qml`, `Login.qml`, button components).
- **Integration role:** Pre-session authentication and power control UX.
- **Risks / study notes:** Authentication wording must be unambiguous; verify consistency between “Log in/Log In” dual strings.

## `sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for Desktop containment / Folder View configuration and desktop context actions.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), sorting/arrangement modes, previews, typing behavior, folder model menu actions (`Refresh`, `Empty Trash`, `Show Target`), performance warning for too many desktop items.
- **Dependencies:** QML config pages + C++ folder plugin (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Integration role:** Governs desktop-as-folder behavior, icon layout, and context menu operations.
- **Risks / study notes:** Very broad surface; obsolete blocks show frequent UX refactors. Validate action wording parity between config UI and runtime context menus.

## `sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.panel.po`
- **Purpose:** Strings for panel applet editing overlay.
- **Important symbols/config:** Remove/configure/show-alternatives actions, spacer width + flexible size, panel edit entry point.
- **Dependencies:** `ConfigOverlay.qml`, `main.qml`.
- **Integration role:** Inline panel edit affordances.
- **Risks / study notes:** Small but interaction-critical; ensure concise labels for cramped panel menus.

## `sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Keyboard layout applet localization.
- **Important symbols/config:** Display style selection, no-flag fallback, link to keyboard KCM configuration.
- **Dependencies:** QML config files.
- **Integration role:** Panel indicator setup for layout/flag/label representation.
- **Risks / study notes:** Contains fuzzy obsolete state in historical entries; verify current “label vs flag” UX terminology.

## `sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Application menu (Kicker) localization.
- **Important symbols/config:** Favorites/activity actions (`code/tools.js`), menu appearance/behavior/search options in `ConfigGeneral.qml`, dark mode preference, “New!” app badges.
- **Dependencies:** QML menu representations + JS helpers.
- **Integration role:** Classic launcher UX with configurable categories and search behavior.
- **Risks / study notes:** Many option strings overlap with Kickoff; maintain cross-launcher term consistency to avoid user confusion.

## `sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Kickoff launcher localization.
- **Important symbols/config:** Icon/label customization, list/grid presentation controls, sidebar position, favorites behavior, power/session button groups, search plugin config.
- **Dependencies:** QML components (`ConfigGeneral.qml`, delegates, pages) + JS tools.
- **Integration role:** Main app launcher for many Plasma setups.
- **Risks / study notes:** Dense options + accessibility strings; check symmetry of left/right labels and sentence-fragment translations.

## `sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Input method panel applet localization.
- **Important symbols/config:** Appearance page, IM list orientation, custom font choice, panel icon sizing strategy, context menu actions (reload/exit/configure IM).
- **Dependencies:** QML config/context components.
- **Integration role:** Frontend for input method switching/status inside Plasma.
- **Risks / study notes:** Font summary formatting `%1 %2 pt` should stay robust across locales.

## `sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Virtual desktop/activity pager applet localization.
- **Important symbols/config:** Layout and text display modes, navigation wrapping, current desktop/activity selection behavior, overflow tooltip pluralization, context actions to add/remove desktops.
- **Dependencies:** QML config + runtime pager UI.
- **Integration role:** Workspace navigation and overview.
- **Risks / study notes:** Activity-vs-desktop wording must remain precise; plural tooltip forms are important for correctness.

## `sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** “Show Activity Manager” applet localization.
- **Important symbols/config:** Icon style choices, show current activity title toggle, tooltip/help strings, configure activities action.
- **Dependencies:** Simple QML config/main files.
- **Integration role:** Quick entry point to activity management.
- **Risks / study notes:** Minimal file; ensure current-activity phrasing matches activity manager module terminology.

## `sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** “Show Desktop / Minimize All / Peek” applet localization.
- **Important symbols/config:** Toggle actions for minimize-all vs restore, peek-on/off semantics, accessible indicator naming.
- **Dependencies:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`.
- **Integration role:** Fast desktop exposure workflows.
- **Risks / study notes:** Different semantics (minimize vs temporary move-away) must stay clearly distinguished.

## `sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Large localization surface for Task Manager applet (appearance, grouping, sorting, context menus, media controls).
- **Important symbols/config:** Behavior/appearance config pages, grouped-click actions, scroll behavior, filtering by desktop/activity/screen, rich window context menu actions, tooltip audio controls/volume.
- **Dependencies:** Backend C++ (`backend.cpp`) + extensive QML (`Config*`, `ContextMenu`, `Task`, `ToolTipInstance`).
- **Integration role:** Core window/task interaction hub in Plasma panels.
- **Risks / study notes:** Highest regression risk due to many sentence fragments and mode-dependent labels; verify consistency between config text and runtime behavior descriptions.

## `sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Trash applet localization.
- **Important symbols/config:** Title/status states (`Emptying`, item count pluralization, `Empty`), context actions (`Open`, `Empty`, settings).
- **Dependencies:** `main.qml`.
- **Integration role:** Lightweight panel/desktop entry for trash operations.
- **Risks / study notes:** Short but plural forms and verb/noun disambiguation of “Empty” are important.

## `sources/desktop/plasma-desktop/po/ro/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Window List applet localization.
- **Important symbols/config:** Active-app display mode, hover-open delay with ms suffix/plurals, window filters, sorting strategies, empty-state placeholder.
- **Dependencies:** `ConfigGeneral.qml`, `main.qml`.
- **Integration role:** Alternative task/window switcher widget.
- **Risks / study notes:** Conditional applicability notes (vertical panel/desktop mode) should remain explicit to avoid misleading users.

## `sources/desktop/plasma-desktop/po/ro/plasma_runner_keys.po`
- **Purpose:** KRunner “keys” plugin localization for shortcut discovery.
- **Important symbols/config:** Usage tip pattern `:q:` and result label format `%1 - %2`.
- **Dependencies:** `keysrunner.cpp`.
- **Integration role:** Command/search runner guidance and result rendering.
- **Risks / study notes:** Query-help wording should stay terse and discoverable.

## `sources/desktop/plasma-desktop/po/ro/plasma_runner_kwin.po`
- **Purpose:** KRunner plugin text for opening KWin debug console.
- **Important symbols/config:** Single command label + description.
- **Dependencies:** `kwin-runner.cpp`.
- **Integration role:** Developer/debug access entry via runner.
- **Risks / study notes:** PO revision is old vs pot date; likely low churn but verify no new strings missing.

## `sources/desktop/plasma-desktop/po/ro/plasma_runner_plasma-desktop.po`
- **Purpose:** KRunner plugin localization for Plasma/KWin interactive console commands.
- **Important symbols/config:** Keywords (`desktop console`, `wm console`, `:q:` variants) and action descriptions for opening consoles with script paths.
- **Dependencies:** `plasma-desktop-runner.cpp`.
- **Integration role:** Script/debug workflow integration through runner.
- **Risks / study notes:** Very old translation metadata; likely candidate for refresh and terminology modernization.

## `sources/desktop/plasma-desktop/po/ro/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Major shell-level localization (activity manager, widget config dialogs, panel settings/edit mode, widget explorer, lock screen UI).
- **Important symbols/config:** Extensive QML across `contents/configuration/*`, `contents/explorer/*`, `contents/lockscreen/*`, `contents/views/*`; includes layout/wallpaper/panel visibility/opacity/floating/shortcuts and lock screen actions/media controls.
- **Dependencies:** Plasma shell QML modules, KCM links, widget metadata/licensing surfaces.
- **Integration role:** Foundation strings for desktop shell management and lock-screen interaction.
- **Risks / study notes:** Very high breadth; prioritize validation of accessibility texts (`@info:whatsthis`, accessible names), destructive actions (“Delete Panel”), and mode-dependent panel options.

## `sources/desktop/plasma-desktop/po/ro/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Minimal localization for panel toolbox entry.
- **Important symbols/config:** “Configure Panel…” action name + accessible description.
- **Dependencies:** `contents/ui/main.qml`.
- **Integration role:** Gateway action into panel configuration UI.
- **Risks / study notes:** Keep exact wording aligned with panel configuration labels elsewhere for navigational consistency.

