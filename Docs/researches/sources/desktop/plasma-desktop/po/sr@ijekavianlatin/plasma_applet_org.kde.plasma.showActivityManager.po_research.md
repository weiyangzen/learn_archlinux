# Research: sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012293-84dddf8bbcaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kaccess.po`
- **Purpose:** Serbian (ijekavian latin) localization for the `kaccess` accessibility helper (AccessX keyboard features, confirmations, and notifications).
- **Important symbols/config:** Metadata (`Plural-Forms`, `X-Text-Markup: kde4`), key state strings (`Shift/Control/Alt/...`), AccessX activation/deactivation prompts, and shortcut category labels from `kaccess.cpp`/`main.cpp`.
- **Dependencies/integration:** Bound to runtime messages in `kaccess.cpp` and app metadata in `main.cpp`; integrates with KDE accessibility gesture/notification flows.
- **Risks:** `PO-Revision-Date` is old (2016) vs POT 2026; includes `#, fuzzy` entries and potential untranslated/new strings.
- **Study notes:** Review grammar-transform syntax (`|/|`, `$[aku ...]`) used for Serbian inflection correctness in parameterized prompts.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_access.po`
- **Purpose:** Localization for the Accessibility KCM (keyboard, bell, mouse navigation, zoom/magnifier, screen reader, color correction, invert, shake pointer).
- **Important symbols/config:** Extensive strings tied to many `.kcfg` schemas and QML pages (`ActivationShortcuts.qml`, `Bell.qml`, `ZoomMagnifier.qml`, etc.); includes Orca setup error strings.
- **Dependencies/integration:** Integrates with KWin effects, Orca (`gsettings`, `orca --setup`), notification settings, shortcut configuration, and accessibility backend settings.
- **Risks:** Large number of empty `msgstr` and `fuzzy` markers indicate major translation lag relative to 2026 UI; higher chance of mixed-language UX.
- **Study notes:** Prioritize high-visibility categories (sidebar titles, toggles, safety warnings) and pluralized units (`ms`, `min`) for consistency.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activities and per-activity behavior).
- **Important symbols/config:** Strings for `ActivityEditor.qml` and `main.qml` (name/description/icon, privacy/power behavior, switch shortcut, deletion confirmation).
- **Dependencies/integration:** Hooks into Activity Manager and activity lifecycle UI flows.
- **Risks:** Several `fuzzy`/empty translations; semantics around delete-confirmation and privacy toggles are user-critical.
- **Study notes:** Verify terminology alignment between “activity” actions (create/save/delete/switch) and older Serbian phrasing.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_baloofile.po`
- **Purpose:** Localization for File Search (Baloo) settings UI.
- **Important symbols/config:** Indexer control actions (pause/resume/delete index), indexing modes (none/names/names+contents), include/exclude locations, status/progress labels.
- **Dependencies/integration:** Integrates with Baloo indexer, KRunner, launcher search, and KDE metadata display.
- **Risks:** Many untranslated 2026 strings; warning dialogs about deleting index data must be clear to avoid accidental expensive reindexing.
- **Study notes:** Keep terminology consistent for “index”, “indexing”, and “locations” to reduce user confusion.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_desktoppaths.po`
- **Purpose:** Localization for desktop/user standard folder paths KCM.
- **Important symbols/config:** Labels/tooltips for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects and “Choose new location”.
- **Dependencies/integration:** Maps to XDG-like user directory configuration used across KDE file dialogs and defaults.
- **Risks:** Mostly untranslated modern strings; incorrect folder-role wording can mislead default save/open behavior expectations.
- **Study notes:** Confirm consistent translation of “folder” vs “directory” across this and other KCMs.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount policy KCM.
- **Important symbols/config:** UI help text for global automount policy, per-device overrides (`On Login`, `On Attach`), and “Forget Device”.
- **Dependencies/integration:** Works with Solid device model (`DeviceModel.cpp`) and system-known device state (attached/disconnected/all).
- **Risks:** Policy wording changed from old behavior; fuzzy strings may invert meaning (“unknown devices” checkbox) if not reviewed carefully.
- **Study notes:** Validate logical negations in automount options; this file contains historically revised semantics.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_kded.po`
- **Purpose:** Localization for managing KDE background services (`kded6`).
- **Important symbols/config:** Start/stop failure messages, service filter groups (all/running/not running), startup toggle labels, inline status notices.
- **Dependencies/integration:** Directly tied to kded service manager and dynamic service auto-start/stop behavior after config apply.
- **Risks:** Untranslated/fuzzy operational error strings reduce diagnosability during service failures.
- **Study notes:** Pay extra attention to concise, actionable wording for failure and status-change notices.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_keyboard.po`
- **Purpose:** Localization for keyboard KCM (layouts, switching behavior, repeat settings, model selection, bindings, preview tool).
- **Important symbols/config:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, and extensive QML (`Switching.qml`, `LayoutDialog.qml`, `main.qml`).
- **Dependencies/integration:** Integrates with XKB layout stack, per-window/app/global switching policy, OSD, shortcut systems, and preview app (`tastenbrett`).
- **Risks:** Large old translation base with many new fuzzy/untranslated strings; shortcut and policy wording must remain precise.
- **Study notes:** Cross-check terminology for “layout”, “variant”, “switching”, and “legacy shortcuts” across X11/Wayland contexts.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings (position, history mode, plugin configuration entry).
- **Important symbols/config:** History mode radio options (disabled/suggestions/autocomplete), clear-history scopes (all activities/current activity), plugin config action.
- **Dependencies/integration:** Integrates with KRunner UI behavior and activity-aware history storage.
- **Risks:** Sparse but important UX strings; untranslated options can obscure privacy/history behavior.
- **Study notes:** Ensure distinction between “suggestions” and “auto-complete” is preserved in Serbian.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management KCM.
- **Important symbols/config:** Favorite vs available plugin lists, KRunner config shortcut, “Get New Plugins”, plugin installer/uninstaller security and failure dialogs.
- **Dependencies/integration:** Connects KRunner/Application Launcher/Overview plugin enablement and plugininstaller jobs (script/PackageKit/RPM workflows).
- **Risks:** Security-warning strings are high impact; untranslated warnings weaken safe decision-making for plugin installation.
- **Study notes:** Prioritize trust/risk phrasing and install/uninstall outcome clarity.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_smserver.po`
- **Purpose:** Localization for session management (logout confirmation, restore policy, firmware reboot options).
- **Important symbols/config:** `smserversettings.kcfg` entries and QML strings for session restore modes, ignored apps, firmware/UEFI next-boot actions.
- **Dependencies/integration:** Integrates with session manager, launcher “Save Session” UX, and firmware reboot request support.
- **Risks:** Ambiguous translation here can cause unexpected session restore or firmware-entry behavior.
- **Study notes:** Verify command-like instructions for ignored app identifiers (desktop file IDs/executables) remain exact.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (rules/conditions/commands for device-triggered actions).
- **Important symbols/config:** `ActionEditor` UI labels, predicate types (`Property Match`, conjunction/disjunction, interface match), command expansion variables (`%f`, `%d`, `%i`).
- **Dependencies/integration:** Uses Solid device interfaces and predicate parsing (`PredicateItem`, `SolidActions.cpp`) to execute context actions.
- **Risks:** Technical condition wording errors can cause misconfigured or unsafe auto-actions.
- **Study notes:** Keep predicate/boolean logic terminology consistent and explicit; this module is configuration-heavy.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_splashscreen.po`
- **Purpose:** Localization for Splash Screen KCM (theme selection, preview, removal, download).
- **Important symbols/config:** “None” option semantics, active-theme deletion constraints, `splashscreensettings.kcfg` (`theme`, `engine`).
- **Dependencies/integration:** Integrates with splash theme packages and “Get New…” theme retrieval flow.
- **Risks:** Untranslated constraints may lead users to confusion about why removal is disabled.
- **Study notes:** Ensure “preview failed” and deletion restrictions are clear and non-ambiguous.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_touchpad.po`
- **Purpose:** Localization for touchpad KCM across Wayland/X11 backends.
- **Important symbols/config:** Backend/runtime errors (`kwin_wayland`, `xlibbackend`), device state messages, and extensive QML options (pointer speed, accel, scrolling, tap/click mappings).
- **Dependencies/integration:** Integrates with input backends, dynamic device hotplug, and device-specific setting dialogs.
- **Risks:** Safety/usability options (disable while typing, natural scrolling, click mapping) need precise translation; many new strings still empty/fuzzy.
- **Study notes:** Review gesture/click terminology consistency with mouse KCM to avoid contradictory mental models.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcm_workspace.po`
- **Purpose:** Localization for general workspace behavior (tooltips, OSD, scrolling, click behavior, drag/drop, tablet mode, middle-click paste).
- **Important symbols/config:** QML groups plus `.kcfg` entries across `kdeglobals`, KWin, and Plasma settings namespaces.
- **Dependencies/integration:** Bridges Plasma UI behavior, KWin input behavior, and restart-required settings.
- **Risks:** Cross-component settings can be misunderstood if labels are vague; many strings are newly added and untranslated.
- **Study notes:** Track wording that forms split sentences in UI (“part of sentence” contexts) to preserve grammatical correctness.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM (manual date/time, timezone, automatic sync/NTP).
- **Important symbols/config:** `dateandtime.ui`, `dtime.cpp`, and `main.cpp` error messages for NTP/time/timezone operations.
- **Dependencies/integration:** Requires privileged operations and system time services; affects whole system.
- **Risks:** Legacy translation with old phrasing; operational errors should remain clear because actions are privileged and global.
- **Study notes:** Validate consistency between “time server/NTP” legacy terms and current auto-time wording.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/kcmmouse.po`
- **Purpose:** Localization for mouse/pointer device KCM (general pointer behavior and extra button bindings).
- **Important symbols/config:** Backend error handling, device hotplug/disconnect messages, QML for speed/accel/scrolling and extra-button keybinding capture.
- **Dependencies/integration:** Integrates with Wayland/X11 input backends and keybinding subsystem for mouse extra buttons.
- **Risks:** New UI strings mostly untranslated; binding prompts must be unambiguous to prevent misbinding.
- **Study notes:** Harmonize wording with touchpad module for shared concepts (pointer speed, acceleration, scrolling inversion).

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (`knetattach`) creating remote folder links (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** Wizard step texts, protocol-specific guidance, save/connect actions, optional encryption and icon creation.
- **Dependencies/integration:** Integrates with KDE remote URL handling and user shortcuts/bookmarks to network resources.
- **Risks:** Older translation; protocol guidance text must remain accurate to avoid connection/setup errors.
- **Study notes:** Verify protocol names and localized acronyms remain understandable for mixed technical users.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet configuration and context actions.
- **Important symbols/config:** Config pages (Location/Icons/Filter), folder model actions (`Refresh`, `Move to Trash`, `Show Target`), sorting/arrangement/icon-size menus.
- **Dependencies/integration:** Ties Plasma desktop icon view behavior with file model, Trash handling, previews, and activity-linked locations.
- **Risks:** Very large surface area; partial fuzzy/untranslated strings can fragment core desktop UX.
- **Study notes:** Pay attention to repeated shared terms (sort/alignment/arrangement/preview) to keep menu coherence.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker launcher applet (favorites/categories/search/presentation options).
- **Important symbols/config:** JS action labels (`Add/Remove Favorites`, activity scope), config toggles for categories/search/appearance, “New!” badge strings.
- **Dependencies/integration:** Integrates with app model, favorites store, activity model, search plugins, and KMenuEdit.
- **Risks:** Many new UI strings and accessibility contexts; untranslated badges/tooltips degrade discoverability.
- **Study notes:** Compare terminology with Kickoff file to keep launcher-family consistency.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher applet (tabbed launcher, favorites/apps/places/session-power actions).
- **Important symbols/config:** Configurable icon/label/sidebar position/layout mode, search plugin config action, “New!” application badges, leave buttons.
- **Dependencies/integration:** Shares backend concepts with Kicker; integrates with user settings, power/session actions, and app/category models.
- **Risks:** Accessibility/help strings are extensive and mostly modern; stale translation increases mixed-language UI in critical launcher.
- **Study notes:** Review sidebar/right-left option wording carefully (two mirrored radio groups present).

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet (IM list, actions, appearance).
- **Important symbols/config:** Orientation/font/icon-size settings, context menu actions (`Configure Input Method`, `Reload Config`, `Exit Input Method`), empty-menu placeholder.
- **Dependencies/integration:** Integrates with input method framework controller and panel rendering constraints.
- **Risks:** Small file but operational actions are sensitive; fuzzy strings can make destructive actions unclear.
- **Study notes:** Ensure imperative action verbs are short and distinct in menu contexts.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Display options (text modes, layout), navigation behavior, current desktop/activity selection behavior, tooltip window-count plurals.
- **Dependencies/integration:** Integrates with virtual desktops, activities, and window state model (including minimized counts).
- **Risks:** Old revision (2016) and fuzzy entries; plural/tooltips are correctness-sensitive.
- **Study notes:** Validate plural forms in window-count strings and activity vs desktop terminology split.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for “Show Activity Manager” panel applet.
- **Important symbols/config:** Appearance config (current activity icon/name), tooltip text indicating current activity and action entry.
- **Dependencies/integration:** Thin wrapper around Activity Manager invocation and activity state display.
- **Risks:** Minimal file, but outdated translation can still create visible inconsistency in panel controls.
- **Study notes:** Keep wording aligned with `kcm_activities.po` and pager activity terminology.

### `sources/desktop/plasma-desktop/po/sr@ijekavianlatin/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for show-desktop/minimize-all applet, including “peek at desktop”.
- **Important symbols/config:** Action labels for toggling restore/minimize and peek start/stop; tooltip subtitles for behavior explanation.
- **Dependencies/integration:** Integrates with window manager actions (minimize/restore/temporary move-away behavior).
- **Risks:** State-dependent actions can confuse users if translations don’t clearly distinguish toggle states.
- **Study notes:** Ensure “restore” vs “stop peeking” semantics are distinct and consistent with other window-management UI.

