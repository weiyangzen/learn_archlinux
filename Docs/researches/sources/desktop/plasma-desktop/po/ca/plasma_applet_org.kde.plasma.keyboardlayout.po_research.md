# Research: sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.plasma.keyboardlayout.po

Source group: `group-011959-8fa4e82b3e65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ca/kaccess.po`
- **Purpose:** Catalan localization for the `kaccess` accessibility daemon UI/messages (AccessX toggles, gesture confirmations, modifier/lock-key notifications, screen reader shortcut).
- **Important symbols/config:** Strings tied to `kaccess.cpp` and `main.cpp`; dynamic placeholders (`%1..%4`) in activation/deactivation dialogs; accessibility feature names (Slow/Bounce/Sticky/Mouse keys).
- **Dependencies/integration role:** Consumed by KDE i18n runtime for `kaccess`; integrates with keyboard accessibility gesture handling and notifications.
- **Risks:** High placeholder-density prompts can break if `%` tokens or quote punctuation are altered; terminology consistency across “Meta/Super/Win/AltGraph” is important.
- **Study notes:** Cross-check with `kcm_access.po` for consistent AccessX wording and gesture semantics.

## `sources/desktop/plasma-desktop/po/ca/kcm_access.po`
- **Purpose:** Localization for Accessibility KCM (QML + kcfg-backed options) covering bell, keyboard filters, modifier keys, mouse keys, zoom/magnifier, screen reader, invert, shake pointer, colorblindness correction.
- **Important symbols/config:** Many `.kcfg` entries (`StickyKeys`, `BounceKeysDelay`, `Enabled` for screen reader, plugin toggles); shortcut/configure buttons; pluralized units (`ms`, `min`, `px`).
- **Dependencies/integration role:** Bridges UI text for KCM frontend and backend (`kcmaccess.cpp`), KWin effects, Orca (`gsettings`, `orca --setup`).
- **Risks:** Very broad scope increases terminology drift risk; platform-conditioned strings (Wayland-only zoom scroll gestures) must stay precise.
- **Study notes:** Review consistency with KWin effect names and Orca-specific failure strings.

## `sources/desktop/plasma-desktop/po/ca/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activity, permissions while active, per-activity shortcut).
- **Important symbols/config:** Activity editor fields (icon/name/description), toggles for tracking and power behavior.
- **Dependencies/integration role:** Used by activities management UI (`activityconfig.cpp`, `ui/*.qml`).
- **Risks:** Deletion confirmation and `%1` activity-name insertion must remain clear and safe.
- **Study notes:** Compare with activity-manager policy wording in other locales/modules for privacy/power options.

## `sources/desktop/plasma-desktop/po/ca/kcm_baloofile.po`
- **Purpose:** Localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** Index mode choices (none/names/content), hidden-files toggle, include/exclude locations, pause/resume/delete index data flow, progress formatting.
- **Dependencies/integration role:** UI strings for Baloo indexer control and status.
- **Risks:** “Delete index data” warning is high-impact and must stay unambiguous; storage-space placeholder `%1` critical.
- **Study notes:** Validate consistency with KRunner/search modules where indexing impact is described.

## `sources/desktop/plasma-desktop/po/ca/kcm_desktoppaths.po`
- **Purpose:** Localization for Desktop Paths KCM (XDG-like user folders).
- **Important symbols/config:** Labels/tooltips for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects and path chooser action.
- **Dependencies/integration role:** Text for folder-location settings consumed system-wide by file dialogs/apps.
- **Risks:** Mislabeling folders can create user data-placement confusion.
- **Study notes:** Check terminology alignment with Dolphin/file-picker UI strings.

## `sources/desktop/plasma-desktop/po/ca/kcm_device_automounter.po`
- **Purpose:** Localization for automount settings of removable devices.
- **Important symbols/config:** Per-device columns (`On Login`, `On Attach`), remembered/unknown device policy, “Forget Device” behavior.
- **Dependencies/integration role:** UI and model strings (`DeviceAutomounterKCM.ui`, `DeviceModel.cpp`) for Solid/automounter policy control.
- **Risks:** Policy text is nuanced; mistranslation can invert security/usability expectations.
- **Study notes:** Verify consistency with solid-actions and removable-media behavior in Plasma notifications.

## `sources/desktop/plasma-desktop/po/ca/kcm_gamecontroller.po`
- **Purpose:** Localization for Game Controller KCM (device info, button/axis state, pointer/keyboard emulation option).
- **Important symbols/config:** Enumerations for controller types/brands/connections; dynamic status labels (`PRESSED`, `Value`, `State`).
- **Dependencies/integration role:** Used by device/model classes and QML device-inspection UI.
- **Risks:** Hardware taxonomy strings may age quickly; one notable mismatch: English “Sony Dualsense” maps to Catalan “Sony Dualshock”.
- **Study notes:** Recheck brand/model mapping entries against upstream enums.

## `sources/desktop/plasma-desktop/po/ca/kcm_kded.po`
- **Purpose:** Localization for KDE service manager KCM (`kded6`) start/stop/autoload management.
- **Important symbols/config:** Error paths for start/stop and save-notify, service filters (all/running/not running), startup vs load-on-demand grouping.
- **Dependencies/integration role:** Frontend for background service control and status messaging.
- **Risks:** Operational failure strings should preserve `%1` diagnostic payload.
- **Study notes:** Confirm consistency with systemd/service-management terminology in related modules.

## `sources/desktop/plasma-desktop/po/ca/kcm_keyboard.po`
- **Purpose:** Localization for keyboard layouts/model/repeat/switching/shortcuts KCM and keyboard preview app.
- **Important symbols/config:** Layout switching actions, numlock startup policy, repeat delay/rate units, “spare layouts”, scope of layout switching, legacy X11 shortcuts guidance.
- **Dependencies/integration role:** Serves multiple UI surfaces (`main.qml`, `Switching.qml`, `LayoutDialog.qml`, `tastenbrett`).
- **Risks:** Complex behavioral options can be misread if wording is not tight; X11/Wayland nuance is important.
- **Study notes:** Compare with `plasma.keyboardlayout` applet strings for layout naming consistency.

## `sources/desktop/plasma-desktop/po/ca/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (applications/commands/services/common actions).
- **Important symbols/config:** Import/export schemes (`*.kksrc`), conflict-resolution dialogs, add/edit command workflows, default vs custom shortcut management.
- **Dependencies/integration role:** Frontend for global accelerator daemon and shortcut models.
- **Risks:** Conflict dialogs with multiple placeholders are high-risk for grammatical/order errors.
- **Study notes:** Validate action-category naming with standard shortcut model (`File/Edit/View/...`) for consistency.

## `sources/desktop/plasma-desktop/po/ca/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings.
- **Important symbols/config:** Position (top/center), history mode (disabled/suggestions/autocomplete), per-activity clear history, plugin-configuration jump.
- **Dependencies/integration role:** KRunner KCM UI integrating activity context and plugin page.
- **Risks:** Activity-specific clear-history label `%1` must remain explicit to avoid unintended deletion scope confusion.
- **Study notes:** Compare with `kcm_plasmasearch.po` plugin terminology.

## `sources/desktop/plasma-desktop/po/ca/kcm_landingpage.po`
- **Purpose:** Localization for Settings landing page quick personalization (theme, behavior, animation speed, click mode).
- **Important symbols/config:** `kdeglobals` kcfg entries for color scheme, single-click, auto look-and-feel, animation factor.
- **Dependencies/integration role:** Acts as gateway UI linking to appearance/behavior KCMs.
- **Risks:** Light/dark automatic tooltip with `%1/%2` theme names must remain natural and precise.
- **Study notes:** Keep click-behavior wording aligned with `kcm_workspace.po`.

## `sources/desktop/plasma-desktop/po/ca/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management and KRunner plugin installer.
- **Important symbols/config:** Favorite vs available plugin lists, install/uninstall flows, script/package confirmation dialogs, risk acceptance actions.
- **Dependencies/integration role:** Integrates KRunner/Application Launcher/Overview plugin enablement and plugin installation backend (PackageKit/script/zypper paths).
- **Risks:** Security-warning text is critical; inaccurate translation can reduce informed consent quality.
- **Study notes:** Review consistency of “install script risk” language across KDE software-center style dialogs.

## `sources/desktop/plasma-desktop/po/ca/kcm_recentFiles.po`
- **Purpose:** Localization for activity/recent-files retention and purge policy KCM.
- **Important symbols/config:** Retention duration (months/forever), forget windows (hour/day/everything), allowlist/blocklist app modes.
- **Dependencies/integration role:** Frontend to `kactivitymanagerd` plugin settings (`kcfg` keys for what/which apps to remember).
- **Risks:** Data-retention semantics are privacy-sensitive; “exclude apps not on list” must stay unambiguous.
- **Study notes:** Cross-check with Activities and Kicker “recent” feature vocabulary.

## `sources/desktop/plasma-desktop/po/ca/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, session restore mode, ignored apps, firmware reboot target).
- **Important symbols/config:** `smserversettings.kcfg` entries, UEFI/firmware restart requests, login restore policies.
- **Dependencies/integration role:** Bridges UI to session manager behavior and firmware-reboot integration.
- **Risks:** Firmware actions are potentially disruptive; failure/success notices must be clear.
- **Study notes:** Validate ignored-app identifier instructions (desktop file IDs vs executable names on X11).

## `sources/desktop/plasma-desktop/po/ca/kcm_solid_actions.po`
- **Purpose:** Localization for custom Solid device actions editor.
- **Important symbols/config:** Predicate types (property/content conjunction/disjunction/interface), command expansions (`%f`, `%d`, `%i`), action add/edit/remove.
- **Dependencies/integration role:** Supports rule-based device action definitions and desktop file generation helpers.
- **Risks:** Predicate/condition wording is technical and easy to mistranslate; invalid-action parsing messages are key for debugging.
- **Study notes:** Check translation consistency for logical operators (“all/any”) across UI and predicate summary messages.

## `sources/desktop/plasma-desktop/po/ca/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection KCM.
- **Important symbols/config:** Special “None” theme semantics, preview/remove actions, delete constraints for active/system themes.
- **Dependencies/integration role:** UI for selecting and managing splash themes including download path.
- **Risks:** Delete restrictions must be explicit to avoid user confusion.
- **Study notes:** Ensure consistency of “Get New…” wording with other KNewStuff-backed modules.

## `sources/desktop/plasma-desktop/po/ca/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet KCM (display mapping, stylus/pad action mapping, calibration, tester).
- **Important symbols/config:** Orientation/map mode enums, action dialog modes (keyboard/mouse/pen/scroll/defer/disabled), calibration flow with timeout, tester event formats.
- **Dependencies/integration role:** Connects backend tablet capabilities with rich QML configuration and diagnostics.
- **Risks:** Complex multi-mode input mapping can be misconfigured if wording is ambiguous; placeholder/event formatting must remain exact.
- **Study notes:** Validate consistency between stylus/pad naming and action-target phrasing across tabs.

## `sources/desktop/plasma-desktop/po/ca/kcm_touchpad.po`
- **Purpose:** Localization for touchpad KCM including backend error handling and gesture/click/scroll configuration.
- **Important symbols/config:** Backend diagnostics (Wayland/X11), enable/disable policies, edge/two-finger scrolling, tap-to-click and drag options, click-method variants.
- **Dependencies/integration role:** UI over touchpad backends (`kwin_wayland`, `xlib`) with device hotplug messaging.
- **Risks:** Similar options with subtle differences (right-click/middle-click/tap variants) are prone to ambiguity.
- **Study notes:** Keep terminology aligned with `kcmmouse.po` for shared concepts (acceleration, speed, swapped buttons).

## `sources/desktop/plasma-desktop/po/ca/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen assignment KCM.
- **Important symbols/config:** Device enabled toggle, target display selection, automatic mapping option.
- **Dependencies/integration role:** Maps touchscreens to displays in multi-monitor setups.
- **Risks:** Mapping terms must remain explicit (device vs display) to prevent misconfiguration.
- **Study notes:** Compare mapping labels with tablet display mapping wording for consistency.

## `sources/desktop/plasma-desktop/po/ca/kcm_workspace.po`
- **Purpose:** Localization for workspace behavior defaults (tooltips/OSD, scrolling model, click/open behavior, middle-click paste, DnD, tablet mode).
- **Important symbols/config:** `kdeglobals`, `kwinsettings`, `plasmasettings` keys; restart-required notice for middle-click paste.
- **Dependencies/integration role:** Cross-cutting KCM influencing many Plasma interactions.
- **Risks:** Cross-app caveats (“some apps may not honor”) should stay precise; restart requirement must be visible.
- **Study notes:** Align duplicated click behavior text with `kcm_landingpage.po`.

## `sources/desktop/plasma-desktop/po/ca/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM (manual time/date, NTP, timezone, privilege-sensitive operations).
- **Important symbols/config:** `dateandtime.ui` tabs/controls, backend failure messages for NTP/time/timezone setting.
- **Dependencies/integration role:** Connects UI to system time services with root/admin implications.
- **Risks:** Admin-rights explanation is long and critical; failure messages should preserve action clarity.
- **Study notes:** Check terminology consistency with other system-level KCMs for permission/error language.

## `sources/desktop/plasma-desktop/po/ca/kcmmouse.po`
- **Purpose:** Localization for mouse KCM (general behavior + extra button bindings).
- **Important symbols/config:** Device enable/swap/middle-click emulation, pointer acceleration/speed, wheel-like middle-button scroll, extra-button keybinding capture flow.
- **Dependencies/integration role:** Backend-driven device config plus binding editor dialog.
- **Risks:** Input-capture prompts for extra buttons require clear state transitions to avoid user confusion.
- **Study notes:** Keep common pointer/scroll wording harmonized with touchpad KCM.

## `sources/desktop/plasma-desktop/po/ca/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced QtQuick rendering settings used by Plasma.
- **Important symbols/config:** SceneGraph backend (`Automatic/OpenGL/Software/Vulkan`), GL core profile force, render loop (`Basic/Threaded`).
- **Dependencies/integration role:** Expert-oriented KCM affecting QtQuick rendering behavior globally for Plasma.
- **Risks:** Safety warning is essential; mistranslation could understate breakage risk.
- **Study notes:** Verify technical capitalization/spelling for graphics APIs in Catalan locale policy.

## `sources/desktop/plasma-desktop/po/ca/knetattach.po`
- **Purpose:** Localization for network-folder wizard (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** Wizard step guidance, protocol-specific field requirements, save/connect actions, optional icon and encryption flags.
- **Dependencies/integration role:** Assists creation of remote-location entries and immediate connection attempts.
- **Risks:** Protocol guidance text must match required fields exactly; connection-failure message is generic.
- **Study notes:** Revisit outdated phrasing for modern SMB/WebDAV expectations if upstream UI evolved.

## `sources/desktop/plasma-desktop/po/ca/org.kde.plasma.emojier.po`
- **Purpose:** Localization for Emoji Selector app.
- **Important symbols/config:** Category names, search/history, skin-tone menu, copy character/description actions, “select variant” dialogs.
- **Dependencies/integration role:** Clipboard-centric utility with category navigation and recent usage storage.
- **Risks:** Emoji skin-tone labels must remain consistent and culturally neutral; copied-notification `%1` placeholder is key.
- **Study notes:** Validate category taxonomy against latest Unicode naming conventions used upstream.

## `sources/desktop/plasma-desktop/po/ca/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma SDDM login theme.
- **Important symbols/config:** Login fields/buttons, session/layout choosers, power actions, caps-lock warning, virtual keyboard toggle, login failure status.
- **Dependencies/integration role:** Used at display-manager login screen where clarity is mission-critical.
- **Risks:** Authentication/power action labels are high-impact; any ambiguity can cause lockout/reboot mistakes.
- **Study notes:** Ensure action verbs are consistent with Plasma session KCM and power-menu terms.

## `sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet configuration and context menus.
- **Important symbols/config:** Config pages (Location/Icons/Filter), sorting/arrangement/view modes, preview plugins, desktop folder warnings, file operations context actions.
- **Dependencies/integration role:** Core desktop icon/folder-view interaction layer integrating file manager actions and desktop UX.
- **Risks:** Very large string surface; repeated concepts (sort/alignment/icon size) increase inconsistency risk.
- **Study notes:** Cross-check with Dolphin terminology for operations like refresh/open/properties/trash/restore.

## `sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel containment editing overlay.
- **Important symbols/config:** Widget remove/configure/alternatives, spacer width/flexible-size controls, add-widgets entry point.
- **Dependencies/integration role:** Used in panel edit mode and widget layout operations.
- **Risks:** Edit-mode accessibility descriptions should remain explicit.
- **Study notes:** Keep action labels aligned with desktop containment overlay equivalents.

## `sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout indicator applet configuration.
- **Important symbols/config:** Display style choice (codes/flags), missing-flag placeholder, shortcut to open keyboard layouts KCM.
- **Dependencies/integration role:** Small applet tightly linked to `kcm_keyboard`.
- **Risks:** Very short UI text; truncation-sensitive.
- **Study notes:** Keep “layouts” terminology identical to keyboard KCM to reduce user confusion.

## `sources/desktop/plasma-desktop/po/ca/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker application launcher (menu/dashboard modes).
- **Important symbols/config:** Favorites/actions, activity-scoped behavior, config options for sorting/categories/search/dark-mode preference, “New!” app badges.
- **Dependencies/integration role:** Frontline app-launch UX integrating activity manager, recent/frequent models, search providers.
- **Risks:** Many behavior toggles with subtle distinctions; category/recent/frequent semantics must remain clear.
- **Study notes:** Compare “recent/frequent” wording with `kcm_recentFiles.po` and `kcm_krunnersettings.po` for consistency.

