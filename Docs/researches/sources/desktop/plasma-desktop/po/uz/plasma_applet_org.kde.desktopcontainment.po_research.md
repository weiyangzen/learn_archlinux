# Research: sources/desktop/plasma-desktop/po/uz/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012380-89b6e3b4918a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/uz/kaccess.po`
- **Purpose:** Uzbek localization for `kaccess` (Plasma accessibility notifier/tool), especially AccessX state changes, modifier lock notifications, activation/deactivation confirmations, and app metadata.
- **Important symbols/config:** Strings map to `kaccess.cpp` and `main.cpp`; includes shortcut category labels (`Accessibility`), feature names (`Slow keys`, `Sticky keys`, etc.), and plural rule `nplurals=1`.
- **Dependencies:** Runtime text consumers are `kaccess` UI/notification code and KDE i18n framework (`kde-format`, `msgctxt`, `%1` substitutions).
- **Integration role:** Supplies end-user messaging for keyboard accessibility gestures and system notifications in Uzbek locale.
- **Risks:** Many untranslated `msgstr ""` entries and `#, fuzzy` markers; very old PO revision date (2006) vs recent POT date (2026) suggests drift and potential mixed terminology.
- **Study notes:** Prioritize high-frequency prompts (activation/deactivation dialogs, warning labels) and verify placeholder fidelity (`%1..%4`) before removing fuzzy flags.

## `sources/desktop/plasma-desktop/po/uz/kcm_access.po`
- **Purpose:** Uzbek localization for Accessibility KCM (System Settings module), covering keyboard/mouse/screen-reader/zoom/invert/bell/shake-pointer/color-correction pages.
- **Important symbols/config:** Large set of `.kcfg` labels and QML UI strings (`ui/*.qml`), including context-rich accessibility labels/tooltips and pluralized suffixes (`ms`, `min`, `px`).
- **Dependencies:** KDE KCM UI + KWin effects + Orca integration messages (`gsettings`, `orca --setup`); localization relies on correct context (`@option`, `@label`, `@info`).
- **Integration role:** User-facing text for configuring accessibility features in Plasma Settings.
- **Risks:** Heavy untranslated coverage, many fuzzy entries, and old translation baseline; risk of inconsistent terminology across related modules (`kaccess.po` vs KCM).
- **Study notes:** Review by feature group (Bell, Keyboard Filters, Screen Reader, Zoom) and enforce consistent Uzbek terms for “Enable”, “Configure…”, “shortcut”, and time/value suffixes.

## `sources/desktop/plasma-desktop/po/uz/kcm_desktoppaths.po`
- **Purpose:** Uzbek localization for Desktop Paths KCM (user folders like Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** Primarily `ui/main.qml` and `ui/UrlRequester.qml` labels/tooltips for XDG-like directory settings.
- **Dependencies:** Path-setting UI and file dialog actions in Plasma Settings.
- **Integration role:** Controls language shown when users rebind default folders.
- **Risks:** Some current strings untranslated/fuzzy; file also contains large obsolete legacy Konqueror-era entries, increasing maintenance noise.
- **Study notes:** Focus on active non-obsolete entries first; ignore `#~` historical backlog unless cleanup is planned.

## `sources/desktop/plasma-desktop/po/uz/kcm_kded.po`
- **Purpose:** Uzbek localization for KDED background services manager KCM.
- **Important symbols/config:** Error messages around start/stop and notify failures; QML labels for service filters (`All/Running/Not Running`), startup toggles, and status lines.
- **Dependencies:** kded6 service management backend and KCM frontend.
- **Integration role:** Presents service control/status UX in Uzbek.
- **Risks:** Mixed translation quality (fuzzy + untranslated), typo-like source string (“saved changed”) mirrors upstream; potential user confusion in failure paths.
- **Study notes:** Validate imperative action wording (`Start`, `Stop`, “automatically loading”) for clarity and consistency with Plasma service-management terminology.

## `sources/desktop/plasma-desktop/po/uz/kcm_keyboard.po`
- **Purpose:** Uzbek localization for Keyboard KCM, including layouts, switching behavior, key repeat, model selection, shortcuts, and preview tooling.
- **Important symbols/config:** Strings tied to `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, plus rich QML pages (`main.qml`, `Switching.qml`, dialogs).
- **Dependencies:** XKB configuration model, keyboard preview app (`tastenbrett`), KCM actions and global shortcuts.
- **Integration role:** Core locale layer for keyboard setup workflow in Plasma.
- **Risks:** Very large file with many untranslated/fuzzy active strings and huge obsolete history; higher risk of inconsistent terms for “layout/variant/model/shortcut”.
- **Study notes:** Build a glossary first (`layout`, `variant`, `key repeat`, `spare layouts`, `legacy shortcuts`) and then batch-translate by UI page to reduce inconsistency.

## `sources/desktop/plasma-desktop/po/uz/kcm_smserver.po`
- **Purpose:** Uzbek localization for Session Management KCM (logout confirmation, restore policy, ignored apps, firmware reboot options).
- **Important symbols/config:** `.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and QML groups (`General`, `Session Restore`, `Firmware`).
- **Dependencies:** Plasma session manager behavior and firmware reboot request path.
- **Integration role:** User-facing policy descriptions for login/logout/session restore behavior.
- **Risks:** Numerous fuzzy/untranslated modern strings; nuanced technical text (desktop file IDs, X11 executable matching) can be mistranslated.
- **Study notes:** Carefully preserve technical examples and separators (`xterm:org.kde.konsole.desktop`) and ensure terminology distinguishes “session restore” from generic session.

## `sources/desktop/plasma-desktop/po/uz/kcmkclock.po`
- **Purpose:** Uzbek localization for Date & Time KCM.
- **Important symbols/config:** UI tab labels (`Date and Time`, `Time Zone`), auto-time checkbox, help text, and backend error messages (`Unable to set timezone/time/NTP settings`).
- **Dependencies:** Date/time backend permissions, NTP configuration path, timezone setting API.
- **Integration role:** Localized guidance and error reporting for system clock administration.
- **Risks:** Old translation base; privileged-operation warnings may be outdated wording-wise; untranslated modern error strings reduce usability in failure cases.
- **Study notes:** Prioritize administrator-facing error and permission texts since they are high-impact during troubleshooting.

## `sources/desktop/plasma-desktop/po/uz/kcmmouse.po`
- **Purpose:** Uzbek localization for Mouse/Pointer KCM, including per-device settings and extra-button bindings.
- **Important symbols/config:** Backend/load/save error strings in `kcm.cpp`, device-read error in Wayland backend, and QML controls for acceleration, scrolling, button mapping, and bindings.
- **Dependencies:** Pointer backend selection (including `kwin_wl`), dynamic device hotplug/disconnect handling, KCM UI.
- **Integration role:** Localized control surface for mouse behavior and extra-button shortcut mapping.
- **Risks:** Critical operational messages are untranslated; ambiguity risk around “pointer speed” vs “acceleration” if inconsistently translated.
- **Study notes:** Keep terminology distinct for `speed`, `acceleration`, `scrolling speed`, and `invert direction`; verify device-state notifications read naturally.

## `sources/desktop/plasma-desktop/po/uz/knetattach.po`
- **Purpose:** Uzbek localization for Network Folder Wizard (`knetattach`) to add WebDAV/SSH/FTP/SMB remote folders.
- **Important symbols/config:** Protocol-specific instruction texts, connect/save actions, wizard labels (`Name`, `Server`, `Port`, `Protocol`, `Folder`, `Encoding`).
- **Dependencies:** KIO/network mounting workflow and wizard UI.
- **Integration role:** Guides users through creating reusable remote-folder entries in Plasma/KDE file infrastructure.
- **Risks:** Mostly translated but dated; protocol names and branding strings may be stylistically inconsistent with newer KDE translations.
- **Study notes:** Validate action button consistency (`Save & Connect`/`Connect`) and technical field labels used across protocol variants.

## `sources/desktop/plasma-desktop/po/uz/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Uzbek localization for Plasma desktop containment/folder view applet (desktop icons, sorting, previews, location, context actions).
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), folder model context menu actions (`Move to Trash`, `Refresh`, `Properties`), view property menu options.
- **Dependencies:** Plasma containment package QML, folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`), desktop shell interactions.
- **Integration role:** Primary locale layer for desktop icon view configuration and file interaction menus.
- **Risks:** Broad feature surface with many untranslated/fuzzy active entries; incorrect translation can impact discoverability of destructive actions (`Remove`, `Empty Trash`, `Delete`).
- **Study notes:** Prioritize safety-critical and high-frequency actions first; maintain strict consistency between config UI labels and context-menu counterparts (e.g., `Sort by`, `Descending`, `Folders first`).

