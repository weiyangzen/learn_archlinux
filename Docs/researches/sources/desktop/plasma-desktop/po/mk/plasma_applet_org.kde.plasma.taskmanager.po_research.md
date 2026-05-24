# Research: sources/desktop/plasma-desktop/po/mk/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012149-d25018f92b42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/mk/kaccess.po`
- **Purpose:** Macedonian localization for `kaccess` (runtime Accessibility daemon/tool), especially AccessX gesture prompts, modifier/lock-key state notifications, and activation/deactivation confirmation dialogs.
- **Important symbols/configuration:** Strings map to `kaccess.cpp` and `main.cpp`, including gesture policy UI (`Change Settings Without Asking`, confirmation modes), feature names (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), and a global shortcut category (`Accessibility`).
- **Dependencies/integration role:** Tightly coupled to keyboard accessibility behavior in the runtime service; works with KDE notification/shortcut systems and System Settings text that references AccessX.
- **Risks:** Very old translation revision (2010) vs recent POT (2026); multiple empty/fuzzy entries (e.g., “Toggle Screen Reader On and Off”, category labels) suggest mixed-language UI and potential accessibility confusion.
- **Study notes:** This file is behavior-critical because it localizes safety/confirmation prompts for accessibility toggles; prioritize completion and review of warning/confirmation wording consistency.

### `sources/desktop/plasma-desktop/po/mk/kcm_access.po`
- **Purpose:** Localization for the Accessibility KCM (`kcm_access`), covering keyboard/mouse accessibility, bell, zoom/magnifier, screen reader, colorblindness correction, invert/shake-pointer effects.
- **Important symbols/configuration:** Rich coverage of `.kcfg` labels (settings schema) and QML UI texts (`ui/*.qml`), including Orca launch/setup errors, KWin effect toggles, Wayland-only zoom-scroll hint, and activation shortcut semantics.
- **Dependencies/integration role:** Integrates with KWin effects, screen reader tooling (Orca/gsettings), Notifications KCM, and keyboard gesture infrastructure shared with `kaccess`.
- **Risks:** Many untranslated and fuzzy strings across core controls; accessibility options can become partially unreadable in mk locale, increasing configuration error risk for users with impairments.
- **Study notes:** Because it localizes both schema labels and interactive guidance/tooltips, prioritize high-impact paths: enable/disable toggles, error states, and platform-specific constraints (Wayland/X11 hints).

### `sources/desktop/plasma-desktop/po/mk/kcm_desktoppaths.po`
- **Purpose:** Localization for desktop/user-paths KCM (desktop, documents, downloads, videos, pictures, music, public, templates, projects).
- **Important symbols/configuration:** Strings tied to `ui/main.qml` and `ui/UrlRequester.qml`; mostly modern “folder” terminology and accessible tooltip/description text.
- **Dependencies/integration role:** Connected to user directory configuration (XDG-style paths) used by file dialogs and desktop shell behavior.
- **Risks:** Stale translation age with several fuzzy entries; inaccurate folder semantics can mislead path assignment (especially Public/Templates/Projects).
- **Study notes:** Verify terminology consistency between old “path” wording and current “folder” UX language to avoid mixed phrasing in one screen.

### `sources/desktop/plasma-desktop/po/mk/kcm_kded.po`
- **Purpose:** Localization for background services manager KCM (`kded6` service control UI).
- **Important symbols/configuration:** Error strings for start/stop failures in `kcmkded.cpp`; QML includes service filters (all/running/not running), startup toggle actions, and guidance inline messages.
- **Dependencies/integration role:** Frontend to KDE service manager daemon (`kded6`), with runtime status and service lifecycle controls.
- **Risks:** A key error string has likely typo in source text (“saved changed”); fuzzy mk entries and old revision reduce clarity during service-management failures.
- **Study notes:** Ensure failure/action strings are fully translated and unambiguous since users depend on them during troubleshooting.

### `sources/desktop/plasma-desktop/po/mk/kcm_keyboard.po`
- **Purpose:** Localization for keyboard KCM: layout management, switching behavior, repeat settings, model selection, and shortcut configuration.
- **Important symbols/configuration:** Strings span C++ (`bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`) and extensive QML (`main.qml`, `Switching.qml`, `LayoutDialog.qml`, phone variant). Includes layout scope policy, OSD, legacy shortcut notes, and preview app messaging.
- **Dependencies/integration role:** Integrates with XKB configuration, global shortcuts, tray indicator behavior, and possibly Wayland/X11-specific switching semantics.
- **Risks:** Many untranslated/fuzzy modern strings; users may misunderstand critical switching policy and shortcut behavior, especially mixed old/new labels.
- **Study notes:** Prioritize translation of action labels and policy descriptions (`All windows` vs `Current window`, “Legacy Shortcuts”) because they directly alter keyboard behavior scope.

### `sources/desktop/plasma-desktop/po/mk/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, restore mode, ignored apps, firmware reboot-to-setup).
- **Important symbols/configuration:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) plus QML text for session restore modes and firmware-entry options.
- **Dependencies/integration role:** Connects Plasma session restore/autostart behavior and system firmware reboot requests (UEFI/firmware setup flow).
- **Risks:** Untranslated/fuzzy strings in critical reboot/session controls may cause accidental behavior changes at login/logout.
- **Study notes:** High priority on explanatory text for ignored-app syntax and firmware options to prevent misconfiguration with system-level consequences.

### `sources/desktop/plasma-desktop/po/mk/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM (time/date editing, timezone, automatic time/NTP controls).
- **Important symbols/configuration:** Mix of legacy `.ui`/C++ strings (`dateandtime.ui`, `dtime.cpp`, `main.cpp`) including permission/admin context and failures for NTP/time/timezone setting.
- **Dependencies/integration role:** Interfaces with privileged system time services and timezone configuration backend.
- **Risks:** Error/status strings for failed time operations are partly untranslated; this can block diagnosis when privileged operations fail.
- **Study notes:** Validate consistency between old explanatory prose and current shorter error texts; ensure admin/permission messaging remains clear in mk locale.

### `sources/desktop/plasma-desktop/po/mk/kcmmouse.po`
- **Purpose:** Localization for mouse/pointer KCM, including device backend errors, pointer speed/acceleration, scroll behavior, and extra-button bindings.
- **Important symbols/configuration:** C++ backend/runtime diagnostics (`kcm.cpp`, Wayland backend), plus QML for device selection, handedness swap, middle-click emulation, scrolling modes, and button-to-key binding flow.
- **Dependencies/integration role:** Depends on backend-specific device stacks (explicit Wayland backend mention) and live hotplug/disconnect handling.
- **Risks:** Untranslated runtime error messages reduce recoverability when backend/device initialization fails; accessibility/performance tooltips may be missed.
- **Study notes:** Prioritize backend failure and hotplug/disconnect messages; these are essential for support triage and user self-recovery.

### `sources/desktop/plasma-desktop/po/mk/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (`knetattach`) for WebDAV, SSH/FISH, FTP, and SMB shortcuts/bookmarks.
- **Important symbols/configuration:** Wizard guidance from `knetattach.cpp` and `knetattach.ui`; includes protocol-specific instructions, save/connect actions, encryption toggle, encoding, and icon creation.
- **Dependencies/integration role:** Integrates with KDE network KIO protocols and file manager access to remote locations.
- **Risks:** Old translation and legacy wording; protocol labels/instructions are mostly present, but any stale terminology can confuse modern network workflows.
- **Study notes:** This file appears comparatively complete; check only newer/changed fields (e.g., protocol label wording) for consistency.

### `sources/desktop/plasma-desktop/po/mk/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder-view applet configuration and desktop icon context actions.
- **Important symbols/configuration:** Large scope across config QML, folder model/actions, and view-properties menu; covers location source, filtering, icon layout/sort, previews, rename behavior, trash actions, link-target errors.
- **Dependencies/integration role:** Central integration point between Plasma desktop shell, file management actions, KRunner activation behavior, and Trash interactions.
- **Risks:** Many fuzzy/untranslated entries in high-traffic desktop UX; mixed-language context menus/settings likely. Includes warning string about too many desktop files, important for performance guidance.
- **Study notes:** Prioritize context-menu actions and config toggles first (sorting, arrange, previews, trash/open/properties), then long tooltips/help text.

### `sources/desktop/plasma-desktop/po/mk/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for Pager widget (virtual desktops/activities overview, switching, and related context menu actions).
- **Important symbols/configuration:** QML config for layout orientation, text display mode, wrapping navigation, current-desktop selection behavior, and widget context menu (`Add/Remove Virtual Desktop`, activities config).
- **Dependencies/integration role:** Integrates with virtual desktop manager and activity manager; reflects workspace navigation semantics.
- **Risks:** Multiple untranslated modern strings may cause ambiguous behavior settings, especially around current desktop/activity click actions.
- **Study notes:** Ensure precise translation of behavior options (“does nothing” vs “shows desktop”) to prevent unintended workspace actions.

### `sources/desktop/plasma-desktop/po/mk/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet, including appearance/behavior settings, task grouping/sorting, context menu window actions, recent items, and media/audio controls.
- **Important symbols/configuration:** Extensive QML + backend strings: grouping policies, scroll/middle-click behavior, filtering by desktop/activity/screen, panel-hidden attention behavior, pin/unpin actions, window management actions, tooltip audio controls.
- **Dependencies/integration role:** Deeply integrated with window manager semantics, activities/desktops, notification counts, media session control, places/recent files providers.
- **Risks:** Very large number of untranslated entries in a primary daily-use UI; interaction-heavy options become hard to configure correctly, and mixed language in context menus is likely.
- **Study notes:** Highest-priority localization target in this batch due to breadth and action density; start with behavior options and context menu actions that trigger window-management side effects.

### `sources/desktop/plasma-desktop/po/mk/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget state and actions (open, empty, settings).
- **Important symbols/configuration:** Minimal QML surface (`main.qml`) with status states (`Emptying…`, item count pluralization, `Empty`) and menu actions.
- **Dependencies/integration role:** Integrates with trash backend and desktop widget menu.
- **Risks:** Small file but user-visible frequently; untranslated modern entries (e.g., settings label) can produce inconsistent widget UX.
- **Study notes:** Quick-win file for completeness: finish remaining untranslated states/actions and validate plural forms for item count.

