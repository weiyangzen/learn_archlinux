# Research: sources/desktop/plasma-desktop/po/hr/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012077-8bd05d36fbff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/hr/kaccess.po`
- **Purpose:** Croatian localization for the `kaccess` accessibility helper (AccessX state changes, confirmation dialogs, startup metadata).
- **Important symbols/config:** Modifier/locking key status strings; AccessX feature names (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`); shortcut category and “Toggle Screen Reader On and Off”.
- **Dependencies/integration:** Bound to `kaccess.cpp`/`main.cpp` runtime notifications and shortcut UI in Plasma accessibility flow.
- **Risks:** Several fuzzy/untranslated entries; likely mistranslations for Win key active/inactive lines (translated as Alt); old PO revision vs new POT can leave new UX partially English.
- **Study notes:** Verify `%1..%4` placeholder ordering in activation/deactivation prompts and consistency with `kcm_access.po`.

## `sources/desktop/plasma-desktop/po/hr/kcm_access.po`
- **Purpose:** Localization for Accessibility KCM (keyboard/mouse filters, screen reader, zoom, invert, bell, color correction, shake pointer).
- **Important symbols/config:** Many `kcfg` labels (e.g., `StickyKeys`, `BounceKeys`, `Enable Screen Reader`, plugin toggles); QML sections (`ActivationShortcuts`, `Bell`, `KeyboardFilters`, `ZoomMagnifier`, etc.).
- **Dependencies/integration:** Integrates with KWin effects, Orca (`orca --setup`, gsettings), notifications KCM, and Wayland/X11 capability messaging.
- **Risks:** Large untranslated surface and fuzzy legacy strings; plural/unit strings (`ms`, `min`) partly empty can degrade UI.
- **Study notes:** High-value review target because it spans most accessibility settings and shares terminology with `kaccess.po`.

## `sources/desktop/plasma-desktop/po/hr/kcm_desktoppaths.po`
- **Purpose:** Localization for Desktop Paths KCM (XDG-like folder locations).
- **Important symbols/config:** Folder labels/tooltips for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects; `Choose new location`.
- **Dependencies/integration:** Used by QML UI controlling default filesystem locations used across Plasma apps.
- **Risks:** Many fuzzy strings from old wording; semantic drift (“path” vs “folder”) may cause inconsistent terminology.
- **Study notes:** Check consistency with current Plasma wording and accessibility-friendly tooltip phrasing.

## `sources/desktop/plasma-desktop/po/hr/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount settings.
- **Important symbols/config:** UI help for remembered vs unknown devices; per-device columns (`Automount Device`, `On Login`, `On Attach`); model categories (`All Known Devices`, `Attached`, `Disconnected`).
- **Dependencies/integration:** Hooks into device model (`DeviceModel.cpp`) and automount policy in Plasma/Solid stack.
- **Risks:** Fuzzy updates around negation logic (“when this is not checked…”); mistranslating these can invert policy meaning.
- **Study notes:** Prioritize correctness of policy text over stylistic polish.

## `sources/desktop/plasma-desktop/po/hr/kcm_kded.po`
- **Purpose:** Localization for Background Services (`kded6`) manager KCM.
- **Important symbols/config:** Start/stop failure messages; service filters (`All Services`, `Running`, `Not Running`); startup toggle accessibility text.
- **Dependencies/integration:** Directly surfaces kded service control state and restart side effects.
- **Risks:** New critical status/info strings mostly untranslated; operational error text must be clear.
- **Study notes:** Verify wording around automatic restart/start-stop behavior to avoid user confusion.

## `sources/desktop/plasma-desktop/po/hr/kcm_keyboard.po`
- **Purpose:** Localization for Keyboard KCM (layouts, switching, repeat, model, bindings).
- **Important symbols/config:** Global actions in `bindings.cpp`; layout dialog strings; switching policy/options; repeat delay/rate labels; XKB option summary (`%1 shortcut(s)`).
- **Dependencies/integration:** Integrates with XKB, KWin/Plasma shortcut stack, and `tastenbrett` keyboard preview tool.
- **Risks:** Many fuzzy/untranslated UI strings; mixed old/new vocabulary can confuse layout switching behavior.
- **Study notes:** Validate all `%1` substitutions and sentence-fragment labels (“… affects”, “or”) used in QML composition.

## `sources/desktop/plasma-desktop/po/hr/kcm_smserver.po`
- **Purpose:** Localization for Session/Logout behavior KCM, including firmware reboot option.
- **Important symbols/config:** `smserversettings.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`); session restore radio options; firmware-entry toggle/status.
- **Dependencies/integration:** Session manager behavior, app exclusion parsing, firmware reboot request flow.
- **Risks:** Untranslated status messages and technical firmware wording; exclusion-field guidance is syntax-sensitive.
- **Study notes:** Confirm clarity of “ignored applications” format examples (desktop file IDs vs X11 executable names).

## `sources/desktop/plasma-desktop/po/hr/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor.
- **Important symbols/config:** Action editor UI (parameter types, predicate logic, command template vars `%f/%d/%i`), validation errors, action list controls.
- **Dependencies/integration:** Solid `DeviceInterface` condition parsing and desktop-action generation workflow.
- **Risks:** At least one apparent semantic error in translation (`must contain` rendered as “must not contain”); correctness here affects rule meaning.
- **Study notes:** Re-check all predicate comparison strings and technical terms (“conjunction/disjunction/interface match”).

## `sources/desktop/plasma-desktop/po/hr/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM.
- **Important symbols/config:** Auto date-time toggle, Date/Time tabs, timezone tab, runtime errors for NTP/time/timezone updates.
- **Dependencies/integration:** System time-setting backend (privileged), timezone service, NTP configuration.
- **Risks:** New runtime error messages mostly untranslated; older explanatory text references legacy privilege model.
- **Study notes:** Focus on actionable error clarity (“Unable to set current time/timezone/NTP settings”).

## `sources/desktop/plasma-desktop/po/hr/kcmmouse.po`
- **Purpose:** Localization for pointer/mouse/touchpad-like pointing device settings in Plasma.
- **Important symbols/config:** Backend/load/save error messages; extra-button binding workflow; pointer speed/acceleration/scroll settings; left-handed swap and middle emulation.
- **Dependencies/integration:** Backend selection (`kwin_wl` mentioned), dynamic device attach/detach handling, task-specific QML dialogs.
- **Risks:** Many untranslated diagnostics and controls; behavior-impact warnings (extra 50ms latency, middle-drag scrolling interference) should be localized clearly.
- **Study notes:** Validate terminology consistency between device-level options and binding subdialog.

## `sources/desktop/plasma-desktop/po/hr/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (`knetattach`).
- **Important symbols/config:** Protocol-specific instructions (WebDAV/SSH/FTP/SMB), server/user/port/protocol/folder/encoding fields, connect/save actions.
- **Dependencies/integration:** KIO network protocols and bookmark-like network location setup.
- **Risks:** Mostly old translations; newer labels like `Protocol` may remain untranslated.
- **Study notes:** Check protocol guidance text accuracy and consistency of “Save & Connect” wording.

## `sources/desktop/plasma-desktop/po/hr/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet and its config/menus.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), icon arrangement/sort/view options, typing behavior, preview plugins, folder model context actions.
- **Dependencies/integration:** Core Plasma desktop shell, folder model, KIO actions (open/move/trash/properties), activities/places integration.
- **Risks:** Very broad untranslated/fuzzy set; action/menu mistranslations can affect discoverability and destructive operations.
- **Study notes:** High-priority file for QA because it covers daily desktop interactions and many contextual menu strings.

## `sources/desktop/plasma-desktop/po/hr/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet.
- **Important symbols/config:** Appearance page, IM list orientation, custom font selection, panel icon scaling, context menu actions (`Configure`, `Reload`, `Exit Input Method`).
- **Dependencies/integration:** IM framework bridge (kimpanel) inside Plasma panel.
- **Risks:** Most modern strings untranslated; can leave mixed-language IM UI.
- **Study notes:** Keep labels compact due panel-space constraints.

## `sources/desktop/plasma-desktop/po/hr/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager widget.
- **Important symbols/config:** General options (window outlines/icons/current screen/wrap), layout mode, text display mode, current-desktop/activity click behavior, context menu actions.
- **Dependencies/integration:** KWin virtual desktop/activity data and pager interaction logic.
- **Risks:** Activity vs desktop wording ambiguity if untranslated/inconsistent.
- **Study notes:** Validate plural tooltip strings and accessible labels for desktop sections.

## `sources/desktop/plasma-desktop/po/hr/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop” widget (minimize-all and peek modes).
- **Important symbols/config:** `Restore Windows`/`Minimize All Windows`; `Peek at Desktop` toggles; accessibility indicator label.
- **Dependencies/integration:** KWin window state management (minimize/restore/move-away behavior).
- **Risks:** New mode-distinguishing strings currently untranslated, reducing feature clarity.
- **Study notes:** Ensure wording clearly differentiates temporary peek vs full minimize-all.

## `sources/desktop/plasma-desktop/po/hr/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet, including behavior/appearance settings, context menus, tooltips, media controls.
- **Important symbols/config:** Grouping/sorting policies, task filtering, scroll/middle-click behaviors, pin/unpin, move-to-desktop/activity actions, recent-files/places actions, audio mute controls.
- **Dependencies/integration:** KWin task model, Activities, Places, MPRIS/media, audio stream control, panel layout logic.
- **Risks:** Large untranslated and sentence-fragment-heavy UI; small wording errors can change behavior semantics.
- **Study notes:** Prioritize config sentence fragments and menu actions users invoke frequently.

## `sources/desktop/plasma-desktop/po/hr/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget.
- **Important symbols/config:** Status texts (`Emptying…`, item count, `Empty`), context menu (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies/integration:** Plasma applet + KIO trash backend.
- **Risks:** Minor but visible untranslated modern strings; plural quality matters for status line.
- **Study notes:** Ensure action/status distinction is preserved (“Empty” verb vs state).

## `sources/desktop/plasma-desktop/po/hr/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List widget.
- **Important symbols/config:** Active-app display mode, hover-open delay, window filters (desktop/activity/screen/minimized), sort modes, empty placeholder.
- **Dependencies/integration:** KWin window tracking and panel/desktop placement behavior.
- **Risks:** Many untranslated config hints and accessibility labels; mode constraints (vertical panel/desktop) should be understandable.
- **Study notes:** Check combined sentence fragments and hover-delay unit/plural handling.

