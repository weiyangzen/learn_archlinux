# Research: sources/desktop/plasma-desktop/po/uk/kcm_device_automounter.po

Source group: `group-012357-03b6b2aa3543`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/uk/kaccess.po`
- **Purpose:** Ukrainian localization for `kaccess` (runtime accessibility notifier/gesture handler), especially AccessX state changes and confirmation dialogs.
- **Important symbols/config:** Modifier/lock key state messages (`Shift/Ctrl/Alt/Meta/Super/Hyper/AltGraph`, `Caps/Num/Scroll Lock`), AccessX feature toggles (`Slow/Bounce/Sticky/Mouse keys`), and multi-placeholder confirmation strings (`%1..%4`).
- **Dependencies/integration role:** Bound to `kaccess.cpp`/`main.cpp` message IDs; feeds user-facing runtime notifications and dialog text in Plasma accessibility flows.
- **Risks:** `PO-Revision-Date` (2020) is much older than `POT-Creation-Date` (2026), so untranslated/new strings are likely; high risk around placeholder correctness and plural/grammar consistency in complex activation/deactivation prompts.
- **Study notes:** Large `#~` obsolete block documents removed legacy UI (bell/visible bell/form pages), useful for migration/history analysis.

## `sources/desktop/plasma-desktop/po/uk/kcm_access.po`
- **Purpose:** Ukrainian localization for Accessibility KCM (`kcm_access`) and its QML pages.
- **Important symbols/config:** Extensive `.kcfg` labels for AccessX, bell, keyboard filters, mouse keys, screen reader, zoom/magnifier, invert, shake pointer, colorblindness correction; many accessibility-context `msgctxt` entries.
- **Dependencies/integration role:** Strings map to `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, and QML UI modules (`ActivationShortcuts.qml`, `Bell.qml`, etc.).
- **Risks:** Very broad surface area increases regression risk for placeholder/plural consistency (`%1 ms`, `%1 min`, `%1 px`); Orca/gsettings error strings require precise wording to support troubleshooting.
- **Study notes:** Recent translation (`2026-05`) suggests active maintenance; obsolete strings reveal recent UX taxonomy/wording changes.

## `sources/desktop/plasma-desktop/po/uk/kcm_activities.po`
- **Purpose:** Localization for Activities KCM editor/list/delete workflows.
- **Important symbols/config:** Activity create/edit/delete UI, per-activity options (tracking usage, power behavior), shortcut assignment labels.
- **Dependencies/integration role:** Used by `activityconfig.cpp` and `ui/ActivityEditor.qml` + `ui/main.qml`.
- **Risks:** Mostly low technical risk; main risk is semantic clarity of destructive action prompts (delete confirmations).
- **Study notes:** Obsolete entries capture older privacy/history-heavy Activities UI that appears reduced in current module.

## `sources/desktop/plasma-desktop/po/uk/kcm_baloofile.po`
- **Purpose:** Localization for file indexing/search KCM (Baloo file search controls).
- **Important symbols/config:** Indexer pause/resume, disable indexing, delete index data warning with `%1` disk-space placeholder, scope choices (none/names-only/names+contents), include hidden files.
- **Dependencies/integration role:** Tied to `ui/main.qml`; text explains effects on KRunner/launcher and KDE metadata display.
- **Risks:** High UX risk if warning strings are imprecise (data deletion/reindex cost); state labels (`Indexed`/`Not indexed`) must remain unambiguous.
- **Study notes:** Obsolete entries show prior restart-required behavior and older structure.

## `sources/desktop/plasma-desktop/po/uk/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user folders/path mapping KCM.
- **Important symbols/config:** Folder labels/tooltips for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects; “Choose new location”.
- **Dependencies/integration role:** QML-driven (`ui/main.qml`, `ui/UrlRequester.qml`), likely backing XDG user-dirs style configuration.
- **Risks:** Medium: wrong wording can cause user confusion about default save/open targets and sharing semantics.
- **Study notes:** Obsolete entries preserve older move-confirmation workflows and autostart-path UI.

## `sources/desktop/plasma-desktop/po/uk/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount policy KCM.
- **Important symbols/config:** Global/known-device automount semantics, “Forget Device”, per-device toggles (`On Login`, `On Attach`), device grouping states.
- **Dependencies/integration role:** Mixed `.ui` (Qt Widgets) and C++ (`DeviceModel.cpp`) strings; integrates with device identity (`UDI: %1`) and policy explanations.
- **Risks:** High policy-risk wording: subtle differences between “unknown”, “known”, login attach behavior can lead to privacy/security mistakes.
- **Study notes:** Obsolete text shows older Plasma 5 branding and broader option set; useful for behavior-change diffs.

## `sources/desktop/plasma-desktop/po/uk/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller settings/test KCM.
- **Important symbols/config:** Device/controller type enums, connection types (USB/Bluetooth), button/axis labels, state text (`PRESSED`), pointer+keyboard emulation toggle.
- **Dependencies/integration role:** Strings from `device.cpp`, models (`axesmodel`, `buttonmodel`, `devicemodel`), and `ui/main.qml`.
- **Risks:** Enum coverage risk when upstream adds new controller types/buttons; mistranslating control labels degrades hardware diagnostics.
- **Study notes:** Includes usability warning about sleep/lock behavior while using controller in non-game contexts.

## `sources/desktop/plasma-desktop/po/uk/kcm_kded.po`
- **Purpose:** Localization for background services manager KCM (`kded6` service control).
- **Important symbols/config:** Start/stop failure messages, save/apply notification failures, service filters (`All/Running/Not Running`), startup vs load-on-demand groups.
- **Dependencies/integration role:** C++ backend error paths (`kcmkded.cpp`) plus QML controls (`ui/main.qml`) for runtime/service startup toggles.
- **Risks:** Operational risk if error strings are unclear; user may misdiagnose service manager failures.
- **Study notes:** Obsolete strings provide historical context from older kcmkded UI and wording.

## `sources/desktop/plasma-desktop/po/uk/kcm_keyboard.po`
- **Purpose:** Localization for keyboard hardware/layout/repeat/switching KCM.
- **Important symbols/config:** Layout switching actions/bindings, model labels, repeat delay/rate units, layout list operations, spare layouts, switching policy, legacy shortcut notes.
- **Dependencies/integration role:** C++ (`bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, preview tool) and many QML screens (`main.qml`, `Switching.qml`, etc.).
- **Risks:** High due to shortcut text precision and policy semantics (window/app/desktop/global scope); malformed labels or placeholder handling can misconfigure input behavior.
- **Study notes:** Contains important warning text for preview failures when model/layout/variant combos are incompatible.

## `sources/desktop/plasma-desktop/po/uk/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (applications, commands, services, common actions).
- **Important symbols/config:** Conflict resolution dialogs (`Reassign`), import/export schemes (`*.kksrc`), command/script add/edit flows, default vs custom shortcut columns.
- **Dependencies/integration role:** Backend model errors (`globalaccelmodel`, `kcm_keys.cpp`) + QML management UI (`ui/main.qml`, `ShortcutActionDelegate.qml`).
- **Risks:** Critical: ambiguous conflict prompts may cause unintended shortcut reassignment; unsaved/export states and deletion-undo wording must be exact.
- **Study notes:** Strong accessibility labeling (`accessible`, `whatsthis`) indicates UI is optimized for assistive tech; preserve context tags carefully.

## `sources/desktop/plasma-desktop/po/uk/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings KCM.
- **Important symbols/config:** Position (`Top`/`Center`), history modes (disabled/suggestions/autocomplete), activity-scoped history clearing, plugin config launcher.
- **Dependencies/integration role:** QML-only surface (`ui/main.qml`), linked functionally to KRunner history and activity context.
- **Risks:** Low-medium; one visible string (“Enable suggestions”) appears translated as “Пропонувати переклад” (looks semantically off for search suggestions).
- **Study notes:** Compact module; obsolete block shows removed activation/history options.

## `sources/desktop/plasma-desktop/po/uk/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing/quick-settings page.
- **Important symbols/config:** `.kcfg` keys around color scheme, single-click behavior, automatic light/dark look-and-feel switching, animation speed.
- **Dependencies/integration role:** QML (`ui/main.qml`, `LookAndFeelBox.qml`) for quick toggles and links into broader appearance/behavior KCMs.
- **Risks:** Medium: wording around click behavior inversion (“opens vs selects”) must be crystal clear to avoid accidental UX changes.
- **Study notes:** Obsolete entries indicate telemetry/feedback messaging was previously present.

## `sources/desktop/plasma-desktop/po/uk/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management and plugin installation flows.
- **Important symbols/config:** Favorites vs available plugins, KRunner config entrypoint, install/uninstall confirmation/security dialogs, script/PackageKit/zypper error messages.
- **Dependencies/integration role:** Includes both KCM UI (`plasmasearch/ui/main.qml`) and installer helper binaries/classes (`plugininstaller/*`).
- **Risks:** High security/operations risk: confirmation dialogs must accurately communicate script/package trust implications and irreversible actions.
- **Study notes:** Good corpus for studying KDE’s secure-install UX language patterns.

## `sources/desktop/plasma-desktop/po/uk/kcm_recentFiles.po`
- **Purpose:** Localization for recent-files/activity history retention KCM.
- **Important symbols/config:** Retention durations (`Forever`, month plurals), quick forget actions (last hour/day/everything), app inclusion/exclusion list controls.
- **Dependencies/integration role:** `kactivitymanagerd` plugin settings keys + widget UI (`RecentFiles.ui`) + logic in `kcm_recentFiles.cpp`.
- **Risks:** Medium-high privacy risk if retention/clear-history wording is misunderstood; pluralization correctness is important for duration UI.
- **Study notes:** `PO-Revision-Date` (2024) older than 2025 POT, so translation freshness gap likely.

## `sources/desktop/plasma-desktop/po/uk/kcm_smserver.po`
- **Purpose:** Localization for session manager KCM (logout confirmation, restore mode, firmware reboot request).
- **Important symbols/config:** `smserversettings.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), firmware setup toggle messages, ignored-apps syntax guidance.
- **Dependencies/integration role:** QML settings UI integrates session restore policy and firmware-restart request flow.
- **Risks:** High impact wording: restore-mode differences (last logout vs manually saved vs empty) and firmware-entry options must remain unambiguous.
- **Study notes:** Inline help specifies separator formats for ignored apps and X11-specific executable-name behavior.

## `sources/desktop/plasma-desktop/po/uk/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (custom actions triggered by device predicates).
- **Important symbols/config:** Predicate editing concepts (`Property Match`, conjunction/disjunction, interface match), command placeholders (`%f`, `%d`, `%i`), validation errors.
- **Dependencies/integration role:** Qt Widgets UI (`ActionEditor.ui`, `SolidActions.ui`) and C++ predicate/action logic (`PredicateItem`, `SolidActions`).
- **Risks:** Very high correctness risk: mistranslating predicate semantics or placeholder docs can break user-authored automations or cause unsafe command execution assumptions.
- **Study notes:** Older translation snapshot (2021) against 2026 POT suggests potential missing/new strings.

## `sources/desktop/plasma-desktop/po/uk/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection KCM.
- **Important symbols/config:** “None” mode, active-theme deletion constraints, preview and remove actions, “Get New” acquisition.
- **Dependencies/integration role:** C++ policy messages (`kcm.cpp`), `splashscreensettings.kcfg`, and QML list/actions.
- **Risks:** Low-medium; primary risk is destructive-action clarity (cannot remove active/system-installed themes).
- **Study notes:** Module is straightforward; obsolete entries map to older naming/buttons (`Uninstall`, legacy descriptions).

