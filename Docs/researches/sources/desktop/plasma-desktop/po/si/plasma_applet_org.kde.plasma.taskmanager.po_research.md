# Research: sources/desktop/plasma-desktop/po/si/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012258-384dbe019824`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/si/kaccess.po`
- **Purpose:** Sinhala localization for `kaccess` runtime accessibility prompts/notifications (AccessX toggles, modifier lock state, activation/deactivation confirmations).
- **Important symbols/config:** Strings map to `kaccess.cpp` for Sticky/Slow/Bounce/Mouse keys, lock keys (Caps/Num/Scroll), gesture-triggered prompts (Shift 5x, Shift 8s), and shortcut category `"Accessibility"`.
- **Dependencies/integration role:** Used by Plasma accessibility helper/daemon UI flows and keyboard gesture confirmation dialogs.
- **Risks/study notes:** Very old translation metadata (2009) vs recent POT date; several `fuzzy`/empty entries (e.g., “Toggle Screen Reader On and Off”) indicate partial coverage and likely mixed-language UI.

## `sources/desktop/plasma-desktop/po/si/kcm_access.po`
- **Purpose:** Sinhala localization for Accessibility KCM (System Settings module) including keyboard, bell, mouse navigation, zoom/magnifier, invert, screen reader, color correction, shake pointer.
- **Important symbols/config:** Extensive `.kcfg` keys (`StickyKeys`, `SlowKeysDelay`, `VisibleBell`, `Enabled` screen reader, KWin plugin flags), plus QML page labels/options (`ActivationShortcuts.qml`, `ZoomMagnifier.qml`, etc.).
- **Dependencies/integration role:** Integrates with KWin effects, Plasma notifications, system bell, Orca (`gsettings`, `orca --setup`), and Wayland/X11 capability differences.
- **Risks/study notes:** Large untranslated surface and many `fuzzy` entries; semantic shifts from older wording (KDE Control Center → System Settings) may leave outdated or inconsistent Sinhala UX.

## `sources/desktop/plasma-desktop/po/si/kcm_desktoppaths.po`
- **Purpose:** Sinhala strings for Desktop Paths KCM (user folders: Desktop, Documents, Downloads, Videos, Pictures, Music, Public, Templates, Projects).
- **Important symbols/config:** `ui/main.qml` labels/tooltips and `UrlRequester.qml` action (“Choose new location”).
- **Dependencies/integration role:** Front-end for configuring standard user directories used by file dialogs and desktop/file-management workflows.
- **Risks/study notes:** Multiple `fuzzy` and empty translations; terminology drift (“path” vs “folder”) can confuse users during directory relocation.

## `sources/desktop/plasma-desktop/po/si/kcm_device_automounter.po`
- **Purpose:** Sinhala localization for automount policy KCM for removable devices.
- **Important symbols/config:** Per-device columns (`Automount Device`, `On Login`, `On Attach`), global option `kcfg_AutomountUnknownDevices`, group filters (`All/Attached/Disconnected Devices`), and “Forget Device”.
- **Dependencies/integration role:** UI over Solid/device model logic controlling automatic mounting behavior at login/attach.
- **Risks/study notes:** Changed negation in help text (“When this is not checked...”) is high-risk for mistranslation; fuzzy legacy entries suggest policy misunderstandings are possible.

## `sources/desktop/plasma-desktop/po/si/kcm_kded.po`
- **Purpose:** Sinhala strings for KDED background services manager KCM.
- **Important symbols/config:** Runtime errors (`Failed to start/stop service`), notification on saving changes to `kded6`, list filtering (All/Running/Not Running), startup vs load-on-demand sections.
- **Dependencies/integration role:** Controls service autoload and start/stop via KDE service manager (`kded6`).
- **Risks/study notes:** Key operational/error strings are new and partially untranslated; this directly affects diagnosability when service control fails.

## `sources/desktop/plasma-desktop/po/si/kcm_keyboard.po`
- **Purpose:** Sinhala localization for Keyboard KCM (layouts, switching, repeat behavior, model selection, shortcuts).
- **Important symbols/config:** Layout-switch actions in `bindings.cpp`, preview app (`tastenbrett`), switching scope (all windows/current desktop/app/window), spare layouts, legacy shortcuts, repeat delay/rate controls.
- **Dependencies/integration role:** Ties into XKB/layout infrastructure, keybinding system, and desktop indicator behavior across X11/Wayland.
- **Risks/study notes:** Many empty `msgstr`; incomplete translation in critical settings pages can break clarity for layout-switch and repeat tuning.

## `sources/desktop/plasma-desktop/po/si/kcm_smserver.po`
- **Purpose:** Sinhala localization for Session Management KCM (logout confirmation, restore behavior, excluded apps, firmware reboot options).
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) plus QML text for UEFI/firmware setup on next restart.
- **Dependencies/integration role:** Configures Plasma session restore policy and reboot-to-firmware request flow.
- **Risks/study notes:** New firmware and session-restore explanatory text is mostly untranslated; risk of user misconfiguration (especially ignored app identifiers format).

## `sources/desktop/plasma-desktop/po/si/kcm_solid_actions.po`
- **Purpose:** Sinhala strings for Solid Actions editor (custom device-triggered actions).
- **Important symbols/config:** Action editor fields (name/command/icon), predicate types (property/content/interface match), command placeholders `%f/%d/%i`, parse/validation errors.
- **Dependencies/integration role:** Works with Solid device interfaces and desktop action definitions to launch commands on matching hardware events.
- **Risks/study notes:** High untranslated ratio; advanced predicate/placeholder semantics are hard even in English, so missing localization likely blocks effective use.

## `sources/desktop/plasma-desktop/po/si/kcmkclock.po`
- **Purpose:** Sinhala localization for Date & Time KCM.
- **Important symbols/config:** UI toggles for automatic date/time, calendar/timezone tabs, and backend errors (`Unable to change NTP settings`, set time/timezone failures).
- **Dependencies/integration role:** Front-end to privileged system time/timezone/NTP operations.
- **Risks/study notes:** Old explanatory text coexists with newer backend error messages; untranslated failure paths reduce supportability when privileged operations fail.

## `sources/desktop/plasma-desktop/po/si/kcmmouse.po`
- **Purpose:** Sinhala localization for Mouse/Pointer KCM.
- **Important symbols/config:** Backend/device error messages, extra-button binding workflow, per-device toggles (enable, swap buttons, middle-click emulation), pointer/scroll speed and acceleration options.
- **Dependencies/integration role:** Uses backend selection (including `kwin_wl` path) and hotplug device handling to expose runtime pointer settings.
- **Risks/study notes:** Many new strings untranslated; device/backend failure messages are important and currently weak for end-user troubleshooting.

## `sources/desktop/plasma-desktop/po/si/knetattach.po`
- **Purpose:** Sinhala localization for Network Folder Wizard (attach remote locations).
- **Important symbols/config:** Connection types (WebDAV, SSH/FISH, FTP, SMB), fields for server/user/port/protocol/folder/encoding, and “Save & Connect”.
- **Dependencies/integration role:** Assists creation of remote location entries using KDE network protocols and connection metadata.
- **Risks/study notes:** Legacy phrasing and minor wording issues; generic connection failure message provides little protocol-specific guidance.

## `sources/desktop/plasma-desktop/po/si/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Sinhala localization for desktop containment/folder view applet (desktop icons, sorting, filtering, previews, location modes, context actions).
- **Important symbols/config:** Config pages (`Location/Icons/Filter`), `FolderModel` actions (`Refresh`, `Move to Trash`, `Properties`), sort/arrangement controls, preview plugin dialog, desktop overload warning.
- **Dependencies/integration role:** Core Plasma desktop shell integration with file model, activities, trash, and contextual file operations.
- **Risks/study notes:** Very broad UI surface with many fuzzy/untranslated modern strings; inconsistencies here have high UX impact across daily desktop use.

## `sources/desktop/plasma-desktop/po/si/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Sinhala strings for Pager applet (virtual desktop/activity overview and switching).
- **Important symbols/config:** Layout mode (default/horizontal/vertical), text display modes (number/name/none), current selection behavior, and context actions for managing activities/desktops.
- **Dependencies/integration role:** Integrates with virtual desktop and activity managers for navigation and quick management actions.
- **Risks/study notes:** Most new UI text untranslated; activity vs desktop terminology needs precise localization to avoid conceptual confusion.

## `sources/desktop/plasma-desktop/po/si/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Sinhala localization for Task Manager applet (appearance, grouping/sorting behavior, context menu actions, media controls, recent files/places integration).
- **Important symbols/config:** Config pages (`ConfigAppearance.qml`, `ConfigBehavior.qml`), complex click/scroll behaviors, grouping policies, pin/unpin, move across desktops/activities, mute/volume controls.
- **Dependencies/integration role:** Central panel component integrating windows/tasks, activities/desktops, compositor capabilities, audio/media metadata, and recent-item backend.
- **Risks/study notes:** Extremely large untranslated area; behavior-heavy settings need precise text, so partial localization can cause mis-click behavior and user frustration.

## `sources/desktop/plasma-desktop/po/si/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Sinhala localization for Trash widget.
- **Important symbols/config:** Status states (`Emptying…`, item count plural, `Empty`), menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies/integration role:** Surface-level control of trash operations from Plasma widget.
- **Risks/study notes:** Some key modern strings are untranslated; plural/status clarity matters for destructive action confidence.

## `sources/desktop/plasma-desktop/po/si/plasma_runner_plasma-desktop.po`
- **Purpose:** Sinhala strings for Plasma desktop runner commands in KRunner.
- **Important symbols/config:** Keywords/queries (`desktop console`, `wm console`, `:q:` variants) and actions opening Plasma or KWin interactive consoles with optional script path.
- **Dependencies/integration role:** Developer/power-user command entrypoint via KRunner to scripting consoles.
- **Risks/study notes:** Keyword localization strategy is sensitive; translated keywords may reduce discoverability if users expect English commands.

