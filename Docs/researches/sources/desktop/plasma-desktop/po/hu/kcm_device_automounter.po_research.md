# Research: sources/desktop/plasma-desktop/po/hu/kcm_device_automounter.po

Source group: `group-012080-13ae0219e4f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/hu/kaccess.po`
- **Purpose:** Hungarian localization for the `kaccess` accessibility helper/daemon UI and runtime notifications.
- **Important symbols/configuration:** AccessX feature labels/messages (Slow/Bounce/Sticky/Mouse keys), modifier/locking key state notifications, gesture-triggered confirmation dialogs, screen-reader toggle shortcut category (`Accessibility`).
- **Dependencies:** Tied to `kaccess.cpp` and `main.cpp` message catalogs; uses KDE i18n contexts (`kde-format`, `msgctxt`) and plural rules.
- **Integration role:** Provides user-facing text for accessibility state changes and safety prompts when keyboard gestures/apps request config changes.
- **Risks:** Many conditional dialog templates with `%1..%4` placeholders; mistranslation or placeholder mismatch could break clarity in critical prompts.
- **Study notes:** Large obsolete block indicates legacy UI evolution; useful for tracing removed accessibility/bell settings.

## `sources/desktop/plasma-desktop/po/hu/kcm_access.po`
- **Purpose:** Hungarian localization for the Accessibility KCM (System Settings module).
- **Important symbols/configuration:** KCM strings map to multiple `.kcfg` domains (bell, keyboard filters, mouse keys, screen reader, zoom/magnifier, invert, shake pointer, colorblindness correction) plus QML pages.
- **Dependencies:** References `kcmaccess.cpp`, many `ui/*.qml`, and `*.kcfg`; external integration hints include KWin effects, Orca (`gsettings`, `orca --setup`), and Wayland-only zoom scroll gestures.
- **Integration role:** Central text layer for a multi-page accessibility configuration surface spanning keyboard, visual, pointer, and assistive-tech controls.
- **Risks:** High terminology density; inconsistencies can confuse accessibility workflows. Environment-specific behavior (Wayland/X11, Orca installed/not installed) must stay clearly translated.
- **Study notes:** Good map of feature coverage and grouping in the modern QML-based accessibility KCM.

## `sources/desktop/plasma-desktop/po/hu/kcm_activities.po`
- **Purpose:** Hungarian localization for Activities configuration UI.
- **Important symbols/configuration:** Activity create/edit/delete flows, per-activity name/description/icon, privacy/power behavior toggles, per-activity switching shortcut.
- **Dependencies:** `activityconfig.cpp` and QML (`ActivityEditor.qml`, `main.qml`).
- **Integration role:** User-facing language for managing activity metadata and runtime behavior constraints.
- **Risks:** Privacy/power toggles are policy-sensitive; vague translation could mislead users about tracking/sleep behavior.
- **Study notes:** Obsolete strings show earlier broader privacy/history controls migrated elsewhere.

## `sources/desktop/plasma-desktop/po/hu/kcm_baloofile.po`
- **Purpose:** Hungarian localization for File Search/Baloo indexing KCM.
- **Important symbols/configuration:** Indexer pause/resume, full disable mode, index-data deletion warning, indexing scope (names vs names+content), hidden files toggle, include/exclude locations, progress/status text.
- **Dependencies:** QML-driven (`ui/main.qml`), integrates with Baloo indexer service and KRunner/launcher search surfaces.
- **Integration role:** Text layer for controlling desktop search indexing cost/coverage tradeoffs.
- **Risks:** Destructive action messaging (delete index data) must be precise; mistranslation can cause accidental expensive reindex cycles.
- **Study notes:** Modernized copy emphasizes user impact in KRunner/launcher metadata availability.

## `sources/desktop/plasma-desktop/po/hu/kcm_desktoppaths.po`
- **Purpose:** Hungarian localization for standard user directory paths KCM.
- **Important symbols/configuration:** Labels/tooltips for Desktop, Documents, Downloads, Videos, Pictures, Music, Public, Templates, Projects folders; “Choose new location”.
- **Dependencies:** QML (`ui/main.qml`, `ui/UrlRequester.qml`) and XDG user-dirs style semantics.
- **Integration role:** Provides explanatory text for default file-dialog/save/open target directories across Plasma apps.
- **Risks:** Wrong folder semantics translation can cause user misconfiguration and workflow confusion.
- **Study notes:** Current surface is minimal and focused; many legacy desktop-behavior strings are obsolete.

## `sources/desktop/plasma-desktop/po/hu/kcm_device_automounter.po`
- **Purpose:** Hungarian localization for removable-media automount KCM.
- **Important symbols/configuration:** Global and per-device automount policy (`On Login`, `On Attach`), “Forget Device”, unknown-device policy, device grouping/filter labels, UDI detail tooltip.
- **Dependencies:** Qt Designer UI (`DeviceAutomounterKCM.ui`) and backend model (`DeviceModel.cpp`).
- **Integration role:** Human-readable controls for Solid/removable-storage automount behavior and remembered-device logic.
- **Risks:** Policy text is nuanced (remembered vs unknown devices); ambiguity could create security or usability issues.
- **Study notes:** Good reference for per-device override behavior relative to global toggles.

## `sources/desktop/plasma-desktop/po/hu/kcm_gamecontroller.po`
- **Purpose:** Hungarian localization for Game Controller KCM.
- **Important symbols/configuration:** Device/controller type taxonomies, connection types (USB/Bluetooth), button/axis/hat state labels, pointer+keyboard emulation toggle and warning text.
- **Dependencies:** Backend models (`device.cpp`, `axesmodel.cpp`, `buttonmodel.cpp`, `hatmodel.cpp`, `devicemodel.cpp`) and QML UI.
- **Integration role:** Surfaces controller diagnostics and optional desktop input emulation behavior.
- **Risks:** Input-label mistranslation (button names/types) can hinder troubleshooting and mapping verification.
- **Study notes:** Includes non-game UX warning about sleep/lock side effects while controller is active.

## `sources/desktop/plasma-desktop/po/hu/kcm_kded.po`
- **Purpose:** Hungarian localization for background services manager KCM (`kded6` services).
- **Important symbols/configuration:** Start/stop failure messages, saved-change notification failure, running/not-running filters, startup vs load-on-demand grouping, per-service auto-load and runtime control actions.
- **Dependencies:** `kcmkded.cpp` plus QML list/control interface; runtime dependency on `kded6`.
- **Integration role:** UI language for service lifecycle management and diagnostics.
- **Risks:** Service control is operationally sensitive; unclear errors can impede recovery when core desktop services fail.
- **Study notes:** Inline caution strings reflect environment-dependent self-disabling service behavior.

## `sources/desktop/plasma-desktop/po/hu/kcm_keyboard.po`
- **Purpose:** Hungarian localization for keyboard hardware/layout/repeat/switching KCM.
- **Important symbols/configuration:** Layout management (add/remove/reorder/preview), switching policies/scopes, legacy shortcut path, XKB options reset, model selection, NumLock startup policy, key repeat timing/rate, spare layouts concept.
- **Dependencies:** C++ (`bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, preview app `tastenbrett`) and multiple QML pages (`main`, `Switching`, dialogs).
- **Integration role:** Primary text surface for input layout behavior across desktop/app/window scopes.
- **Risks:** High shortcut/policy complexity; terminology mistakes can cause unintended global input behavior.
- **Study notes:** Includes explicit warning about geometry preview failures for unsupported model/layout/variant combos.

## `sources/desktop/plasma-desktop/po/hu/kcm_keys.po`
- **Purpose:** Hungarian localization for global shortcuts KCM.
- **Important symbols/configuration:** Component categories (Applications/Commands/System Services/Common Actions), import/export `.kksrc` schemes, add/edit custom commands/scripts, conflict resolution dialog, default vs custom shortcut management.
- **Dependencies:** Backend models (`globalaccelmodel`, `standardshortcutsmodel`, `basemodel`, `kcm_keys.cpp`) and QML UI delegates/dialogs.
- **Integration role:** User-facing layer for system-wide accelerator assignment and persistence.
- **Risks:** Conflict-resolution wording must be unambiguous; errors here directly affect core usability and discoverability of actions.
- **Study notes:** Export is blocked on unsaved changes; this behavior is explicitly surfaced in strings.

## `sources/desktop/plasma-desktop/po/hu/kcm_krunnersettings.po`
- **Purpose:** Hungarian localization for KRunner behavior/settings KCM.
- **Important symbols/configuration:** Screen position (Top/Center), history modes (disabled/suggestions/autocomplete), per-activity/all-activity history clearing, plugin configuration entry point.
- **Dependencies:** QML UI; logical dependency on KRunner history store and plugin system.
- **Integration role:** Controls launcher/search interaction style and privacy footprint.
- **Risks:** History mode descriptions must stay precise to avoid privacy expectation mismatch.
- **Study notes:** This file is settings-focused; plugin install lifecycle strings moved to `kcm_plasmasearch`.

## `sources/desktop/plasma-desktop/po/hu/kcm_landingpage.po`
- **Purpose:** Hungarian localization for System Settings landing/quick settings page.
- **Important symbols/configuration:** Theme quick switch (light/dark/automatic), animation speed slider, single-click vs double-click behavior, links to more appearance/behavior pages, frequently used pages section.
- **Dependencies:** `landingpage_kdeglobalssettings.kcfg` + QML (`LookAndFeelBox.qml`, `main.qml`).
- **Integration role:** High-level entrypoint text for common personalization toggles.
- **Risks:** Ambiguous behavior copy (click opens vs selects) can cause immediate UX confusion.
- **Study notes:** KCFG keys reveal coupling to global look-and-feel package and animation duration factor.

## `sources/desktop/plasma-desktop/po/hu/kcm_plasmasearch.po`
- **Purpose:** Hungarian localization for search plugin management KCM plus plugin installer flow.
- **Important symbols/configuration:** Favorite vs available plugins, KRunner config/get-new-plugins actions, install/uninstall status and security confirmation dialogs, PackageKit/script-based install paths.
- **Dependencies:** `plasmasearch/ui/main.qml`, `plasmasearch/kcm.h`, and `plugininstaller/*` C++ classes.
- **Integration role:** Governs search plugin enablement/prioritization and third-party plugin installation UX.
- **Risks:** Security-critical prompts (script/package install risk) must be exact; mistranslation can reduce informed consent.
- **Study notes:** Strong overlap with historical KRunner settings/plugin management responsibilities.

## `sources/desktop/plasma-desktop/po/hu/kcm_recentFiles.po`
- **Purpose:** Hungarian localization for recent files/activity history retention KCM.
- **Important symbols/configuration:** Retention duration (`Forever`, month pluralization), forgetting windows (last hour/two hours/day/all), remember scope (all apps/none/specific), block-by-default toggle.
- **Dependencies:** `kactivitymanagerd_plugins_settings.kcfg`, `kcm_recentFiles.cpp`, and Qt Widgets UI (`ui/RecentFiles.ui`).
- **Integration role:** Configures activity/resource history policy used by recent-files style features.
- **Risks:** Policy wording impacts privacy expectations; especially allowlist/blocklist semantics.
- **Study notes:** Widget-based (not QML) module; useful contrast with newer KCM architecture.

## `sources/desktop/plasma-desktop/po/hu/kcm_smserver.po`
- **Purpose:** Hungarian localization for session management KCM (login/logout/session restore/firmware reboot entry).
- **Important symbols/configuration:** Confirm shutdown/restart/logout, session restore modes (last logout/manual save/empty), ignored applications syntax guidance, firmware/UEFI setup on next restart.
- **Dependencies:** `smserversettings.kcfg` and QML UI; integrates with session manager and platform firmware reboot hooks.
- **Integration role:** User text for restoring app sessions and controlling leave/restart behavior.
- **Risks:** Firmware-entry messaging is high-impact; mistranslation can cause unintended reboot path expectations.
- **Study notes:** Includes explicit delimiter guidance for ignored app identifiers (comma/colon, desktop IDs/executables on X11).

## `sources/desktop/plasma-desktop/po/hu/kcm_solid_actions.po`
- **Purpose:** Hungarian localization for Solid device action editor KCM.
- **Important symbols/configuration:** Action add/edit/remove flows, predicate/condition tree terms (property match, conjunction/disjunction, interface match), command template tokens (`%f`, `%d`, `%i`), validation/parsing error strings.
- **Dependencies:** C++/Qt Widgets stack (`ActionEditor.*`, `PredicateItem.cpp`, `SolidActions.cpp`, `.ui` forms), Solid device interfaces.
- **Integration role:** Defines text for rule-based automatic actions on device events.
- **Risks:** PO appears old (revision 2021 vs POT 2026); likely translation drift and missing newer strings.
- **Study notes:** Important for understanding legacy/advanced device-automation logic still present in Plasma tooling.

## `sources/desktop/plasma-desktop/po/hu/kcm_splashscreen.po`
- **Purpose:** Hungarian localization for splash screen theme KCM.
- **Important symbols/configuration:** Theme selection including `None`, preview, install/get-new, uninstall/delete constraints (active/system-installed cannot be removed), current theme name in KCFG.
- **Dependencies:** `kcm.cpp`, `splashscreensettings.kcfg`, QML UI.
- **Integration role:** Text surface for startup splash theming lifecycle.
- **Risks:** Delete restriction messages are important to avoid confusing failed removal actions.
- **Study notes:** Small, focused module; clear distinction between user-installed vs system-provided themes.

## `sources/desktop/plasma-desktop/po/hu/kcm_tablet.po`
- **Purpose:** Hungarian localization for drawing tablet configuration KCM.
- **Important symbols/configuration:** Tablet display mapping/orientation/mapped area modes, stylus modes (pen/mouse), pressure curve/range, calibration workflow, left-handed mode, pad button/ring/dial action mapping, tester event log strings.
- **Dependencies:** C++ backend (`kcmtablet.cpp`, `inputsequence.cpp`) and extensive QML (`ActionDialog`, `DisplayTab`, `StylusTab`, `PadTab`, `Calibration`, `Tester`, etc.).
- **Integration role:** Full input-device configuration layer bridging hardware events to desktop actions and screen mapping.
- **Risks:** Complex action-mapping and calibration copy is error-prone; miswording can make devices unusable until reset.
- **Study notes:** Includes explicit notice when third-party userspace driver manages the device; indicates mixed-driver ecosystem handling.

