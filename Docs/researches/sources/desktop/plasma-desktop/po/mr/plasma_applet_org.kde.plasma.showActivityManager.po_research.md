# Research: sources/desktop/plasma-desktop/po/mr/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012152-b36130b4a54e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/mr/kaccess.po`
- **Purpose:** Marathi localization for `kaccess` (keyboard accessibility daemon/tool prompts, notifications, and shortcut labels).
- **Important symbols/config:** Accessibility feature strings for Sticky/Slow/Bounce/Mouse keys, modifier/locking key state announcements, gesture confirmation flows, and shortcut category naming.
- **Dependencies:** KDE i18n (`kde-format`), runtime strings emitted by `kaccess.cpp`/`main.cpp`.
- **Integration role:** Provides user-facing Marathi text for AccessX state changes and confirmation dialogs in Plasma accessibility flows.
- **Risks:** Many stale entries (`PO-Revision-Date` 2013 vs `POT` 2026), fuzzy/untranslated strings, and at least one semantic mismatch (Win-key lock line translated as Alt-key lock).
- **Study notes:** Prioritize review of safety/confirmation prompts and key-state notifications; these strings affect accessibility correctness and user trust.

### `sources/desktop/plasma-desktop/po/mr/kcm_access.po`
- **Purpose:** Marathi localization for the Accessibility KCM (System Settings module).
- **Important symbols/config:** Extensive `kcfg` labels (keyboard, bell, mouse keys, screen reader, zoom/magnifier, shake pointer, colorblindness correction) and modern QML UI text.
- **Dependencies:** KCM backend (`kcmaccess.cpp`), KConfigXT schemas, QML pages under `ui/`.
- **Integration role:** Localizes nearly all accessibility configuration surfaces in Plasma Settings.
- **Risks:** Large untranslated surface (many empty `msgstr`), fuzzy legacy carryover, and potential terminology inconsistency across new QML-based UI.
- **Study notes:** Audit high-frequency controls first (`Enable`, delays in `ms/min`, screen reader and shortcut configuration) for consistency and completeness.

### `sources/desktop/plasma-desktop/po/mr/kcm_desktoppaths.po`
- **Purpose:** Marathi localization for Desktop Paths KCM (XDG user directories).
- **Important symbols/config:** Labels/tooltips for Desktop, Documents, Downloads, Videos, Pictures, Music, Public, Templates, Projects folder paths.
- **Dependencies:** QML UI (`ui/main.qml`, `ui/UrlRequester.qml`) and XDG directory handling backend.
- **Integration role:** Controls localized path-setting UX for user content folders.
- **Risks:** Some newer labels/tooltips are untranslated; legacy translations may reference older wording (“path” vs “folder”).
- **Study notes:** Check clarity of folder-purpose tooltips; these strings guide data-location decisions.

### `sources/desktop/plasma-desktop/po/mr/kcm_device_automounter.po`
- **Purpose:** Marathi localization for removable-device automount settings.
- **Important symbols/config:** Device list help text, per-device automount columns (`On Login`, `On Attach`), known/attached/disconnected filters, “Forget Device”.
- **Dependencies:** Qt UI file `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`.
- **Integration role:** Localizes policy and per-device override UX for automount behavior.
- **Risks:** Fuzzy legacy translations around unknown/removable-device policy; wording inversions can mislead security-sensitive mount behavior.
- **Study notes:** Validate negative/positive policy phrasing carefully (“not checked” semantics).

### `sources/desktop/plasma-desktop/po/mr/kcm_kded.po`
- **Purpose:** Marathi localization for background services manager KCM (`kded6` services).
- **Important symbols/config:** Start/stop failure messages, service state filters, startup toggle accessibility text, inline status notices.
- **Dependencies:** `kcmkded.cpp`, QML `ui/main.qml`, kded service manager.
- **Integration role:** Provides localized control plane for Plasma background service lifecycle.
- **Risks:** Core error strings partly fuzzy/untranslated; typo in source-facing text appears (“saved changed”) and remains untranslated.
- **Study notes:** Focus on operational/error messages because they are used during service failure recovery.

### `sources/desktop/plasma-desktop/po/mr/kcm_keyboard.po`
- **Purpose:** Marathi localization for keyboard KCM and keyboard preview tooling.
- **Important symbols/config:** Layout switching shortcuts, model labels, NumLock startup policy, repeat delay/rate, layout list manipulation, switching policy dialog.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, QML UI (`main.qml`, `Switching.qml`, etc.), preview app (`tastenbrett`).
- **Integration role:** Localizes keyboard hardware/layout configuration and shortcut management.
- **Risks:** Mixed old/new vocabulary and many fuzzy entries; accessibility strings and shortcut labels may be inconsistent.
- **Study notes:** Verify consistency of “layout/switching/shortcut” terms and unit strings (`ms`, `repeats/s`).

### `sources/desktop/plasma-desktop/po/mr/kcm_smserver.po`
- **Purpose:** Marathi localization for session management and restore behavior KCM.
- **Important symbols/config:** Confirmation on shutdown/restart/logout, restore mode options, ignored app list syntax hint, firmware setup restart option.
- **Dependencies:** `smserversettings.kcfg`, QML `ui/main.qml`, session manager and firmware-restart integration.
- **Integration role:** Localizes session restore policy and firmware-entry UX.
- **Risks:** New firmware and modern session strings mostly untranslated; high chance of incomplete UX in Marathi.
- **Study notes:** Review long explanatory help text for clarity; it contains operational behavior users rely on.

### `sources/desktop/plasma-desktop/po/mr/kcm_solid_actions.po`
- **Purpose:** Marathi localization for Solid device action editor.
- **Important symbols/config:** Action edit/add/remove UI, predicate/parameter model wording, command placeholder docs (`%f`, `%d`, `%i`), validation errors.
- **Dependencies:** `ActionEditor.*`, `PredicateItem.cpp`, `SolidActions.cpp`, Qt Designer `.ui` files.
- **Integration role:** Supports localized authoring of auto-actions for device events.
- **Risks:** Technical predicate/command help partly untranslated; mistranslation could cause misconfigured actions.
- **Study notes:** Prioritize translation QA for command-token docs and predicate semantics (“equals/contains/conjunction/disjunction”).

### `sources/desktop/plasma-desktop/po/mr/kcmkclock.po`
- **Purpose:** Marathi localization for Date & Time KCM.
- **Important symbols/config:** Automatic date/time toggle, timezone tab, privilege-related help, NTP/time/timezone failure messages.
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`, system time/NTP backend.
- **Integration role:** Localizes system clock configuration and failure reporting.
- **Risks:** Critical error strings (`Unable to set current time/timezone`) untranslated; admin guidance text may remain English.
- **Study notes:** Verify security/privilege messaging and failure text first due to high user impact.

### `sources/desktop/plasma-desktop/po/mr/kcmmouse.po`
- **Purpose:** Marathi localization for Pointer/Mouse KCM.
- **Important symbols/config:** Device backend/load/save error messages, per-device settings (swap buttons, acceleration, scrolling, middle-button scroll), extra-button key bindings.
- **Dependencies:** Backend (`kwin_wl_backend.cpp`, `kcm.cpp`), QML pages (`ui/main.qml`, `ui/bindings.qml`).
- **Integration role:** Localizes modern pointer configuration for Wayland-centric backend paths.
- **Risks:** Most new strings are untranslated; troubleshooting messages and advanced options may be inaccessible to Marathi users.
- **Study notes:** Check consistency between device-state errors and UI actions (“Enable device”, “Configure Extra Buttons”).

### `sources/desktop/plasma-desktop/po/mr/knetattach.po`
- **Purpose:** Marathi localization for Network Folder Wizard (`knetattach`).
- **Important symbols/config:** Wizard instructions per protocol (WebDAV/SSH/FTP/SMB), server/user/port/path fields, save/connect actions.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, KDE I/O network protocols.
- **Integration role:** Localizes guided setup for remote folder bookmarks/mount-style entries.
- **Risks:** Mostly older translations; may miss modern protocol/security wording updates.
- **Study notes:** Validate protocol-specific instructional text accuracy (esp. secure shell vs web folder differences).

### `sources/desktop/plasma-desktop/po/mr/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Marathi localization for desktop containment/folder view applet (desktop icons and behavior).
- **Important symbols/config:** Config pages (Location/Icons/Filter), sorting/arrangement/view mode, previews, typing behavior, trash actions, folder model context menu.
- **Dependencies:** QML config/UI, folder model C++ plugin, desktop containment runtime.
- **Integration role:** Localizes core desktop-icon workflow and context menus in Plasma desktop shell.
- **Risks:** Very large and partially stale catalog with many fuzzy strings; desktop interaction labels can become inconsistent or ambiguous.
- **Study notes:** Prioritize action labels and destructive operations (`Move to Trash`, `Empty Trash`, `Remove`) plus sorting/alignment terms.

### `sources/desktop/plasma-desktop/po/mr/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Marathi localization for Kicker app launcher menu.
- **Important symbols/config:** Favorites actions, activity scoping, category visibility, search behavior, dark-mode preference, “New!” badges, menu configuration actions.
- **Dependencies:** QML (`ConfigGeneral.qml`, representations), JS helpers (`code/tools.js`), launcher integration.
- **Integration role:** Localizes primary application launcher experience.
- **Risks:** Many modern config strings untranslated; mixed capitalization changes (“Favorites”) may cause inconsistent UI.
- **Study notes:** Audit favorites/add-remove verbs and category labels first; these are most visible daily strings.

### `sources/desktop/plasma-desktop/po/mr/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Marathi localization for input method panel applet.
- **Important symbols/config:** Appearance page, IM list orientation, custom font chooser, panel icon size policy, context menu actions (configure/reload/exit IM).
- **Dependencies:** QML applet files and external input method framework.
- **Integration role:** Localizes panel UX for switching/configuring input methods.
- **Risks:** Several foundational UI labels still untranslated, reducing usability for IM-heavy workflows.
- **Study notes:** Check action-menu terms (`Hide %1`, `Reload Config`, `Configure Input Method`) for clarity and consistency.

### `sources/desktop/plasma-desktop/po/mr/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Marathi localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Text display mode, layout/orientation, navigation wrapping, current-desktop click behavior, overflow tooltip and window-count strings, context menu desktop actions.
- **Dependencies:** QML pager config and main UI, virtual desktop/activity manager integration.
- **Integration role:** Localizes workspace navigation controls in panel/desktop.
- **Risks:** Plural/tooltip updates may be partially untranslated; activity vs virtual desktop wording must stay distinct.
- **Study notes:** Validate distinction between “activity” and “virtual desktop” strings throughout.

### `sources/desktop/plasma-desktop/po/mr/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Marathi localization for “Show Activity Manager” applet.
- **Important symbols/config:** Appearance config for icon/title style and tooltip text including current activity.
- **Dependencies:** QML config and main applet files, activity manager backend.
- **Integration role:** Localizes quick launcher/control for Plasma Activities.
- **Risks:** Mostly untranslated modern strings; small catalog but high-visibility tooltip text.
- **Study notes:** Ensure concise translation for activity status/tooltips to fit panel UI constraints.

### `sources/desktop/plasma-desktop/po/mr/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Marathi localization for “Show Desktop / Minimize All” applet.
- **Important symbols/config:** Mode-dependent actions (restore/minimize all, peek/start-stop peeking), tooltip subtitles, accessibility indicator label.
- **Dependencies:** QML controllers (`MinimizeAllController.qml`, `PeekController.qml`, `main.qml`).
- **Integration role:** Localizes a core window-management affordance in Plasma panels.
- **Risks:** New strings untranslated; action polarity must be precise to avoid accidental window state changes.
- **Study notes:** Prioritize accurate contrast pairs (`Restore` vs `Minimize`, `Peek` vs `Stop Peeking`) and accessibility label quality.

