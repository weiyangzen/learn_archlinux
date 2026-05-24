# Research: sources/desktop/plasma-desktop/po/fy/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012065-7fe51cc9edde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-desktop/po/fy/kaccess.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/kaccess.po)
- **Purpose:** Frisian localization for the `kaccess` accessibility helper (AccessX state changes, confirmation prompts, feature toggles, notifications).
- **Important symbols/config:** Strings tied to `kaccess.cpp` and `main.cpp`; key-state announcements (`Shift`, `Control`, `Alt`, `Meta`, `Super`, `Hyper`, locks), shortcut category name, and activation/deactivation multi-feature prompt templates with `%1..%4`.
- **Dependencies:** Integrates with keyboard accessibility features (Sticky/Slow/Bounce/Mouse keys), system notifications/dialogs, and screen reader toggle action.
- **Integration role:** User-facing messaging layer for runtime a11y behavior changes and consent dialogs.
- **Risks / study notes:** Contains untranslated/fuzzy entries and very old PO revision metadata vs new POT date; verify `%` placeholders and consistency of key terminology across modern UI text.

### [sources/desktop/plasma-desktop/po/fy/kcm_access.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/kcm_access.po)
- **Purpose:** Localization for the Accessibility KCM (System Settings module), including keyboard/mouse a11y, bell, zoom/magnifier, invert, screen reader, shake pointer, colorblindness correction.
- **Important symbols/config:** Extensive `.kcfg` option labels and QML UI strings; Wayland-specific zoom gesture note; Orca setup/error strings (`gsettings`, `orca --setup`); many category titles in `ui/main.qml`.
- **Dependencies:** KWin effects/plugins, Orca screen reader tooling, notification KCM, keyboard gesture framework.
- **Integration role:** Primary configuration surface for Plasma accessibility features, with many contextual tooltips and accessibility labels.
- **Risks / study notes:** Large amount of empty/fuzzy Frisian translations indicates major drift; this file should be prioritized for l10n refresh and QA because it covers high-impact accessibility UX.

### [sources/desktop/plasma-desktop/po/fy/kcm_desktoppaths.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/kcm_desktoppaths.po)
- **Purpose:** Localization for desktop/user-folder path settings (Desktop, Documents, Downloads, Videos, Pictures, Music, Public, Templates, Projects).
- **Important symbols/config:** `ui/main.qml` labels/tooltips and `ui/UrlRequester.qml` action text.
- **Dependencies:** User-directory path management (likely XDG user dirs) and file-location picker UI.
- **Integration role:** Defines wording for where Plasma stores/opens common content categories.
- **Risks / study notes:** Several fuzzy/empty strings and old terminology (“path” vs “folder” migration); check consistency with current KDE naming conventions and migration prompts.

### [sources/desktop/plasma-desktop/po/fy/kcm_kded.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/kcm_kded.po)
- **Purpose:** Localization for background services manager KCM (`kded6`) start/stop and autoload control.
- **Important symbols/config:** Service start/stop failure strings, status filters (All/Running/Not Running), section headers (Startup/Load-on-Demand), and inline diagnostics when `kded6` is unavailable/restarted.
- **Dependencies:** KDE service manager daemon (`kded6`) and service metadata.
- **Integration role:** User-visible control plane for daemon-managed background services.
- **Risks / study notes:** Newer operational/error text appears untranslated; there is also a source-string typo (“saved changed”) surfaced in translation stream, worth upstream note.

### [sources/desktop/plasma-desktop/po/fy/kcm_keyboard.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/kcm_keyboard.po)
- **Purpose:** Localization for keyboard KCM: layouts, switching behavior, key repeat, NumLock startup behavior, and keyboard preview app.
- **Important symbols/config:** `bindings.cpp` actions (next/last-used/specific layout), `xkboptionsmodel` plural strings, `Switching.qml` policy and shortcut text, `LayoutDialog.qml` labels.
- **Dependencies:** XKB layout/model data, Plasma shortcut infrastructure, X11/Wayland behavior differences, `tastenbrett` preview tool.
- **Integration role:** Governs text for core input-configuration workflows and shortcut discoverability.
- **Risks / study notes:** Many untranslated/fuzzy entries in newly expanded QML UI; verify placeholder safety and policy wording, especially for legacy shortcut paths and accessibility labels.

### [sources/desktop/plasma-desktop/po/fy/kcm_smserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/kcm_smserver.po)
- **Purpose:** Localization for session management KCM (logout confirmation, restore mode, ignored apps, firmware/UEFI reboot handoff).
- **Important symbols/config:** `smserversettings.kcfg` labels; `ui/main.qml` groups for General, Session Restore, Firmware; “Restart Now” and firmware-entry status messages.
- **Dependencies:** Session restore subsystem and firmware reboot API/path.
- **Integration role:** Controls user-facing semantics for login restoration and shutdown/restart behavior.
- **Risks / study notes:** New strings are largely untranslated; terminology precision matters here because options are safety-critical and stateful.

### [sources/desktop/plasma-desktop/po/fy/kcm_solid_actions.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/kcm_solid_actions.po)
- **Purpose:** Localization for Solid device action editor (create/edit/remove per-device actions and matching predicates).
- **Important symbols/config:** Predicate types, property match modes, command template placeholders (`%f`, `%d`, `%i`), parse/validation errors, desktop-file generator metadata.
- **Dependencies:** Solid hardware abstraction, action desktop files, predicate parser/editor UI.
- **Integration role:** Text layer for advanced removable-device automation rules.
- **Risks / study notes:** Mostly populated but includes fuzzy/typo-prone older translations; verify technical terms (“predicate”, “device interface”, placeholder semantics) to avoid user misconfiguration.

### [sources/desktop/plasma-desktop/po/fy/kcmkclock.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/kcmkclock.po)
- **Purpose:** Localization for Date/Time KCM, including automatic time and timezone handling.
- **Important symbols/config:** `dateandtime.ui` labels, help text in `dtime.cpp`, runtime error messages in `main.cpp` (NTP/time/timezone set failures).
- **Dependencies:** System time services, timezone data, privilege/auth path for system clock modification.
- **Integration role:** User-facing system time control and diagnostics.
- **Risks / study notes:** New failure strings are untranslated; ensure error wording is clear since this module frequently involves privileged operations and user troubleshooting.

### [sources/desktop/plasma-desktop/po/fy/kcmmouse.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/kcmmouse.po)
- **Purpose:** Localization for mouse/pointer KCM, including per-device settings and extra-button bindings.
- **Important symbols/config:** Backend/device lifecycle errors in `kcm.cpp` and `kwin_wl_backend.cpp`; QML options for swapping buttons, pointer acceleration, scroll behavior, middle-button scrolling, and binding capture flows.
- **Dependencies:** Backend abstraction (notably KWin Wayland path), pointer device hotplug events, input stack.
- **Integration role:** Dynamic per-device UI and diagnostics for pointer configuration.
- **Risks / study notes:** Large untranslated surface in modern QML text; especially important for device error handling and binding prompts where ambiguity causes support churn.

### [sources/desktop/plasma-desktop/po/fy/knetattach.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/knetattach.po)
- **Purpose:** Localization for the network-folder wizard (WebDAV, SSH/FISH, FTP, SMB attachment).
- **Important symbols/config:** Guided setup copy in `knetattach.cpp`; wizard fields in `.ui` (name/user/server/port/protocol/folder/encoding/encryption); connect/save actions.
- **Dependencies:** KIO network protocols and remote path connection workflow.
- **Integration role:** First-run UX for creating reusable remote-folder links.
- **Risks / study notes:** Mostly translated, but some newer/field labels remain empty; check protocol/security wording for clarity and correctness.

### [sources/desktop/plasma-desktop/po/fy/plasma_applet_org.kde.desktopcontainment.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/plasma_applet_org.kde.desktopcontainment.po)
- **Purpose:** Localization for desktop containment/folder-view applet configuration and runtime menus.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), icon arrangement/sorting/view-mode controls, previews, typing behavior, context menu actions (refresh, trash actions, properties), and folder plugin menu labels.
- **Dependencies:** Plasma folder model/plugin, activities, places, trash integration, file previews.
- **Integration role:** Core desktop icon/file interaction text layer for containment behavior.
- **Risks / study notes:** Very high translation churn with many empty/fuzzy entries; many context-sensitive strings (`@action`, `@item`, accessibility hints) require careful disambiguation during l10n refresh.

### [sources/desktop/plasma-desktop/po/fy/plasma_applet_org.kde.plasma.pager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/plasma_applet_org.kde.plasma.pager.po)
- **Purpose:** Localization for the virtual desktop/activity pager widget.
- **Important symbols/config:** General config toggles (outlines/icons/current screen/wrap), layout mode, text-display mode, selection behavior, tooltip pluralization, context menu actions for activity/desktop management.
- **Dependencies:** Plasma virtual desktop and activity subsystems.
- **Integration role:** Navigation/overview widget text for multi-desktop and multi-activity workflows.
- **Risks / study notes:** Multiple new strings (including plural tooltip lines) are untranslated; maintain clear distinction between “activity” and “virtual desktop” in Frisian terminology.

### [sources/desktop/plasma-desktop/po/fy/plasma_applet_org.kde.plasma.taskmanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/plasma_applet_org.kde.plasma.taskmanager.po)
- **Purpose:** Localization for Task Manager widget appearance/behavior, media controls, task grouping/sorting, and window/context actions.
- **Important symbols/config:** Config QML for grouping/sorting/click-wheel behavior/filters; context menu window-management actions; audio mute/unmute controls; “Recent Places/Downloads/Connections” actions.
- **Dependencies:** Window manager controls, activities/desktops, media session/audio stream integration, places/recent-files backend.
- **Integration role:** High-traffic panel component; translation quality directly affects core daily navigation.
- **Risks / study notes:** Very large set of newly introduced untranslated strings and nuanced sentence fragments; high priority for glossary-consistent, context-aware localization QA.

### [sources/desktop/plasma-desktop/po/fy/plasma_applet_org.kde.plasma.trash.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fy/plasma_applet_org.kde.plasma.trash.po)
- **Purpose:** Localization for Trash widget status and menu actions.
- **Important symbols/config:** State labels (`Emptying…`, item count plural, `Empty`), menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** Trash backend and file-manager integration.
- **Integration role:** Small but frequently visible status/action applet.
- **Risks / study notes:** Coverage is better than larger files, but some newer action labels remain untranslated; quick win candidate in a broader Frisian localization pass.

