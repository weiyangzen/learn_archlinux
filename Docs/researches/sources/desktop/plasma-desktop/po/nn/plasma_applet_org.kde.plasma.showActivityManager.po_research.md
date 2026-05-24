# Research: sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012182-531d936cba3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/nn/kaccess.po`
- Purpose: Norwegian Nynorsk localization for `kaccess` (Plasma accessibility daemon/UI prompts).
- Important symbols/configuration: AccessX feature strings (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), modifier/lock key state notifications, activation/deactivation confirmation dialogs, screen reader shortcut category.
- Dependencies: Tied to `kaccess.cpp`/`main.cpp` i18n keys and KDE shortcut/notification/dialog frameworks.
- Integration role: Supplies runtime text for accessibility gesture handling and user confirmation flows.
- Risks: `PO-Revision-Date` is old (2020) vs recent POT (2026), increasing risk of outdated/missing translations.
- Study notes: Good map of AccessX behavior states and triggers; useful for tracing accessibility UX text paths.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_access.po`
- Purpose: Nynorsk translation for Accessibility KCM (`kcm_access`) and many QML pages.
- Important symbols/configuration: `.kcfg` entries for bell, keyboard filters, mouse keys, screen reader, invert/zoom/shake/colorblindness plugins; many `@option/@label/@info` UI contexts.
- Dependencies: Binds to `kcmaccess.cpp`, multiple `kcfg` schemas, and `ui/*.qml` accessibility panels.
- Integration role: Frontend text layer for configuring accessibility effects and shortcuts across KWin/Plasma.
- Risks: Numerous `#, fuzzy` and many empty `msgstr ""` entries indicate incomplete localization coverage.
- Study notes: Strong source to understand feature surface area and newly added accessibility options.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_activities.po`
- Purpose: Localization for Activities KCM editor/list/delete UI.
- Important symbols/configuration: Activity create/edit/delete flows, per-activity permissions (tracking, screen-off, suspend), shortcut assignment.
- Dependencies: `activityconfig.cpp` and `ui/ActivityEditor.qml`/`ui/main.qml`.
- Integration role: Text for lifecycle management of Plasma Activities.
- Risks: Minor wording quality issue visible (“At skjermen skjermen…” duplication).
- Study notes: Useful for mapping activity policy toggles exposed to users.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_baloofile.po`
- Purpose: Localization for File Search/Baloo indexing KCM.
- Important symbols/configuration: Indexer pause/resume, delete index data warning, scope modes (none/names/names+contents), hidden files, include/exclude locations, progress/status strings.
- Dependencies: `ui/main.qml` and Baloo indexer state backend.
- Integration role: User-facing controls for search indexing behavior and disk/performance tradeoffs.
- Risks: Warnings are high-impact UX text; translation accuracy affects data-loss expectations.
- Study notes: Clear indicator of operational states and destructive-action messaging.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_desktoppaths.po`
- Purpose: Localization for standard user-folder path configuration KCM.
- Important symbols/configuration: Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects path labels and tooltips.
- Dependencies: `ui/main.qml`, `ui/UrlRequester.qml`.
- Integration role: Controls XDG-like folder defaults used by apps/file dialogs.
- Risks: Apparent mistranslation for Pictures tooltip (reuses video wording).
- Study notes: Good file for consistency checks across folder semantics.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_device_automounter.po`
- Purpose: Localization for removable-device automount KCM.
- Important symbols/configuration: Remembered vs unknown devices, automount on login/attach, “Forget Device”, per-device status tooltips.
- Dependencies: Qt Designer UI (`DeviceAutomounterKCM.ui`) and `DeviceModel.cpp`.
- Integration role: Text for policy around automount trust and per-device behavior.
- Risks: Long explanatory strings are policy-critical; mistranslation can alter security expectations.
- Study notes: Useful for understanding “known device” model and UDI-centric metadata.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_gamecontroller.po`
- Purpose: Localization for game controller KCM.
- Important symbols/configuration: Device/controller/connection type enums, button/axis labels, “allow as pointer and keyboard” mode, sleep/lock interaction warning.
- Dependencies: `device.cpp`, model classes, `ui/main.qml`.
- Integration role: Bridges input-hardware diagnostics and desktop interaction settings.
- Risks: Device taxonomy must stay aligned with backend enum growth.
- Study notes: Good reference for SDL/XInput-like controller vocabulary in Plasma.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_kded.po`
- Purpose: Localization for background services manager KCM (`kded6` services).
- Important symbols/configuration: Start/stop failure messages, startup autoload toggles, running/not-running filters, service grouping.
- Dependencies: `kcmkded.cpp` and `ui/main.qml`.
- Integration role: User control over KDE daemonized services and runtime state.
- Risks: Error strings are operationally important for troubleshooting service failures.
- Study notes: Highlights expected side effects when restarting `kded6`.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_keyboard.po`
- Purpose: Localization for keyboard KCM (layouts, repeat, switching, options).
- Important symbols/configuration: layout switching actions, model/layout dialogs, repeat delay/rate controls, spare layouts, legacy X11 shortcuts, preview app messages.
- Dependencies: `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `ui/*.qml`, `tastenbrett`.
- Integration role: Central text layer for keyboard behavior and multilingual layout workflows.
- Risks: Complex terminology and many accessibility labels; consistency is critical.
- Study notes: Strong source for feature boundaries between modern and legacy shortcut systems.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_keys.po`
- Purpose: Localization for global shortcuts KCM.
- Important symbols/configuration: component categories, export/import schemes (`*.kksrc`), conflict-resolution dialogs, custom command management, shortcut editor states.
- Dependencies: `globalaccelmodel`, `kcm_keys.cpp`, `ui/main.qml`, shortcut delegate QML.
- Integration role: User interface text for defining and resolving global accelerator mappings.
- Risks: Conflict dialogs are safety-critical; wording ambiguity can cause unintended reassignment.
- Study notes: Good for tracing full shortcut lifecycle (add/edit/delete/import/export).

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_krunnersettings.po`
- Purpose: Localization for KRunner behavior KCM.
- Important symbols/configuration: on-screen position, history modes (disabled/suggestions/autocomplete), clear history scope per activity, plugin config entrypoint.
- Dependencies: `ui/main.qml`.
- Integration role: Small but central settings surface for launcher/search interaction model.
- Risks: History-clearing scope text must be precise to avoid privacy confusion.
- Study notes: Useful for activity-aware history behavior.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_landingpage.po`
- Purpose: Localization for the System Settings landing page quick controls.
- Important symbols/configuration: light/dark/automatic theme switching, animation speed, single-click behavior, links to more appearance/behavior pages.
- Dependencies: `landingpage_kdeglobalssettings.kcfg`, QML components.
- Integration role: Entry UX for high-frequency appearance/behavior toggles.
- Risks: Ambiguous short labels can impact discoverability of deeper settings.
- Study notes: Captures high-level preference knobs surfaced to new users.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_plasmasearch.po`
- Purpose: Localization for Plasma Search plugin management and plugin installer helper.
- Important symbols/configuration: favorite vs available plugins, configure KRunner, “Get New Plugins”, installer/uninstaller warnings and confirmation dialogs.
- Dependencies: `plasmasearch` UI plus `plugininstaller/*` C++ jobs/dialogs (PackageKit/script/zypper paths).
- Integration role: Combines UX for enabling search plugins with security prompts for plugin install flows.
- Risks: Security warning text quality is high-stakes; mistranslation can weaken trust decisions.
- Study notes: Key file for understanding plugin installation threat model messaging.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_recentFiles.po`
- Purpose: Localization for recent-files/activity-history retention KCM.
- Important symbols/configuration: retention duration (“Forever”, months), forget-last-hour/day/everything actions, include/exclude application lists.
- Dependencies: `kactivitymanagerd` plugin settings and `ui/RecentFiles.ui`.
- Integration role: Privacy/history policy controls for activity manager data.
- Risks: Granularity of “forget” actions must be unambiguous.
- Study notes: Helpful for mapping history retention schema to UI copy.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_smserver.po`
- Purpose: Localization for session manager KCM (logout/session restore/firmware reboot).
- Important symbols/configuration: confirm logout, login restore modes, ignored apps syntax guidance, UEFI/firmware restart request status.
- Dependencies: `smserversettings.kcfg`, `ui/main.qml`.
- Integration role: Governs session persistence behavior and firmware-entry workflow.
- Risks: Firmware-entry wording must be clear due reboot implications.
- Study notes: Good source for session restore semantics and ignored-app identifier format.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_solid_actions.po`
- Purpose: Localization for Solid device action editor.
- Important symbols/configuration: action add/edit/remove UI, predicate/parameter types, command placeholders (`%f`, `%d`, `%i`), parser/validation errors.
- Dependencies: `ActionEditor.*`, `PredicateItem.cpp`, `SolidActions.cpp`, Qt Designer UI files.
- Integration role: Text for rule-based automations triggered by device properties/interfaces.
- Risks: Technical predicate terms are complex; translation drift can reduce admin usability.
- Study notes: Valuable for understanding Solid predicate grammar and action command templating.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_splashscreen.po`
- Purpose: Localization for splash screen theme selection KCM.
- Important symbols/configuration: “None” behavior, preview/remove restrictions, “Get New” action, active/system theme deletion constraints.
- Dependencies: `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- Integration role: User-facing management of login/startup splash theme assets.
- Risks: Deletion constraints need clear wording to prevent confusion.
- Study notes: Minimal module, mostly theme lifecycle actions.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_tablet.po`
- Purpose: Localization for drawing-tablet KCM (display mapping, stylus, pad, calibration, tester).
- Important symbols/configuration: action mapping types (keyboard/mouse/pen/scroll/none), orientation/mapped area modes, pressure curve/range, calibration workflow, event tester legend.
- Dependencies: `kcmtablet.cpp`, `inputsequence.cpp`, many `ui/*.qml`.
- Integration role: Comprehensive UI text for tablet hardware integration and remapping.
- Risks: Many fuzzy/empty/new strings; module is feature-dense and translation lag is visible.
- Study notes: Strong source for end-to-end tablet capability model in Plasma.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_touchpad.po`
- Purpose: Localization for touchpad KCM.
- Important symbols/configuration: backend errors (Wayland/X11), device enable/disable logic, speed/acceleration, scrolling modes, tap/drag gestures, click method mapping.
- Dependencies: `backends/*`, `kcm.cpp`, `ui/main.qml`.
- Integration role: Per-device pointer/gesture behavior configuration.
- Risks: Terminology overlap with mouse/touchscreen can confuse; precise labels matter for gestures.
- Study notes: Useful for comparing libinput-style options exposed in Plasma UI.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_touchscreen.po`
- Purpose: Localization for touchscreen KCM.
- Important symbols/configuration: device enabled state, target display mapping, automatic display selection.
- Dependencies: `kcmtouchscreen.cpp`, `ui/main.qml`.
- Integration role: Small module for touchscreen-to-display association.
- Risks: Limited text surface; mapping clarity is key.
- Study notes: Complements tablet mapping model with simpler touchscreen path.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcm_workspace.po`
- Purpose: Localization for workspace behavior KCM (clicking, scrolling, tablet mode, OSD/tooltips).
- Important symbols/configuration: single vs double click, middle-click paste, drag-and-drop policy, smooth scrolling, tablet mode behavior, OSD/tooltip toggles.
- Dependencies: `ui/main.qml` and multiple settings schemas (`workspaceoptions_*`).
- Integration role: Cross-cutting defaults affecting file interaction and Plasma shell behavior.
- Risks: Several fuzzy entries; behavior toggles can be misunderstood if wording is imprecise.
- Study notes: Good high-level map of desktop interaction defaults.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcmkclock.po`
- Purpose: Localization for Date & Time KCM.
- Important symbols/configuration: automatic date/time (NTP), date/time editor guidance, timezone tab, privileged-operation failure messages.
- Dependencies: `dateandtime.ui`, `dtime.cpp`, `main.cpp`.
- Integration role: System clock/timezone administration UI text.
- Risks: Old translation revision (2024) vs newer POT (2026); likely missing newer strings.
- Study notes: Mix of legacy rich-text help and operational error reporting.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcmmouse.po`
- Purpose: Localization for mouse KCM, including extra-button bindings.
- Important symbols/configuration: device/back-end errors, left-handed swap, middle emulation, pointer/scroller speed, invert scrolling, middle-button drag-scroll, extra button keybinding capture.
- Dependencies: `kcm.cpp`, `ui/main.qml`, `ui/bindings.qml`, Wayland backend.
- Integration role: Per-pointer hardware tuning and auxiliary button remapping.
- Risks: Interaction hints for middle emulation and drag-scroll are behavior-critical.
- Study notes: Parallel structure with touchpad KCM aids consistency reviews.

## FILE: `sources/desktop/plasma-desktop/po/nn/kcmqtquicksettings.po`
- Purpose: Localization for advanced QtQuick rendering settings KCM.
- Important symbols/configuration: scene graph backend (Automatic/OpenGL/Software/Vulkan), render loop modes, GL core profile force toggle, high-risk warning banner.
- Dependencies: `kcmqtquicksettingswidget.ui`.
- Integration role: Low-level rendering override UI for Plasma’s QtQuick stack.
- Risks: Potential desktop breakage is explicitly warned; translation must preserve severity.
- Study notes: Good file for identifying expert-only configuration surface.

## FILE: `sources/desktop/plasma-desktop/po/nn/knetattach.po`
- Purpose: Localization for Network Folder Wizard.
- Important symbols/configuration: protocol-specific onboarding text (WebDAV/SSH/FTP/SMB), server/folder/user/port fields, save+connect flow, encryption and icon options.
- Dependencies: `knetattach.cpp`, `knetattach.ui`, `main.cpp`.
- Integration role: Guided creation of remote locations in KDE file infrastructure.
- Risks: Very old PO revision (2015) suggests high drift risk against 2025 POT.
- Study notes: Legacy wizard-style UX; good candidate for modernization/translation audit.

## FILE: `sources/desktop/plasma-desktop/po/nn/org.kde.plasma.emojier.po`
- Purpose: Localization for Emoji Selector applet/app.
- Important symbols/configuration: search, recent history clear, skin tone and variant selection, copy character/description actions, category names.
- Dependencies: `app/*.cpp`, `app/ui/*.qml`, `emojicategory.cpp`.
- Integration role: Clipboard-focused emoji picker UX in Plasma.
- Risks: Several untranslated/fuzzy strings remain in newer features.
- Study notes: Includes accessibility/status strings for copy feedback and empty states.

## FILE: `sources/desktop/plasma-desktop/po/nn/plasma-desktop-sddm-theme.po`
- Purpose: Localization for Plasma SDDM login theme.
- Important symbols/configuration: username/password placeholders, login action, caps-lock warning, power/session controls, virtual keyboard toggle, error status.
- Dependencies: SDDM theme QML (`Main.qml`, `Login.qml`, etc.).
- Integration role: First-boot/login UX language layer.
- Risks: Login/power action text is critical for user trust and safety.
- Study notes: Concise but high-visibility translation surface.

## FILE: `sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.desktopcontainment.po`
- Purpose: Localization for desktop containment/folder view applet and its configuration.
- Important symbols/configuration: location/filter/icons config pages, sorting/arrangement/view mode, previews/tooltips/selection markers, context actions (open, trash, paste, properties), large-file-count warning.
- Dependencies: QML configs and C++ folder plugin (`foldermodel`, `viewpropertiesmenu`, directory picker).
- Integration role: Core desktop icon/file presentation and interaction behavior.
- Risks: Contains fuzzy entries; broad feature surface increases inconsistency risk.
- Study notes: Key file for desktop file-management UX semantics.

## FILE: `sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.panel.po`
- Purpose: Localization for panel containment editing UI.
- Important symbols/configuration: widget context menu (remove/configure/alternatives), spacer width/flexible sizing, panel edit-mode entry.
- Dependencies: `ConfigOverlay.qml`, `main.qml`.
- Integration role: Text for panel customization workflows.
- Risks: Mostly short action labels; accessibility descriptions should stay clear.
- Study notes: Small module but central to panel editing affordances.

## FILE: `sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.plasma.keyboardlayout.po`
- Purpose: Localization for keyboard layout indicator applet config.
- Important symbols/configuration: display style, no-flag fallback, shortcut to open full keyboard-layout KCM.
- Dependencies: `qml/config*.qml`.
- Integration role: Lightweight panel applet for active layout visibility/switching.
- Risks: Minimal; mostly terminology consistency with keyboard KCM.
- Study notes: Good cross-check point for layout naming conventions.

## FILE: `sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.plasma.kicker.po`
- Purpose: Localization for classic app launcher (`kicker`).
- Important symbols/configuration: favorites/activity visibility actions, display modes (name/description), category sorting, recent/often-used groups, search expansion, dark-mode preference, “New!” badges.
- Dependencies: `code/tools.js`, multiple QML views/delegates.
- Integration role: Main launcher UX copy for app discovery and quick actions.
- Risks: Some fuzzy labels and new-badge semantics need consistency with Kickoff.
- Study notes: Useful for comparing launcher variants (`kicker` vs `kickoff`).

## FILE: `sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.plasma.kickoff.po`
- Purpose: Localization for Kickoff launcher.
- Important symbols/configuration: icon/label customization, list/grid modes, category behavior, sidebar position, favorites and leave buttons, search-plugin config hook, new-app highlighting.
- Dependencies: QML components (`ConfigGeneral`, `Header`, `Footer`, delegates).
- Integration role: Default launcher text and interaction model in many Plasma setups.
- Risks: High-frequency UI; inconsistencies with `kicker` may confuse users.
- Study notes: Rich accessibility text (`@info:whatsthis`, tooltips) makes this file important for a11y QA.

## FILE: `sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.plasma.kimpanel.po`
- Purpose: Localization for input method panel applet.
- Important symbols/configuration: IM list orientation, custom font selection, panel icon size policy, context actions (configure/reload/exit IM).
- Dependencies: `qml/*.qml` for config, menus, and main panel.
- Integration role: Shell-level integration point for IME frameworks (e.g., Fcitx/IBus style workflows).
- Risks: Old revision date (2022) vs newer POT implies likely stale/incomplete coverage.
- Study notes: Good candidate for translation refresh due age and UX sensitivity for multilingual users.

## FILE: `sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.plasma.pager.po`
- Purpose: Localization for virtual desktop/activity pager applet.
- Important symbols/configuration: window outline display, current-screen filter, wrap navigation, layout orientation, text display modes, “select current desktop/activity” behavior, context menu actions for desktops/activities.
- Dependencies: `qml/configGeneral.qml`, `qml/main.qml`.
- Integration role: Navigation/control surface for virtual desktops and activities.
- Risks: Several fuzzy annotations; dynamic tooltip pluralization must remain correct.
- Study notes: Good source for desktop/activity dual-mode behavior semantics.

## FILE: `sources/desktop/plasma-desktop/po/nn/plasma_applet_org.kde.plasma.showActivityManager.po`
- Purpose: Localization for Activity Manager launcher applet.
- Important symbols/configuration: icon mode (current vs generic), title visibility, tooltip showing current activity, action to open manager.
- Dependencies: `qml/config.qml`, `qml/ConfigAppearance.qml`, `qml/main.qml`.
- Integration role: Compact activity-status and entrypoint widget.
- Risks: Small file but contains several fuzzy-marked strings.
- Study notes: Useful for validating consistency with pager/activity KCM terminology.

