# Research: sources/desktop/plasma-desktop/po/pt_BR/kcm_device_automounter.po

Source group: `group-012208-78afb2db1636`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/pt_BR/kaccess.po`
- **Purpose:** Brazilian Portuguese localization for the `kaccess` runtime accessibility helper (AccessX gestures, modifier/lock key state feedback, screen reader toggle, confirmation dialogs).
- **Important symbols/config:** High-density strings tied to `kaccess.cpp` state transitions (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), multi-placeholder confirmation prompts (`%1`…`%4`), and shortcut category naming.
- **Dependencies/integration:** Consumed by KDE i18n lookup at runtime; tightly coupled to `kaccess.cpp` message IDs and contexts.
- **Risks:** `PO-Revision-Date` (2020) is much older than `POT-Creation-Date` (2026), so untranslated/new strings are likely; placeholder/order mistakes in activation/deactivation prompts can break UX clarity.
- **Study notes:** Contains many obsolete (`#~`) strings from older UI; useful for historical behavior comparison but should not be treated as active surface.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_access.po`
- **Purpose:** Localization for the Accessibility KCM (`kcm_access`), including keyboard/mouse access features, zoom/magnifier, invert, colorblindness correction, shake pointer, and Orca integration.
- **Important symbols/config:** Extensive `kcfg` labels (feature toggles and numeric parameters), QML tab/category labels, pluralized unit suffixes (`ms`, `min`, `px`), and Wayland/X11 capability text.
- **Dependencies/integration:** Bridges C++ backend (`kcmaccess.cpp`) and many QML files (`ui/*.qml`); also reflects dependencies on KWin effects and Orca (`gsettings`, `orca --setup` errors).
- **Risks:** Very broad UI coverage increases chance of terminology drift/inconsistency; accessibility wording quality directly affects discoverability and safe feature use.
- **Study notes:** Good canonical source for current Plasma accessibility feature taxonomy and user-facing language.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_activities.po`
- **Purpose:** Localization for Activities KCM editor/list management (create, edit, delete activities and per-activity behavior flags).
- **Important symbols/config:** `ActivityEditor.qml` form fields (`Icon`, `Name`, `Description`), privacy/power-related toggles, and delete-confirmation dialog strings with `%1`.
- **Dependencies/integration:** Used by activity manager UI; likely connected to Activity Manager daemon/settings via the KCM backend.
- **Risks:** Semantics of “tracking file and app use” vs privacy expectations are sensitive; translation must preserve exact opt-in meaning.
- **Study notes:** Active string set is small and focused; many legacy privacy/history strings are now obsolete in this file.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_baloofile.po`
- **Purpose:** Localization for file indexing/search KCM (Baloo front-end controls).
- **Important symbols/config:** Indexer control actions (pause/resume/delete index), indexing modes (none/names-only/names+contents), hidden-file toggle, include/exclude location management.
- **Dependencies/integration:** Integrates with Baloo indexer state/progress and impacts KRunner/launcher metadata behavior (explicitly described in strings).
- **Risks:** Destructive action text (“Delete Index Data”) must remain unambiguous; inaccurate translation can cause accidental expensive reindex operations.
- **Study notes:** Clear user-impact messaging around storage and rebuild cost; useful for mapping operational vs configurational actions.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user directory path settings KCM.
- **Important symbols/config:** Path labels/tooltips for Desktop, Documents, Downloads, Videos, Pictures, Music, Public, Templates, Projects; reusable URL requester action text.
- **Dependencies/integration:** Works with XDG-like path settings and file dialog defaults across Plasma apps.
- **Risks:** Terminology must distinguish folder purpose from implementation path; mistranslation can mislead data-placement behavior.
- **Study notes:** Modern strings are concise and accessibility-oriented; old move-confirmation workflow is preserved only in obsolete entries.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount policy KCM.
- **Important symbols/config:** Per-device overrides (“On Login”, “On Attach”), remembered vs unknown device policy, “Forget Device” behavior, and model grouping labels.
- **Dependencies/integration:** Binds UI (`.ui`) and `DeviceModel.cpp` states/tooltips; depends on Solid/udisks-like device identity and remembered-state persistence.
- **Risks:** Policy text is nuanced; mistranslation can invert security/usability expectations (auto-mount trusted-only vs all removable).
- **Study notes:** Includes explicit UDI display string and per-state explanatory tooltips useful for debugging automount decisions.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller KCM (device detection, metadata, live input inspection, and desktop-pointer/keyboard emulation permission).
- **Important symbols/config:** Controller/device type enumerations, connection type labels, button/axis status, and safety note about sleep/lock behavior.
- **Dependencies/integration:** Tied to backend device classification (`device.cpp`, models) plus QML UI for per-device telemetry.
- **Risks:** Vendor/type labels can become stale; incorrect mapping labels reduce troubleshooting value for unsupported/unknown hardware.
- **Study notes:** Strong indicator of SDL-like controller taxonomy exposure in Plasma UI.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_kded.po`
- **Purpose:** Localization for background services manager KCM (`kded6`) startup/runtime controls.
- **Important symbols/config:** Service start/stop error surfaces, service filter states (all/running/not running), startup vs load-on-demand sectioning, and auto-restart notice.
- **Dependencies/integration:** Depends on communication with `kded6`; includes explicit failure notification string for save/apply propagation.
- **Risks:** Error clarity is critical; one string appears to contain a source typo (“saved changed”), which may propagate into localized UX.
- **Study notes:** Useful for identifying operational model: toggle startup autoload separately from immediate run state.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_keyboard.po`
- **Purpose:** Localization for keyboard hardware/layout/repeat and switching behavior KCM.
- **Important symbols/config:** Layout management actions, NumLock startup policy, key repeat delay/rate units, switching scope policy, OSD toggle, shortcut and legacy shortcut UI, preview subsystem messages.
- **Dependencies/integration:** Interacts with XKB model/layout data, shortcut system, and layout preview app (`tastenbrett`).
- **Risks:** High shortcut/behavior complexity; translation must preserve distinction between global shortcuts and legacy X11 options.
- **Study notes:** Includes detailed failure message for geometry preview mismatch, valuable for diagnosing model/layout incompatibilities.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (applications, commands/scripts, services, common actions).
- **Important symbols/config:** Conflict-resolution dialogs with rich placeholders, import/export scheme flows (`*.kksrc`), command/script creation UI, default vs custom shortcut presentation.
- **Dependencies/integration:** Requires global shortcuts daemon/service communication; backend models (`globalaccelmodel`, `standardshortcutsmodel`) drive group/action structure.
- **Risks:** Conflict dialog placeholder ordering is high-stakes; mistranslation can prompt wrong reassignment decisions.
- **Study notes:** Captures full lifecycle: discover, edit, add command, export/import, and deferred deletion/undo semantics.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings KCM (position, history/suggestion mode, history clearing, plugin settings handoff).
- **Important symbols/config:** Radio groups for screen position and history behavior; per-activity history clear menu labels.
- **Dependencies/integration:** Integrates with activity context and delegates plugin configuration to search plugin KCM.
- **Risks:** Subtle distinction between “suggestions” and “auto-complete” must be retained for correct user expectation.
- **Study notes:** Represents a narrowed/split settings surface compared with older combined search KCM.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_landingpage.po`
- **Purpose:** Localization for Settings landing/quick-settings page (theme mode, animation speed, click behavior, links to common KCMs).
- **Important symbols/config:** `kcfg` keys for color scheme, single-click behavior, automatic look-and-feel switching, animation factor; quick-toggle labels in QML.
- **Dependencies/integration:** Reads/writes global KDE settings (`kdeglobals`-related keys) and links outward to appearance/behavior modules.
- **Risks:** Behavioral phrasing (“click selects” vs “click opens”) must be exact to avoid accidental workflow changes.
- **Study notes:** Combines policy toggles and navigation shortcuts; acts as user-facing abstraction over multiple deeper KCMs.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management (favorites, enabled plugins, installation/uninstallation pipeline messaging).
- **Important symbols/config:** Favorites vs available plugin lists, toolbar actions (`Configure KRunner`, `Get New Plugins`), and extensive plugin installer confirmation/error flows.
- **Dependencies/integration:** Ties into KRunner plugin ecosystem, PackageKit/script-based installer backends, and file operations (`copy/remove`) for plugin artifacts.
- **Risks:** Security confirmations must remain precise; ambiguous translation can lower caution around script/binary installation risk.
- **Study notes:** Contains robust operational/error vocabulary useful for installer-path testing and support documentation.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_recentFiles.po`
- **Purpose:** Localization for recent-files/activity-history retention KCM.
- **Important symbols/config:** Retention horizon labels (hour/day/month/forever), what-to-remember policy, application include/exclude lists, and clear-history UI.
- **Dependencies/integration:** References `kactivitymanagerd` plugin settings (`kactivitymanagerd_plugins_settings.kcfg`) and a Qt Widgets UI form (`RecentFiles.ui`).
- **Risks:** `PO-Revision-Date` (2025-02) predates `POT-Creation-Date` (2025-11), indicating possible untranslated additions.
- **Study notes:** Good source for retention policy options and wording consistency with activities/privacy features.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, session restore mode, ignored apps, firmware-entry-on-restart).
- **Important symbols/config:** `smserversettings.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), session restore mode explanations, firmware setup toggles/messages.
- **Dependencies/integration:** Integrates with session manager behavior and reboot-to-firmware capability exposed by platform services.
- **Risks:** “Ignored applications” syntax guidance (desktop ID vs executable on X11) is technical; mistranslation can cause ineffective exclusions.
- **Study notes:** Rich explanatory text documents manual session save UX and helps map modern Plasma restore model.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (rule/predicate-based action definition and command execution).
- **Important symbols/config:** Predicate parameter types (property match, conjunction/disjunction, interface match), command expansion tokens (`%f`, `%d`, `%i`), and validation/error dialogs.
- **Dependencies/integration:** Connected to Solid device interfaces, action desktop file generation tooling, and UI editors (`ActionEditor.ui`, `SolidActions.ui`).
- **Risks:** Predicate/condition language is logically dense; translation errors can produce misconfigured automations.
- **Study notes:** Older module style (Qt Widgets) with explicit rule engine semantics; useful for understanding legacy device-action architecture.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection KCM.
- **Important symbols/config:** Theme list actions (`Get New`, preview, remove), guardrails for non-removable active/system themes, and `kcfg` keys for current theme.
- **Dependencies/integration:** Integrates with Plasma theme package management and preview rendering.
- **Risks:** Deletion constraints must stay explicit to prevent confusion about why some entries cannot be removed.
- **Study notes:** Minimal, action-oriented surface; suitable for quick end-to-end UI sanity checks.

## `sources/desktop/plasma-desktop/po/pt_BR/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet KCM (device mapping, stylus/pad actions, calibration, testing).
- **Important symbols/config:** Action type matrix (keyboard/mouse/pen/scroll/disabled/defer), screen mapping modes, orientation enums, pressure curve/range controls, calibration workflow and timeout warning, tester event log labels.
- **Dependencies/integration:** Coupled to tablet backend in `kcmtablet.cpp` and extensive QML views (`DisplayTab`, `StylusTab`, `PadTab`, `Calibration`, `Tester`); depends on compositor/input stack capabilities.
- **Risks:** High technical density and many placeholders/units increase localization error surface; incorrect action labels can cause input misconfiguration.
- **Study notes:** Strong reference for modern tablet feature scope in Plasma, including left-handed mode, per-button remapping, and custom calibration lifecycle.

