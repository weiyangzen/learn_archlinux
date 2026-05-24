# Research: sources/desktop/plasma-desktop/po/ku/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012143-8f90e8213cfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ku/kaccess.po`
- **Purpose:** Kurdish (`ku`) localization for the `kaccess` accessibility helper daemon/tool (AccessX gestures, modifier/lock key state announcements, confirmation prompts).
- **Important symbols/config:** Strong linkage to `kaccess.cpp` and `main.cpp`; includes shortcut category labels and runtime notifications; has untranslated entries (for example “Toggle Screen Reader On and Off”).
- **Dependencies:** KDE i18n runtime (`kde-format`), `kaccess` binary string catalog loading, AccessX feature naming consistency.
- **Integration role:** User-facing text for accessibility state changes and confirmation dialogs in Plasma session.
- **Risks:** Very old `PO-Revision-Date` (2009) vs new POT dates (2026) implies drift; fuzzy entries and inconsistent wording (including one likely typo around “Control … neniha çalak e”).
- **Study notes:** Compare with current `kaccess.cpp` logic for gesture-triggered enable/disable flows; prioritize untranslated/fuzzy strings tied to safety/confirmation UX.

## `sources/desktop/plasma-desktop/po/ku/kcm_access.po`
- **Purpose:** Kurdish localization for Accessibility KCM (System Settings module) including keyboard filters, bell, screen reader, zoom/magnifier, invert, shake pointer, color blindness correction.
- **Important symbols/config:** Mirrors many `.kcfg` entries and QML pages (`ui/*.qml`), with many new strings untranslated; includes Orca setup error messages and KWin effect toggles.
- **Dependencies:** KCM config schemas (`kcfg`), QML UI components, KWin effects/plugins, Orca/gsettings integration.
- **Integration role:** Primary settings UI text for accessibility configuration in Plasma System Settings.
- **Risks:** Large untranslated surface area will produce mixed-language UI; fuzzy legacy mappings may misrepresent modern semantics (Wayland notes, activation shortcuts, plugin labels).
- **Study notes:** Prioritize translating category names and action buttons first (navigation-critical), then tooltips/help text.

## `sources/desktop/plasma-desktop/po/ku/kcm_desktoppaths.po`
- **Purpose:** Kurdish localization for Desktop Paths KCM (XDG user directories like Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** QML labels/tooltips for each folder path and chooser action; mostly newer strings still untranslated.
- **Dependencies:** KCM QML (`ui/main.qml`, `ui/UrlRequester.qml`), underlying user-dir path config.
- **Integration role:** Controls default save/open locations and desktop-visible folder mapping.
- **Risks:** Untranslated tooltips reduce clarity for path-impacting changes; old legacy translations in obsolete block may not reflect current UX.
- **Study notes:** Verify terminology consistency for folder names across Plasma and file manager.

## `sources/desktop/plasma-desktop/po/ku/kcm_kded.po`
- **Purpose:** Kurdish localization for Background Services manager (`kded6`) KCM.
- **Important symbols/config:** Strings for start/stop service actions, status filters (All/Running/Not Running), and inline warnings about auto-(re)start behavior.
- **Dependencies:** `kcmkded.cpp`, QML UI, DBus/service manager interactions with `kded6`.
- **Integration role:** User control plane for startup/on-demand KDE services.
- **Risks:** Critical error text mostly untranslated; one message has source typo-like phrase (“saved changed”), indicating upstream text quality dependency.
- **Study notes:** Ensure start/stop failure messages are clearly localized since they’re troubleshooting-critical.

## `sources/desktop/plasma-desktop/po/ku/kcm_keyboard.po`
- **Purpose:** Kurdish localization for Keyboard KCM (layout/model/switching/repeat/shortcuts/preview).
- **Important symbols/config:** Strings span C++ (`bindings.cpp`, `keyboardmodel.cpp`) and extensive QML (`main.qml`, `Switching.qml`, `LayoutDialog.qml`); many modern entries untranslated.
- **Dependencies:** XKB model/layout metadata, shortcut system, preview tool (`tastenbrett`).
- **Integration role:** Central keyboard behavior/layout configuration UI and global layout-switch actions.
- **Risks:** Mixed localization in shortcut/setup dialogs can cause misconfiguration; old translations may not cover Wayland-era behavior and current accessibility wording.
- **Study notes:** Map “legacy shortcuts” vs modern switching text carefully to avoid semantic inversion.

## `sources/desktop/plasma-desktop/po/ku/kcm_smserver.po`
- **Purpose:** Kurdish localization for session management KCM (logout confirmation, session restore mode, firmware reboot options).
- **Important symbols/config:** `smserversettings.kcfg` entries plus QML inline status/action strings (“Restart Now”, firmware setup toggles).
- **Dependencies:** Session manager config backend, reboot-to-firmware support, QML form.
- **Integration role:** Governs login restore behavior and leave/shutdown UX.
- **Risks:** Mostly untranslated modern strings can obscure high-impact settings (session restore and firmware entry).
- **Study notes:** Prioritize radio-option text where choices are mutually exclusive and behavior-changing.

## `sources/desktop/plasma-desktop/po/ku/kcmkclock.po`
- **Purpose:** Kurdish localization for Date & Time KCM.
- **Important symbols/config:** Mix of Qt Designer `.ui` labels and backend error strings (`Unable to change NTP settings`, set time/timezone failures).
- **Dependencies:** Time/date backend, NTP configuration path, privileged settings writes.
- **Integration role:** System clock/timezone configuration messaging and permission/error feedback.
- **Risks:** Key failure messages are untranslated, weakening diagnosis when time sync fails.
- **Study notes:** Keep admin/root requirement wording explicit; this module affects whole-system state.

## `sources/desktop/plasma-desktop/po/ku/kcmmouse.po`
- **Purpose:** Kurdish localization for Mouse/Pointer KCM.
- **Important symbols/config:** Backend error/reporting strings (`kcm.cpp`, Wayland backend), plus QML for device selection, acceleration, scrolling, extra buttons/bindings.
- **Dependencies:** Backend selection (likely Wayland/X11 paths), pointer device hotplug events, QML controls.
- **Integration role:** Per-device pointer configuration and advanced bindings.
- **Risks:** Diagnostic strings untranslated; users may not understand backend/device failure states.
- **Study notes:** High-value translations are device-error and save-failure lines shown during runtime issues.

## `sources/desktop/plasma-desktop/po/ku/knetattach.po`
- **Purpose:** Kurdish localization for Network Folder Wizard (`knetattach`) handling WebDAV/SSH/FTP/SMB attachment.
- **Important symbols/config:** Wizard guidance and field labels in `knetattach.cpp`/`.ui`; includes connect/save actions and failure message.
- **Dependencies:** KIO network protocols, wizard UI flow, remote path/server parameters.
- **Integration role:** Creates user-visible network folder entries and initiates remote connections.
- **Risks:** Terminology is older and protocol-specific wording may be dated; however coverage is relatively complete compared with other files.
- **Study notes:** Validate protocol naming consistency (`WebFolder`, `Secure shell`, SMB wording) with current KDE docs.

## `sources/desktop/plasma-desktop/po/ku/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Kurdish localization for desktop containment/folder view applet and desktop context actions.
- **Important symbols/config:** Extensive QML config strings (Location/Icons/Filter), folder model context actions (`Refresh`, `Empty Trash`, `Properties`), sorting/arrangement menus.
- **Dependencies:** Plasma containment package QML, folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`), desktop interaction model.
- **Integration role:** Core desktop icon/folder behavior and its configuration surfaces.
- **Risks:** Large untranslated modern UI + old fuzzy entries risks inconsistent desktop UX and discoverability; performance warning text untranslated may hide important guidance.
- **Study notes:** This file is high-impact due to daily desktop interaction; prioritize context menu and config-pane labels.

## `sources/desktop/plasma-desktop/po/ku/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Kurdish localization for Pager widget (virtual desktops/activities overview and switching).
- **Important symbols/config:** Config options for layout, text display mode, wrap navigation, behavior on selecting current desktop/activity; main tooltip/context actions.
- **Dependencies:** Plasma pager QML, virtual desktop/activity managers.
- **Integration role:** Navigation between desktops/activities from panel widget.
- **Risks:** Many untranslated options affect understanding of navigation semantics; older translations reference deprecated wording.
- **Study notes:** Ensure activity vs virtual desktop terms remain distinct in Kurdish.

## `sources/desktop/plasma-desktop/po/ku/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Kurdish localization for Show Desktop / Minimize All widget, including “peek” mode.
- **Important symbols/config:** Controller actions (`Restore Windows`, `Minimize All Windows`, `Peek at Desktop`) and accessible indicator label.
- **Dependencies:** Plasma applet QML controllers, window manager interaction.
- **Integration role:** Quick desktop reveal/minimize control on panel.
- **Risks:** New core actions are untranslated, causing tooltip/menu inconsistency.
- **Study notes:** Distinguish persistent minimize-all vs temporary peek behavior in wording.

## `sources/desktop/plasma-desktop/po/ku/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Kurdish localization for Task Manager applet (appearance/behavior config, context menus, tooltips, media controls, recent items).
- **Important symbols/config:** Very large QML surface (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `Task`, `ToolTipInstance`) plus backend recent-places strings.
- **Dependencies:** Task manager backend, window model, virtual desktops/activities, media session controls, places/recent files integration.
- **Integration role:** Primary app/window launcher-switcher UX in Plasma panel.
- **Risks:** High untranslated volume in critical interaction menus can reduce usability; nuanced behavior options (grouping/sorting/scroll actions) are especially error-prone if mistranslated.
- **Study notes:** Prioritize context menu verbs and behavior-setting sentences that complete partial phrases.

## `sources/desktop/plasma-desktop/po/ku/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Kurdish localization for Trash widget state/actions.
- **Important symbols/config:** Status text (`Emptying…`, item counts, `Empty`), menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** Trash KIO backend state, widget QML.
- **Integration role:** Panel-level trash state visualization and quick actions.
- **Risks:** New status/action strings mostly untranslated; could reduce confidence around destructive action (“Empty”).
- **Study notes:** Confirm plural handling and destructive-action wording clarity for safety.

