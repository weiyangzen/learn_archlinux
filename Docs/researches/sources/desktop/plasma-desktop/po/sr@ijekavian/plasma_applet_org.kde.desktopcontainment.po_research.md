# Research: sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012290-9308c289b82e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kaccess.po`
- **Purpose:** Serbian (Ijekavian) localization for the `kaccess` accessibility daemon/tool (AccessX keyboard features, gesture confirmations, modifier/locking key notifications).
- **Important symbols/config:** AccessX feature labels (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), activation/deactivation confirmation templates with `%1..%4`, shortcut category (`Accessibility`), and lock-key state notifications.
- **Dependencies/integration:** Tied to strings in `kaccess.cpp`/`main.cpp`; includes KDE i18n metadata (`kde-format`, `X-Text-Markup: kde4`, Serbian plural rule with 4 forms).
- **Risks:** `PO-Revision-Date` (2016) is much older than `POT-Creation-Date` (2026); several entries are fuzzy/legacy, so runtime UI may show English fallbacks or outdated wording.
- **Study notes:** Contains advanced Serbian grammar transforms (`|/|`, `$[аку ...]`) that are important for correct inflection in parameterized dialogs.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_access.po`
- **Purpose:** Localization for the Accessibility KCM (System Settings module), especially modern QML UI for keyboard, bell, screen reader, zoom/magnifier, color correction, shake pointer, and invert.
- **Important symbols/config:** Many `.kcfg` entry labels (e.g., `StickyKeys`, `VisibleBell`, `Zoom`, `ShakeCursorMagnification`) and QML contexts (`@option:check`, `@label:spinbox`, Wayland-only zoom gesture hint).
- **Dependencies/integration:** Maps to `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, and `ui/*.qml`; bridges KWin effects and Orca setup/`gsettings`.
- **Risks:** Large amount of untranslated empty `msgstr` and fuzzy entries; very high chance of mixed Serbian/English UX in this module.
- **Study notes:** Good file to audit translation coverage for newly added accessibility features introduced post-2017.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (activity creation/edit/delete and behavior toggles).
- **Important symbols/config:** Activity editor window titles, toggles for tracking usage, screen-off/sleep allowance, switching shortcut label.
- **Dependencies/integration:** Connected to `activityconfig.cpp` and `ui/ActivityEditor.qml`/`ui/main.qml`.
- **Risks:** Old revision (2016) with fuzzy and empty strings from newer UI; possible fallback to English in key dialogs.
- **Study notes:** Tracks terminology change from older “Activity switching” wording to current “Activity Manager”.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_baloofile.po`
- **Purpose:** Localization for File Search/Baloo indexing settings KCM.
- **Important symbols/config:** Indexer control actions (`Pause/Resume Indexer`, `Delete Index Data`), indexing scope (`Nothing`, `File names only`, `File names and contents`), include/exclude folder dialogs.
- **Dependencies/integration:** Used by QML UI and Baloo indexer control/status; affects KRunner, launchers, and metadata exposure in KDE apps.
- **Risks:** Many new strings untranslated; warning/decision prompts may appear in English.
- **Study notes:** Important user-impact text around deleting index data and performance tradeoffs should be prioritized for translation QA.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user folders path configuration (Desktop, Documents, Downloads, etc.).
- **Important symbols/config:** Labels/tooltips for XDG-like directories and “Choose new location”.
- **Dependencies/integration:** QML-driven KCM, likely writes directory mappings used across file dialogs and apps.
- **Risks:** Nearly all modern strings empty; module likely displays mostly English.
- **Study notes:** Terminology consistency with `xdg-user-dirs` concepts is important for Serbian locale usability.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount policy KCM.
- **Important symbols/config:** Per-device overrides (`On Login`, `On Attach`), remembered/unknown device policy, device groups (`Attached/Disconnected`), “Forget Device”.
- **Dependencies/integration:** Mix of `.ui` form and C++ model strings (`DeviceModel.cpp`), integrates with Solid/hardware device stack.
- **Risks:** Fuzzy rewrites around “unknown devices” logic could invert meaning if mistranslated; must verify semantics carefully.
- **Study notes:** Good candidate for behavioral regression checks because policy text is subtle and security-relevant.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_kded.po`
- **Purpose:** Localization for background services manager KCM (`kded6`) controls.
- **Important symbols/config:** Service start/stop failure messages, running filters, startup/load-on-demand sections, auto-load toggle text.
- **Dependencies/integration:** `kcmkded.cpp` and QML UI; directly reflects service-manager state.
- **Risks:** Notable typo in source msgid (`saved changed`) indicates upstream string issue; untranslated new strings reduce diagnostics clarity.
- **Study notes:** Error-path messages are operationally important; prioritize translation completeness for troubleshooting.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_keyboard.po`
- **Purpose:** Localization for keyboard model/layout/repeat/switching KCM and preview utility.
- **Important symbols/config:** Layout switch actions, layout dialog, key repeat controls, NumLock startup behavior, switching policies, legacy shortcuts, OSD behavior.
- **Dependencies/integration:** C++ (`bindings.cpp`, `keyboardmodel.cpp`), QML pages (`main.qml`, `Switching.qml`), and keyboard preview app (`tastenbrett`).
- **Risks:** Many fuzzy/empty entries in redesigned UI; mixed-language controls likely.
- **Study notes:** Complex domain with XKB/X11/Wayland nuances; verify translated labels preserve technical distinctions (global/app/window scope, legacy vs modern shortcuts).

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings (position, history mode, plugin configuration entry point).
- **Important symbols/config:** History modes (`Disabled`, `Enable suggestions`, `Enable auto-complete`), per-activity clear-history menu.
- **Dependencies/integration:** QML UI and KRunner history subsystem.
- **Risks:** Sparse untranslated strings in core controls; user-facing privacy/history actions may be unclear in Serbian.
- **Study notes:** Compare terminology with `kcm_plasmasearch.po` to keep search-related wording consistent.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma search plugin management and KRunner plugin install/uninstall flows.
- **Important symbols/config:** Favorite/available plugin sections, “Configure KRunner”, “Get New Plugins”, and extensive installer risk/confirmation dialogs.
- **Dependencies/integration:** KCM QML plus `plugininstaller/*` C++ jobs (PackageKit/script/zypper paths).
- **Risks:** Security-critical warnings (script risk, missing uninstall scripts, binary package trust) are untranslated; this is a high-priority gap.
- **Study notes:** Treat installer warning strings as safety-critical localization.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_smserver.po`
- **Purpose:** Localization for session management and login restore behavior KCM.
- **Important symbols/config:** Logout confirmation, restore mode (`last logout`, `manually saved`, `empty session`), ignored apps list syntax hints, firmware/UEFI restart toggles.
- **Dependencies/integration:** `.kcfg` plus QML UI; interacts with session manager and firmware restart request path.
- **Risks:** New firmware-related strings untranslated; could confuse high-impact reboot behavior.
- **Study notes:** Distinguish “session restore” concept from general startup/autostart wording.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device actions editor (rules + command execution on device match).
- **Important symbols/config:** Predicate model terms (`Property Match`, `Content Conjunction/Disjunction`, `Device Interface Match`), command placeholders (`%f`, `%d`, `%i`), action add/edit/remove UI.
- **Dependencies/integration:** Qt Widgets `.ui` + C++ (`ActionEditor`, `PredicateItem`, `SolidActions`); integrates with Solid hardware event system.
- **Risks:** Command/predicate text must remain precise; mistranslation can cause wrong rule authoring.
- **Study notes:** One of the better-populated files; includes rich translator explanations and domain-specific phrasing.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_splashscreen.po`
- **Purpose:** Localization for splash-screen theme selection KCM.
- **Important symbols/config:** Built-in “None” theme, preview/remove/get-new actions, deletion constraints (active/system-installed themes).
- **Dependencies/integration:** `kcm.cpp`, `.kcfg`, and QML list/actions.
- **Risks:** Old translation age (2015) with many untranslated modern strings.
- **Study notes:** Short module; low volume makes it a quick win for full localization coverage.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_touchpad.po`
- **Purpose:** Localization for touchpad configuration across Wayland/X11 backends.
- **Important symbols/config:** Backend/device errors, general enable/disable behavior, pointer/scroll speed, acceleration, tapping and multi-finger click mapping, natural scrolling.
- **Dependencies/integration:** Backend C++ (`kwin_wayland`, `xlibbackend`), KCM C++, and extensive QML UI.
- **Risks:** Safety/usability-sensitive options are partly untranslated; users may misconfigure input behavior.
- **Study notes:** Many legacy strings retained as obsolete entries; helps trace migration from older Synaptics-era UI to current libinput-style options.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcm_workspace.po`
- **Purpose:** Localization for global workspace interaction behavior (clicking, scrolling, OSD/tooltips, tablet mode, middle-click paste).
- **Important symbols/config:** Drag-and-drop policy text with modifier hints, single vs double click behavior, smooth scrolling, tablet mode auto/always/never.
- **Dependencies/integration:** QML UI with multiple `.kcfg` targets (`kdeglobals`, `kwin`, `plasma` settings groups).
- **Risks:** Many strings currently untranslated; this module controls fundamental interaction semantics, so clarity matters.
- **Study notes:** Good example of cross-component settings KCM (Plasma + KWin + global KDE config).

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcmkclock.po`
- **Purpose:** Localization for date/time/timezone settings KCM.
- **Important symbols/config:** Manual date/time editing help text, NTP auto-setting toggle, error messages for setting time/timezone/NTP.
- **Dependencies/integration:** Qt Widgets (`dateandtime.ui`), C++ (`dtime.cpp`, `main.cpp`), and system privilege/polkit operations.
- **Risks:** Module has old but relatively complete translations for legacy UI; newer strings may still lag.
- **Study notes:** Privilege-sensitive messaging is present and should stay explicit for non-root users.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/kcmmouse.po`
- **Purpose:** Localization for mouse/pointer device KCM (modern QML + backend error handling).
- **Important symbols/config:** Device enablement, handedness swap, middle-click emulation via simultaneous buttons, pointer acceleration/speed, scrolling options, extra button bindings.
- **Dependencies/integration:** Wayland backend C++, KCM C++, QML UI including extra-button key binding workflow.
- **Risks:** Numerous empty translations in new UI paths; essential device controls may display in English.
- **Study notes:** Closely parallels `kcm_touchpad.po`; shared terminology should be harmonized.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/knetattach.po`
- **Purpose:** Localization for “Network Folder Wizard” (`knetattach`) to create remote folder shortcuts (WebDAV, SSH/FISH, FTP, SMB).
- **Important symbols/config:** Wizard flow labels, server/port/folder/user/protocol fields, optional icon creation and encryption checkbox, save-and-connect actions.
- **Dependencies/integration:** Qt Widgets wizard (`knetattach.ui`) and `knetattach.cpp`; integrates with KDE remote URL handling/bookmarks.
- **Risks:** Mostly translated, but older terminology and protocol wording may be dated.
- **Study notes:** Includes strong instructional copy per protocol type; good reference for consistent network-storage terminology.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet configuration and context menus.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), sorting/arrangement/view mode controls, preview plugin dialog, desktop context actions (refresh, empty trash, properties).
- **Dependencies/integration:** QML package UI + folder plugin C++ (`foldermodel`, `viewpropertiesmenu`, directory picker).
- **Risks:** High mix of fuzzy/new strings; desktop interaction menus may be partially untranslated.
- **Study notes:** Large surface area touching both settings UI and live desktop context actions; prioritize high-frequency menu strings first.

## `sources/desktop/plasma-desktop/po/sr@ijekavian/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for the Kicker application launcher applet.
- **Important symbols/config:** Favorites actions, activity scope actions, config options for category visibility/sorting/search behavior, dark-mode preference, “New!” badges for newly installed apps.
- **Dependencies/integration:** QML UI (`ConfigGeneral.qml`, menu/dashboard representations) and JS helpers (`code/tools.js`).
- **Risks:** Several new labels/tooltips untranslated; launcher UX may be mixed-language in commonly used paths.
- **Study notes:** Contains both configuration and runtime launcher strings; useful for checking consistency of app-discovery terminology across Plasma.

