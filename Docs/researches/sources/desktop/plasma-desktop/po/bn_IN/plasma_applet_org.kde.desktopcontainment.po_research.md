# Research: sources/desktop/plasma-desktop/po/bn_IN/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-011955-d0ee7844d727`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/bn_IN/kaccess.po`
- **Purpose:** Bengali (India) localization for the `kaccess` accessibility helper (AccessX state changes, confirmations, notifications, shortcut category labels).
- **Important symbols/config:** `msgctxt` usage for translator metadata and shortcut category naming; many `%1..%4` parameterized confirmation strings; plural rule header `nplurals=2`.
- **Dependencies:** Runtime strings referenced from `kaccess.cpp` and `main.cpp`; KDE i18n formatting (`kde-format`).
- **Integration role:** Used when Plasma accessibility features (Sticky/Slow/Bounce/Mouse keys, modifier/lock key feedback) are toggled or queried.
- **Risks:** Very old translation base (`PO-Revision-Date: 2009`) vs 2026 template; multiple empty `msgstr` and `fuzzy` entries; possible terminology drift (“gesture” vs newer “shortcut” language).
- **Study notes:** Prioritize untranslated safety/confirmation text and shortcut labels first, since these are high-impact UX prompts.

### `sources/desktop/plasma-desktop/po/bn_IN/kcm_access.po`
- **Purpose:** Localization for the Accessibility KCM UI (keyboard/mouse accessibility, bell, zoom/magnifier, invert, shake pointer, screen reader, colorblindness correction).
- **Important symbols/config:** Extensive `kcfg` label strings plus QML UI text (`ui/*.qml`); many unit/plural strings (`%1 ms`, `%1 min`), accessibility contexts (`@option`, `@label`, `@info`).
- **Dependencies:** KCM backend (`kcmaccess.cpp`), KConfigXT schemas, QML pages, and external screen reader integration messages (Orca).
- **Integration role:** Drives all user-facing text in System Settings > Accessibility for modern Plasma UI.
- **Risks:** Large untranslated surface area and many fuzzy entries; mixed legacy terminology; context-sensitive accessibility labels may become inconsistent if partially translated.
- **Study notes:** Translate by feature cluster (Activation shortcuts, Bell, Keyboard filters, Mouse navigation, Screen reader, Zoom) to avoid inconsistent wording.

### `sources/desktop/plasma-desktop/po/bn_IN/kcm_desktoppaths.po`
- **Purpose:** Localization for desktop/user-folder paths settings UI.
- **Important symbols/config:** Folder-specific labels/tooltips (Desktop, Documents, Downloads, Videos, Pictures, Music, Public, Templates, Projects); action text for choosing a new location.
- **Dependencies:** QML UI (`ui/main.qml`, `ui/UrlRequester.qml`) and path-setting backend.
- **Integration role:** User-facing strings for directory location preferences in System Settings.
- **Risks:** Many new labels are fuzzy or untranslated; old “path” wording changed to “folder,” so partial updates can look inconsistent.
- **Study notes:** Keep terminology uniform (`folder` vs `path`) across all entries and align with current Plasma phrasing.

### `sources/desktop/plasma-desktop/po/bn_IN/kcm_kded.po`
- **Purpose:** Localization for Background Services manager (kded6) control module.
- **Important symbols/config:** Start/stop failure messages (with and without `%1`), service list filters (All/Running/Not Running), startup toggle actions.
- **Dependencies:** `kcmkded.cpp` and `ui/main.qml`; runtime interaction with `kded6`.
- **Integration role:** Text shown when enabling/disabling autoload and starting/stopping background services.
- **Risks:** Key diagnostic strings remain fuzzy/untranslated; error clarity is important for troubleshooting service state issues.
- **Study notes:** Verify action phrasing pairs (“Start/Stop service”) for consistency and ensure `%1` service-name interpolation reads naturally.

### `sources/desktop/plasma-desktop/po/bn_IN/kcm_keyboard.po`
- **Purpose:** Localization for Keyboard KCM (layouts, switching, model selection, key repeat, shortcuts, preview tool).
- **Important symbols/config:** Global shortcut labels in `bindings.cpp`; model formatting (`%1 | %2`); extensive QML for desktop and phone variants; pluralized shortcuts count.
- **Dependencies:** Keyboard model/options backends (`keyboardmodel.cpp`, `xkboptionsmodel.cpp`), layout preview app (`tastenbrett`), QML UI.
- **Integration role:** Core input configuration strings for layout management and repeat behavior.
- **Risks:** Many untranslated modern UI/accessibility strings; old translations focus on legacy UI; risk of mismatch between desktop and phone variants.
- **Study notes:** Harmonize key terms (`layout`, `switching`, `repeat`, `NumLock`) and validate technical warning text about unsupported geometry/layout combinations.

### `sources/desktop/plasma-desktop/po/bn_IN/kcm_smserver.po`
- **Purpose:** Localization for Session Management KCM (logout confirmation, session restore policy, ignored apps, firmware reboot options).
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`); QML inline status and firmware options.
- **Dependencies:** Session manager settings backend and firmware-restart request pathway referenced by UI messages.
- **Integration role:** Controls startup/restore behavior and shutdown UX text.
- **Risks:** Fuzzy/untranslated policy strings can confuse restore semantics; ignored-apps input guidance is technical and should be translated carefully.
- **Study notes:** Keep distinction clear between “session restore” policy and “shutdown/restart/logout” confirmation settings.

### `sources/desktop/plasma-desktop/po/bn_IN/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM.
- **Important symbols/config:** UI tab labels (“Date and Time”, “Time Zone”), auto-sync checkbox, privileged-operation/error messages (`Unable to set current time/timezone/NTP settings`).
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`; system time/NTP/timezone setters.
- **Integration role:** User-visible feedback for time configuration success/failure and permissions constraints.
- **Risks:** Outdated translation baseline; several core operational errors are untranslated; long explanatory admin text needs clarity.
- **Study notes:** Prioritize translation of failure strings first, since they directly affect support/debug workflows.

### `sources/desktop/plasma-desktop/po/bn_IN/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (`knetattach`), covering setup for WebDAV/SSH/FTP/SMB-style remote folders.
- **Important symbols/config:** Protocol-specific setup instructions, connect/save actions, wizard page labels, field labels (`Name`, `User`, `Server`, `Port`, `Protocol`, `Folder`, `Encoding`).
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, wizard flow and network protocol handlers.
- **Integration role:** Guides users through creating/saving remote folder links.
- **Risks:** Mostly old-era translations; any untranslated field labels reduce form usability; protocol naming consistency matters.
- **Study notes:** Check instruction text for accuracy and brevity across protocol variants to reduce user setup errors.

### `sources/desktop/plasma-desktop/po/bn_IN/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet (desktop icons, sorting, filtering, previews, location, context menus).
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), rich QML option labels, C++ folder model actions (`Refresh`, `Empty Trash`, `Show Target`, sorting menu).
- **Dependencies:** QML package files and folder plugin backend (`foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`).
- **Integration role:** Primary text surface for desktop icon view behavior and right-click actions.
- **Risks:** Very large, partially stale catalog with many fuzzy/untranslated modern strings; high chance of mixed terminology in menus.
- **Study notes:** Treat as high-priority due to breadth; verify consistency of action verbs across config UI and context menus.

### `sources/desktop/plasma-desktop/po/bn_IN/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for Pager applet (virtual desktop/activity overview and switching).
- **Important symbols/config:** Config choices for layout, text display mode, current-desktop click behavior; tooltip/plural window-count strings; context menu actions for activities/desktops.
- **Dependencies:** Pager QML (`configGeneral.qml`, `main.qml`) and Plasma virtual desktop/activity subsystems.
- **Integration role:** User text for navigation between desktops/activities from panel widget.
- **Risks:** Untranslated new options and contextual distinctions (“activity” vs “virtual desktop”) can be confusing.
- **Study notes:** Standardize phrasing for desktop/activity terminology and verify pluralized tooltip strings.

### `sources/desktop/plasma-desktop/po/bn_IN/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (appearance/behavior settings, context menus, media controls, tooltips, activity/desktop actions).
- **Important symbols/config:** Extensive QML config strings (grouping, sorting, scrolling, filtering); action-heavy context menu entries; dynamic placeholders (`%1`, percentages, plural messages).
- **Dependencies:** `backend.cpp` recent-files/places hooks plus QML task/context/tooltip components; window management and media/session integration.
- **Integration role:** Core panel UX text for launching, grouping, switching, and controlling app windows.
- **Risks:** Large untranslated scope; many behavior labels are sentence fragments requiring precise grammar; inconsistent translation here heavily impacts daily UX.
- **Study notes:** Translate in functional slices (ConfigAppearance, ConfigBehavior, ContextMenu, Tooltip) and validate placeholder rendering paths.

### `sources/desktop/plasma-desktop/po/bn_IN/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget status/actions.
- **Important symbols/config:** Widget title/status states (`Emptying…`, item count pluralization, `Empty`), menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** `main.qml` trash applet UI and trash backend state reporting.
- **Integration role:** Minimal but high-visibility panel/desktop widget text.
- **Risks:** Some key plural/status strings still untranslated; incorrect state wording can confuse destructive actions.
- **Study notes:** Ensure destructive action wording is unambiguous and consistent with broader Plasma trash terminology.

