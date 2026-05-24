# Research: sources/desktop/plasma-desktop/po/bs/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-011957-b8740982ea34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/bs/kaccess.po`
- **Purpose:** Bosnian localization for `kaccess` (keyboard accessibility daemon/tool), especially AccessX state changes, confirmation dialogs, and shortcut category text.
- **Important symbols/config:** Modifier key state strings (`Shift/Control/Alt/Meta/Super/Hyper/AltGr`), lock key notifications (`NumLock/CapsLock/ScrollLock`), activation/deactivation prompts with `%1..%4` placeholders.
- **Dependencies:** Referenced source files `kaccess.cpp`, `main.cpp`; KDE i18n context markers (`kde-format`, `msgctxt`).
- **Integration role:** Supplies runtime UI/notification text for accessibility gestures and feedback in Plasma accessibility flow.
- **Risks:** Very old `PO-Revision-Date` (2013) vs POT 2026; multiple untranslated/fuzzy entries (e.g., “Toggle Screen Reader On and Off”, shortcut category names).
- **Study notes:** Check placeholder fidelity and punctuation consistency in multi-item activation/deactivation prompts; prioritize fuzzy entries affecting visible shortcut/category labels.

## `sources/desktop/plasma-desktop/po/bs/kcm_access.po`
- **Purpose:** Bosnian translations for Accessibility KCM (`kcm_access`) covering keyboard filters, bell, zoom/magnifier, invert, screen reader, mouse navigation, colorblindness correction, shake pointer.
- **Important symbols/config:** Extensive `.kcfg` labels (`kcmaccessibility*.kcfg`) and QML UI strings (`ui/*.qml`), including units/plurals (`ms`, `min`, `%1`).
- **Dependencies:** KWin effects, Orca integration (`gsettings`, `orca --setup`), notifications KCM linkouts, Wayland-only zoom gesture note.
- **Integration role:** Localized settings UI for Plasma System Settings accessibility modules and related effects.
- **Risks:** Large untranslated surface and many fuzzy carryovers; old translations can mismatch newer feature semantics (e.g., modern wording, new categories).
- **Study notes:** Validate plural forms/usages for Bosnian in spinbox suffixes and ensure accessibility-context strings (`@info`, `@option`, `@action`) are complete.

## `sources/desktop/plasma-desktop/po/bs/kcm_baloofile.po`
- **Purpose:** Localization for File Search (Baloo) KCM: indexing enablement, scope, locations, status, and index-data deletion warnings.
- **Important symbols/config:** `ui/main.qml` actions (`Pause/Resume Indexer`, include/exclude folders), status labels (`Indexed/Not indexed`), warning about deleting index data.
- **Dependencies:** Baloo indexer state/progress, KRunner/launcher integration messaging.
- **Integration role:** Provides translated UX for controlling system-wide desktop search indexing behavior.
- **Risks:** Almost all new strings untranslated; users likely see English for core controls.
- **Study notes:** High-priority for user-critical warnings and destructive action text (“Delete Index Data”).

## `sources/desktop/plasma-desktop/po/bs/kcm_desktoppaths.po`
- **Purpose:** Translations for Desktop Paths KCM (standard user folders: Desktop/Documents/Downloads/Videos/etc.).
- **Important symbols/config:** `ui/main.qml` labels and tooltips for XDG-like folders; `UrlRequester.qml` action text.
- **Dependencies:** Folder path configuration plumbing in Plasma/KIO.
- **Integration role:** Localized path-management UI in System Settings.
- **Risks:** Many fuzzy entries; terminology drift (older “path” phrasing vs current “folder” phrasing).
- **Study notes:** Ensure consistent Bosnian naming for media folders and accessibility tooltip clarity.

## `sources/desktop/plasma-desktop/po/bs/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount KCM, including per-device overrides.
- **Important symbols/config:** UI help text (`DeviceAutomounterKCM.ui`), model labels (`On Login`, `On Attach`, device groups), tooltip/status explanations.
- **Dependencies:** Device model backend (`DeviceModel.cpp`), remembered-device logic.
- **Integration role:** Controls automount policy and presents device-level state in translated form.
- **Risks:** Fuzzy text around “unknown/removable media” policy can invert meaning if mistranslated.
- **Study notes:** Re-verify negation-sensitive strings (“When this is not checked...”) and group labels for clarity.

## `sources/desktop/plasma-desktop/po/bs/kcm_kded.po`
- **Purpose:** Localization for Background Services (`kded6`) manager KCM.
- **Important symbols/config:** Service start/stop failures, filter categories (`All/Running/Not Running`), startup toggle tooltips.
- **Dependencies:** `kcmkded.cpp`, `ui/main.qml`, runtime communication with `kded6`.
- **Integration role:** Translated control plane for enabling/disabling and starting/stopping KDE services.
- **Risks:** Newer operational messages (restart side effects, manager missing) mostly untranslated.
- **Study notes:** Pay attention to error string quality; these are troubleshooting-critical.

## `sources/desktop/plasma-desktop/po/bs/kcm_keyboard.po`
- **Purpose:** Keyboard KCM localization: layouts, switching, repeat behavior, key bindings, preview app.
- **Important symbols/config:** `bindings.cpp`, `keyboardmodel.cpp`, `ui/*.qml`, switching policy options, shortcut labels, repeat timing/rate units.
- **Dependencies:** XKB layout/options model, shortcut subsystem, preview app (`tastenbrett`).
- **Integration role:** Major user-facing localization for keyboard configuration workflows.
- **Risks:** Mixed old/new translations, many fuzzy/untranslated accessibility labels; could degrade usability in dense settings pages.
- **Study notes:** Validate technical terms (layout/variant/model) consistency and shortcut-related wording precision.

## `sources/desktop/plasma-desktop/po/bs/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings (position, history mode, plugin config entrypoint).
- **Important symbols/config:** `ui/main.qml` history modes (`Disabled`, suggestions, auto-complete), per-activity clear history entries.
- **Dependencies:** KRunner history storage, activities support.
- **Integration role:** Small but central localization for launcher/search behavior tuning.
- **Risks:** Mostly untranslated current strings.
- **Study notes:** Ensure activity-scoped history deletion labels are clear and unambiguous.

## `sources/desktop/plasma-desktop/po/bs/kcm_plasmasearch.po`
- **Purpose:** Translations for Plasma Search plugin management and plugin installer/uninstaller flows.
- **Important symbols/config:** Favorites/Available plugin labels, install confirmation dialogs, script risk warnings, PackageKit/Zypper errors.
- **Dependencies:** `plasmasearch` UI, plugin installer jobs (`AbstractJob`, `PackageKitJob`, script dialogs).
- **Integration role:** Localizes both routine plugin toggling and high-risk install-security messaging.
- **Risks:** Security-related warnings currently untranslated; high impact.
- **Study notes:** Prioritize confirmation/risk dialogs and failure messages before cosmetic UI strings.

## `sources/desktop/plasma-desktop/po/bs/kcm_smserver.po`
- **Purpose:** Session management KCM localization (logout confirmation, restore mode, firmware/UEFI restart flag).
- **Important symbols/config:** `smserversettings.kcfg` entries and `ui/main.qml` group labels and explanatory text.
- **Dependencies:** Session restore subsystem, firmware restart request support.
- **Integration role:** Translated controls for login/session behavior and reboot-to-firmware options.
- **Risks:** New firmware messages untranslated; could confuse critical reboot behavior.
- **Study notes:** Carefully preserve technical distinction between UEFI settings vs generic firmware setup screen.

## `sources/desktop/plasma-desktop/po/bs/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device actions editor (predicate-based auto-actions for devices).
- **Important symbols/config:** `ActionEditor` UI labels, predicate types (`Property Match`, conjunction/disjunction, interface match), command expansion tokens (`%f`, `%d`, `%i`).
- **Dependencies:** Solid device condition parsing and action desktop-file generation tooling.
- **Integration role:** Enables localized authoring/editing of device-triggered actions.
- **Risks:** Complex technical strings; mistranslation can mislead users configuring predicates and command templates.
- **Study notes:** Keep token semantics exact and verify terminology around logical predicates.

## `sources/desktop/plasma-desktop/po/bs/kcm_splashscreen.po`
- **Purpose:** Splash screen KCM localization (theme selection, preview, deletion constraints).
- **Important symbols/config:** `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml` action/tooltip strings.
- **Dependencies:** Splash theme management and preview runtime.
- **Integration role:** Translates theme management UI and safety constraints (cannot delete active/system themes).
- **Risks:** Most modern strings untranslated.
- **Study notes:** Prioritize deletion-prevention messages to avoid destructive misunderstandings.

## `sources/desktop/plasma-desktop/po/bs/kcm_touchpad.po`
- **Purpose:** Touchpad KCM localization for Wayland/X11 backends, gestures, click/tap/scroll behavior, speed/acceleration.
- **Important symbols/config:** Backend error strings (`kwin_wayland`, `xlib`), `ui/main.qml` control labels, contextual help text.
- **Dependencies:** Backend selection logic, per-device capability detection, runtime hotplug handling.
- **Integration role:** Localized configuration UX for touchpad input behavior.
- **Risks:** Many untranslated strings in critical controls; backend error clarity may be poor.
- **Study notes:** Verify consistency with mouse KCM terminology (speed/acceleration/scrolldirection) to reduce user confusion.

## `sources/desktop/plasma-desktop/po/bs/kcm_workspace.po`
- **Purpose:** Localization for general workspace behavior (single/double click mode, scrolling, drag/drop, tablet mode, Plasma tooltips/OSD, middle-click paste).
- **Important symbols/config:** `ui/main.qml` grouped settings; `workspaceoptions_*.kcfg` keys across KDE globals, KWin, Plasma.
- **Dependencies:** Plasma shell, KWin input settings, global UI behavior configs.
- **Integration role:** Cross-cutting translated settings for core desktop interaction patterns.
- **Risks:** New strings largely untranslated; restart-required message for middle-click paste is user-critical.
- **Study notes:** Check sentence-fragment translations that are split across labels/options.

## `sources/desktop/plasma-desktop/po/bs/kcmkclock.po`
- **Purpose:** Date & Time KCM localization (manual time/date, automatic time, timezone).
- **Important symbols/config:** `dateandtime.ui`, `dtime.cpp`, `main.cpp` error paths for NTP/time/timezone changes.
- **Dependencies:** System time services/polkit path for privileged changes.
- **Integration role:** Localized administrative UI and error feedback for clock settings.
- **Risks:** Several new failure messages untranslated; can impair troubleshooting.
- **Study notes:** Preserve admin/root implications in explanatory text; verify NTP-related wording modernity.

## `sources/desktop/plasma-desktop/po/bs/kcmmouse.po`
- **Purpose:** Mouse KCM localization including per-device settings and extra-button bindings.
- **Important symbols/config:** Backend init/load/save error strings, `ui/main.qml`, `ui/bindings.qml` for extra mouse button key mapping.
- **Dependencies:** KWin Wayland backend and pointer-device management.
- **Integration role:** Translated controls for pointing devices and advanced bindings.
- **Risks:** Current UI mostly untranslated; accessibility/tooltips for binding flow are important.
- **Study notes:** Align wording with touchpad KCM for shared concepts (speed, acceleration, scrolling).

## `sources/desktop/plasma-desktop/po/bs/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB connection setup and save/connect flow).
- **Important symbols/config:** `knetattach.cpp` protocol-specific guidance, wizard page labels (`knetattach.ui`), connect error text.
- **Dependencies:** KIO network protocols and bookmark/remote folder integration.
- **Integration role:** Translates guided remote-folder creation UX.
- **Risks:** Older but fairly complete; less untranslated modern churn than other files.
- **Study notes:** Validate protocol terms and ensure consistency of “folder/path/server/port” phrasing.

## `sources/desktop/plasma-desktop/po/bs/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet configuration and context actions.
- **Important symbols/config:** Config pages (`Location/Icons/Filter`), sorting/arrangement/view mode, preview plugins dialog, context menu actions (`Refresh`, `Empty Trash`, `Properties`).
- **Dependencies:** QML package UI, folder model/viewproperties menu backend.
- **Integration role:** Core desktop icon/folder-view behavior localization.
- **Risks:** Significant untranslated modern strings including warnings and contextual actions.
- **Study notes:** High-value areas: sorting/view labels, destructive actions, and empty/error status messages.

## `sources/desktop/plasma-desktop/po/bs/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker application launcher variant (favorites, categories, search behavior, appearance options).
- **Important symbols/config:** `ConfigGeneral.qml`, dashboard/menu representations, “New!” app badge text, category toggles (recent/often used).
- **Dependencies:** Plasma launcher model, activities context, KRunner/search integration.
- **Integration role:** Translated launcher UX and configuration.
- **Risks:** Mixed state: legacy strings translated, many new configuration/accessibility strings untranslated.
- **Study notes:** Ensure consistency with Kickoff launcher terminology for shared concepts.

## `sources/desktop/plasma-desktop/po/bs/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher (sidebar tabs, favorites/apps views, search, power/session actions, layout options).
- **Important symbols/config:** `ConfigGeneral.qml`, `Header/Footer/LeaveButtons`, grid/list delegates with “New!” badge and accessibility text.
- **Dependencies:** Plasma shell launcher framework, search plugins, session/power action providers.
- **Integration role:** Main start-menu experience localization.
- **Risks:** Many modern strings untranslated, especially accessibility/help texts and configuration details.
- **Study notes:** Prioritize high-frequency UI text (tabs, buttons, search status) and power/session labels for immediate UX impact.

