# Research: sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012086-a1e96b1bd045`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/id/kcm_workspace.po`
- **Purpose:** Indonesian localization for Workspace Behavior KCM (clicking, scrolling, drag/drop, tablet mode, Plasma tooltip/OSD behavior).
- **Important symbols/config:** UI strings map to `ui/main.qml`; config keys referenced from `workspaceoptions_kdeglobalssettings.kcfg`, `workspaceoptions_kwinsettings.kcfg`, `workspaceoptions_plasmasettings.kcfg` (e.g., `singleClick`, `dndBehavior`, `smoothScroll`, `tabletMode`, `primarySelection`, OSD/tooltip toggles).
- **Dependencies/integration:** Bridges System Settings UI text with KDE globals, KWin, and Plasma settings backends.
- **Risks:** Multiple `#, fuzzy` entries and several empty `msgstr` values indicate partial/stale translation; wording drift around “Touch Mode”→“Tablet Mode”; old obsolete strings suggest ongoing UX migration.
- **Study notes:** Cross-check current QML labels/usagetips for consistency and untranslated group titles.

### `sources/desktop/plasma-desktop/po/id/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM (manual time/date edits, auto time/NTP, timezone operations, error reporting).
- **Important symbols/config:** Strings from `dateandtime.ui`, `dtime.cpp`, `main.cpp` including failure paths (`Unable to set current time/timezone/NTP settings`).
- **Dependencies/integration:** UI + backend actions likely mediated via privileged system services (time/timezone/NTP).
- **Risks:** PO revision (2024) behind POT (2026); old removed NTP/server strings indicate historical backend transitions.
- **Study notes:** Verify whether auth/polkit and timezone UX strings changed upstream and need refresh.

### `sources/desktop/plasma-desktop/po/id/kcmmouse.po`
- **Purpose:** Localization for pointer device KCM (device enablement, buttons, acceleration, scrolling, extra button bindings).
- **Important symbols/config:** Backend errors in `kcm.cpp`/`kwin_wl_backend.cpp`; UI in `ui/main.qml` and `ui/bindings.qml` (swap buttons, middle-click emulation, acceleration, inverted scroll, drag-to-scroll).
- **Dependencies/integration:** Depends on backend selection (Wayland/KWin backend visible), per-device runtime hotplug/disconnect flow.
- **Risks:** Several fuzzy strings and some untranslated entries; terminology inconsistency (`perangkat/peranti`, `restart` phrasing) may hurt UX clarity.
- **Study notes:** Validate translation around new accessibility/context-help text and middle-button drag caveats.

### `sources/desktop/plasma-desktop/po/id/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced Plasma QtQuick rendering settings KCM.
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; options include Automatic/OpenGL/Software/Vulkan and Basic/Threaded loop.
- **Dependencies/integration:** Tied to Qt Scene Graph/render loop runtime behavior used by Plasma shell/components.
- **Risks:** High-impact warning text exists, but stale translation date may miss newer backend labels/semantics.
- **Study notes:** Confirm “Open GL” naming style and whether “GL Core Profile” help text is sufficient in Indonesian.

### `sources/desktop/plasma-desktop/po/id/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB attachment).
- **Important symbols/config:** Wizard pages and protocol-specific prompts in `knetattach.cpp` and `knetattach.ui`; actions `Save & Connect` / `Connect`.
- **Dependencies/integration:** Integrates with KDE network places/remotes and protocol handlers.
- **Risks:** Very old PO revision (2019) vs 2025 POT; likely untranslated/newer strings and outdated language tone.
- **Study notes:** Re-review protocol labels and connection error wording for modern KDE networking stack.

### `sources/desktop/plasma-desktop/po/id/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector applet/app (search, categories, recents, skin tones, copy actions).
- **Important symbols/config:** UI in `app/ui/*.qml`; category labels from `emojicategory.cpp`; supports variant picker and history clearing.
- **Dependencies/integration:** Clipboard actions, category taxonomy, emoji skin-tone variant menus.
- **Risks:** Several untranslated strings (skin tone labels, variant prompts, empty-state variants); fuzzy markers present.
- **Study notes:** Ensure consistency between menu labels and accessibility contexts (`@action`, `@label`, `@title`).

### `sources/desktop/plasma-desktop/po/id/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme (login form, session/layout selector, power actions).
- **Important symbols/config:** QML strings in `Login.qml`, `Main.qml`, `KeyboardButton.qml`, `SessionButton.qml`.
- **Dependencies/integration:** Used by SDDM greeter with keyboard layout/session menus and suspend/restart/shutdown controls.
- **Risks:** PO revision is old (2022) with many fuzzy/untranslated modern context-tagged strings.
- **Study notes:** Prioritize auth/status/action strings to avoid login-screen mixed-language UX.

### `sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for Folder View/desktop containment configuration and desktop context operations.
- **Important symbols/config:** Extensive `package/contents/ui/*.qml` config labels (location/icons/filter/sorting/previews/typing behavior), folder model actions in `plugins/folder/*.cpp`.
- **Dependencies/integration:** Connects desktop folder view UI with file operations, trash, sorting/arrangement, previews, and notifications.
- **Risks:** Many fuzzy strings; some new labels empty (`Typing on the desktop`, `Activates KRunner`); high surface area raises consistency risk.
- **Study notes:** Check parity between config dialog labels and runtime context menu strings.

### `sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel applet-level edit overlay actions.
- **Important symbols/config:** `ConfigOverlay.qml` and `main.qml` entries for remove/configure/alternatives and spacer sizing.
- **Dependencies/integration:** Used within panel edit mode and widget manipulation menus.
- **Risks:** Small file but fuzzy markers indicate context updates not fully reviewed.
- **Study notes:** Validate accessibility phrasing (“Open Panel configuration ui”) for consistent capitalization/style.

### `sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout indicator applet configuration.
- **Important symbols/config:** `qml/configGeneral.qml` options for display style, fallback “No flag available”, and launching keyboard KCM.
- **Dependencies/integration:** Integrates with keyboard layouts subsystem and `kcm_keyboard`.
- **Risks:** Some fuzzy strings; possible ambiguity between showing code/flag/label.
- **Study notes:** Verify shortest placeholder translation requirement is respected.

### `sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for classic application launcher (Kicker).
- **Important symbols/config:** Favorites/activity actions in `code/tools.js`; extensive `ConfigGeneral.qml` options (sorting, categories, search expansion, dark mode preference, new-app highlighting).
- **Dependencies/integration:** Integrates with activities, search plugins, app metadata, and menu rendering modes.
- **Risks:** Mix of translated/untranslated recent features (`New!`, dark mode/help text); fuzzy remnants.
- **Study notes:** Compare with Kickoff terms to keep launcher family terminology aligned.

### `sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for modern Kickoff launcher (sidebar, favorites, places, power/session actions).
- **Important symbols/config:** `ConfigGeneral.qml` controls for icon/label, layout modes, sidebar position, button sets, search plugins, newly-installed badge.
- **Dependencies/integration:** Integrates with panel orientation logic, search KCM, places/history models, and launcher action menus.
- **Risks:** Several fuzzy/new strings; mixed translation freshness despite 2025 revision.
- **Study notes:** Focus on accessibility/usability strings (tooltips/whatsthis) and “new app” badges.

### `sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for Input Method panel widget.
- **Important symbols/config:** Appearance config in `qml/ConfigAppearance.qml` (orientation, custom font, panel icon size); runtime menu actions in `ContextMenu.qml`.
- **Dependencies/integration:** IM framework UI bridge (show/hide/config/reload/exit input method).
- **Risks:** Old revision (2022), fuzzy strings, and some copied obsolete emoji-related old entries in removed section hint at historical churn.
- **Study notes:** Revalidate active strings against current IM backend behavior and terminology.

### `sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager widget.
- **Important symbols/config:** `configGeneral.qml` options (window outlines/icons, screen filtering, wrap navigation, layout/text modes, current desktop selection behavior); menu actions to manage activities/desktops.
- **Dependencies/integration:** Depends on virtual desktop and activity manager subsystems.
- **Risks:** Fuzzy markers on many UI labels; context-sensitive strings (activity vs desktop wording) can mistranslate if unchecked.
- **Study notes:** Verify dual-mode labels correctly switch between activity and desktop variants.

### `sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” applet and its appearance config.
- **Important symbols/config:** Icon/title display options in `ConfigAppearance.qml`; tooltip/action text in `main.qml`.
- **Dependencies/integration:** Tied directly to Activity Manager launcher action.
- **Risks:** Minor fuzzy labels; low volume but high visibility widget text.
- **Study notes:** Confirm consistency with activity terminology used in pager/shell files.

### `sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for Show Desktop / Minimize All widget.
- **Important symbols/config:** Distinguishes “Minimize All” and “Peek at Desktop” flows via `MinimizeAllController.qml` and `PeekController.qml`.
- **Dependencies/integration:** Interacts with window manager minimize/restore and temporary “peek” behavior.
- **Risks:** Mostly current, but one fuzzy accessibility label remains.
- **Study notes:** Ensure subtitle/tooltip verbs match actual behavior (restore vs temporary move-away).

### `sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for task manager widget (appearance, grouping/sorting/filtering, context menu/media controls).
- **Important symbols/config:** Large config surface in `ConfigAppearance.qml` and `ConfigBehavior.qml`; runtime menus in `ContextMenu.qml`; tooltip/audio controls in `ToolTipInstance.qml`; backend recents/place strings in `backend.cpp`.
- **Dependencies/integration:** Deep integration with windows, activities/desktops, media sessions, panel behavior, and compositor capabilities.
- **Risks:** High complexity + many fuzzy/new entries (scroll behavior modes, hide-from-screencast, wording variants) can cause inconsistent UX.
- **Study notes:** Prioritize verifying context-bound sentence fragments and pluralized action strings.

### `sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget state and actions.
- **Important symbols/config:** States `Emptying…`, item count plural forms, and menu actions (`Open`, `Empty`, `Trash Settings…`) in `main.qml`.
- **Dependencies/integration:** Connects to trash backend status and empty operation progress.
- **Risks:** Mostly healthy; one fuzzy state transition string indicates recent behavior change.
- **Study notes:** Confirm ellipsis style and status wording during asynchronous empty operation.

### `sources/desktop/plasma-desktop/po/id/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List widget config and placeholder states.
- **Important symbols/config:** `ConfigGeneral.qml` options for active-app display mode, hover-open delay, filters, sorting modes; `main.qml` empty and desktop title text.
- **Dependencies/integration:** Integrates with window model, desktop/activity/screen filters, and panel orientation constraints.
- **Risks:** Multiple untranslated strings (new config labels/options); fuzzy markers present.
- **Study notes:** Fill missing `msgstr` for new filtering/sorting modes to avoid mixed-language config UI.

### `sources/desktop/plasma-desktop/po/id/plasma_runner_kwin.po`
- **Purpose:** Localization for KRunner entry to open KWin debug console.
- **Important symbols/config:** `kwin-runner.cpp` command description/action text.
- **Dependencies/integration:** KRunner plugin targeting KWin debug tooling.
- **Risks:** Old revision (2022) but tiny surface area.
- **Study notes:** Check if any new trigger keywords were added upstream but untranslated here.

### `sources/desktop/plasma-desktop/po/id/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for KRunner keywords/actions opening Plasma/KWin interactive consoles with script paths.
- **Important symbols/config:** Keywords like `desktop console`, `wm console`, and `:q:` variants in `plasma-desktop-runner.cpp`.
- **Dependencies/integration:** KRunner plugin interface to Plasma desktop and KWin scripting consoles.
- **Risks:** Very old revision (2018); likely stale terminology and potential missing newer hints.
- **Study notes:** Recheck keyword localization policy (usually keywords often stay English for discoverability).

### `sources/desktop/plasma-desktop/po/id/plasma_shell_org.kde.plasma.desktop.po`
- **Purpose:** Core shell localization covering activities UI, widget explorer/config dialogs, panel configuration, lockscreen UI, edit mode, and general shell actions.
- **Important symbols/config:** Massive QML coverage across `contents/configuration/*`, `contents/explorer/*`, `contents/lockscreen/*`, `contents/views/*`; includes panel sizing/visibility/opacity/floating and widget management flows.
- **Dependencies/integration:** Central integration point across Plasma shell, KCMs, widgets, lockscreen, activities, and panel management.
- **Risks:** Very large, many fuzzy/new strings and some empty translations; high regression risk for accessibility labels and critical lock/login flows.
- **Study notes:** Treat as priority file for translation QA; validate sentence fragments and context-specific role tags (`@action`, `@info`, `@title`).

### `sources/desktop/plasma-desktop/po/id/plasma_toolbox_org.kde.paneltoolbox.po`
- **Purpose:** Localization for panel toolbox entry point (“Configure Panel…”).
- **Important symbols/config:** Minimal strings in `contents/ui/main.qml` for accessible name/description.
- **Dependencies/integration:** Appears in panel toolbox affordance; bridges to panel configuration UI.
- **Risks:** Old revision (2022) and fuzzy context updates.
- **Study notes:** Ensure “ui” term and capitalization align with other panel config strings.

### `sources/desktop/plasma-desktop/po/id/plasmaactivitymanager.po`
- **Purpose:** Localization for activity usage recency descriptions and activity switcher actions.
- **Important symbols/config:** Relative-time buckets/plurals in `sortedactivitiesmodel.cpp`; switcher actions in `switcherbackend.cpp`.
- **Dependencies/integration:** Used by activity manager models and keyboard/activity switching UI.
- **Risks:** Old revision (2019); plural/grammar quality matters for temporal phrases.
- **Study notes:** Verify Indonesian naturalness of time-ago phrases and typo (`berberapa`) in existing translation.

