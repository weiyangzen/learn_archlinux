# Research: sources/desktop/plasma-desktop/po/kk/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012136-d0ec0e274852`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/kk/kaccess.po`
- **Purpose:** Kazakh localization for the `kaccess` accessibility runtime component (AccessX gestures, modifier/lock key state messages, activation/deactivation prompts).
- **Important symbols/config:** Strings tied to `kaccess.cpp` and `main.cpp`; includes `%1..%4` placeholders in confirmation dialogs; `Plural-Forms: nplurals=1; plural=0;`.
- **Dependencies:** Integrates with keyboard accessibility features (Sticky/Slow/Bounce/Mouse keys), notifications/dialog flows, and shortcut category naming.
- **Integration role:** User-facing safety/confirmation layer when accessibility state changes are triggered by gestures or apps.
- **Risks:** Very old translation revision (2009) vs POT 2026; several empty/fuzzy entries (e.g., “Toggle Screen Reader On and Off”, “Accessibility” context) and some awkward/possibly incorrect wording in activation prompts.

## `sources/desktop/plasma-desktop/po/kk/kcm_access.po`
- **Purpose:** Kazakh localization for the Accessibility KCM UI (keyboard, bell, mouse navigation, zoom/magnifier, screen reader, colorblindness correction, invert, shake pointer).
- **Important symbols/config:** Heavy coverage of `*.kcfg` keys and many QML contexts (`@option:check`, `@label`, `@title`), plus Orca launch/errors and KWin effect toggles.
- **Dependencies:** Depends on KWin effects, Orca, notification config KCM, and keyboard/mouse accessibility subsystems.
- **Integration role:** Translates both settings metadata and runtime UI labels/tooltips for modern QML-based accessibility configuration.
- **Risks:** PO revision is 2008 while POT is 2026; large volume of untranslated strings and fuzzy legacy carryover likely causes mixed-language UI and accessibility regressions for KK users.

## `sources/desktop/plasma-desktop/po/kk/kcm_desktoppaths.po`
- **Purpose:** Localization for Desktop Paths KCM (XDG user directories like Desktop/Documents/Downloads/Videos/Pictures/etc.).
- **Important symbols/config:** QML labels and tooltips for folder pickers, including “Projects folder” and “Choose new location”.
- **Dependencies:** Tied to desktop-path management logic and URL requester UI.
- **Integration role:** Governs how default file dialog/save/open targets are described to users.
- **Risks:** Old revision (2009) with fuzzy entries; potential terminology drift (“path” vs “folder”), and incomplete translation for new labels/tooltips.

## `sources/desktop/plasma-desktop/po/kk/kcm_device_automounter.po`
- **Purpose:** Localization for removable device automount KCM.
- **Important symbols/config:** `AutomountUnknownDevices`, per-device overrides (`On Login`, `On Attach`), model groups (“All/Attached/Disconnected Devices”), “Forget Device”.
- **Dependencies:** Device model backend (`DeviceModel.cpp`) and KCM UI state logic for remembered/unknown devices.
- **Integration role:** Explains policy precedence and per-device behavior in automount decisions.
- **Risks:** PO from 2011; multiple fuzzy updates and wording flips (notably checked/unchecked semantics) increase risk of misleading policy descriptions.

## `sources/desktop/plasma-desktop/po/kk/kcm_kded.po`
- **Purpose:** Localization for background services manager KCM (`kded6` services).
- **Important symbols/config:** Start/stop failure strings, service filtering (“All/Running/Not Running”), startup toggle actions.
- **Dependencies:** Service manager daemon (`kded6`) and QML status messaging.
- **Integration role:** User control/diagnostics for startup and on-demand services.
- **Risks:** Stale translation (2011) with new 2026 strings mostly untranslated; typo-like source text appears (“saved changed”), and mixed localization could obscure service-state errors.

## `sources/desktop/plasma-desktop/po/kk/kcm_keyboard.po`
- **Purpose:** Localization for keyboard KCM (layout switching, model selection, repeat behavior, switching policies, shortcut config, preview).
- **Important symbols/config:** `bindings.cpp` actions, `xkboptionsmodel.cpp` shortcut counts, extensive QML labels for switching behavior and per-window/per-app policies.
- **Dependencies:** XKB/model metadata, keybindings infrastructure, preview app (`tastenbrett`), and layout switcher logic.
- **Integration role:** Central translation layer for both hardware keyboard behavior and multilingual layout workflows.
- **Risks:** Very old PO (2013) vs modern QML strings; many fuzzy entries and new accessibility labels missing; placeholder integrity (`%1`) must be preserved in hotkey labels.

## `sources/desktop/plasma-desktop/po/kk/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, session restore mode, ignored apps, firmware reboot options).
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and QML firmware restart messages.
- **Dependencies:** Session manager, shutdown/restart UX, and firmware setup request path (UEFI/firmware screen).
- **Integration role:** Communicates restoration semantics and shutdown behavior at login/logout lifecycle boundaries.
- **Risks:** PO from 2010; many new strings untranslated; sensitive wording around session restore and firmware boot targets may confuse users if partially localized.

## `sources/desktop/plasma-desktop/po/kk/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device actions editor (rules/predicates + action command execution).
- **Important symbols/config:** Predicate types (property match, conjunction/disjunction, interface match), `%f/%d/%i` command expansions, add/edit/remove action UI.
- **Dependencies:** Solid device interface classes, predicate parser, desktop action descriptors.
- **Integration role:** Enables user-defined device-triggered actions with condition trees.
- **Risks:** Outdated PO (2011); some fuzzy modernized labels (“Edit…”, “Add…”), and translation precision is critical for predicate logic comprehension.

## `sources/desktop/plasma-desktop/po/kk/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM (manual time/date, timezone, auto sync/NTP-related messaging).
- **Important symbols/config:** `setDateTimeAuto`, date/time tab labels, errors for setting NTP/time/timezone.
- **Dependencies:** System time services/polkit pathways and timezone backend.
- **Integration role:** User-facing messaging for privileged system clock operations.
- **Risks:** PO revision 2013; newer operational error strings are untranslated; inaccurate localization can hide permission/state failure causes.

## `sources/desktop/plasma-desktop/po/kk/kcmmouse.po`
- **Purpose:** Localization for mouse/pointer KCM (device selection, handedness, speed/acceleration, scrolling, extra button bindings).
- **Important symbols/config:** Backend/device failure messages, per-device enablement, “extra button” binding flow, scroll inversion and drag-scroll options.
- **Dependencies:** Backend selection (`kwin_wl` etc.), pointer device hotplug handling, keybinding integration.
- **Integration role:** Bridges hardware-specific pointer settings to QML UX and error handling.
- **Risks:** Old PO (2011) with many new strings untranslated; backend error paths likely surface English-only messages in failure cases.

## `sources/desktop/plasma-desktop/po/kk/knetattach.po`
- **Purpose:** Localization for network folder wizard (WebDAV/SSH/Fish/FTP/SMB).
- **Important symbols/config:** Protocol-specific setup instructions, server/user/port/path fields, save/connect actions.
- **Dependencies:** KIO network protocols and wizard UI flow.
- **Integration role:** Guides users through creating persistent remote folder entries.
- **Risks:** Stale PO (2011); lower churn than other files, but protocol guidance text must remain precise to avoid connection misconfiguration.

## `sources/desktop/plasma-desktop/po/kk/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet configuration and desktop context actions.
- **Important symbols/config:** Config pages (Location/Icons/Filter), sort/arrangement/view mode options, previews, trash/file actions, link-target warnings.
- **Dependencies:** Folder model/view, file operations, preview plugins, desktop containment UI.
- **Integration role:** Defines user interaction language for desktop icons, file filtering, sorting, and desktop context menus.
- **Risks:** Heavy surface area + old PO (2013); many modern contexts untranslated; action strings in file ops are high-impact and must preserve semantics.

## `sources/desktop/plasma-desktop/po/kk/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff application launcher (favorites, places, power/session actions, layout/config options).
- **Important symbols/config:** `tools.js` favorites/activity actions, config options for list/grid display and sidebar placement, search/plugin config button.
- **Dependencies:** App launcher model, activities, session/power controls, search plugins.
- **Integration role:** Front-door UI text for launching apps and session actions.
- **Risks:** PO revision 2013 vs actively evolving UI; many new strings missing; inconsistent capitalization style shifts (“Add to Favorites” etc.) may produce uneven UX.

## `sources/desktop/plasma-desktop/po/kk/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet (appearance, list orientation, font, context menu actions).
- **Important symbols/config:** Font chooser flow, panel icon size behavior, show/hide/config/reload/exit IM actions.
- **Dependencies:** Input method framework integration and panel rendering behavior.
- **Integration role:** User controls for IME panel visualization and lifecycle commands.
- **Risks:** Old PO (2012) with modern strings untranslated; menu actions are operational, so partial localization may reduce discoverability.

## `sources/desktop/plasma-desktop/po/kk/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Layout modes, text display modes, behavior when selecting current desktop/activity, context menu actions for desktop/activity management.
- **Dependencies:** Virtual desktop manager, activity manager, pager QML rendering.
- **Integration role:** Workspace navigation and overview text layer.
- **Risks:** PO from 2013; new QML accessibility and tooltip strings likely untranslated; ambiguous “activity vs desktop” wording requires careful consistency.

## `sources/desktop/plasma-desktop/po/kk/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for activity manager launcher applet.
- **Important symbols/config:** Appearance choices (current activity icon/name), tooltip text, configure activities menu action.
- **Dependencies:** Activity manager service and applet tooltip/context menu.
- **Integration role:** Entry point to activity switching/management.
- **Risks:** Small file but stale (2011); untranslated modern contexts can leave mixed-language tooltips.

## `sources/desktop/plasma-desktop/po/kk/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop”/minimize-all applet including peek mode.
- **Important symbols/config:** Toggle actions (“Minimize All Windows” vs “Restore Windows”), peek behavior labels/tooltips, accessibility indicator label.
- **Dependencies:** Window management actions and applet state toggles.
- **Integration role:** Quick global window-state control from panel/desktop.
- **Risks:** PO revision 2010; modern action text currently largely untranslated, which can obscure destructive-looking global actions.

