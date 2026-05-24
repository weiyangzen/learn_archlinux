# Research: sources/desktop/plasma-desktop/po/ko/kcm_device_automounter.po

Source group: `group-012141-ecc50452b685`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ko/kaccess.po`
- **Purpose:** Korean localization for `kaccess` (Plasma accessibility daemon/tool), especially AccessX state changes, confirmations, and notifications.
- **Important symbols/config:** Modifier/locking key state messages (`Shift`, `Control`, `Alt`, `Meta/Super/Hyper`, `AltGr`, `Caps/Num/Scroll Lock`), AccessX feature names (`Slow/Bounce/Sticky/Mouse keys`), and gesture-triggered confirmation text.
- **Dependencies:** Tied to `kaccess.cpp`/`main.cpp` message catalogs and Plasma notification/dialog systems.
- **Integration role:** Provides user-facing Korean text for runtime accessibility toggles and warning flows triggered by keyboard gestures or app requests.
- **Risks:** Header is old (`PO-Revision-Date: 2021`) versus very new POT date; likely drift and missing newer phrasing consistency. Contains many obsolete (`#~`) entries indicating significant historical churn.
- **Study notes:** Good file to trace AccessX UX policy and gesture semantics; compare with `kcm_access.po` for settings UI wording alignment.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_access.po`
- **Purpose:** Korean localization for the Accessibility KCM (System Settings module).
- **Important symbols/config:** Extensive coverage of `.kcfg` keys for keyboard, bell, mouse keys, screen reader, color correction, invert/zoom/shake effects; QML pages (`ActivationShortcuts`, `Bell`, `KeyboardFilters`, `ZoomMagnifier`, etc.).
- **Dependencies:** Integrates with KWin effects and shortcuts, Orca (`gsettings`, `orca --setup`), notification KCM, and Wayland/X11 capability differences.
- **Integration role:** Primary Korean UI for configuring accessibility behavior across multiple subsystems (input filtering, visual effects, assistive tech).
- **Risks:** One visible untranslated entry (`"Sharpen screen content while zoomed in"` has empty `msgstr`), and old `#~`/fuzzy history suggests potential terminology drift.
- **Study notes:** This file is a high-value map of accessibility feature surface area and backend touchpoints.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_activities.po`
- **Purpose:** Korean localization for Activities KCM (create/edit/delete activities and per-activity behavior options).
- **Important symbols/config:** Activity editor fields (icon/name/description), behavior toggles (tracking, screen power, suspend/shutdown), switching shortcut.
- **Dependencies:** `activityconfig.cpp` and QML (`ActivityEditor.qml`, `main.qml`), Activity Manager service.
- **Integration role:** Frontend translation for activity lifecycle management and user-level policy controls.
- **Risks:** Mostly current, but many removed legacy strings indicate prior UI model changes; terminology consistency with other activity/history modules should be checked.
- **Study notes:** Useful for understanding current reduced-scope Activities UI vs older privacy/history-heavy design.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_baloofile.po`
- **Purpose:** Korean localization for File Search (Baloo indexing) KCM.
- **Important symbols/config:** Indexer pause/resume, index data deletion warning, indexing mode radio options, hidden file indexing, include/exclude folder controls, live indexing status.
- **Dependencies:** QML UI and Baloo indexer state/progress APIs; integration with KRunner and launcher search behavior.
- **Integration role:** User-facing control plane for indexing scope/performance tradeoffs.
- **Risks:** Wording implies destructive actions (delete index) and long rebuild; translation clarity here is operationally important.
- **Study notes:** Strong source for understanding Baloo UX decisions around discoverability vs resource cost.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_desktoppaths.po`
- **Purpose:** Korean localization for user directory path settings (XDG-style folders).
- **Important symbols/config:** Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects folder labels and tooltips; location picker action.
- **Dependencies:** QML (`main.qml`, `UrlRequester.qml`) and underlying user-dir path config.
- **Integration role:** Localized interface for default save/open locations used across applications.
- **Risks:** Contains fuzzy-marked new “Projects folder” strings; needs QA for final Korean wording accuracy.
- **Study notes:** Good reference for how Plasma surfaces XDG-like directories in modern UI.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_device_automounter.po`
- **Purpose:** Korean localization for removable-device automount configuration.
- **Important symbols/config:** Global automount policy, “unknown/familiar device” behavior, per-device override columns (`On Login`, `On Attach`), “Forget Device”.
- **Dependencies:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`, Solid device metadata (UDI).
- **Integration role:** Bridges user policy and per-device remembered state for automount behavior.
- **Risks:** Complex explanatory strings; mistranslation could invert policy meaning (especially “unknown devices” semantics).
- **Study notes:** Useful for understanding remembered-device model and policy precedence.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_gamecontroller.po`
- **Purpose:** Korean localization for game controller settings/testing KCM.
- **Important symbols/config:** Controller/device types, button/axis labels, connection type, “use as pointer and keyboard” option, sleep/lock advisory.
- **Dependencies:** Device models (`axesmodel`, `buttonmodel`, `hatmodel`, `device.cpp`) and QML diagnostic UI.
- **Integration role:** Provides localized introspection and behavior toggles for non-game desktop controller use.
- **Risks:** Hardware-specific terminology (controller/button names) must stay precise for troubleshooting.
- **Study notes:** Good catalog of SDL-like controller taxonomy and exposed diagnostics.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_kded.po`
- **Purpose:** Korean localization for background services manager (kded6) KCM.
- **Important symbols/config:** Service start/stop failures, startup auto-load toggles, running/not-running filters, restart side-effects messaging.
- **Dependencies:** `kcmkded.cpp`, QML list UI, D-Bus communication with `kded6`.
- **Integration role:** Localized admin surface for service lifecycle and startup behavior.
- **Risks:** Error string includes typo in source text (`saved changed`), so translation inherits odd phrasing; operational messages should be monitored.
- **Study notes:** Clear view of runtime-vs-startup service model in Plasma.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_keyboard.po`
- **Purpose:** Korean localization for keyboard model/layout/repeat/switching KCM.
- **Important symbols/config:** Layout switching actions, keyboard model display, NumLock startup policy, repeat delay/rate, layout list management, spare layouts, OSD, legacy shortcuts.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, multiple QML pages (`Switching`, `LayoutDialog`, `KeyBindings`), XKB.
- **Integration role:** Core localized UI for keyboard behavior and multi-layout workflow.
- **Risks:** Heavy shortcut/terminology density; inconsistency can cause user misconfiguration. Preview failure text indicates model/layout mismatch edge cases.
- **Study notes:** Valuable file for mapping modern Wayland/X11 hybrid shortcut strategy and per-scope switching policy.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_keys.po`
- **Purpose:** Korean localization for global/custom shortcut management KCM.
- **Important symbols/config:** Conflict resolution dialogs, import/export scheme (`*.kksrc`), add app/command/script, default vs custom shortcut states, grouped sources (apps/commands/services/common actions).
- **Dependencies:** `globalaccel` daemon/service, `kcm_keys.cpp`, QML delegates for editing/capturing shortcuts.
- **Integration role:** Frontend for platform-wide shortcut assignment and persistence.
- **Risks:** Conflict dialog wording is critical; any ambiguity can lead to accidental reassignment. Export blocked with unsaved changes is an important workflow guard.
- **Study notes:** Good source for understanding Plasma shortcut governance and schema portability.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_krunnersettings.po`
- **Purpose:** Korean localization for KRunner behavior settings.
- **Important symbols/config:** Runner position (top/center), history mode (disabled/suggestions/autocomplete), activity-scoped history clearing, plugin configuration entrypoint.
- **Dependencies:** QML UI and KRunner history/plugin subsystems.
- **Integration role:** Lightweight policy layer over KRunner UX and recall behavior.
- **Risks:** History mode labels are subtle; incorrect translation could blur privacy/UX differences.
- **Study notes:** Pairs closely with `kcm_plasmasearch.po` where plugin enablement/prioritization lives.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_landingpage.po`
- **Purpose:** Korean localization for System Settings landing/quick settings page.
- **Important symbols/config:** Theme mode (light/dark/automatic), animation speed, single-vs-double-click file behavior, links to frequently used pages.
- **Dependencies:** `landingpage_kdeglobalssettings.kcfg` (look-and-feel, click behavior, animation factor), QML components.
- **Integration role:** First-touch UX layer for major appearance/behavior toggles.
- **Risks:** This page is high-visibility; wording quality strongly affects onboarding and discoverability.
- **Study notes:** Useful to identify “top-level” settings Plasma considers most important.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_plasmasearch.po`
- **Purpose:** Korean localization for Plasma Search/KRunner plugin management KCM.
- **Important symbols/config:** Favorite vs available plugins, configure KRunner, install new plugins, add/remove favorites, installer confirmation/security dialogs.
- **Dependencies:** `plasmasearch` KCM + plugin installer helpers (`PackageKit`, script-based flows, rpm/zypper pathways).
- **Integration role:** Governs search plugin availability and ranking; also localizes plugin install risk messaging.
- **Risks:** Security-related install/uninstall warning text is critical and must remain explicit.
- **Study notes:** Strong file for understanding plugin lifecycle and trust model in KDE search extensibility.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_recentFiles.po`
- **Purpose:** Korean localization for recent files/activity history retention settings.
- **Important symbols/config:** Retention period (`Forever`, months), quick forget ranges (hour/day/everything), per-app remember policy (all/none/specific + exclusion mode).
- **Dependencies:** `kactivitymanagerd` plugin settings (`kcfg`), C++ controller, Qt Designer UI file.
- **Integration role:** Privacy and productivity control for remembered document/activity metadata.
- **Risks:** Data-retention wording affects privacy expectations; must stay unambiguous.
- **Study notes:** Complements Activities/KRunner history modules for broader “memory” behavior in Plasma.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_smserver.po`
- **Purpose:** Korean localization for session management (login/logout/restore/firmware reboot options) KCM.
- **Important symbols/config:** Confirm leave actions, session restore modes (last/manual/empty), ignored apps list syntax, firmware-entry-on-next-restart toggle.
- **Dependencies:** `smserversettings.kcfg`, QML, session manager backend, firmware reboot request path (UEFI/firmware).
- **Integration role:** Controls session persistence semantics and restart behavior from settings UI.
- **Risks:** Misunderstood restore mode text can cause unexpected app relaunch behavior; ignored-app identifier format is error-prone.
- **Study notes:** Good reference for Plasma’s current session restore model and user-facing firmware handoff.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_solid_actions.po`
- **Purpose:** Korean localization for Solid device action editor (custom actions on device conditions).
- **Important symbols/config:** Action add/edit/remove, parameter types (property match, conjunction/disjunction, interface match), command expansions (`%f`, `%d`, `%i`), predicate validation errors.
- **Dependencies:** `ActionEditor`, `PredicateItem`, `SolidActions` UI/backend, Solid device interfaces.
- **Integration role:** Enables rule-based device-triggered command actions with localized condition-building UI.
- **Risks:** Old PO revision date (2021) vs 2026 POT date suggests potential stale coverage; condition/command wording is technical and easy to misinterpret.
- **Study notes:** Important for understanding legacy-but-powerful device automation facilities in KDE.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_splashscreen.po`
- **Purpose:** Korean localization for splash screen theme selection KCM.
- **Important symbols/config:** Theme selection including `None`, preview/remove actions, restriction messages for active/system-installed themes.
- **Dependencies:** `splashscreensettings.kcfg`, `kcm.cpp`, QML UI, KNS “Get New”.
- **Integration role:** Localizes startup branding/theme control.
- **Risks:** Operationally low-risk, but delete-eligibility messages must remain clear to avoid user confusion.
- **Study notes:** Simple module; useful as baseline for KCM theme-list patterns.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_tablet.po`
- **Purpose:** Korean localization for graphics tablet configuration/testing KCM.
- **Important symbols/config:** Device mapping/orientation/mapped-area modes, stylus pressure curve/range, calibration flow, pad button/ring/dial action assignment, input sequence rendering.
- **Dependencies:** `kcmtablet.cpp`, QML tabs/dialogs (`Display`, `Pen`, `Pad`, `Calibration`, `Tester`), tablet input backend, screen topology.
- **Integration role:** Full localized control surface for tablet behavior across desktop, drawing, and accessibility workflows.
- **Risks:** Complex interaction text; incorrect action mapping terminology can break user workflows. Calibration guidance is safety-critical for usability.
- **Study notes:** Rich source for event vocabulary (`X/Y/P/TX/TY`, V120) and advanced input mapping semantics.

## FILE: `sources/desktop/plasma-desktop/po/ko/kcm_touchpad.po`
- **Purpose:** Korean localization for touchpad settings KCM.
- **Important symbols/config:** Backend error handling (Wayland/X11), general enable/disable policies, acceleration/speed, scrolling modes, natural scrolling, click methods, tap/drag behavior, two-/three-finger mappings.
- **Dependencies:** Backend implementations (`kwin_wayland`, `xlib`), KCM controller, QML settings UI.
- **Integration role:** User-facing localization of pointer behavior policy on laptops and external touchpads.
- **Risks:** High impact on day-to-day input; subtle wording mistakes in click/gesture modes can cause immediate usability regressions.
- **Study notes:** Good file to compare backend capability exposure and UI constraints between X11 and Wayland paths.

