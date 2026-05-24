# Research: sources/desktop/plasma-desktop/po/se/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012257-743759c96cf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/plasma-desktop/po/se/kaccess.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/se/kaccess.po)
- **Purpose:** Northern Sami localization for `kaccess` (keyboard accessibility helper), especially runtime notifications and confirmation dialogs for AccessX features.
- **Important symbols/config:** Strings map to `kaccess.cpp`/`main.cpp`; includes modifier/locking key state messages, activation/deactivation prompts with `%1..%4`, feature names (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), and shortcut category labels.
- **Dependencies:** KDE i18n pipeline (`kde-format`), runtime code in `kaccess.cpp`, and keyboard accessibility subsystem behaviors exposed by KDE.
- **Integration role:** User-facing text for gesture-triggered accessibility flows (Shift 5x, hold Shift, etc.) and keyboard-state notifications.
- **Risks:** Many untranslated `msgstr ""`; placeholder-heavy strings must preserve argument order/quotes; very old `PO-Revision-Date` (2007) vs recent POT date increases drift risk.
- **Study notes:** Audit untranslated confirmations/status strings first; verify terminology consistency for modifier keys (`Meta/Super/AltGraph/Win`) across related PO files.

## [sources/desktop/plasma-desktop/po/se/kcm_access.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/se/kcm_access.po)
- **Purpose:** Northern Sami localization for Accessibility KCM UI (keyboard, bell, screen reader, zoom/magnifier, color correction, shake pointer, invert, etc.).
- **Important symbols/config:** Large coverage of `.kcfg` keys (e.g., `Gestures`, `StickyKeys`, `SlowKeysDelay`, `MouseKeys`, `Enabled` for screen reader) and many QML pages (`ActivationShortcuts.qml`, `Bell.qml`, `ZoomMagnifier.qml`, etc.) with pluralized units (`ms`, `min`, `px`).
- **Dependencies:** KCM backend (`kcmaccess.cpp`), KWin effects toggles, Orca integration (`gsettings`, `orca --setup`), and Wayland/X11 capability messaging.
- **Integration role:** Provides all visible text for accessibility configuration in System Settings; bridges low-level settings and end-user controls.
- **Risks:** Very high untranslated volume; plural/context correctness critical (`msgctxt`, `msgid_plural`); cross-module term consistency required (same concepts appear in multiple pages).
- **Study notes:** Prioritize core onboarding strings (`Enable`, tooltips, errors, screen reader install guidance) and action buttons (`Configure Notifications…`, `Configure Shortcuts…`) for usability.

## [sources/desktop/plasma-desktop/po/se/kcm_desktoppaths.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/se/kcm_desktoppaths.po)
- **Purpose:** Localization for Desktop Paths KCM (default folders for Desktop, Documents, Downloads, media, Templates, Projects).
- **Important symbols/config:** `ui/main.qml` labels/tooltips for each standard user directory plus `UrlRequester.qml` action (`Choose new location`).
- **Dependencies:** QML KCM UI and underlying user-dir settings backend (not shown here).
- **Integration role:** Text layer for configuring default save/open locations used by other apps.
- **Risks:** Mostly untranslated; accessibility tooltips are important and currently empty.
- **Study notes:** Keep folder-name vocabulary aligned with other KDE modules and XDG user-dir concepts.

## [sources/desktop/plasma-desktop/po/se/kcm_kded.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/se/kcm_kded.po)
- **Purpose:** Localization for background services manager KCM (`kded6`) UI and error reporting.
- **Important symbols/config:** Start/stop failure messages, “notify kded6 of saved changes” error, list filters (`All Services`, `Running`, `Not Running`), startup toggle actions, runtime status labels.
- **Dependencies:** `kcmkded.cpp`, QML service list UI, KDE service manager daemon (`kded6`).
- **Integration role:** User control text for enabling autoload and manually starting/stopping KDE services.
- **Risks:** Some entries marked `fuzzy`; many empty translations in newer strings can degrade manageability during service troubleshooting.
- **Study notes:** Review service-control verbs carefully (“Start/Stop”, “Enable/Disable automatically loading”) to avoid ambiguous polarity.

## [sources/desktop/plasma-desktop/po/se/kcm_keyboard.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/se/kcm_keyboard.po)
- **Purpose:** Localization for keyboard KCM (model/layout selection, switching behavior, repeat settings, shortcuts, preview).
- **Important symbols/config:** `bindings.cpp` global actions (next layout, last-used layout), keyboard model naming (`vendor | model`), preview app (`tastenbrett`), extensive QML (`Switching.qml`, `LayoutDialog.qml`, `main.qml`, `main_phone.qml`), XKB option summaries.
- **Dependencies:** XKB model/layout backend, KGlobalAccel bindings, desktop/Wayland-X11 behavior differences.
- **Integration role:** End-user wording for all keyboard layout and repeat controls, including spare layouts and legacy shortcut migration.
- **Risks:** Many untranslated/fuzzy strings in critical controls; placeholder/plural units (`%1 ms`, `%1 repeats/s`) need strict correctness.
- **Study notes:** Validate consistency between desktop and phone variants, and between “Configure Switching”, “Change layout”, and “Legacy Shortcuts” terminology.

## [sources/desktop/plasma-desktop/po/se/kcm_smserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/se/kcm_smserver.po)
- **Purpose:** Localization for Session Management KCM (logout confirmation, session restore policy, ignored apps, firmware reboot target).
- **Important symbols/config:** `.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and `ui/main.qml` options for restore modes and firmware-entry actions.
- **Dependencies:** Session manager settings backend, firmware reboot request path, QML UI.
- **Integration role:** Text for session lifecycle policy and firmware setup reboot workflow in System Settings.
- **Risks:** Most operational strings untranslated; ignored-app syntax help text is dense and error-prone if mistranslated.
- **Study notes:** Keep technical terms precise (“desktop file identifier”, “session restoration”, “UEFI firmware settings”).

## [sources/desktop/plasma-desktop/po/se/kcmkclock.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/se/kcmkclock.po)
- **Purpose:** Localization for Date & Time KCM (manual time/date edits, timezone tab, automatic time/NTP handling feedback).
- **Important symbols/config:** UI labels (`Date and Time`, `Time Zone`, auto-set checkbox), explanatory help text from `dtime.cpp`, and runtime errors from `main.cpp` (`Unable to change NTP settings/time/timezone`).
- **Dependencies:** Date/time backend with privileged operations, Qt UI (`dateandtime.ui`), timezone viewer.
- **Integration role:** Communicates privileged/system-wide impact and failure states when changing clock settings.
- **Risks:** Key actionable errors untranslated; old translation revision may not cover current NTP/permission semantics.
- **Study notes:** Prioritize translating failure messages and privilege explanation text since they directly affect support/debug flows.

## [sources/desktop/plasma-desktop/po/se/kcmmouse.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/se/kcmmouse.po)
- **Purpose:** Localization for Mouse KCM, including device selection, pointer/scroll behavior, acceleration, and extra button bindings.
- **Important symbols/config:** Backend and KCM errors (`kwin_wl_backend.cpp`, `kcm.cpp`), plus QML controls for left-handed mode, middle-click emulation, speed sliders, scroll inversion, and “Add Binding…” flow.
- **Dependencies:** Input backend selection (notably Wayland KWin backend), device hotplug/disconnect handling, keybinding assignment UI.
- **Integration role:** User-facing text for both normal tuning and failure recovery when device/backend operations fail.
- **Risks:** Many untranslated operational errors reduce diagnosability; fuzzy legacy entries may mismatch updated semantics.
- **Study notes:** Translate backend error paths first (`load/save/default/hotplug`) and then high-frequency settings labels/tooltips.

## [sources/desktop/plasma-desktop/po/se/knetattach.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/se/knetattach.po)
- **Purpose:** Localization for Network Folder Wizard (WebDAV, SSH/FISH, FTP, SMB) used to create/save/connect remote locations.
- **Important symbols/config:** Protocol-specific setup instructions in `knetattach.cpp`, connection failure message, wizard page labels/fields in `knetattach.ui` (`Name`, `User`, `Server`, `Port`, `Protocol`, `Folder`, `Encoding`, encryption/icon options).
- **Dependencies:** Wizard UI + network KIO-style connection backend (implied by module role).
- **Integration role:** Guides users through remote-folder mount/shortcut creation and connection attempts.
- **Risks:** Several important prompts/buttons untranslated (`Save & Connect`, failure message), impacting task completion.
- **Study notes:** Verify consistency of protocol names and access fields across all connection types.

## [sources/desktop/plasma-desktop/po/se/plasma_applet_org.kde.desktopcontainment.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/se/plasma_applet_org.kde.desktopcontainment.po)
- **Purpose:** Localization for Plasma desktop containment/folder view applet configuration and desktop context actions.
- **Important symbols/config:** QML config pages (`Location`, `Icons`, `Filter`), rich icon-view controls (sort, arrangement, previews, label width, text lines), desktop behavior options (typing behavior, rename), and C++ folder plugin actions/notifications (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Dependencies:** Plasma containment package QML, folder plugin backend, notifications, trash/link handling.
- **Integration role:** Core textual surface of desktop icon/folder experience and contextual menus.
- **Risks:** Large untranslated surface in high-traffic UI; mixed old/fuzzy translations can create inconsistent desktop terminology.
- **Study notes:** Prioritize menu/action strings and warning notifications first (refresh, trash actions, link target missing, performance warning).

## [sources/desktop/plasma-desktop/po/se/plasma_applet_org.kde.plasma.pager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/se/plasma_applet_org.kde.plasma.pager.po)
- **Purpose:** Localization for Pager applet (virtual desktops/activities overview and switching behavior).
- **Important symbols/config:** Config UI options for layout, text mode, window outlines/icons, wrap-around navigation; runtime tooltips with pluralized window counts; context menu actions for activity/desktop management.
- **Dependencies:** Pager QML (`configGeneral.qml`, `main.qml`), virtual desktop/activity subsystems.
- **Integration role:** Text for both pager configuration and live interactive switching hints/tooltips.
- **Risks:** Most strings untranslated; plural-sensitive tooltips (`%1 window/windows`) require careful Northern Sami plural handling.
- **Study notes:** Ensure consistent distinction between “Activity” and “Virtual Desktop” across labels and option sentences.

