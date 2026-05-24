# Research: sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.plasma.keyboardlayout.po

Source group: `group-012066-81c4787a9fb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ga/kaccess.po`
- **Purpose:** Irish localization for `kaccess` (AccessX runtime prompts, keyboard modifier state notifications, accessibility gesture confirmations).
- **Important symbols/config:** References to `kaccess.cpp`/`main.cpp`; shortcut category `"Accessibility"`; activation/deactivation message templates with `%1..%4`.
- **Dependencies/integration:** Tied to Plasma accessibility daemon/UI behavior, notification system, and keyboard gesture handling.
- **Risks:** One activation sentence appears semantically inconsistent in Irish (`%3` line says activate where source says deactivate); several key names kept untranslated by design (AltGraph/Meta/etc.).
- **Study notes:** High-impact file for assistive UX clarity; verify plural/placeholder agreement and action polarity.

## `sources/desktop/plasma-desktop/po/ga/kcm_access.po`
- **Purpose:** Localization for Accessibility KCM (keyboard filters, bell, mouse keys, zoom/magnifier, screen reader, color-blindness correction).
- **Important symbols/config:** Many `.kcfg` keys (e.g., `StickyKeys`, `SlowKeysDelay`, `Enabled` for screen reader), QML pages (`ActivationShortcuts.qml`, `ZoomMagnifier.qml`, etc.), pluralized `ms/min`.
- **Dependencies/integration:** Integrates KWin effects, Orca (`gsettings`, `orca --setup`), notifications KCM, and Wayland-specific zoom gesture messaging.
- **Risks:** A few strings look awkward/possibly malformed (e.g., Orca launch text concatenation; untranslated empty msgstr for “Sharpen screen content while zoomed in”).
- **Study notes:** Core for accessibility discoverability; prioritize consistency of technical terms across tabs.

## `sources/desktop/plasma-desktop/po/ga/kcm_activities.po`
- **Purpose:** Irish strings for Activities KCM (create/edit/delete activities).
- **Important symbols/config:** `activityconfig.cpp`, `ActivityEditor.qml`, `ui/main.qml`; activity deletion confirmation with `%1`.
- **Dependencies/integration:** Hooks into Activity Manager and activity metadata editing UI.
- **Risks:** Minimal coverage file; mostly straightforward UI labels.
- **Study notes:** Validate tone/consistency for destructive actions (“Delete Activity”).

## `sources/desktop/plasma-desktop/po/ga/kcm_baloofile.po`
- **Purpose:** Localization for File Search/Baloo indexing settings.
- **Important symbols/config:** `ui/main.qml` strings for index mode (`Nothing`, `File names only`, `File names and contents`), location include/exclude, index deletion warnings.
- **Dependencies/integration:** Baloo indexer state, KRunner/search launcher behavior, metadata availability in KDE apps.
- **Risks:** “Resume Indexer” translated oddly (`Innéacsóir CV`), which may confuse users.
- **Study notes:** Messaging is operationally sensitive; verify pause/resume and irreversible delete wording.

## `sources/desktop/plasma-desktop/po/ga/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user folder paths KCM.
- **Important symbols/config:** QML labels/tooltips for Desktop/Documents/Downloads/etc., including new `Projects folder`.
- **Dependencies/integration:** XDG user dirs and file dialogs default locations.
- **Risks:** `Projects folder` entries are marked fuzzy and currently reuse incorrect older strings.
- **Study notes:** Needs focused cleanup for new “Projects” terminology.

## `sources/desktop/plasma-desktop/po/ga/kcm_device_automounter.po`
- **Purpose:** Irish strings for removable device automount policy KCM.
- **Important symbols/config:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp` columns/states (`On Login`, `On Attach`, `UDI: %1`).
- **Dependencies/integration:** Solid device stack, remembered-device policy logic, login/attach automount behavior.
- **Risks:** One major `whatsThis` block remains untranslated (empty `msgstr`).
- **Study notes:** Policy explanations are long and critical; translation completeness directly affects safe device behavior.

## `sources/desktop/plasma-desktop/po/ga/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller settings and live input display.
- **Important symbols/config:** `device.cpp` controller/button enums, `ui/main.qml` mapping/status labels.
- **Dependencies/integration:** Input subsystem, controller identification (USB/Bluetooth), optional pointer/keyboard emulation.
- **Risks:** Terminology consistency for controller parts (“paddle”, “d-pad”, “stick”) may need style normalization.
- **Study notes:** Useful reference file for hardware vocabulary in Irish.

## `sources/desktop/plasma-desktop/po/ga/kcm_kded.po`
- **Purpose:** Localization for background services manager (`kded6`) KCM.
- **Important symbols/config:** `kcmkded.cpp` start/stop failure strings; `ui/main.qml` service filters and state text.
- **Dependencies/integration:** kded service control, startup/load-on-demand service lists.
- **Risks:** Error text quality is important for troubleshooting; one typo in source-ref text (`saved changed`) is mirrored contextually.
- **Study notes:** Focus on operational clarity in failure/inlinemessage strings.

## `sources/desktop/plasma-desktop/po/ga/kcm_keyboard.po`
- **Purpose:** Localization for keyboard model/layout/repeat/switching KCM and preview app.
- **Important symbols/config:** `bindings.cpp`, `tastenbrett/main.cpp`, multiple QML pages (`Switching.qml`, `LayoutDialog.qml`), plural forms for shortcuts.
- **Dependencies/integration:** XKB model/layout options, global shortcuts, OSD layout switching.
- **Risks:** Long explanatory strings may drift from technical meaning; ensure “legacy shortcuts” phrasing remains clear.
- **Study notes:** Broad, high-traffic config area; consistent terms for layout/model/variant are key.

## `sources/desktop/plasma-desktop/po/ga/kcm_keys.po`
- **Purpose:** Localization for global shortcuts management KCM.
- **Important symbols/config:** Conflict dialogs in `kcm_keys.cpp`; export/import scheme flow in `ui/main.qml`; sections (Applications/Commands/System Services/Common Actions).
- **Dependencies/integration:** Global shortcut daemon/service, per-app action models, scheme files (`*.kksrc`).
- **Risks:** Conflict-resolution prompts are complex and must preserve actor/action placeholders correctly.
- **Study notes:** Verify `%1..%5` placement in reassignment dialogs and accessibility labels.

## `sources/desktop/plasma-desktop/po/ga/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings.
- **Important symbols/config:** Position (`Top/Center`), history mode (`Disabled/Suggestions/Auto-complete`), per-activity history clearing.
- **Dependencies/integration:** KRunner UI behavior and plugin management entrypoint.
- **Risks:** Small file, low structural risk.
- **Study notes:** Ensure “history” modes are semantically distinct in Irish.

## `sources/desktop/plasma-desktop/po/ga/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing page quick appearance/behavior controls.
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` keys (`colorScheme`, `singleClick`, animation factor), main QML quick toggles.
- **Dependencies/integration:** Global theme packages, day/night auto theme switching, shared single-click behavior setting.
- **Risks:** Cross-module consistency required (single-click text repeats in workspace KCM).
- **Study notes:** Acts as high-level entrypoint; wording should be concise and directive.

## `sources/desktop/plasma-desktop/po/ga/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search/KRunner plugin management and installer flow.
- **Important symbols/config:** Favorites vs available plugins, plugin installer confirmation/error strings, install/uninstall command help.
- **Dependencies/integration:** KRunner, launcher, overview effect; PackageKit/script installers; security confirmation dialogs.
- **Risks:** Security-critical messaging (script/package trust warnings) must remain explicit and unambiguous.
- **Study notes:** Good file to audit for risk language consistency and technical correctness.

## `sources/desktop/plasma-desktop/po/ga/kcm_recentFiles.po`
- **Purpose:** Localization for activity/recent-files retention and clearing controls.
- **Important symbols/config:** `kactivitymanagerd_plugins_settings.kcfg` retention keys; forget intervals; month pluralization.
- **Dependencies/integration:** Activity Manager resource scoring/history subsystem.
- **Risks:** Slightly unnatural translation for “Do not remember”; ensure retention semantics are clear.
- **Study notes:** Time-span options are user-sensitive; verify “Forever” and purge options nuance.

## `sources/desktop/plasma-desktop/po/ga/kcm_smserver.po`
- **Purpose:** Localization for session management/logout behavior KCM.
- **Important symbols/config:** `smserversettings.kcfg` (`confirmLogout`, `loginMode`, `excludeApps`), firmware restart-entry options.
- **Dependencies/integration:** Session restore behavior, launcher “Save Session”, firmware setup reboot integration.
- **Risks:** Some UEFI/firmware strings are untranslated (`msgstr` empty), causing mixed-language UI.
- **Study notes:** Clarify X11-specific app identifier hint text for modern users.

## `sources/desktop/plasma-desktop/po/ga/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (rules + commands bound to device conditions).
- **Important symbols/config:** `ActionEditor.ui`, predicate types (`Property Match`, conjunction/disjunction), tokenized command macros `%f/%d/%i`.
- **Dependencies/integration:** Solid hardware interfaces, desktop file/action generation, predicate parsing.
- **Risks:** Highly technical strings; mistranslation can break user-authored rules comprehension.
- **Study notes:** Preserve exact macro semantics and condition logic wording.

## `sources/desktop/plasma-desktop/po/ga/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection KCM.
- **Important symbols/config:** `splashscreensettings.kcfg` (`theme`, future-use `engine`), preview/remove constraints.
- **Dependencies/integration:** Theme management and preview execution.
- **Risks:** Several tooltip strings are untranslated (empty `msgstr`), reducing polish.
- **Study notes:** Small file; easy completeness win.

## `sources/desktop/plasma-desktop/po/ga/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet KCM (display mapping, stylus, pad buttons/dials, calibration, tester).
- **Important symbols/config:** `inputsequence.cpp`, `kcmtablet.cpp`, multiple QML tabs/dialogs; many mode/action enums and `%`/`px`/position formats.
- **Dependencies/integration:** Tablet input backend, screen mapping, per-app forwarding, calibration workflow.
- **Risks:** One visible untranslated output (`"None"` in `inputsequence.cpp:216`); some strings appear awkward (“Cuir an t‑iarratas siar” for defer).
- **Study notes:** Complex device UX; verify consistency across pen/pad/button action terminology.

## `sources/desktop/plasma-desktop/po/ga/kcm_touchpad.po`
- **Purpose:** Localization for touchpad settings KCM.
- **Important symbols/config:** Backend errors (`x11`, `kwin_wayland`), general/scroll/tap/right-click behavior strings.
- **Dependencies/integration:** Input backend selection, device hotplug, per-device settings dialogs.
- **Risks:** Contains fuzzy/renamed terminology from “touch mode” to “tablet mode” in related modules; ensure alignment.
- **Study notes:** Error messaging and gesture terminology should match mouse/touchscreen KCMs.

## `sources/desktop/plasma-desktop/po/ga/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen mapping KCM.
- **Important symbols/config:** `kcmtouchscreen.cpp` automatic target and display mapping labels.
- **Dependencies/integration:** Touchscreen device selection and target display assignment.
- **Risks:** Very small file; low risk.
- **Study notes:** Keep terminology aligned with tablet/touch mode modules.

## `sources/desktop/plasma-desktop/po/ga/kcm_workspace.po`
- **Purpose:** Localization for workspace behavior options (tooltips, OSD, scrolling, click behavior, drag/drop, tablet mode).
- **Important symbols/config:** `workspaceoptions_*.kcfg` keys (`smoothScroll`, `tabletMode`, `primarySelection`, etc.), extensive `ui/main.qml`.
- **Dependencies/integration:** Plasma shell behavior, KWin input mode, global click/selection conventions.
- **Risks:** Multiple fuzzy entries around “Tablet Mode” rename; one empty translation near virtual keyboard hint.
- **Study notes:** Cross-cutting settings; terminology consistency with landing page and file manager behavior is critical.

## `sources/desktop/plasma-desktop/po/ga/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM.
- **Important symbols/config:** `dateandtime.ui`, `dtime.cpp`, privileged-operation failure strings (`NTP`, current time, timezone).
- **Dependencies/integration:** System time service/polkit-level operations.
- **Risks:** Low structural risk; ensure root/admin guidance remains precise.
- **Study notes:** Legacy HTML-rich help text should remain readable and accurate.

## `sources/desktop/plasma-desktop/po/ga/kcmmouse.po`
- **Purpose:** Localization for mouse settings KCM including extra-button bindings.
- **Important symbols/config:** Device backend errors, `ui/main.qml` pointer/scroll options, `ui/bindings.qml` binding capture flow.
- **Dependencies/integration:** KWin backend, hotplugged pointer devices, keyboard shortcut mapping for mouse buttons.
- **Risks:** Similar strings to touchpad; drift between modules can confuse users.
- **Study notes:** Keep “pointer speed/acceleration/scrolling speed” phrasing identical where behavior matches.

## `sources/desktop/plasma-desktop/po/ga/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced QtQuick rendering backend settings.
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `ForceGlCoreProfile`.
- **Dependencies/integration:** Plasma QtQuick rendering pipeline (OpenGL/Software/Vulkan, threaded/basic loop).
- **Risks:** High-impact warning text must stay strong; translator metadata contains generic placeholder names.
- **Study notes:** Niche but dangerous settings; clarity over style.

## `sources/desktop/plasma-desktop/po/ga/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** `knetattach.cpp` guidance and connect/save actions; `knetattach.ui` multi-step wizard fields.
- **Dependencies/integration:** KIO network protocols and bookmark/connection setup flow.
- **Risks:** Protocol-specific instructions are long; minor inaccuracies can break onboarding.
- **Study notes:** Verify terminology for server/port/folder/protocol consistency across KDE network UIs.

## `sources/desktop/plasma-desktop/po/ga/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector applet/app.
- **Important symbols/config:** `CategoryPage.qml` search/history/skin-tone menu, category names in `emojicategory.cpp`.
- **Dependencies/integration:** Clipboard copy feedback, recent history management, emoji variant chooser.
- **Risks:** Some strings untranslated (`Search`, “No recent emojis”); one fuzzy entry for skin-tone button format.
- **Study notes:** Needs completeness pass; ensure tone labels stay short and accessible.

## `sources/desktop/plasma-desktop/po/ga/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme.
- **Important symbols/config:** Login form placeholders, power/session actions, status messages in `Main.qml`.
- **Dependencies/integration:** SDDM greeter UI (session chooser, keyboard layout chooser, virtual keyboard toggle).
- **Risks:** Login-path strings are security/UX critical; keep concise and unmistakable.
- **Study notes:** Good candidate for consistency checks with session/power wording in kickoff/smserver.

## `sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view (desktop icons, filtering, sorting, context actions).
- **Important symbols/config:** Config pages (`Location/Icons/Filter`), folder model actions, sorting/icon size menus, warnings.
- **Dependencies/integration:** Desktop folder model, file operations (trash/paste/properties), previews plugin dialog.
- **Risks:** One/new strings appear untranslated (e.g., typing behavior group and KRunner activation).
- **Study notes:** Large UX surface; maintain alignment with Dolphin/file-management terminology.

## `sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel edit overlay and spacer controls.
- **Important symbols/config:** `ConfigOverlay.qml` actions (`Remove`, `Configure`, `Show Alternatives`), spacer width/flexible size.
- **Dependencies/integration:** Plasma panel edit mode and widget management.
- **Risks:** Small file, low risk.
- **Study notes:** Ensure consistency with desktop containment/panel editing vocabulary.

## `sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout indicator applet.
- **Important symbols/config:** Display style selector, fallback “No flag available”, link to `kcm_keyboard`.
- **Dependencies/integration:** Keyboard layout stack and tray/indicator rendering.
- **Risks:** Minimal.
- **Study notes:** Keep strings short; this UI has tight space constraints.

## `sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker launcher applet configuration and views.
- **Important symbols/config:** Favorites toggles in `tools.js`, appearance/search/category settings in `ConfigGeneral.qml`, “New!” app badge strings.
- **Dependencies/integration:** App launcher model, KRunner/search plugin integration, activity-aware favorites.
- **Risks:** Several new-badge strings untranslated/empty.
- **Study notes:** Ensure parity with Kickoff wording to avoid mixed launcher behavior language.

## `sources/desktop/plasma-desktop/po/ga/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff application launcher.
- **Important symbols/config:** Icon/label customization, sidebar behavior, favorites/app grids/lists, power/session button mode, “New!” badges.
- **Dependencies/integration:** App menu model, search plugins, user/session actions, panel orientation constraints.
- **Risks:** Some fuzzy/newly-installed phrasing still transitioning; verify badge accessibility text coherence.
- **Study notes:** High-visibility file; keep consistency with Kicker and global session/power terminology.

