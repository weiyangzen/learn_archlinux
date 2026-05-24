# Research: sources/desktop/plasma-desktop/po/sr@latin/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012296-2940cf18ca84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/sr@latin/kaccess.po`
- **Purpose:** Serbian Latin localization for `kaccess` (keyboard accessibility daemon/tool prompts and notifications).
- **Important symbols/config:** AccessX feature strings (Slow/Bounce/Sticky/Mouse keys), modifier/toggle key state announcements, gesture-confirmation dialog text, `%1..%4` argument-heavy activation/deactivation prompts, plural forms (`nplurals=4`).
- **Dependencies:** `kaccess.cpp`, `main.cpp`; KDE i18n context markers (`kde-format`, `msgctxt`, KDE-specific grammar extensions like `|/|` forms).
- **Integration role:** User-facing text for runtime accessibility toggles and warning flows in Plasma session.
- **Risks:** Very old PO revision (2016) vs POT 2026; potential stale phrasing; presence of fuzzy markers; complex grammar substitutions increase breakage risk if placeholders change.
- **Study notes:** Validate all `%` placeholders and grammatical transforms against current `kaccess.cpp` branches for multi-feature confirmation dialogs.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_access.po`
- **Purpose:** Localization for Accessibility KCM (QML + KConfig labels for keyboard/mouse/screen-reader/zoom/bell/invert/shake/colorblindness settings).
- **Important symbols/config:** Many `kcfg` labels (`kcmaccessibility*.kcfg`), large QML surface (`ui/*.qml`), Wayland-specific zoom hint, Orca integration errors.
- **Dependencies:** `kcmaccess.cpp`, many `*.kcfg`, QML pages, KWin shortcut/action names.
- **Integration role:** Drives translated Settings UI for broad accessibility stack.
- **Risks:** Large number of untranslated empty `msgstr` entries and fuzzy entries; mixed old/new terminology; high chance of incomplete UI in Serbian.
- **Study notes:** Prioritize auditing untranslated QML labels and short units (`ms`, `min`, `px`) to avoid mixed-language UX.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (activity create/edit/delete, permissions while active).
- **Important symbols/config:** `ActivityEditor.qml`, `main.qml`, dynamic `%1` activity-name prompts.
- **Dependencies:** `activityconfig.cpp`, activity manager UI QML.
- **Integration role:** User-visible activity lifecycle management in System Settings.
- **Risks:** Old translation date and fuzzy entries; potential mismatch with current activity terminology.
- **Study notes:** Check deletion confirmation wording and action button consistency with current HIG wording.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_baloofile.po`
- **Purpose:** Localization for Baloo File Search KCM.
- **Important symbols/config:** Indexer pause/resume, data-scope radios (none/names/contents), include/exclude folder actions, index deletion warning with `%1` freed space.
- **Dependencies:** `ui/main.qml` for Baloo settings.
- **Integration role:** Controls desktop search behavior and metadata indexing UX.
- **Risks:** Many empty translations; high-impact warnings may display in English; terminology drift (“index data”, “hidden files”).
- **Study notes:** Verify safety-critical warning strings and status labels (`Indexed`/`Not indexed`) first.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user folder path settings.
- **Important symbols/config:** Labels/tooltips for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects; URL chooser action.
- **Dependencies:** `ui/main.qml`, `ui/UrlRequester.qml`.
- **Integration role:** Localized explanations for XDG-style path defaults in Settings.
- **Risks:** Mostly untranslated; tooltip clarity loss in Serbian userspace.
- **Study notes:** Ensure folder names align with localized filesystem conventions used by distro defaults.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount policy KCM.
- **Important symbols/config:** Per-device overrides (`On Login`, `On Attach`), remembered/unknown media policy, “Forget Device”, device groups (`All/Attached/Disconnected`).
- **Dependencies:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`.
- **Integration role:** User control of Solid/UDisks automount behavior.
- **Risks:** Fuzzy rewrites around key policy semantics can invert meaning if mistranslated.
- **Study notes:** Re-check negative/positive policy sentence polarity for unknown/rememebered devices.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_kded.po`
- **Purpose:** Localization for background services manager KCM (`kded6` services).
- **Important symbols/config:** Start/stop failure messages, service state filters (All/Running/Not Running), startup autoload toggles.
- **Dependencies:** `kcmkded.cpp`, `ui/main.qml`, interaction with `kded6`.
- **Integration role:** Service lifecycle management and diagnostics in Settings.
- **Risks:** Newer error strings appear untranslated; typo in source-like string (“saved changed”) may propagate.
- **Study notes:** Track runtime notifications after restart flow; confirm action labels remain unambiguous.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_keyboard.po`
- **Purpose:** Localization for keyboard hardware/layout/repeat/switching KCM and preview tool.
- **Important symbols/config:** Global shortcuts (`Switch to Next/Last-Used`), layout dialogs, switching policy, spare layouts, XKB option groups, NumLock startup behavior.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `ui/*.qml`, `tastenbrett`.
- **Integration role:** Central keyboard setup UX in Plasma.
- **Risks:** Many fuzzy/empty entries in newly modernized QML; complex accessibility strings and units can degrade usability.
- **Study notes:** Validate shortcut-related labels and policy options (`window/application/global`) for consistency with backend behavior.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings KCM.
- **Important symbols/config:** Position (Top/Center), history modes (Disabled/Suggestions/Auto-complete), per-activity history clear actions, plugin configuration launcher.
- **Dependencies:** `ui/main.qml`.
- **Integration role:** Fine-grained runner UX preferences exposed in Settings.
- **Risks:** Untranslated core controls; could confuse users about privacy/history behavior.
- **Study notes:** Prioritize history-mode terminology to avoid ambiguity between suggestions vs completion.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma search plugin management (favorites/available plugins + installer flows).
- **Important symbols/config:** KRunner config/open actions, plugin install/uninstall confirmations, script risk warnings, PackageKit/Zypper error messages.
- **Dependencies:** `plasmasearch` KCM UI, `plugininstaller/*.cpp/h`.
- **Integration role:** Controls search providers and external plugin lifecycle with security prompts.
- **Risks:** Security-critical dialogs mostly untranslated; user may accept risky scripts without localized warning comprehension.
- **Study notes:** Audit all confirmation-dialog strings first (`Accept Risk`, `View Script`, missing uninstall script warnings).

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, restore mode, firmware reboot option).
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), firmware-entry messages, ignored-app identifiers.
- **Dependencies:** QML UI + session manager backend.
- **Integration role:** Governs restore/autostart behavior and leave workflow.
- **Risks:** New firmware/UEFI strings untranslated; mixed legacy and new wording can mislead.
- **Study notes:** Check distinction between “on last logout” and “manually saved session” since it changes restore semantics.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor KCM.
- **Important symbols/config:** Predicate editor terms (property match, conjunction/disjunction, interface match), command expansion tokens `%f/%d/%i`, action CRUD labels.
- **Dependencies:** `ActionEditor.*`, `SolidActions.*`, `PredicateItem.cpp`, UI forms.
- **Integration role:** User-defined automations triggered by device properties.
- **Risks:** Technical strings must be precise; mistranslation can cause misconfigured or unsafe actions.
- **Study notes:** Verify expansion-token descriptions and predicate operator wording against actual parser behavior.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme KCM.
- **Important symbols/config:** “None” theme behavior, preview failure, download/remove actions, deletion restrictions.
- **Dependencies:** `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- **Integration role:** Startup visual theme management.
- **Risks:** Many new management strings untranslated; removal constraints may be unclear.
- **Study notes:** Ensure “cannot delete active/system-installed” messages are localized to reduce accidental support issues.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_touchpad.po`
- **Purpose:** Localization for touchpad KCM (Wayland/X11 backends and rich gesture/click/scroll config).
- **Important symbols/config:** Backend error states, device connect/disconnect handling, tap/drag/two-finger/edge scroll/rmb/mmb mappings, acceleration and speed controls.
- **Dependencies:** `backends/kwin_wayland`, `backends/x11`, `kcm.cpp`, `ui/main.qml`.
- **Integration role:** Input-device behavior tuning for laptops/external touchpads.
- **Risks:** Safety/ergonomics hints untranslated; terminology drift from “touchpad” to “pointer device” partially mixed.
- **Study notes:** Audit mode explanations (natural scroll, middle-click emulation latency impact) for high user-impact clarity.

## `sources/desktop/plasma-desktop/po/sr@latin/kcm_workspace.po`
- **Purpose:** Localization for global workspace interaction options (clicking, scrolling, tablet mode, OSD/tooltips).
- **Important symbols/config:** Multiple KConfig sources (`kdeglobals`, `kwinsettings`, `plasmasettings`), middle-click paste restart notice, DnD behavior policy.
- **Dependencies:** `ui/main.qml`, `workspaceoptions_*.kcfg`.
- **Integration role:** Cross-component behavioral defaults across Plasma and KWin.
- **Risks:** Untranslated policy text can hide system-wide impact; some settings only partially honored by apps.
- **Study notes:** Validate wording for settings requiring restart and settings with partial app compliance.

## `sources/desktop/plasma-desktop/po/sr@latin/kcmkclock.po`
- **Purpose:** Localization for date/time/timezone KCM.
- **Important symbols/config:** Auto date/time checkbox, date picker guidance, timezone tab, backend errors for NTP/time/timezone changes.
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`.
- **Integration role:** System clock and timezone management UX.
- **Risks:** Core strings mostly translated but very old; newer backend error contexts may diverge.
- **Study notes:** Re-verify privilege-sensitive and failure strings since they affect admin troubleshooting.

## `sources/desktop/plasma-desktop/po/sr@latin/kcmmouse.po`
- **Purpose:** Localization for mouse/pointer KCM and extra button bindings.
- **Important symbols/config:** Backend selection/load/save errors, device enable/swap/middle emulation, pointer/scroll speed, acceleration, middle-button scrolling mode, extra-button binding workflow.
- **Dependencies:** Wayland backend, `kcm.cpp`, `ui/main.qml`, `ui/bindings.qml`.
- **Integration role:** General pointer device behavior and advanced button mapping in Settings.
- **Risks:** Many fresh strings untranslated; accessibility/help tooltips may remain English.
- **Study notes:** Check terminology parity with touchpad KCM to avoid inconsistent “pointer speed/scroll speed” vocabulary.

## `sources/desktop/plasma-desktop/po/sr@latin/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB attachments).
- **Important symbols/config:** Protocol-specific guidance text, connect/save actions, server/folder/user/port/protocol fields, optional encryption and desktop icon creation.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`.
- **Integration role:** Guided remote-folder mount/bookmark flow in KDE file stack.
- **Risks:** Old but relatively complete translation; protocol naming may be dated.
- **Study notes:** Confirm error text for failed connections remains actionable with current KIO backends.

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet configuration and context menus.
- **Important symbols/config:** Config pages (Location/Icons/Filter), sort/arrangement modes, preview plugins, desktop folder/custom location modes, trash actions, folder model context actions.
- **Dependencies:** `package/contents/ui/*.qml`, `plugins/folder/*.cpp`.
- **Integration role:** Core desktop icon/folder behavior and desktop context interactions.
- **Risks:** Large surface with many fuzzy entries; context-menu action wording must stay precise.
- **Study notes:** Validate action semantics around trash (`Move to Trash`, `Restore`, `Remove Trash Icon`) and link target warnings.

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for “Application Menu” (`kicker`) applet.
- **Important symbols/config:** Favorites actions, activity scoping, config options for category visibility/search behavior/layout appearance, “new app” badge labels.
- **Dependencies:** QML (`ConfigGeneral`, menu representations), `code/tools.js`.
- **Integration role:** User-facing launcher variant in Plasma panel.
- **Risks:** Mixed translated/untranslated strings; fuzzy entries around case and phrasing; accessibility labels may degrade.
- **Study notes:** Check consistency of category labels (`recent/often used`) with kickoff and KRunner terminology.

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for default Kickoff launcher applet.
- **Important symbols/config:** Icon/text label config, sidebar positioning, favorites/apps grid/list modes, power/session button selection, search plugin configuration, “new app” badges.
- **Dependencies:** QML (`ConfigGeneral`, `Header/Footer`, delegates), `code/tools.js`.
- **Integration role:** Primary start menu UX in many Plasma setups.
- **Risks:** Several new accessibility/help strings untranslated; risk of partial bilingual UI.
- **Study notes:** Audit icon-menu actions (`reset/remove`) and label behavior constraints on vertical panels.

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet.
- **Important symbols/config:** IM list orientation, custom font selection, panel icon scaling modes, IM control context actions (configure/reload/exit).
- **Dependencies:** `qml/*.qml`.
- **Integration role:** Frontend for IM framework status/actions in panel.
- **Risks:** Mostly small module; untranslated options can still affect discoverability.
- **Study notes:** Verify “Scale with Panel height/width” wording for clarity in horizontal vs vertical panels.

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Window outline toggles, layout mode, text display options, current-desktop selection behavior, context menu actions for desktops/activities.
- **Dependencies:** `qml/configGeneral.qml`, `qml/main.qml`.
- **Integration role:** Workspace navigation widget.
- **Risks:** Fuzzy entries and old revision date; activity vs virtual-desktop phrasing must stay distinct.
- **Study notes:** Re-check context labels where behavior differs by mode (activity pager vs desktop pager).

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for panel button that opens Activity Manager.
- **Important symbols/config:** Appearance config (current/generic icon, optional title), tooltip showing current activity.
- **Dependencies:** `qml/ConfigAppearance.qml`, `qml/main.qml`.
- **Integration role:** Lightweight activity switch/entry point applet.
- **Risks:** Very old translation base; new contextual labels may remain untranslated.
- **Study notes:** Validate tooltip phrasing and menu action naming for consistency with pager/kicker activity wording.

## `sources/desktop/plasma-desktop/po/sr@latin/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for “Show Desktop / Minimize All” applet.
- **Important symbols/config:** Toggle actions (`Minimize All Windows` / `Restore Windows`), “Peek at Desktop” mode and explanatory subtitles, accessibility indicator label.
- **Dependencies:** `main.qml`, `MinimizeAllController.qml`, `PeekController.qml`.
- **Integration role:** Quick workspace-clearing control in panel.
- **Risks:** New accessibility strings may be untranslated; action distinctions (peek vs minimize) must remain clear.
- **Study notes:** Ensure Serbian phrasing clearly separates temporary peek behavior from full minimize/restore state.

