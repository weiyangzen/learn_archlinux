# Research: sources/desktop/plasma-desktop/po/ne/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012159-51c5bf1ecc8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ne/kaccess.po`
- **Purpose:** Nepali localization for `kaccess` (keyboard accessibility helper), especially AccessX state changes, modifier lock notifications, and confirmation dialogs.
- **Important symbols/config:** Heavy use of `%1..%4` placeholders in activation/deactivation prompts; key names (`AltGraph`, `Hyper`, `Super`, etc.); shortcut category/context strings; metadata shows very old Nepali revision (2007) vs new POT date (2026-05-09).
- **Dependencies:** Bound to `kaccess.cpp` and `main.cpp` message IDs and contexts; depends on KDE i18n formatting (`kde-format`, `msgctxt`).
- **Integration role:** Provides user-facing runtime feedback when accessibility gestures or key-lock states change.
- **Risks:** Multiple `fuzzy` markers and untranslated entries (e.g., screen reader toggle); stale terminology likely mismatched with current Plasma wording; placeholder mistranslation risk in multi-argument dialogs.
- **Study notes:** Validate placeholder fidelity and fuzzy entries first; prioritize high-frequency notifications and confirmation text consistency.

## FILE: `sources/desktop/plasma-desktop/po/ne/kcm_access.po`
- **Purpose:** Nepali strings for the Accessibility KCM UI (keyboard filters, bell, mouse navigation, zoom/magnifier, screen reader, color correction, invert/shake pointer).
- **Important symbols/config:** Large set of `.kcfg` labels (`StickyKeys`, `SlowKeysDelay`, `VisibleBell`, `Enabled`, etc.) and QML UI text/contexts; pluralized units (`ms`, `min`, `px`).
- **Dependencies:** Connected to `kcmaccess.cpp`, many `ui/*.qml` files, and accessibility config schemas (`kcmaccessibility*.kcfg`).
- **Integration role:** Localizes almost the entire Accessibility settings surface, including feature toggles and explanatory tooltips.
- **Risks:** Very high untranslated volume (`msgstr ""`), many fuzzy legacy mappings, and semantic drift from old KDE4 phrasing to modern Plasma 6 UI.
- **Study notes:** Treat as high-impact backlog file; review unit/plural strings and all accessibility-critical instructions/tooltips.

## FILE: `sources/desktop/plasma-desktop/po/ne/kcm_desktoppaths.po`
- **Purpose:** Nepali localization for Desktop Paths KCM (Desktop/Documents/Downloads/etc. folder locations).
- **Important symbols/config:** Labels and accessible tooltip text in `ui/main.qml`; includes newer folders like `Public`, `Templates`, `Projects`.
- **Dependencies:** QML-only surface (`ui/main.qml`, `ui/UrlRequester.qml`), likely tied to XDG user-dirs handling upstream.
- **Integration role:** Guides users when remapping standard user directories.
- **Risks:** Many fuzzy/empty translations can cause mixed-language settings UI; folder naming consistency matters for usability.
- **Study notes:** Verify terminology uniformity for “folder/path/location” and ensure accessibility descriptions are translated.

## FILE: `sources/desktop/plasma-desktop/po/ne/kcm_kded.po`
- **Purpose:** Nepali localization for background services manager (`kded6`) KCM.
- **Important symbols/config:** Error/status strings for start/stop and restart behavior; filter values (`All Services`, `Running`, `Not Running`); startup toggle actions.
- **Dependencies:** `kcmkded.cpp` and `ui/main.qml`; runtime interaction with KDE service manager daemon.
- **Integration role:** Communicates service control results and service state filtering in System Settings.
- **Risks:** Critical error messages partly untranslated/fuzzy; typo-like source string (“saved changed”) should be tracked upstream; stale wording may mislead troubleshooting.
- **Study notes:** Prioritize exact translation of failure messages and action labels (`Start/Stop`) to avoid operational ambiguity.

## FILE: `sources/desktop/plasma-desktop/po/ne/kcm_keyboard.po`
- **Purpose:** Nepali localization for keyboard KCM (layouts, switching shortcuts/policy, model, repeat behavior, preview).
- **Important symbols/config:** Shortcut/action strings in `bindings.cpp`; model display formatting (`%1 | %2`); many QML controls for layout management, key repeat, and switching scopes.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `tastenbrett` preview app, and multiple QML pages.
- **Integration role:** Enables localized configuration of keyboard behavior and multilingual layout workflows.
- **Risks:** Many untranslated modern UI strings; potentially confusing legacy carryover around switching behavior; placeholder correctness required for accessibility labels.
- **Study notes:** Review switching-policy terminology carefully (`window/application/global` semantics) and ensure rate/delay unit strings are natural.

## FILE: `sources/desktop/plasma-desktop/po/ne/kcm_smserver.po`
- **Purpose:** Nepali localization for session management KCM (logout confirmation, restore behavior, firmware-entry restart option).
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`); QML strings for session restore and firmware setup triggers.
- **Dependencies:** Config schema + `ui/main.qml`; runtime likely integrates with session manager and system firmware reboot interfaces.
- **Integration role:** Localizes policy choices for logout/login restoration and special reboot targets.
- **Risks:** New firmware-related strings largely untranslated; session semantics are subtle and easy to mistranslate.
- **Study notes:** Validate “session restore” phrasing and excluded-app identifier instructions (desktop file IDs vs executable names).

## FILE: `sources/desktop/plasma-desktop/po/ne/kcmkclock.po`
- **Purpose:** Nepali localization for Date & Time KCM.
- **Important symbols/config:** UI tab labels in `dateandtime.ui`; help text from `dtime.cpp`; error strings in `main.cpp` for NTP/timezone/set-time failures.
- **Dependencies:** Qt UI form + C++ backend; ties into privileged system time and NTP controls.
- **Integration role:** Communicates critical configuration and failure states for system time.
- **Risks:** Core error messages are untranslated in current snippet; old translations still mention legacy “Control Center” wording.
- **Study notes:** Prioritize admin/error-path strings and modernize terminology for System Settings and time-zone wording consistency.

## FILE: `sources/desktop/plasma-desktop/po/ne/kcmmouse.po`
- **Purpose:** Nepali localization for Mouse/Pointer KCM (device selection, acceleration, scrolling, extra button bindings).
- **Important symbols/config:** Backend and load/save failure texts (`kcm.cpp`, `kwin_wl_backend.cpp`), plus QML labels for swap buttons, scrolling inversion, middle-button scrolling, and bindings dialog.
- **Dependencies:** Wayland backend, KCM controller, and QML front-end.
- **Integration role:** Localizes both hardware-state error handling and per-device pointer behavior UI.
- **Risks:** Device/error messages untranslated; usability-sensitive toggles may be misunderstood if mixed-language; warnings about side effects need precise translation.
- **Study notes:** Ensure consistent wording for “pointer”, “scrolling”, and “acceleration”; validate safety/tooltips that explain behavioral tradeoffs.

## FILE: `sources/desktop/plasma-desktop/po/ne/knetattach.po`
- **Purpose:** Nepali localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB attach).
- **Important symbols/config:** Wizard instructions for protocol-specific required fields; button labels (`Save & Connect`, `Connect`); form fields (`Server`, `Port`, `Protocol`, `Encoding`).
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, and main entrypoint metadata.
- **Integration role:** Helps users create and save remote location shortcuts.
- **Risks:** Some newer fields remain untranslated (`Protocol`, `Encoding`); connection failure message quality is critical for troubleshooting.
- **Study notes:** Check protocol naming consistency and verify imperative wizard guidance remains clear and short.

## FILE: `sources/desktop/plasma-desktop/po/ne/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Nepali localization for Desktop containment / Folder View applet configuration and context menus.
- **Important symbols/config:** Extensive QML config text (`Location`, `Icons`, `Filter` pages), folder view actions (`Refresh`, `Empty Trash`, `Move to Trash`, `Properties`), sort/arrangement menus, and preview controls.
- **Dependencies:** `package/contents/ui/*.qml`, `plugins/folder/*.cpp`.
- **Integration role:** Covers core desktop interaction language (icon layout, sorting, file actions, trash behavior, previews).
- **Risks:** High number of untranslated strings in a frequently used desktop surface; action-label ambiguity can cause user mistakes (trash/delete/restore).
- **Study notes:** Prioritize action verbs and context-menu items; verify trash/restore terminology and sorting terminology consistency.

## FILE: `sources/desktop/plasma-desktop/po/ne/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Nepali localization for Pager applet (virtual desktops/activities overview and switching behavior).
- **Important symbols/config:** Config options for layout orientation, text mode, wrap-around navigation, current-desktop click behavior; context-menu actions for managing desktops/activities.
- **Dependencies:** `qml/config*.qml` and `qml/main.qml`; integrates with virtual desktop and activity subsystems.
- **Integration role:** Localizes workspace navigation and pager configuration text.
- **Risks:** File header indicates auto-generated/very old translation base; most modern strings untranslated, including accessibility/tooltips.
- **Study notes:** Review activity vs virtual-desktop terminology carefully; ensure pluralized window-count tooltips are natural and accurate.

