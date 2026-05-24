# Research: sources/desktop/plasma-desktop/po/eu/kcm_device_automounter.po

Source group: `group-012048-7b9bee6cd792`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [kaccess.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kaccess.po)
- **Purpose:** Basque localization for the `kaccess` accessibility helper (AccessX gestures, sticky/slow/bounce/mouse keys, modifier/lock-key notifications).
- **Important symbols/config:** `msgctxt` translator metadata; many `%1..%4` placeholder prompts; references to `kaccess.cpp`/`main.cpp`; `Plural-Forms: nplurals=2`.
- **Dependencies:** Gettext PO pipeline + KI18n runtime; tied to `kaccess` C++ message IDs.
- **Integration role:** Supplies runtime UI/dialog text when keyboard accessibility toggles are triggered.
- **Risks:** `PO-Revision-Date` is 2020 while `POT-Creation-Date` is 2026, so likely stale/missing newer strings; long conditional dialogs are placeholder-sensitive.

## [kcm_access.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_access.po)
- **Purpose:** Basque localization for the Accessibility KCM (keyboard filters, bell, zoom/magnifier, invert, screen reader, mouse keys, colorblindness, shake pointer).
- **Important symbols/config:** Dense `.kcfg` key labels (`StickyKeys`, `SlowKeysDelay`, `VisibleBellPause`, `Zoom`, etc.); QML UI strings across many tabs; Orca/KWin action strings.
- **Dependencies:** KCM C++ + QML + KConfigXT keys; KWin effects and Orca integration flows.
- **Integration role:** User-facing text for nearly all accessibility settings pages in Plasma System Settings.
- **Risks:** At least one untranslated entry (`"Sharpen screen content while zoomed in"` has empty `msgstr`); very high placeholder/units/markup surface (`%1 ms`, `<shortcut>`, ellipsis consistency).

## [kcm_activities.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_activities.po)
- **Purpose:** Localization for Activities KCM (create/edit/delete activities, shortcuts, per-activity behavior allowances).
- **Important symbols/config:** Strings mapped to `activityconfig.cpp` and `ui/*.qml` (`ActivityEditor.qml`, `main.qml`).
- **Dependencies:** Activity Manager backend + QML UI.
- **Integration role:** Defines Basque UX for activity lifecycle and activity-specific privacy/power behavior toggles.
- **Risks:** Mostly current (2026 revision), but old obsolete block indicates historical behavior changes; shortcut/action phrasing must stay precise.

## [kcm_baloofile.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_baloofile.po)
- **Purpose:** Localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** Index mode options (none/names/names+contents), include/exclude folder actions, pause/resume indexer, index deletion warning with `%1` space value.
- **Dependencies:** Baloo indexer status API + QML UI.
- **Integration role:** User messaging around indexing scope, storage tradeoffs, and progress.
- **Risks:** Progress translation appears suspicious (`"%1, %%2 osatuta"` vs source `%1, %2% complete`), which may render malformed percent output.

## [kcm_desktoppaths.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_desktoppaths.po)
- **Purpose:** Localization for default user directory paths (Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** `ui/main.qml` field labels and accessibility tooltips; includes new `Projects folder` strings.
- **Dependencies:** XDG user-dir settings KCM QML.
- **Integration role:** Text for path-selection form used by applications and file dialogs defaults.
- **Risks:** `Projects folder` entries are marked fuzzy and currently copied from unrelated “Pictures/Documents” translations, likely incorrect.

## [kcm_device_automounter.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_device_automounter.po)
- **Purpose:** Localization for removable-device automount policy KCM.
- **Important symbols/config:** UI explains login/attach automount, “remembered devices”, and per-device overrides (`On Login`, `On Attach`, `UDI`).
- **Dependencies:** Solid device model (`DeviceModel.cpp`) + Qt Widgets `.ui`.
- **Integration role:** Basque strings for global + per-device automount behavior.
- **Risks:** Long explanatory tooltips are easy to desync with actual policy semantics; terminology consistency matters (`mount`, `attach`, `remembered`).

## [kcm_gamecontroller.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_gamecontroller.po)
- **Purpose:** Localization for game controller settings and live diagnostics.
- **Important symbols/config:** Device type/controller type enums, button/axis labels, connection type, pointer+keyboard emulation warning text.
- **Dependencies:** SDL/controller backend enums mapped in `device.cpp`; QML diagnostic UI.
- **Integration role:** Presents real-time controller metadata and mapping status in System Settings.
- **Risks:** Enum growth (new controller types/buttons) can quickly create untranslated gaps; all labels must remain unambiguous for testing screens.

## [kcm_kded.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_kded.po)
- **Purpose:** Localization for background services manager (kded6) KCM.
- **Important symbols/config:** Start/stop failure messages, service filtering (`All/Running/Not Running`), startup auto-load toggles.
- **Dependencies:** kded6 DBus/service-control layer + QML list UI.
- **Integration role:** User-visible service lifecycle and startup management text.
- **Risks:** Error strings include `%1` service identifiers; mistranslation can obscure operational failures.

## [kcm_keyboard.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_keyboard.po)
- **Purpose:** Localization for keyboard model/layout/switching/repeat behavior KCM.
- **Important symbols/config:** Layout management flows (`Add`, `Preview`, spare layouts), switching scope policy, legacy X11 shortcuts guidance, repeat delay/rate units.
- **Dependencies:** XKB model/options backend, global shortcut bindings, QML dialogs.
- **Integration role:** Central UI text for keyboard behavior and layout switching.
- **Risks:** High complexity around shortcut semantics and per-window/per-app scope; placeholder correctness (`%1 repeats/s`, `%1 shortcut(s)`) is critical.

## [kcm_keys.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_keys.po)
- **Purpose:** Localization for global/custom shortcuts KCM.
- **Important symbols/config:** Conflict-resolution dialogs, import/export of `.kksrc` schemes, add/edit command/script dialogs, category grouping.
- **Dependencies:** Global shortcuts daemon/service, model layers (`globalaccelmodel`, `basemodel`), QML editor UI.
- **Integration role:** User text for managing system-wide accelerators and command bindings.
- **Risks:** Conflict dialogs combine multiple placeholders and markup (`<shortcut>`, `<application>`, `<interface>`); translation errors can cause wrong reassignment decisions.

## [kcm_krunnersettings.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_krunnersettings.po)
- **Purpose:** Localization for KRunner behavior settings (position/history/clear history/plugins entry point).
- **Important symbols/config:** History modes (`Disabled`, `Enable suggestions`, `Enable auto-complete`), activity-scoped history clearing.
- **Dependencies:** KRunner history backend + settings QML.
- **Integration role:** Fine-grained UX text for launcher behavior and privacy controls.
- **Risks:** Terms “suggestions” vs “auto-complete” must remain distinct; activity name placeholder `%1` needs exact quoting behavior.

## [kcm_landingpage.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_landingpage.po)
- **Purpose:** Localization for System Settings landing/quick-settings page.
- **Important symbols/config:** Theme quick switch (light/dark/automatic), animation speed slider, single vs double click behavior, links to “most used pages”.
- **Dependencies:** KConfig keys (`landingpage_kdeglobalssettings.kcfg`) + QML quick-settings UI.
- **Integration role:** Entry-point text guiding common appearance/behavior adjustments.
- **Risks:** Semantic clarity is important because labels are short and high-traffic; toggles must read as mutually exclusive behavior choices.

## [kcm_plasmasearch.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_plasmasearch.po)
- **Purpose:** Localization for Plasma search plugin management and KRunner plugin installation flows.
- **Important symbols/config:** Favorite vs available plugin lists; installer security confirmations (scripts/packagekit), install/uninstall status messages.
- **Dependencies:** Plasma Search/KRunner plugin model + plugin installer utilities.
- **Integration role:** User-facing control over plugin availability/priority and plugin lifecycle trust prompts.
- **Risks:** Security warning text is high-stakes; any softening/mistranslation can mislead users about execution risk.

## [kcm_recentFiles.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_recentFiles.po)
- **Purpose:** Localization for recent-files/activity-history retention KCM.
- **Important symbols/config:** Retention windows (`Forever`, hours/day), clear-history action, allow/block app list policy.
- **Dependencies:** `kactivitymanagerd` scoring plugin settings (`kactivitymanagerd_plugins_settings.kcfg`) + Qt Widgets UI.
- **Integration role:** Controls what usage/document history is stored and for how long.
- **Risks:** File is older (2024 revision); policy wording (“exclude not on list”) must stay precise to avoid inverted privacy behavior.

## [kcm_smserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_smserver.po)
- **Purpose:** Localization for session manager/logout behavior KCM.
- **Important symbols/config:** Confirm logout, session restore modes, ignored apps list syntax, firmware setup-on-next-restart options/messages.
- **Dependencies:** Session manager settings backend + QML UI + firmware reboot request path.
- **Integration role:** User messaging for login restore strategy and shutdown/restart behavior.
- **Risks:** Firmware/UEFI messaging is operationally sensitive; small wording mistakes can cause user confusion on next boot behavior.

## [kcm_solid_actions.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_solid_actions.po)
- **Purpose:** Localization for Solid device action editor (custom actions triggered by device predicates).
- **Important symbols/config:** Predicate types (property/content conjunction/disjunction/interface match), command expansion tokens `%f/%d/%i`, action validity errors.
- **Dependencies:** Solid device interfaces, Qt Widgets editors (`ActionEditor.ui`, `SolidActions.ui`), predicate parser.
- **Integration role:** Text for defining device-conditional command actions.
- **Risks:** Very stale (`PO-Revision-Date` 2021 vs POT 2026), so likely untranslated new strings; command-token docs must remain exact or user actions break.

## [kcm_splashscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_splashscreen.po)
- **Purpose:** Localization for splash-screen theme KCM.
- **Important symbols/config:** `None` option semantics, preview/remove actions, deletion constraints (active/system-installed themes).
- **Dependencies:** Splash theme model + QML UI + kcfg (`theme` key).
- **Integration role:** Startup visual theme selection UX text.
- **Risks:** Minor, but delete/preview failure wording must clearly distinguish permission vs runtime error.

## [kcm_tablet.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_tablet.po)
- **Purpose:** Localization for drawing tablet KCM (display mapping, stylus, pad buttons/rings/dials, calibration, test tool).
- **Important symbols/config:** Action type matrix (`Defer to application`, key/mouse/pen/scroll/do nothing), orientation/mapping modes, pressure curve labels, tester event logs with coordinates/pressure/tilt.
- **Dependencies:** Tablet input backend + QML-heavy UI + calibration workflow.
- **Integration role:** Full device-configuration surface for pen tablets in Plasma.
- **Risks:** Many technical placeholders (`%1`, `%2,%3 %4×%5`, `%1%`) and contextual strings; mistakes can break comprehension of calibration/mapping behavior.

## [kcm_touchpad.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/eu/kcm_touchpad.po)
- **Purpose:** Localization for touchpad KCM (enable/disable, typing guard, click methods, scrolling/tapping, pointer speed/acceleration).
- **Important symbols/config:** Backend failure diagnostics (X11/Wayland), multi-mode click/gesture options, warnings about latency and gaming interference.
- **Dependencies:** Multiple backends (`kwin_wayland`, `xlib`) + QML UI.
- **Integration role:** User-facing input behavior controls and error/status reporting.
- **Risks:** Dense option interactions (tap/click/scroll/right-click mode combos) demand precise phrasing; stale or ambiguous text can cause misconfiguration.

