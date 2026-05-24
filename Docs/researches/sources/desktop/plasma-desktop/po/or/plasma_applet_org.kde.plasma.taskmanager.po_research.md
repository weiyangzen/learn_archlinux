# Research: sources/desktop/plasma-desktop/po/or/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012185-211eb58924c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/or/kaccess.po`
- **Purpose:** Oriya localization catalog for the `kaccess` accessibility helper (AccessX gestures, sticky/slow/bounce/mouse keys, modifier/lock-key notifications, screen reader toggle).
- **Important symbols/config:** Strings tied to `kaccess.cpp` and `main.cpp`, including gesture confirmation policy (`Change Settings Without Asking`, confirmation dialog, deactivate-all mode) and many `%1..%4` formatted activation/deactivation prompts.
- **Dependencies:** KDE i18n (`kde-format`), KWin/Plasma accessibility stack, keyboard accessibility features (AccessX-style behavior), notification/dialog subsystems.
- **Integration role:** Provides user-facing text for runtime accessibility state changes and confirmation flows triggered by keyboard gestures or app requests.
- **Risks:** `msgstr` entries are empty, so Oriya users will likely see fallback language; placeholder-heavy strings (`%1`) are sensitive to translation mistakes; accessibility messages must remain precise.
- **Study notes:** Cross-check with `kaccess.cpp` logic paths for 1/2/3/4-feature activation/deactivation sentence variants and consistent terminology for modifier keys (Meta/Super/Hyper/AltGraph).

## `sources/desktop/plasma-desktop/po/or/kcm_access.po`
- **Purpose:** Oriya localization for the Accessibility KCM (QML UI + KConfig options for keyboard, bell, screen reader, zoom/magnifier, invert, shake pointer, colorblindness correction).
- **Important symbols/config:** Many `.kcfg` entries (`StickyKeys`, `SlowKeysDelay`, `AccessXTimeout`, `VisibleBell`, `Enabled` screen reader, etc.) and UI pages (`ActivationShortcuts.qml`, `Bell.qml`, `ZoomMagnifier.qml`, etc.).
- **Dependencies:** KDE KCM framework, QML UI, KWin effects/plugins, Orca integration (`gsettings` + `orca --setup` error strings), notifications KCM linking.
- **Integration role:** Localization layer across both configuration metadata and UI interactions; this is the primary translated text surface for accessibility settings.
- **Risks:** Empty translations reduce accessibility for Oriya users; plural forms and unit suffixes (`ms`, `min`, `px`) require careful locale handling; wayland/X11 conditional messaging must stay clear.
- **Study notes:** Review consistency between KConfig labels and QML labels for the same feature; verify wording differences between “Zoom” and “Magnify region” to avoid user confusion.

## `sources/desktop/plasma-desktop/po/or/kcm_desktoppaths.po`
- **Purpose:** Oriya localization for Desktop Paths KCM (default folders for Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** `ui/main.qml` labels/tooltips for XDG-like user directories and `ui/UrlRequester.qml` action (`Choose new location`).
- **Dependencies:** KDE KCM/QML, path requester widget, underlying desktop-path settings backend.
- **Integration role:** Translates path-description guidance in system settings where users redefine default content folders.
- **Risks:** Empty `msgstr` means no localized guidance; folder semantics must be explicit to avoid accidental path remapping.
- **Study notes:** Confirm mapping to actual config keys (likely XDG user dirs) in source code when auditing behavior.

## `sources/desktop/plasma-desktop/po/or/kcm_kded.po`
- **Purpose:** Oriya localization for Background Services KCM (`kded6` service manager UI).
- **Important symbols/config:** Error paths (`Failed to start/stop service`, `Failed to notify ... kded6`) and status/filter UI (`All Services`, `Running`, `Not Running`, startup vs load-on-demand).
- **Dependencies:** `kded6`, KDE service control APIs, QML inline message/status components.
- **Integration role:** Localizes operational service-management UX, including restart side-effects and startup autoload toggles.
- **Risks:** Operational strings are failure-critical; mistranslation could cause unsafe service toggling decisions; currently untranslated.
- **Study notes:** Check typo in source string `saved changed` (likely intended “saved changes”) before translation polishing.

## `sources/desktop/plasma-desktop/po/or/kcm_keyboard.po`
- **Purpose:** Oriya localization for Keyboard KCM (model/layout selection, switching behavior, key repeat, shortcuts, preview tool).
- **Important symbols/config:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `tastenbrett` preview warnings, and extensive QML pages (`main.qml`, `Switching.qml`, `LayoutDialog.qml`).
- **Dependencies:** XKB model/layout data, KDE shortcuts, QML UI, keyboard preview utility.
- **Integration role:** Translates both advanced keyboard-layout workflow and mobile-oriented form (`main_phone.qml`).
- **Risks:** Heavy use of accessibility labels and dynamic `%1` values; incorrect shortcut terminology can break usability; all strings currently empty.
- **Study notes:** Verify consistent terms for “layout,” “variant,” “legacy shortcuts,” and “spare layouts” across desktop and phone UIs.

## `sources/desktop/plasma-desktop/po/or/kcm_smserver.po`
- **Purpose:** Oriya localization for Session Management KCM (logout confirmation, session restore policy, ignored apps, firmware-restart flag).
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and QML options for restore modes/manual save/empty session.
- **Dependencies:** Plasma session manager, app launcher integration (“Save Session”), firmware restart request support (UEFI/firmware entry).
- **Integration role:** Localization for high-impact session/lifecycle settings, including inline status for firmware setup scheduling.
- **Risks:** Misunderstanding restore modes can cause unexpected app relaunch behavior; untranslated help text reduces safe use of `excludeApps` syntax.
- **Study notes:** Confirm platform-specific wording for UEFI vs generic firmware path is preserved during translation.

## `sources/desktop/plasma-desktop/po/or/kcmkclock.po`
- **Purpose:** Oriya localization for Date & Time KCM (`kcmkclock`).
- **Important symbols/config:** UI tab labels (`Date and Time`, `Time Zone`), auto time checkbox, and backend error strings (`Unable to change NTP settings`, set time/timezone failures).
- **Dependencies:** Time service/NTP backend, timezone management, privileged system settings operations.
- **Integration role:** Translates both interactive UI and privileged-operation failure/help messages.
- **Risks:** Time-setting text is operationally sensitive; untranslated admin warning (`root` requirement) hurts supportability.
- **Study notes:** Revisit legacy “root password” wording for modern privilege models if upstream code was modernized elsewhere.

## `sources/desktop/plasma-desktop/po/or/kcmmouse.po`
- **Purpose:** Oriya localization for Mouse KCM (device selection, pointer behavior, scroll behavior, extra-button bindings).
- **Important symbols/config:** Backend error/status strings (`kwin_wl_backend.cpp`, `kcm.cpp`) and QML sections for acceleration, scroll inversion, middle-button emulation, extra button mapping.
- **Dependencies:** Input backends (notably KWin Wayland backend), hotplug device detection, keybinding assignment UI.
- **Integration role:** Localizes troubleshooting/status messages plus per-device configuration controls.
- **Risks:** Failure-path messages are important for diagnosing backend issues; untranslated warnings about latency/interference can lead to confusing behavior.
- **Study notes:** Track which options are backend-specific (Wayland/X11 differences implied by backend naming) when validating translation context.

## `sources/desktop/plasma-desktop/po/or/knetattach.po`
- **Purpose:** Oriya localization for Network Folder Wizard (`knetattach`) used to create remote folder connections.
- **Important symbols/config:** Protocol-specific guidance strings for WebDAV/SSH(FISH)/FTP/SMB, connection failure message, wizard labels (`Name`, `User`, `Server`, `Port`, `Folder`, encryption, icon creation).
- **Dependencies:** KDE I/O protocols (KIO stack implied), Qt Wizard UI, network authentication/connectivity.
- **Integration role:** Provides localized setup flow for creating and optionally saving remote location entries.
- **Risks:** Wrong protocol/security wording can cause connection misuse; untranslated setup instructions reduce first-time usability.
- **Study notes:** Confirm terminology consistency between protocol names in radio buttons and explanatory text.

## `sources/desktop/plasma-desktop/po/or/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Oriya localization for desktop containment/folder view applet (desktop icons, folder display, sorting/filtering, previews, overlay actions).
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), folder model actions (`Refresh`, `Empty Trash`, `Show Target`, `Move to Trash`), view properties menus (sort/icon size/arrangement).
- **Dependencies:** Plasma containment framework, folder model plugin, file operations/trash integration, activities/places integration, QML config UI.
- **Integration role:** Core text surface for desktop-icon behavior and context menus in Plasma desktop containment.
- **Risks:** Large string surface + many action verbs; mistranslations can cause destructive-action confusion; performance warning text should remain clear.
- **Study notes:** Prioritize consistency between config UI labels and context-menu labels (e.g., sort/type/date terms) since users see both.

## `sources/desktop/plasma-desktop/po/or/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Oriya localization for Pager applet (virtual desktop/activity navigation and display).
- **Important symbols/config:** General options (window outlines/icons/current screen/wrap navigation), layout mode, text-display mode, behavior on selecting current desktop/activity, tooltip plural strings.
- **Dependencies:** Virtual desktop manager, activity manager, compositor/window metadata for outlines/tooltips.
- **Integration role:** Localizes both configuration and runtime interaction hints/context menu actions.
- **Risks:** Activity vs desktop wording must stay distinct; plural tooltip strings need correct inflection; untranslated labels reduce discoverability.
- **Study notes:** Check conditionally dual-labeled strings (activity vs desktop variants from same source location).

## `sources/desktop/plasma-desktop/po/or/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Oriya localization for Task Manager applet (appearance/behavior settings, task context menus, media controls, tooltips, grouping/sorting/filtering).
- **Important symbols/config:** Extensive QML strings across `ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `Task`, `ToolTipInstance`, plus backend recent-items actions.
- **Dependencies:** Window/task model, activities/desktops, media control/MPRIS-like integration, audio stream controls, places/recent-files providers.
- **Integration role:** One of the largest user-facing localization surfaces in Plasma panel workflow.
- **Risks:** Huge breadth of action verbs and state-dependent text (`Pin/Unpin`, `Mute/Unmute`, move across desktops/activities) makes consistency critical; all untranslated currently.
- **Study notes:** Build a glossary for repetitive UX verbs (“Show”, “Move”, “Group”, “Sort”, “Minimize”, “Restore”) before doing Oriya translation to reduce drift.

## `sources/desktop/plasma-desktop/po/or/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Oriya localization for Trash applet widget.
- **Important symbols/config:** Title/status states (`Emptying…`, `One item`/`%1 items`, `Empty`) and menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** Plasma widget framework, trash backend state/count, context menu actions.
- **Integration role:** Minimal but high-frequency UI strings for trash status and actions on panel/desktop.
- **Risks:** Action clarity is important due to destructive empty operation; untranslated status text degrades quick state recognition.
- **Study notes:** Validate plural behavior and ensure destructive action wording remains unmistakable.

