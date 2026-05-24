# Research: sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012384-15dad5bea207`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

**Cross-file observations**
- All files are Walloon (`wa`) PO catalogs for Plasma Desktop components.
- `POT-Creation-Date` is 2025–2026, while many `PO-Revision-Date` values are 2008–2012: substantial localization drift is likely.
- Many entries are `fuzzy` or have empty `msgstr`, so mixed-language UI is a key risk.

### [sources/desktop/plasma-desktop/po/wa/kaccess.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/kaccess.po)
- **Purpose:** Runtime accessibility notifications/dialogs for `kaccess` (AccessX features, modifier/lock key state changes, confirmation prompts).
- **Important symbols/config:** Strings tied to `kaccess.cpp` and `main.cpp`; includes feature names (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`) and activation/deactivation templates with `%1..%4`.
- **Dependencies/integration:** Used by the accessibility daemon and shortcut category labels in Plasma.
- **Risks/study notes:** New entries like “Toggle Screen Reader On and Off” and modern category labels are untranslated/fuzzy; placeholder-heavy confirmation strings should be reviewed for grammar under plural/compound cases.

### [sources/desktop/plasma-desktop/po/wa/kcm_access.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/kcm_access.po)
- **Purpose:** Localization for Accessibility KCM UI (QML) plus multiple `.kcfg` schemas.
- **Important symbols/config:** Keys across bell, keyboard filters, mouse navigation, screen reader, zoom/magnifier, invert, shake pointer, color blindness correction; Orca error strings (`gsettings`, `orca --setup`).
- **Dependencies/integration:** Bridges KCM frontend (`ui/*.qml`) with stored config (`kcfg`) and KWin effects/Orca.
- **Risks/study notes:** Very high untranslated volume in newly added QML labels/tooltips; Wayland-specific zoom gesture text requires precise wording.

### [sources/desktop/plasma-desktop/po/wa/kcm_desktoppaths.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/kcm_desktoppaths.po)
- **Purpose:** KCM for user directory path labels/tooltips (Desktop, Documents, Downloads, Videos, etc.).
- **Important symbols/config:** `ui/main.qml` folder fields and `ui/UrlRequester.qml` “Choose new location”.
- **Dependencies/integration:** Likely maps to XDG user-dir settings exposed in Plasma settings.
- **Risks/study notes:** Many renamed modern labels (“folder” terminology) are fuzzy/untranslated; older obsolete strings show significant UX text evolution.

### [sources/desktop/plasma-desktop/po/wa/kcm_device_automounter.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/kcm_device_automounter.po)
- **Purpose:** Automount policy UI for removable devices.
- **Important symbols/config:** `DeviceAutomounterKCM.ui` explanatory logic; `DeviceModel.cpp` columns/states (`On Login`, `On Attach`, known/attached/disconnected devices, `UDI: %1`).
- **Dependencies/integration:** Integrates with Solid device model and per-device automount overrides.
- **Risks/study notes:** Core policy explanation paragraphs are untranslated; “remembered vs unknown device” behavior needs careful terminology consistency.

### [sources/desktop/plasma-desktop/po/wa/kcm_kded.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/kcm_kded.po)
- **Purpose:** Background services manager (`kded6`) KCM text.
- **Important symbols/config:** Start/stop failure messages; service filtering (`All Services`, `Running`, `Not Running`); startup auto-load toggles.
- **Dependencies/integration:** Talks to KDE Service Manager daemon; reflects daemon running state and restart side effects.
- **Risks/study notes:** New diagnostics/status strings mostly untranslated; message “saved changed” appears source-odd and worth upstream check.

### [sources/desktop/plasma-desktop/po/wa/kcm_keyboard.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/kcm_keyboard.po)
- **Purpose:** Keyboard KCM (layout switching, model/layout selection, repeat behavior, shortcut setup).
- **Important symbols/config:** `bindings.cpp` switch actions; `tastenbrett` preview warnings; QML for layout list, spare layouts, switching scopes, legacy shortcuts.
- **Dependencies/integration:** XKB model/layout infrastructure, global shortcuts, tray indicator behavior.
- **Risks/study notes:** Many newly added accessible labels are untranslated; scope wording (`all windows`, `current window`) is behavior-critical.

### [sources/desktop/plasma-desktop/po/wa/kcm_smserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/kcm_smserver.po)
- **Purpose:** Session management KCM (logout confirmation, restore policy, ignored apps, firmware reboot option).
- **Important symbols/config:** `smserversettings.kcfg` (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and firmware-related inlinemessages.
- **Dependencies/integration:** Session restore subsystem plus firmware/UEFI restart request pathway.
- **Risks/study notes:** Firmware UI strings untranslated; ignored-app identifier guidance is detailed and should stay precise.

### [sources/desktop/plasma-desktop/po/wa/kcm_solid_actions.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/kcm_solid_actions.po)
- **Purpose:** Editor for Solid device-triggered custom actions.
- **Important symbols/config:** Predicate types (`Property Match`, conjunction/disjunction, interface match), validation errors, command placeholders `%f`, `%d`, `%i`.
- **Dependencies/integration:** Solid device interfaces, desktop action definitions, predicate parser.
- **Risks/study notes:** Validation/help text quality directly affects safe action authoring; placeholder documentation is partly untranslated.

### [sources/desktop/plasma-desktop/po/wa/kcmkclock.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/kcmkclock.po)
- **Purpose:** Date/time KCM text (manual time/date, timezone, auto time via NTP).
- **Important symbols/config:** `dateandtime.ui`, `dtime.cpp` explanatory/help text, `main.cpp` operational error messages.
- **Dependencies/integration:** Time-setting backend privileges and NTP/timezone services.
- **Risks/study notes:** Modern failure strings are untranslated; old obsolete text suggests backend/error behavior changed over time.

### [sources/desktop/plasma-desktop/po/wa/kcmmouse.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/kcmmouse.po)
- **Purpose:** Mouse/pointer settings KCM including extra-button bindings.
- **Important symbols/config:** Backend/device lifecycle errors (`kwin_wl_backend`, load/save/hotplug/disconnect), QML controls for speed, acceleration, scroll behavior, middle-button drag scroll.
- **Dependencies/integration:** Backend abstraction (Wayland KWin backend indicated), per-device configuration UI.
- **Risks/study notes:** Operational error texts are untranslated (high support impact); new contextual-help text is extensive and should be verified for clarity.

### [sources/desktop/plasma-desktop/po/wa/knetattach.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/knetattach.po)
- **Purpose:** Network Folder Wizard localization (WebDAV, SSH/FISH, FTP, SMB).
- **Important symbols/config:** Instructional per-protocol onboarding text; fields for name/user/server/port/protocol/folder/encoding; save/connect actions.
- **Dependencies/integration:** KIO network protocols and connection validation.
- **Risks/study notes:** Several key guidance/error strings untranslated, reducing first-run usability.

### [sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.desktopcontainment.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.desktopcontainment.po)
- **Purpose:** Desktop containment / folder view applet localization (config + runtime menus/actions).
- **Important symbols/config:** Config pages `Location`, `Icons`, `Filter`; sorting/arrangement/view mode/preview toggles; folder actions (`Refresh`, `Empty Trash`, `Show Target`, `Properties`).
- **Dependencies/integration:** Plasma containment QML, folder plugin model, trash and file operations.
- **Risks/study notes:** Very broad UI surface with many fuzzy/untranslated strings; accessibility/status notifications (e.g., too many desktop files warning) deserve priority.

### [sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.plasma.pager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.plasma.pager.po)
- **Purpose:** Virtual desktop/activity pager widget text and config.
- **Important symbols/config:** Layout mode, text display mode, “select current desktop/activity” behavior, context menu actions for activities and virtual desktops.
- **Dependencies/integration:** Plasma activities + virtual desktop managers.
- **Risks/study notes:** Activity-vs-desktop wording is easy to mistranslate; new tooltip/context strings are mostly untranslated.

### [sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.plasma.showdesktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.plasma.showdesktop.po)
- **Purpose:** Show Desktop widget (minimize-all and peek modes).
- **Important symbols/config:** `Restore Windows`, `Minimize All Windows`, `Peek at Desktop`, and accessibility indicator label.
- **Dependencies/integration:** Window-management operations through Plasma/KWin behavior.
- **Risks/study notes:** Nearly all active UI strings are untranslated; semantic distinction between “peek” and “minimize all” should be preserved.

### [sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.plasma.taskmanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.plasma.taskmanager.po)
- **Purpose:** Task Manager widget localization (appearance/behavior config, context menus, tooltips, media/audio controls).
- **Important symbols/config:** Group/sort/filter options; panel-layout behavior; task actions (pin/unpin, move across desktops/activities, window ops); recent files/places actions.
- **Dependencies/integration:** Task/window model, KWin actions, activities/desktops, media session and per-task audio stream controls.
- **Risks/study notes:** Largest untranslated set in this group; many sentence-fragment options rely on context and can break UX if mistranslated.

### [sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.plasma.trash.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.plasma.trash.po)
- **Purpose:** Trash widget title/status and menu commands.
- **Important symbols/config:** Status states (`Emptying…`, `One item/%1 items`, `Empty`) and actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies/integration:** Trash backend and widget menu action wiring.
- **Risks/study notes:** New status/action labels mostly fuzzy/untranslated; “Empty” noun/verb contexts must stay distinct.

### [sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.plasma.windowlist.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/plasma_applet_org.kde.plasma.windowlist.po)
- **Purpose:** Window List widget config and empty-state/runtime labels.
- **Important symbols/config:** Active-app display mode, hover-open delay, window scope filters, sort strategies.
- **Dependencies/integration:** Window list model; panel orientation and desktop/activity/screen filtering.
- **Risks/study notes:** Most modern settings are untranslated; orientation-specific constraints (“icons only on vertical panel”) should be checked for clarity.

### [sources/desktop/plasma-desktop/po/wa/plasma_runner_plasma-desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/wa/plasma_runner_plasma-desktop.po)
- **Purpose:** KRunner runner keywords/descriptions for opening Plasma or KWin interactive consoles.
- **Important symbols/config:** Keywords `desktop console`, `wm console`, plus `:q:` pattern for script path argument.
- **Dependencies/integration:** KRunner command matching and console-launch actions.
- **Risks/study notes:** Keyword localization affects discoverability; verify whether localized + original aliases are both expected for user workflows.

