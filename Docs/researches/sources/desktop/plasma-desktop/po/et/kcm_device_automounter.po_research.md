# Research: sources/desktop/plasma-desktop/po/et/kcm_device_automounter.po

Source group: `group-012043-30f6f911a254`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/et/kaccess.po`
- **Purpose:** Estonian localization for the standalone Accessibility helper (`kaccess`) that reacts to AccessX gestures and modifier/lock key state changes.
- **Important symbols/config:** Strings map heavily to `kaccess.cpp` gesture flows (activate/deactivate slow/bounce/sticky/mouse keys, confirmation dialogs, notifications) plus shortcut category/action names.
- **Dependencies:** KDE i18n (`kde-format`, `msgctxt`), runtime integration with keyboard accessibility features and notification/dialog UI.
- **Integration role:** User-facing safety layer for accidental gesture triggers; translated warnings directly affect whether users can recover from unexpected keyboard behavior changes.
- **Risks:** PO is old (`PO-Revision-Date: 2019`) vs POT 2026; several obsolete/fuzzy entries indicate drift and possible partial English fallback.
- **Study notes:** Verify plural/context correctness for multi-feature activation prompts and ensure AccessX explanatory text remains semantically precise in Estonian.

## `sources/desktop/plasma-desktop/po/et/kcm_access.po`
- **Purpose:** Estonian translations for the Accessibility KCM (System Settings module), including keyboard/mouse filters, bell, screen reader, zoom/invert, shake pointer, colorblindness correction.
- **Important symbols/config:** Many `.kcfg` labels and QML strings (`ui/*.qml`), plus backend error text (`kcmaccess.cpp`) for Orca launch and gsettings failures.
- **Dependencies:** KCM UI (QML), KWin effects toggles, Orca tooling, and accessibility plugin settings.
- **Integration role:** Primary settings surface for accessibility workflows; translation quality impacts discoverability of assistive features.
- **Risks:** Large number of empty `msgstr` and `fuzzy` items means significant untranslated 2026 UI; inconsistent terminology likely across pages.
- **Study notes:** Prioritize untranslated accessibility-critical controls (`Enable`, tracking options, shortcut behavior, zoom/reader controls) and validate technical terms (Wayland-only hints, modifier tracking).

## `sources/desktop/plasma-desktop/po/et/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activities, privacy/power/switching options).
- **Important symbols/config:** `activityconfig.cpp` title/branding and `ui/ActivityEditor.qml`, `ui/main.qml` controls for metadata and behavior toggles.
- **Dependencies:** KDE Activities subsystem and activity switching shortcuts.
- **Integration role:** Defines user mental model for per-activity workspace setup.
- **Risks:** Some fuzzy/new strings; PO last revised 2020 while POT is 2026.
- **Study notes:** Confirm consistency between “Activity Manager”, “Activity Settings”, and deletion confirmation phrasing to avoid destructive-action ambiguity.

## `sources/desktop/plasma-desktop/po/et/kcm_baloofile.po`
- **Purpose:** Estonian localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** QML text for indexer pause/resume, index-data deletion warning, indexing scope (`nothing`, `names only`, `names+contents`), include/exclude locations.
- **Dependencies:** Baloo indexer state/progress and KRunner/launcher search integration.
- **Integration role:** Explains search-performance/privacy tradeoffs to end users.
- **Risks:** Multiple fuzzy items and old revision date can leave critical warnings partially untranslated.
- **Study notes:** Check clarity of irreversible actions (“Delete Index Data”) and status labels (“Indexed/Not indexed”) since these drive user trust in indexing state.

## `sources/desktop/plasma-desktop/po/et/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user-folder path configuration (Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** QML labels/tooltips for XDG-like folders and shared/template/project paths.
- **Dependencies:** System Settings KCM + filesystem path chooser component (`UrlRequester.qml`).
- **Integration role:** Governs defaults used by file dialogs and related apps.
- **Risks:** Many fuzzy entries; wording drift from older “path” terminology to newer “folder” phrasing.
- **Study notes:** Validate consistency with current KDE folder naming conventions and ensure tooltip semantics match actual behavior (default open/save locations).

## `sources/desktop/plasma-desktop/po/et/kcm_device_automounter.po`
- **Purpose:** Estonian strings for removable-device automount policy KCM.
- **Important symbols/config:** Device list behavior, per-device overrides (`On Login`, `On Attach`), remembered vs unknown device policy, and “Forget Device”.
- **Dependencies:** Solid hardware model (`DeviceModel.cpp`) and UI form (`DeviceAutomounterKCM.ui`).
- **Integration role:** Security/usability control point for external storage auto-availability.
- **Risks:** Fuzzy text around “unknown devices” option can invert meaning if mistranslated.
- **Study notes:** Re-verify negation-heavy strings (checked vs unchecked behavior) and terminology for attached/disconnected/all known devices.

## `sources/desktop/plasma-desktop/po/et/kcm_kded.po`
- **Purpose:** Localization for background services manager KCM (`kded6`).
- **Important symbols/config:** Start/stop failure messages, service state filters, startup auto-load toggles, and inline warnings.
- **Dependencies:** KDE Service Manager daemon (`kded6`) and QML list UI.
- **Integration role:** Operational control for startup and on-demand services.
- **Risks:** Legacy `kded5` wording remains in old/fuzzy history; incorrect daemon naming can confuse diagnostics.
- **Study notes:** Confirm all user-visible references now consistently target `kded6` and keep action labels clear for risky service toggles.

## `sources/desktop/plasma-desktop/po/et/kcm_keyboard.po`
- **Purpose:** Estonian localization for keyboard hardware/layout/repeat and switching KCM.
- **Important symbols/config:** Global shortcut names (`bindings.cpp`), layout dialogs, switching behavior policies, spare layouts, preview warnings.
- **Dependencies:** XKB model/layout data, shortcut system, QML pages (`main.qml`, `Switching.qml`, `LayoutDialog.qml`).
- **Integration role:** Central input-language and typing behavior configuration module.
- **Risks:** Mixed old/new terminology and fuzzy labels can break shortcut comprehension; warning text about unsupported geometry is critical.
- **Study notes:** Audit consistency for “layout vs variant vs model”, and verify accessibility strings for shortcut configuration actions.

## `sources/desktop/plasma-desktop/po/et/kcm_keys.po`
- **Purpose:** Localization for global shortcuts management KCM.
- **Important symbols/config:** Conflict-resolution dialog text, import/export scheme flow, custom command editing, category grouping, shortcut delegate UI.
- **Dependencies:** Global shortcut daemon/service, model classes (`globalaccelmodel`, `basemodel`, `standardshortcutsmodel`), QML editor.
- **Integration role:** Governs system-wide shortcut UX and conflict handling.
- **Risks:** Conflict prompts are high-impact; mistranslation could cause unintended reassignment.
- **Study notes:** Prioritize precision in reassignment dialogs and destructive actions (“remove all shortcuts”, deletion undo states).

## `sources/desktop/plasma-desktop/po/et/kcm_krunnersettings.po`
- **Purpose:** Estonian translations for KRunner behavior settings (position, history mode, plugin configuration entry points).
- **Important symbols/config:** Position radio group, history modes (`disabled`, `suggestions`, `auto-complete`), activity-scoped history clearing.
- **Dependencies:** KRunner settings UI and plugin configuration linkage.
- **Integration role:** Controls search interaction defaults across launcher-style surfaces.
- **Risks:** Fuzzy entries around history behavior can miscommunicate privacy implications.
- **Study notes:** Check that “suggestions” vs “auto-complete” distinctions are linguistically clear and privacy-preserving.

## `sources/desktop/plasma-desktop/po/et/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing/overview page quick controls (theme, animation speed, click behavior shortcuts to other KCMs).
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` keys (color scheme, single-click, automatic light/dark look-and-feel switching).
- **Dependencies:** Global theme/look-and-feel packages and shared KDE globals settings.
- **Integration role:** First-touch UX for common appearance/behavior settings.
- **Risks:** New automatic day/night theme strings may remain untranslated or ambiguous.
- **Study notes:** Verify succinctness and clarity for quick-toggle labels where space is constrained.

## `sources/desktop/plasma-desktop/po/et/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management and plugin installation workflow.
- **Important symbols/config:** Favorite/available plugin grouping, toolbar actions (“Configure KRunner”, “Get New Plugins”), installer warnings/confirmation dialogs.
- **Dependencies:** KRunner plugin ecosystem, PackageKit/script-based installer jobs, terminal execution feedback.
- **Integration role:** Security-sensitive path for adding/removing search plugins.
- **Risks:** Installation risk warnings must be exact; weak translation can reduce user awareness of script/binary trust boundaries.
- **Study notes:** Review all confirmation dialogs (`Accept Risk And Continue`, missing uninstall script warnings) for legal/security clarity.

## `sources/desktop/plasma-desktop/po/et/kcm_recentFiles.po`
- **Purpose:** Localization for recent files/activity history retention settings.
- **Important symbols/config:** Retention duration labels, clear-history scopes, remember policy across all/specific/no applications, blocklist semantics.
- **Dependencies:** `kactivitymanagerd` plugin settings and QtWidgets UI (`RecentFiles.ui`).
- **Integration role:** Privacy and recency behavior control for activity history.
- **Risks:** “Exclude applications not on the list” is fuzzy; logic inversion risk is high.
- **Study notes:** Validate all remember/forget options against actual backend behavior to prevent accidental over-collection.

## `sources/desktop/plasma-desktop/po/et/kcm_smserver.po`
- **Purpose:** Localization for session management (logout confirmation, restore mode, ignored apps, firmware reboot-to-setup).
- **Important symbols/config:** `smserversettings.kcfg` keys and QML inline firmware status/error strings.
- **Dependencies:** Session manager and firmware setup request path (UEFI/BIOS handoff).
- **Integration role:** Defines login restore strategy and shutdown UX defaults.
- **Risks:** Similar but distinct “UEFI firmware settings” vs generic “firmware setup screen” text can confuse platforms.
- **Study notes:** Ensure ignored-app identifier instructions (desktop file ID vs executable) remain technically accurate and readable.

## `sources/desktop/plasma-desktop/po/et/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (legacy QtWidgets KCM).
- **Important symbols/config:** Action editor dialogs, predicate/parameter type labels, command token documentation (`%f`, `%d`, `%i`), parse/validation errors.
- **Dependencies:** Solid device interfaces, predicate parser/model classes, desktop-file generation tooling.
- **Integration role:** Advanced automation hooks for device-triggered actions.
- **Risks:** Old PO (2016) and technical vocabulary; mistranslation can misconfigure predicates or command templates.
- **Study notes:** Re-check exact semantics of logical operators (“conjunction/disjunction”) and placeholder tokens in command help text.

## `sources/desktop/plasma-desktop/po/et/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection KCM.
- **Important symbols/config:** “None” option description, preview/remove actions, delete restrictions (active/system-installed themes).
- **Dependencies:** Splash theme model and preview execution path.
- **Integration role:** Startup branding customization UX.
- **Risks:** Deletion constraints are safety-critical; unclear wording may imply removable when not allowed.
- **Study notes:** Confirm tooltips clearly distinguish “cannot delete active” vs “cannot delete system-installed”.

## `sources/desktop/plasma-desktop/po/et/kcm_touchpad.po`
- **Purpose:** Localization for touchpad/pointer-device settings KCM (Wayland/X11 backends).
- **Important symbols/config:** Backend errors (`kwin_wayland`, `xlib`), device enablement, typing-disable, click emulation, scrolling modes, tapping/dragging gestures.
- **Dependencies:** Input backend selection, libinput/X11 capabilities, QML control surface.
- **Integration role:** Core laptop input behavior and accessibility/usability tuning.
- **Risks:** Many nuanced gesture options; translation ambiguity can cause misconfigured click/scroll behavior.
- **Study notes:** Validate phrasing for mutually exclusive right/middle-click emulation options and warnings about added latency/game interference.

## `sources/desktop/plasma-desktop/po/et/kcm_workspace.po`
- **Purpose:** Localization for general workspace behavior (tooltips, OSD, scrolling, click mode, drag-and-drop, tablet mode, middle-click paste).
- **Important symbols/config:** QML groups plus `workspaceoptions_*settings.kcfg` keys for KDE/KWin/Plasma settings.
- **Dependencies:** Plasma shell behavior, KWin input settings, shared globals.
- **Integration role:** Cross-cutting defaults affecting many applications/components.
- **Risks:** Some settings are advisory (“apps may not honor”); mistranslation can create false expectations.
- **Study notes:** Pay special attention to sentence-fragment pairs (`part of sentence`) so Estonian grammar remains natural when assembled in UI.

## `sources/desktop/plasma-desktop/po/et/kcmkclock.po`
- **Purpose:** Estonian localization for Date & Time KCM (system time/date/timezone, automatic sync).
- **Important symbols/config:** UI tab labels, auto date/time checkbox, help text, backend failure strings for NTP/time/timezone changes.
- **Dependencies:** Time-setting backend privileges, timezone management, optional NTP tooling.
- **Integration role:** System-level clock configuration, potentially privilege-gated.
- **Risks:** PO revision is old (2019) vs POT 2026; operational failure messages must stay precise for troubleshooting.
- **Study notes:** Review legacy NTP-related obsolete strings against current implementation to avoid maintaining stale terminology.

