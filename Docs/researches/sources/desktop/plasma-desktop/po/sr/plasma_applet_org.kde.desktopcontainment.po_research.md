# Research: sources/desktop/plasma-desktop/po/sr/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012283-0846092e5ba0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/sr/kaccess.po`
- **Purpose:** Serbian localization for `kaccess` (Accessibility runtime tool), especially AccessX state-change notifications, confirmation dialogs, and shortcut category labels.
- **Important symbols/config:** Dense coverage of modifier/lock-key status strings (`Shift`, `Control`, `Alt`, `Meta`, `Super`, `Hyper`, `AltGr`, `Caps/Num/Scroll Lock`), AccessX feature names (`Slow/Bounce/Sticky/Mouse keys`), and gesture-triggered confirmation text.
- **Dependencies:** Tied to `kaccess.cpp` and `main.cpp` string IDs/contexts; uses KDE i18n metadata and Serbian plural rules.
- **Integration role:** Supplies user-facing messaging for accessibility toggles and safety prompts in Plasma’s keyboard accessibility flow.
- **Risks/study notes:** `PO-Revision-Date` is old (2016) vs `POT-Creation-Date` (2026), with at least one `fuzzy` marker; likely translation drift/missing updates for newer strings.

## `sources/desktop/plasma-desktop/po/sr/kcm_access.po`
- **Purpose:** Serbian localization for Accessibility KCM UI (keyboard filters, bell, screen reader, zoom/magnifier, colorblindness correction, shake pointer, invert, mouse navigation).
- **Important symbols/config:** Many `.kcfg` labels (feature toggles and timing values), QML page/category labels, and Orca/KWin action strings.
- **Dependencies:** References `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, and many QML files under `ui/`.
- **Integration role:** Text layer for the full System Settings accessibility module, including effect plugins and shortcut configuration.
- **Risks/study notes:** Large number of empty `msgstr ""` and `fuzzy` entries indicates incomplete Serbian coverage, especially for newer QML-first UX.

## `sources/desktop/plasma-desktop/po/sr/kcm_activities.po`
- **Purpose:** Serbian translations for Activities KCM (activity manager/editor/create/delete dialogs).
- **Important symbols/config:** Activity edit fields (`Icon`, `Name`, `Description`), per-activity permissions (tracking usage, power behavior), delete confirmations.
- **Dependencies:** `activityconfig.cpp` and QML (`ui/ActivityEditor.qml`, `ui/main.qml`).
- **Integration role:** Localizes activity lifecycle management in Plasma settings.
- **Risks/study notes:** Several `fuzzy` entries and many untranslated new strings; older PO revision (2016) vs newer POT suggests stale localization.

## `sources/desktop/plasma-desktop/po/sr/kcm_baloofile.po`
- **Purpose:** Serbian localization for File Search (Baloo) KCM.
- **Important symbols/config:** Indexer pause/resume/delete actions, indexing scope modes (none/names/names+contents), hidden-file inclusion, include/exclude locations, progress/status texts.
- **Dependencies:** Primarily `ui/main.qml`.
- **Integration role:** User-facing controls for Baloo indexing behavior and data management.
- **Risks/study notes:** Most newly added UI strings are untranslated or fuzzy; risk of mixed-language settings experience.

## `sources/desktop/plasma-desktop/po/sr/kcm_desktoppaths.po`
- **Purpose:** Serbian translations for default user-folder path settings (Desktop, Documents, Downloads, etc.).
- **Important symbols/config:** Label+tooltip pairs for each standard directory; chooser button text in `UrlRequester.qml`.
- **Dependencies:** `ui/main.qml`, `ui/UrlRequester.qml`.
- **Integration role:** Localizes XDG-like path customization module in System Settings.
- **Risks/study notes:** Nearly all presented strings are untranslated, implying low Serbian readiness for current UI wording.

## `sources/desktop/plasma-desktop/po/sr/kcm_device_automounter.po`
- **Purpose:** Localization for removable device automount policy UI and per-device override model.
- **Important symbols/config:** Global/unknown-device automount policy text, per-device columns (`On Login`, `On Attach`), device grouping labels (`All/Attached/Disconnected`), UDI details.
- **Dependencies:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`.
- **Integration role:** Exposes policy + per-device automount controls in hardware settings.
- **Risks/study notes:** Some key policy strings are fuzzy or newly changed wording; mistranslation risk around negation logic (“when unchecked/checked”).

## `sources/desktop/plasma-desktop/po/sr/kcm_kded.po`
- **Purpose:** Serbian localization for background service manager KCM (kded6 services start/stop/autoload).
- **Important symbols/config:** Service control errors, filters (`All/Running/Not Running`), startup/load-on-demand sections, runtime status labels.
- **Dependencies:** `kcmkded.cpp`, `ui/main.qml`.
- **Integration role:** Localizes service management UX and operational warnings.
- **Risks/study notes:** Several fuzzy strings and at least one potentially typo-prone source text (“saved changed”); needs validation for operator clarity.

## `sources/desktop/plasma-desktop/po/sr/kcm_keyboard.po`
- **Purpose:** Localization for keyboard hardware/layout/repeat/switching KCM plus layout preview tool.
- **Important symbols/config:** Layout switching actions/bindings, model labels, repeat timing/rate controls, switching scope policy, spare layouts, legacy shortcut messaging.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `tastenbrett/main.cpp`, QML pages (`main`, `Switching`, `LayoutDialog`, etc.), `xkboptionsmodel.cpp`.
- **Integration role:** Core i18n for keyboard behavior and multilingual layout workflows in Plasma.
- **Risks/study notes:** Many new QML strings untranslated/fuzzy; complex terminology (layout scope, legacy X11 shortcuts) needs consistency checks.

## `sources/desktop/plasma-desktop/po/sr/kcm_krunnersettings.po`
- **Purpose:** Serbian localization for KRunner behavior settings KCM.
- **Important symbols/config:** Screen position (top/center), history mode (disabled/suggestions/autocomplete), per-activity history clearing, plugin configuration entry point.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Provides text for launcher/search interaction preferences.
- **Risks/study notes:** New options mostly untranslated; activity-scoped history wording should be reviewed for clarity.

## `sources/desktop/plasma-desktop/po/sr/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management KCM and plugin installer/uninstaller dialogs.
- **Important symbols/config:** Favorite vs available plugins, “Configure KRunner”, “Get New Plugins”, security confirmation dialogs for scripts/package installs, install/uninstall job statuses.
- **Dependencies:** `plasmasearch/kcm.h`, `plasmasearch/ui/main.qml`, `plugininstaller/*` C++ sources.
- **Integration role:** Bridges search plugin ranking and third-party plugin lifecycle UX.
- **Risks/study notes:** Security-critical confirmation texts appear untranslated; high priority for localization completeness to reduce unsafe user choices.

## `sources/desktop/plasma-desktop/po/sr/kcm_smserver.po`
- **Purpose:** Serbian translation for Session Management KCM (logout/session restore/firmware restart options).
- **Important symbols/config:** `smserversettings.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and QML labels for restore strategies and firmware setup restart.
- **Dependencies:** `smserversettings.kcfg`, `ui/main.qml`.
- **Integration role:** Localizes session lifecycle and restart behavior settings.
- **Risks/study notes:** Mix of fuzzy and untranslated modern strings; firmware-related options need accurate, unambiguous wording.

## `sources/desktop/plasma-desktop/po/sr/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (predicate-based automations on device events).
- **Important symbols/config:** Action editor fields (name/icon/command), predicate parameter types (property match, conjunction/disjunction, interface match), command token docs (`%f`, `%d`, `%i`), validation errors.
- **Dependencies:** `ActionEditor.cpp/.ui`, `SolidActions.cpp/.ui`, `PredicateItem.cpp`, `DesktopFileGenerator.cpp`.
- **Integration role:** Provides strings for advanced device-triggered action authoring.
- **Risks/study notes:** Core coverage exists, but some UI modernizations (`Edit…`, `Add…`) are newer; verify terminology consistency for logical predicate concepts.

## `sources/desktop/plasma-desktop/po/sr/kcm_splashscreen.po`
- **Purpose:** Serbian localization for splash screen theme selection KCM.
- **Important symbols/config:** “None” theme behavior, preview/remove actions, constraints on deleting active/system-installed themes, settings keys in `splashscreensettings.kcfg`.
- **Dependencies:** `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- **Integration role:** Localizes startup appearance customization flow.
- **Risks/study notes:** Sparse file, but several current UI strings remain untranslated/fuzzy.

## `sources/desktop/plasma-desktop/po/sr/kcm_touchpad.po`
- **Purpose:** Localization for touchpad settings KCM across Wayland/X11 backends.
- **Important symbols/config:** Backend/device error messages, per-device enablement, typing-disable behavior, button emulation modes, pointer/scroll speed, acceleration, tap/drag/two-finger gestures, natural scrolling.
- **Dependencies:** `backends/kwin_wayland/*`, `backends/x11/*`, `kcm.cpp`, `ui/main.qml`.
- **Integration role:** Text layer for rich touchpad behavior and gesture configuration.
- **Risks/study notes:** Significant new UI text untranslated; some legacy Serbian terms remain while new generic “pointer device” wording changed, so consistency audit is needed.

## `sources/desktop/plasma-desktop/po/sr/kcm_workspace.po`
- **Purpose:** Localization for workspace-wide interaction options (click behavior, scrolling, DnD policy, tablet mode, Plasma tooltips/OSD).
- **Important symbols/config:** Restart-required notice for middle-click paste, single vs double click semantics, smooth scrolling, scrollbar track behavior, drag/drop defaults, tablet mode policy; backed by several `.kcfg` files.
- **Dependencies:** `ui/main.qml`, `workspaceoptions_kdeglobalssettings.kcfg`, `workspaceoptions_kwinsettings.kcfg`, `workspaceoptions_plasmasettings.kcfg`.
- **Integration role:** Central i18n for desktop interaction defaults across Plasma/KWin.
- **Risks/study notes:** Mostly untranslated modern strings; this module is high-visibility, so untranslated UI will be noticeable.

## `sources/desktop/plasma-desktop/po/sr/kcmkclock.po`
- **Purpose:** Serbian localization for Date & Time KCM.
- **Important symbols/config:** Date/time tab labels, auto time setting checkbox, timezone tab, explanatory help, privilege/error messages for NTP/timezone/time changes.
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`.
- **Integration role:** Localizes system clock/timezone management workflows.
- **Risks/study notes:** Core strings are translated but old; newer backend/error paths may need review against current privilege/NTP stack behavior.

## `sources/desktop/plasma-desktop/po/sr/kcmmouse.po`
- **Purpose:** Localization for mouse/pointer settings KCM, including extra button bindings.
- **Important symbols/config:** Backend/device errors, device selector, handedness swap, middle-click emulation, pointer/scroll speed, acceleration toggle, scroll inversion, press-middle-to-scroll, extra-button binding dialog.
- **Dependencies:** `backends/kwin_wl/*`, `kcm.cpp`, `ui/main.qml`, `ui/bindings.qml`.
- **Integration role:** i18n for modern per-device pointer configuration and key-binding mapping.
- **Risks/study notes:** Many main UI strings are currently untranslated; parity with touchpad module terminology should be checked.

## `sources/desktop/plasma-desktop/po/sr/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (`knetattach`) for WebDAV/SSH/FTP/SMB connections.
- **Important symbols/config:** Protocol-specific guidance text, connect/save actions, wizard page labels, fields (`name/user/server/port/protocol/folder/encoding`), encryption and desktop-icon options.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`.
- **Integration role:** Localizes guided remote folder bookmark/mount setup.
- **Risks/study notes:** Mostly translated legacy UI; check whether protocol naming and branding remain current in newer KDE UX copy.

## `sources/desktop/plasma-desktop/po/sr/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet config and context menus.
- **Important symbols/config:** Config pages (`Location/Icons/Filter`), sorting/arrangement/view mode, icon size/label behavior, previews, typing behavior, folder source options, desktop context actions (`Refresh`, `Empty Trash`, `Properties`), and file/link notifications.
- **Dependencies:** QML config/UI files under `package/contents/*`, plus C++ plugin code (`foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`).
- **Integration role:** Core localization for desktop icon view behavior and right-click operations.
- **Risks/study notes:** Large surface area with many fuzzy/untranslated modern strings; this can produce mixed-language desktop menus and settings.

## `sources/desktop/plasma-desktop/po/sr/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker application launcher applet (menu/dashboard forms).
- **Important symbols/config:** Favorites actions, activity scoping, app display style, category toggles (recent/often used apps/files/places), search behavior, dark-mode preference, “New!” badges, menu actions like “Edit Applications…”.
- **Dependencies:** JS helper (`code/tools.js`) and multiple QML views (`ConfigGeneral.qml`, `MenuRepresentation.qml`, `DashboardRepresentation.qml`, delegates).
- **Integration role:** User-facing text for one of Plasma’s primary launch/search entry points.
- **Risks/study notes:** Many newer strings remain untranslated/fuzzy; high UX impact because launcher is frequently used.

