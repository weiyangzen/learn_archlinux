# Research: sources/desktop/plasma-desktop/po/mai/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012148-cdb25645945a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/mai/kaccess.po`
- **Purpose:** Maithili translations for the `kaccess` accessibility helper (AccessX state changes, modifier/lock-key announcements, activation/deactivation confirmations).
- **Important symbols/config:** Strings tied to `kaccess.cpp` include feature names (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), gesture prompts, and a shortcut category (`Accessibility`) plus screen reader toggle action.
- **Dependencies/integration:** Consumed by runtime accessibility notifications/dialogs in Plasma; interacts with keyboard gesture flows and system notifications.
- **Risks:** Many untranslated/fuzzy entries (for newer 2026 template content) can cause mixed-language UI; old `PO-Revision-Date` (2009) vs new `POT-Creation-Date` indicates drift.
- **Study notes:** Check `%1..%4` placeholder ordering in long confirmation strings and ensure new screen-reader/AccessX explanatory text gets localized.

## FILE: `sources/desktop/plasma-desktop/po/mai/kcm_access.po`
- **Purpose:** Translation catalog for the Accessibility KCM (keyboard/mouse accessibility, bell, zoom/magnifier, invert, shake pointer, screen reader, colorblindness correction).
- **Important symbols/config:** Extensive `.kcfg` keys (`StickyKeys`, `SlowKeysDelay`, `MouseKeys`, `SystemBell`, `Enabled` for screen reader, plugin toggles like `Invert`, `Zoom`, `Magnifier`, `ShakeCursor`); QML pages under `ui/*`.
- **Dependencies/integration:** Integrates with KWin effects/shortcuts, notifications KCM, Orca (`gsettings`, `orca --setup`), and Wayland-specific zoom scroll gesture behavior.
- **Risks:** Large untranslated surface in QML/kcfg labels and tooltips; accessibility settings are high-impact so partial localization harms usability.
- **Study notes:** Prioritize translation of actionable controls and warnings first (enable/disable toggles, delay units `ms/min`, Orca missing/install messages).

## FILE: `sources/desktop/plasma-desktop/po/mai/kcm_desktoppaths.po`
- **Purpose:** Translates Desktop Paths KCM text for user folders (Desktop, Documents, Downloads, Videos, Pictures, Music, Public, Templates, Projects).
- **Important symbols/config:** QML labels and accessibility tooltips in `ui/main.qml`; location chooser action in `ui/UrlRequester.qml`.
- **Dependencies/integration:** Feeds system settings UI for default open/save locations used by apps.
- **Risks:** Some fuzzy legacy mappings suggest semantic mismatches from older labels (“path” phrasing vs new “folder” phrasing).
- **Study notes:** Validate terminology consistency for “folder” vs “path” and ensure tooltip meaning matches each folder purpose.

## FILE: `sources/desktop/plasma-desktop/po/mai/kcm_device_automounter.po`
- **Purpose:** Localization for removable-media automount KCM.
- **Important symbols/config:** UI text for per-device automount modes and policy (`AutomountUnknownDevices`), device grouping labels (“All Known Devices”, “Attached”, “Disconnected”), login/attach toggles.
- **Dependencies/integration:** Works with device model (`DeviceModel.cpp`) and remembered-device logic; reflects system hardware/udisks-style state in UI.
- **Risks:** Untranslated policy explanations can lead to incorrect automount security/privacy behavior.
- **Study notes:** Carefully review “remembered vs unknown device” wording; it encodes key behavior differences.

## FILE: `sources/desktop/plasma-desktop/po/mai/kcm_kded.po`
- **Purpose:** Translation for Background Services (`kded6`) management KCM.
- **Important symbols/config:** Error/status strings for service start/stop failures and save-notification failure; filters (`All Services`, `Running`, `Not Running`); startup toggle actions.
- **Dependencies/integration:** Directly tied to kded service manager runtime and restart/apply workflow.
- **Risks:** Failure messages are currently untranslated; troubleshooting becomes harder for Maithili users.
- **Study notes:** Keep “startup services” vs “load-on-demand services” distinction clear in localization.

## FILE: `sources/desktop/plasma-desktop/po/mai/kcm_keyboard.po`
- **Purpose:** Translations for Keyboard KCM and related layout-switching/preview tooling.
- **Important symbols/config:** Actions in `bindings.cpp` (next/last-used layout, switch to specific `%1`), keyboard model formatting (`%1 | %2`), repeat delay/rate units, layout management dialogs, switching policy options.
- **Dependencies/integration:** Integrates with XKB model/layout options, shortcut configuration, and `tastenbrett` keyboard preview.
- **Risks:** Many newer UI strings untranslated; layout/switching controls are dense and placeholder-heavy.
- **Study notes:** Verify accessibility labels for spinboxes and ensure consistency between desktop and phone QML variants.

## FILE: `sources/desktop/plasma-desktop/po/mai/kcm_smserver.po`
- **Purpose:** Session management KCM localization (logout confirmation, restore policy, ignored apps, firmware restart behavior).
- **Important symbols/config:** `smserversettings.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), QML controls for session restore modes and firmware setup flags.
- **Dependencies/integration:** Connects Plasma session restore behavior with firmware restart requests (UEFI/firmware setup messaging).
- **Risks:** Ambiguous translation of restore modes may cause unexpected app relaunch behavior.
- **Study notes:** Preserve technical distinction between “last logout”, “manually saved session”, and “empty session”.

## FILE: `sources/desktop/plasma-desktop/po/mai/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (add/edit/remove device-triggered actions).
- **Important symbols/config:** Predicate parameter types (“Property Match”, “Content Conjunction/Disjunction”, “Device Interface Match”); command expansion tokens `%f`, `%d`, `%i`; validation errors.
- **Dependencies/integration:** Tied to Solid device interface classes, desktop file generation, and predicate parser.
- **Risks:** Untranslated validation text and predicate descriptions can lead to incorrect custom action logic.
- **Study notes:** Treat predicate semantics as critical; mistranslation changes rule meaning (AND/OR/equality/contains).

## FILE: `sources/desktop/plasma-desktop/po/mai/kcmkclock.po`
- **Purpose:** Date/Time KCM translations.
- **Important symbols/config:** Auto date/time toggle, date picker help, timezone tab label, runtime errors (`Unable to change NTP settings`, set time/timezone failures).
- **Dependencies/integration:** Hooks into system time services and timezone management.
- **Risks:** Error strings mostly untranslated; impacts diagnosability for privileged operations.
- **Study notes:** Ensure administrative-warning text remains precise since it explains root/admin constraints.

## FILE: `sources/desktop/plasma-desktop/po/mai/kcmmouse.po`
- **Purpose:** Mouse/pointer KCM localization (device enablement, handedness/swap, speed, acceleration, scroll behavior, extra button bindings).
- **Important symbols/config:** Backend/load/save error messages in `kcm.cpp`, Wayland backend critical-device-info error, QML controls for extra button key bindings and scrolling modes.
- **Dependencies/integration:** Depends on backend selection (incl. `kwin_wl`), hotplug device events, and per-device settings dialogs.
- **Risks:** Untranslated runtime errors + high number of new controls can confuse users during device failures.
- **Study notes:** Verify wording for middle-button scrolling warning and simultaneous button latency caveat.

## FILE: `sources/desktop/plasma-desktop/po/mai/knetattach.po`
- **Purpose:** Network Folder Wizard translations for creating remote folder shortcuts.
- **Important symbols/config:** Protocol flows for WebDAV, SSH/FISH, FTP, SMB; form fields (`Name`, `User`, `Server`, `Port`, `Protocol`, `Folder`, `Encoding`), save/connect actions.
- **Dependencies/integration:** Integrates with KDE network URL handling and remote-location bookmarking/icon creation.
- **Risks:** Incomplete introductory guidance strings may reduce successful connection setup.
- **Study notes:** Keep protocol names and security wording (encryption, secure shell) unambiguous.

## FILE: `sources/desktop/plasma-desktop/po/mai/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Large translation domain for desktop containment/folder view widget (desktop icons, filtering, sorting, previews, context menus).
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), view options (arrangement, sort alignment/order, icon size, label width, text lines), behavior toggles (tooltips, selection markers, typing behavior, inline rename, preview plugins), file operations in `foldermodel.cpp`.
- **Dependencies/integration:** Central to desktop icon mode, folder model actions, trash interaction, and file manager integration.
- **Risks:** Very broad and partially stale catalog; untranslated context-menu/action strings degrade daily desktop workflows.
- **Study notes:** Prioritize translation of destructive/critical actions (`Move to Trash`, `Empty Trash`, restore/link-target warnings) and configuration terms that users change often.

## FILE: `sources/desktop/plasma-desktop/po/mai/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Pager widget localization for virtual desktops/activities navigation.
- **Important symbols/config:** General toggles (window outlines, icon overlays, wrap navigation), layout orientation, text-display mode, behavior when selecting current desktop/activity, context-menu actions for adding/removing desktops and opening config.
- **Dependencies/integration:** Uses virtual desktop and activity subsystems; reflects window counts and minimized state in tooltips.
- **Risks:** Missing translations in interaction-heavy labels can make pager behavior unclear.
- **Study notes:** Keep “desktop” vs “activity” terminology distinct across all option texts.

## FILE: `sources/desktop/plasma-desktop/po/mai/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Translation set for Task Manager applet (appearance, grouping/sorting behavior, context menu/window controls, media/audio controls, recent places/files).
- **Important symbols/config:** Config pages `Appearance` and `Behavior`; grouping policies; click/middle-click/scroll behaviors; task filters (desktop/activity/screen/minimized); context menu actions (move/resize/maximize/minimize, activities/desktops pinning); tooltip volume/media controls.
- **Dependencies/integration:** Integrates with window management, activities/desktops, media sessions/audio streams, recent-documents/places backend.
- **Risks:** Many untranslated UX strings in behavior controls can cause misconfiguration; heavy placeholder and action semantics require precision.
- **Study notes:** Prioritize translations that alter behavior (radio/checkbox options), then action menus, then tooltip/status text.

## FILE: `sources/desktop/plasma-desktop/po/mai/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Trash widget translations (state text and context menu actions).
- **Important symbols/config:** Status states (`Emptying…`, item count pluralization, `Empty`), actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies/integration:** Connected to trash backend operations and widget context menu.
- **Risks:** Minimal scope but high-frequency UI; untranslated status/action text is visible constantly.
- **Study notes:** Re-check plural forms for item count display.

## FILE: `sources/desktop/plasma-desktop/po/mai/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Window List widget localization.
- **Important symbols/config:** Active-app display mode (icon/name), hover-open with delay (`ms`), task/window filtering (desktop/activity/screen/minimized), sort modes (open time, alphabetical variants, last activated, horizontal position).
- **Dependencies/integration:** Uses panel orientation and window model metadata for filtering/sorting.
- **Risks:** Untranslated config hints around vertical panel/desktop applicability may confuse mode constraints.
- **Study notes:** Preserve distinction between “active application display” and “window list filtering/sorting”.

## FILE: `sources/desktop/plasma-desktop/po/mai/plasma_runner_plasma-desktop.po`
- **Purpose:** KRunner plugin localization for opening Plasma/KWin interactive consoles.
- **Important symbols/config:** Keywords: `desktop console`, `wm console`, and `... :q:` forms with script path argument.
- **Dependencies/integration:** Integrates with KRunner command matching and launches Plasma desktop or KWin consoles.
- **Risks:** Keywords untranslated/empty may reduce discoverability for Maithili users.
- **Study notes:** Keep command keywords technically consistent; these are trigger phrases, not just descriptive text.

