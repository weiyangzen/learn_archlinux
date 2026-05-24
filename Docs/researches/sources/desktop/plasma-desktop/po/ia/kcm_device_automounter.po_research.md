# Research: sources/desktop/plasma-desktop/po/ia/kcm_device_automounter.po

Source group: `group-012083-1f52801b9837`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ia/kaccess.po`
- **Purpose:** Interlingua strings for `kaccess` runtime accessibility feedback (AccessX toggles, modifier/lock-key state, gesture confirmations, screen-reader shortcut).
- **Important symbols/config:** `kaccess.cpp` messages for Sticky/Slow/Bounce/Mouse keys, confirmation dialog choices, dynamic `%1..%4` activation/deactivation prompts, `main.cpp` metadata.
- **Dependencies:** KDE notification/dialog stack, keyboard accessibility subsystem, global shortcut category “Accessibility”.
- **Integration role:** User-facing text layer for the daemon/tool that reacts to keyboard gestures and accessibility state changes.
- **Risks:** PO is old (`PO-Revision-Date: 2020`) vs 2026 template; several “inactive” lock-key strings appear mistranslated as “active”; legacy/fuzzy removed strings suggest drift.
- **Study notes:** Validate all lock-state pairs and pluralized/dependent prompt variants against current `kaccess.cpp` behavior.

## `sources/desktop/plasma-desktop/po/ia/kcm_access.po`
- **Purpose:** Interlingua localization for the Accessibility KCM (QML UI + KConfig labels + runtime errors).
- **Important symbols/config:** Many `.kcfg` entries (keyboard, bell, screen reader, color correction, zoom, shake pointer, invert), QML pages (`ActivationShortcuts`, `Bell`, `KeyboardFilters`, `ZoomMagnifier`, etc.), Orca launch/gsettings error strings.
- **Dependencies:** KWin effects, Orca/gsettings, notification KCM, Wayland/X11 feature gating (zoom scroll gestures).
- **Integration role:** Central user configuration surface for Plasma accessibility features.
- **Risks:** Very high string volume; quality issues (typos, grammar, at least one truncated translation) can break clarity in assistive settings.
- **Study notes:** Audit by functional tab; prioritize safety-critical toggles (screen reader, sticky/slow keys, visual/audible bell).

## `sources/desktop/plasma-desktop/po/ia/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activity, permissions/behavior toggles).
- **Important symbols/config:** `ActivityEditor.qml` fields (icon/name/description), toggles for tracking/screen-off/sleep behavior, shortcut assignment, delete confirmation.
- **Dependencies:** Activity Manager backend and activity metadata/shortcut handling.
- **Integration role:** UI text for lifecycle and per-activity behavior controls.
- **Risks:** Small file but includes behavior-sensitive wording (“allow tracking”, power behavior) where ambiguity affects privacy/energy expectations.
- **Study notes:** Compare current active strings vs many removed legacy privacy/history strings to understand feature evolution.

## `sources/desktop/plasma-desktop/po/ia/kcm_baloofile.po`
- **Purpose:** Interlingua UI for File Search indexing (Baloo) settings.
- **Important symbols/config:** Pause/Resume indexer, “delete index data” warning with `%1` freed space, indexing modes (none/names/content), hidden files toggle, include/exclude locations, status strings.
- **Dependencies:** Baloo indexer service; KRunner/launcher metadata consumers.
- **Integration role:** User control layer for indexing scope/performance/privacy tradeoffs.
- **Risks:** Destructive action wording must be exact; mistranslation could cause accidental index deletion or incorrect expectations.
- **Study notes:** Verify terminology consistency for “index”, “search”, “hidden files”, and include/exclude folder actions.

## `sources/desktop/plasma-desktop/po/ia/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user-folder path settings.
- **Important symbols/config:** Labels/tooltips for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects plus “Choose new location”.
- **Dependencies:** XDG user directories / file chooser requester component.
- **Integration role:** Defines user-facing descriptions for default save/open locations across Plasma apps.
- **Risks:** Folder-description inaccuracies can mislead data placement behavior.
- **Study notes:** Check consistency of “folder/path/location” terminology and grammatical clarity for default-use explanations.

## `sources/desktop/plasma-desktop/po/ia/kcm_device_automounter.po`
- **Purpose:** Interlingua strings for removable-device automount policy KCM.
- **Important symbols/config:** Per-device toggles (“On Login”, “On Attach”), remember/forget device semantics, unknown-device policy checkbox, device filtering states, UDI display.
- **Dependencies:** Solid device model, session/login attach events, removable-media detection.
- **Integration role:** Textual policy surface for global and per-device automount overrides.
- **Risks:** Policy strings are subtle; any polarity mistake (“unknown devices” vs “only remembered”) can invert security/usability expectations.
- **Study notes:** Re-verify translated checkbox text against original logic in `DeviceAutomounterKCM.ui` and `DeviceModel.cpp`.

## `sources/desktop/plasma-desktop/po/ia/kcm_gamecontroller.po`
- **Purpose:** Localization for Game Controller KCM diagnostics/config.
- **Important symbols/config:** Device/controller type enums, connection type, button/axis labels, pressed state, “allow as pointer/keyboard” feature and warning text.
- **Dependencies:** Controller input backend and Plasma input mapping layer.
- **Integration role:** Presents controller capabilities/state and desktop-integration toggle.
- **Risks:** Hardware-label mistranslations (buttons/axes/types) can confuse mapping and troubleshooting.
- **Study notes:** Keep vendor/product names literal; verify action-oriented strings (pointer/keyboard mode warning).

## `sources/desktop/plasma-desktop/po/ia/kcm_kded.po`
- **Purpose:** Interlingua strings for KDE background services manager (`kded6`) KCM.
- **Important symbols/config:** Start/stop failure errors, save-notify failure, service filters (All/Running/Not Running), startup auto-load toggle text.
- **Dependencies:** `kded6` daemon/service manager and service metadata.
- **Integration role:** UI copy for controlling service lifecycle and startup behavior.
- **Risks:** Error phrasing quality impacts supportability; at least one awkward source/translation phrase around “saved changes”.
- **Study notes:** Validate operational verbs (start/stop/load) for consistency across buttons, statuses, and tooltips.

## `sources/desktop/plasma-desktop/po/ia/kcm_keyboard.po`
- **Purpose:** Localization for keyboard model/layout/switching KCM and preview helper.
- **Important symbols/config:** Layout switching actions, model naming, repeat delay/rate controls, layout list management, spare layouts, switching policy scope, OSD toggle, legacy X11 shortcuts notes.
- **Dependencies:** XKB model/layout data, global shortcut system, keyboard preview (`tastenbrett`), X11/Wayland behavior differences.
- **Integration role:** Primary keyboard layout behavior and shortcut configuration text.
- **Risks:** Complex technical guidance strings; mistranslation can cause layout/shortcut conflicts and incorrect policy expectations.
- **Study notes:** Focus on switching-policy and shortcut semantics; verify the long geometry-failure diagnostic text.

## `sources/desktop/plasma-desktop/po/ia/kcm_keys.po`
- **Purpose:** Interlingua localization for Global Shortcuts KCM.
- **Important symbols/config:** Categories (Applications/Commands/System Services/Common Actions), conflict-resolution dialogs, import/export `.kksrc`, custom command/script editor, shortcut delegate states.
- **Dependencies:** Global shortcuts daemon/service, component action registries, file dialogs.
- **Integration role:** User-facing management of system-wide key bindings.
- **Risks:** Conflict dialogs must preserve actor/action placeholders correctly; import/export and deletion copy must be unambiguous.
- **Study notes:** Validate `%1..%5` placeholder ordering in reassignment prompts and accessibility labels.

## `sources/desktop/plasma-desktop/po/ia/kcm_krunnersettings.po`
- **Purpose:** Localization for high-level KRunner behavior settings.
- **Important symbols/config:** Screen position (Top/Center), history mode tri-state (disabled/suggestions/auto-complete), clear history scope per activity, plugin configuration entrypoint.
- **Dependencies:** KRunner history storage and activity context, separate plugin KCM.
- **Integration role:** Lightweight behavioral front-end for launcher/search experience.
- **Risks:** History-mode wording affects user privacy expectations.
- **Study notes:** Cross-check terminology with `kcm_plasmasearch.po` to avoid overlapping/conflicting language.

## `sources/desktop/plasma-desktop/po/ia/kcm_landingpage.po`
- **Purpose:** Interlingua strings for “Quick Settings” landing page.
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` entries (color scheme, single click, automatic look-and-feel by time, animation factor), quick toggles and navigation to other settings pages.
- **Dependencies:** KDE globals settings, look-and-feel package switching.
- **Integration role:** Entry hub for common appearance/behavior toggles.
- **Risks:** Time-based automatic theme description must remain precise to avoid user surprise.
- **Study notes:** Verify consistency between “theme”, “look and feel”, and light/dark automatic tooltip text.

## `sources/desktop/plasma-desktop/po/ia/kcm_plasmasearch.po`
- **Purpose:** Localization for search plugin management and plugin installer flow.
- **Important symbols/config:** Favorite/available plugin sections, configure KRunner/get-new-plugins actions, installer/uninstaller job messages, script/package security confirmations.
- **Dependencies:** KRunner plugin framework, PackageKit/zypper/script installers, terminal execution paths.
- **Integration role:** Enables/disables/reorders search plugins and mediates plugin installation trust UX.
- **Risks:** Security prompt text is high-stakes; mistranslation can weaken informed-consent decisions.
- **Study notes:** Review all installation-warning variants and action buttons (“Accept Risk”, “View Script/File/Source Directory”).

## `sources/desktop/plasma-desktop/po/ia/kcm_recentFiles.po`
- **Purpose:** Interlingua UI for recent-files/activity-history retention settings.
- **Important symbols/config:** `kactivitymanagerd` scoring plugin config labels, retention presets (“last hour/day/everything”), per-app remember/block modes, clear history notification.
- **Dependencies:** `kactivitymanagerd` resources/scoring plugin.
- **Integration role:** Privacy/history policy editor for recent documents/activity traces.
- **Risks:** Old translation date vs newer POT suggests potential stale coverage.
- **Study notes:** Validate retention-unit/plural forms and blocked-by-default behavior wording.

## `sources/desktop/plasma-desktop/po/ia/kcm_smserver.po`
- **Purpose:** Localization for session management (login/logout restore policy) and firmware-restart options.
- **Important symbols/config:** `smserversettings.kcfg` (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), restore-mode radio options, ignored apps syntax help, firmware setup toggles and restart feedback.
- **Dependencies:** Plasma session manager, launcher integration for “Save Session”, firmware/UEFI restart request path.
- **Integration role:** Governs session persistence and reboot-to-firmware UX.
- **Risks:** Misworded restore/firmware options can trigger unexpected startup behavior or reboot targets.
- **Study notes:** Check X11-specific ignored-app guidance and terminology around logout vs session restore.

## `sources/desktop/plasma-desktop/po/ia/kcm_solid_actions.po`
- **Purpose:** Interlingua strings for Solid device actions editor (legacy-style Qt UI).
- **Important symbols/config:** Action editor fields (name/command/icon/predicate), predicate parameter types (property/content/device-interface match), command expansion tokens `%f/%d/%i`, parser errors.
- **Dependencies:** Solid device interfaces, predicate parser/evaluator, desktop-file generation tooling.
- **Integration role:** Defines conditional automations when devices are attached and match predicates.
- **Risks:** Very old PO revision (2021) vs 2026 POT; command-template misunderstandings can produce unsafe or broken actions.
- **Study notes:** Revalidate token help text and predicate semantics (“all/any contained properties”).

## `sources/desktop/plasma-desktop/po/ia/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection KCM.
- **Important symbols/config:** “None” option + explanatory text, preview/remove actions, non-deletable constraints (active/system-installed), settings keys for current theme.
- **Dependencies:** KSplash theme system and Get-New-Things integration.
- **Integration role:** User-facing management of startup splash visual theme.
- **Risks:** Deletion constraints must be clear to prevent confusion/support noise.
- **Study notes:** Confirm tooltip distinctions between “cannot delete active” and “cannot delete system-installed”.

## `sources/desktop/plasma-desktop/po/ia/kcm_tablet.po`
- **Purpose:** Comprehensive tablet/stylus/pad localization.
- **Important symbols/config:** Input-sequence labels, orientation/mapping modes, display mapping strategies, pen/pad action dialog types, calibration workflow and rollback timer, tester event log format.
- **Dependencies:** Tablet input stack, multi-display geometry, calibration backend, per-device capabilities (pen/pad rings/dials/buttons).
- **Integration role:** Full configuration surface for drawing tablet behavior and diagnostics.
- **Risks:** Complex interaction vocabulary (dial/ring/up/down keybinds, pressure curve) is error-prone; calibration messaging is safety-critical.
- **Study notes:** Validate all action-mode labels and calibration instructions; ensure `%`/coordinate placeholders remain intact.

## `sources/desktop/plasma-desktop/po/ia/kcm_touchpad.po`
- **Purpose:** Localization for touchpad settings KCM across backends.
- **Important symbols/config:** Backend error states (X11/Wayland), general toggles (enable/disable while mouse/typing), click behavior modes, pointer/scroll speed and acceleration, scrolling method/direction, tap/drag and multi-finger click mapping.
- **Dependencies:** Xlib and KWin Wayland backends, pointer-device hotplug handling.
- **Integration role:** Main touchpad behavior tuning and diagnostics.
- **Risks:** High semantic density and many mutually exclusive options; mistranslation can invert gestures/click assignments.
- **Study notes:** Check polarity-sensitive strings (“invert”, “disable”, “press both”) and backend error text clarity.

## `sources/desktop/plasma-desktop/po/ia/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen device mapping KCM.
- **Important symbols/config:** Device selector, enabled state, target display selection, “Automatic” mapping label.
- **Dependencies:** Touchscreen device enumeration and display geometry mapping backend.
- **Integration role:** Minimal UI for associating touch input with displays.
- **Risks:** Placeholder help text mentions external touchpad (likely wording mismatch for touchscreen context).
- **Study notes:** Audit for terminology consistency (`touchscreen` vs `touchpad`) and keep geometry-format placeholders exact.

