# Research: sources/desktop/plasma-desktop/po/nl/kcm_device_automounter.po

Source group: `group-012160-619d6bad9b48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/nl/kaccess.po`
- **Purpose:** Dutch localization for the `kaccess` accessibility helper (AccessX toggles, modifier/lock-key state notifications, activation gesture confirmations, screen reader toggle action).
- **Key symbols/config:** Strings map to `kaccess.cpp` and `main.cpp` (e.g., Slow/Bounce/Sticky/Mouse keys, gesture prompts, multi-feature activate/deactivate confirmation templates `%1..%4`).
- **Dependencies/integration:** Integrates with Plasma notifications, keyboard accessibility stack, and global shortcut category `"Accessibility"`.
- **Risks:** `PO-Revision-Date` is 2020 while `POT-Creation-Date` is 2026; likely untranslated/new strings and linguistic drift. Many legacy `#~` entries indicate substantial UI evolution and possible terminology inconsistency.
- **Study notes:** Verify placeholder/order correctness in multi-argument prompts; compare active strings vs `#~` history to catch regressions in accessibility wording.

## `sources/desktop/plasma-desktop/po/nl/kcm_access.po`
- **Purpose:** Dutch localization for the Accessibility KCM UI (keyboard, bell, screen reader, zoom/magnifier, color blindness correction, shake pointer, invert, mouse navigation).
- **Key symbols/config:** Extensive `.kcfg` labels and QML strings (`ui/*.qml`), plus C++ errors (`kcmaccess.cpp`) for Orca setup and gsettings failures.
- **Dependencies/integration:** Tight integration with KWin effects, Orca (`orca --setup`), notifications KCM entry points, and Wayland/X11 feature gating (e.g., zoom scroll gesture note).
- **Risks:** High string volume and many context-sensitive labels (`@option`, `@label`, plurals) increase risk of inconsistent UI terms and accessibility text quality.
- **Study notes:** Focus validation on screen-reader workflow, Wayland-only hints, plural/unit suffixes (`ms`, `min`, `px`), and tooltip clarity.

## `sources/desktop/plasma-desktop/po/nl/kcm_activities.po`
- **Purpose:** Dutch localization for Activities management KCM (create/edit/delete activity, per-activity permissions and shortcut).
- **Key symbols/config:** `activityconfig.cpp` title and QML editor/main dialog strings (name, description, tracking, power behavior, delete confirmation).
- **Dependencies/integration:** Integrates with Activity Manager and Activity-aware workspace behavior.
- **Risks:** Permission labels (“tracking file and app use”, auto screen-off/sleep) are policy-sensitive; wording ambiguity can cause user trust issues.
- **Study notes:** Check consistency between create/edit titles and destructive-action confirmation phrasing.

## `sources/desktop/plasma-desktop/po/nl/kcm_baloofile.po`
- **Purpose:** Dutch localization for File Search/Baloo indexing KCM.
- **Key symbols/config:** QML strings for indexer pause/resume, data scope modes (none/names/names+content), hidden files toggle, include/exclude locations, progress/status text.
- **Dependencies/integration:** Integrates with KRunner, launcher menus, KDE metadata display, Baloo index lifecycle.
- **Risks:** Disabling/deleting-index warnings are high-impact; mistranslation can cause accidental data/index loss or misunderstanding of reindex cost.
- **Study notes:** Validate warning copy and `%1` size placeholder messages; ensure include/exclude folder picker labels are unambiguous.

## `sources/desktop/plasma-desktop/po/nl/kcm_desktoppaths.po`
- **Purpose:** Dutch localization for standard user directories KCM (Desktop/Documents/Downloads/etc.).
- **Key symbols/config:** QML labels and tooltips for each known path plus `UrlRequester` action text.
- **Dependencies/integration:** Tied to XDG user-dirs semantics and default file dialog targets across KDE apps.
- **Risks:** Path-description mistranslation can confuse default save/open behavior; historic `kcmkonq` legacy metadata suggests long migration history.
- **Study notes:** Confirm terminology consistency for “folder/map” across all directory types and public-sharing description.

## `sources/desktop/plasma-desktop/po/nl/kcm_device_automounter.po`
- **Purpose:** Dutch localization for removable-device automount settings.
- **Key symbols/config:** UI help text from `.ui` (remembered vs unknown devices), model headers (`On Login`, `On Attach`), device grouping/status messages, UDI detail.
- **Dependencies/integration:** Integrates with Solid/hardware detection and session/login attach flows.
- **Risks:** Policy wording is complex; misunderstanding “remembered device” semantics can lead to security/privacy surprises.
- **Study notes:** Review long explanatory paragraphs for readability and precise conditional logic.

## `sources/desktop/plasma-desktop/po/nl/kcm_gamecontroller.po`
- **Purpose:** Dutch localization for game controller settings/test KCM.
- **Key symbols/config:** Device/controller type enums (`device.cpp`), button/axis state labels, pointer-and-keyboard emulation option, device detail labels.
- **Dependencies/integration:** Integrates with input stack for controller introspection and optional desktop control emulation.
- **Risks:** Enum coverage must remain aligned with upstream controller types; mistranslated action hints can affect usability for non-game contexts.
- **Study notes:** Verify naming consistency for controller brands/types and button labels with context comments.

## `sources/desktop/plasma-desktop/po/nl/kcm_kded.po`
- **Purpose:** Dutch localization for background services manager KCM (`kded6` services).
- **Key symbols/config:** Service start/stop error messages, restart/apply notices, startup toggle actions, running/not-running filters.
- **Dependencies/integration:** Depends on kded6 daemon lifecycle and service control APIs.
- **Risks:** Error text includes a likely source typo (“saved changed”); translation may preserve confusing phrasing. Operational messages are support-critical.
- **Study notes:** Validate action labels for startup vs runtime toggles and ensure failure messages remain diagnostically useful.

## `sources/desktop/plasma-desktop/po/nl/kcm_keyboard.po`
- **Purpose:** Dutch localization for keyboard model/layout/switching KCM and keyboard preview tool.
- **Key symbols/config:** Layout switcher actions (`bindings.cpp`), model naming, repeat/NumLock controls, layout list management, switching policy, legacy shortcuts guidance.
- **Dependencies/integration:** Integrates with XKB data, global shortcuts, OSD, and preview app (`tastenbrett`).
- **Risks:** Dense shortcut and policy wording can confuse users; preview failure warning is technical and must stay clear.
- **Study notes:** Prioritize consistency of “layout/indeling”, shortcut wording, and accessibility labels for move/preview/remove actions.

## `sources/desktop/plasma-desktop/po/nl/kcm_keys.po`
- **Purpose:** Dutch localization for global shortcuts KCM (applications/commands/services/common actions).
- **Key symbols/config:** Conflict-resolution dialogs (`kcm_keys.cpp`), import/export scheme workflow (`*.kksrc`), custom command editor, shortcut delegate states.
- **Dependencies/integration:** Integrates with global shortcuts daemon/service, component action models, and scheme serialization.
- **Risks:** Conflict prompts are decision-critical; placeholders for action/app names must remain exact to avoid wrong reassignment.
- **Study notes:** Verify all `%1..%5` conflict strings and import/export state messaging with unsaved-change constraints.

## `sources/desktop/plasma-desktop/po/nl/kcm_krunnersettings.po`
- **Purpose:** Dutch localization for KRunner behavior settings (position, history mode, plugin entry point).
- **Key symbols/config:** QML radio groups for screen position and history behavior; activity-scoped history clear actions.
- **Dependencies/integration:** Integrates with KRunner history store and plugin management KCM.
- **Risks:** “suggestions” vs “auto-complete” distinctions must remain precise to avoid UX confusion.
- **Study notes:** Check menu text for per-activity clear operations and cross-link button wording.

## `sources/desktop/plasma-desktop/po/nl/kcm_landingpage.po`
- **Purpose:** Dutch localization for System Settings landing/quick-settings page.
- **Key symbols/config:** `.kcfg` keys for color scheme, single-click behavior, automatic light/dark look-and-feel switching, animation speed; QML quick toggles and links.
- **Dependencies/integration:** Bridges KDE globals, look-and-feel packages, and common KCM navigation.
- **Risks:** Quick-setting labels are concise by design; over-compression can reduce clarity, especially single-click behavior explanation.
- **Study notes:** Validate day/night automatic theme tooltip and paired behavior toggles (“Selects them” vs “Opens them”).

## `sources/desktop/plasma-desktop/po/nl/kcm_plasmasearch.po`
- **Purpose:** Dutch localization for Plasma Search plugin management and KRunner plugin installation flow.
- **Key symbols/config:** Favorite/available plugin headings, configure/get-new actions, installer job errors, script/package risk confirmation dialogs.
- **Dependencies/integration:** Integrates with KRunner, launcher/overview search providers, PackageKit/zypper/script-based installer backends.
- **Risks:** Security warnings are high-stakes; any softened wording can increase unsafe installs. Installer diagnostics must keep command/file details intact.
- **Study notes:** Audit risk-confirmation texts and action-button semantics (“Accept Risk”, “View Script/Source Directory”) carefully.

## `sources/desktop/plasma-desktop/po/nl/kcm_recentFiles.po`
- **Purpose:** Dutch localization for recent-files/activity-history retention and clearing.
- **Key symbols/config:** `kactivitymanagerd` plugin settings labels, retention durations, “forget last hour/day/everything” actions, app allow/block policy UI.
- **Dependencies/integration:** Integrates with Activity Manager resource scoring/history backend.
- **Risks:** `PO-Revision-Date` (2024) predates `POT` (2025), so possible untranslated deltas. Privacy-facing copy must be exact.
- **Study notes:** Validate retention phrasing (“For X months/Forever”) and blocked-by-default behavior wording.

## `sources/desktop/plasma-desktop/po/nl/kcm_smserver.po`
- **Purpose:** Dutch localization for session management KCM (logout confirmation, restore mode, ignored apps, firmware reboot target).
- **Key symbols/config:** `smserversettings.kcfg` entries and QML for session restore modes, save-session explanation, firmware setup reboot options.
- **Dependencies/integration:** Integrates with Plasma session manager, launcher “Save Session” action, and system firmware reboot interface (UEFI/BIOS-style).
- **Risks:** Firmware-entry options are potentially disruptive; exact wording is critical. Ignored-apps syntax guidance (desktop IDs/executables, delimiters) must remain precise.
- **Study notes:** Re-check long explanatory blocks for readability and technical correctness.

## `sources/desktop/plasma-desktop/po/nl/kcm_solid_actions.po`
- **Purpose:** Dutch localization for Solid device action editor (custom actions triggered by hardware predicates).
- **Key symbols/config:** Editor/forms for action metadata, command expansion tokens (`%f`, `%d`, `%i`), predicate tree semantics, parse/validation errors.
- **Dependencies/integration:** Integrates with Solid device interfaces, desktop file generation, and predicate evaluation logic.
- **Risks:** Technical terms (conjunction/disjunction, property match) are hard to translate consistently; mistakes can misconfigure hardware-triggered commands.
- **Study notes:** Validate command-token explanations and predicate error strings for advanced users troubleshooting action rules.

## `sources/desktop/plasma-desktop/po/nl/kcm_splashscreen.po`
- **Purpose:** Dutch localization for splash screen theme selection KCM.
- **Key symbols/config:** “None” mode semantics, preview/remove actions, deletion constraints (active/system-installed themes), `KSplash` config keys.
- **Dependencies/integration:** Integrates with theme package management and startup splash selection.
- **Risks:** Removal constraints must be explicit to prevent perceived failures (“cannot delete active/system theme”).
- **Study notes:** Confirm distinction between “no splash” functional mode and theme uninstall operations.

## `sources/desktop/plasma-desktop/po/nl/kcm_tablet.po`
- **Purpose:** Dutch localization for drawing tablet KCM (display mapping, stylus, pad buttons/dials/rings, calibration, tester).
- **Key symbols/config:** Rich QML/C++ action vocabularies (input sequence states, orientation, mapping modes, pressure curve, calibration flow, tester event logs).
- **Dependencies/integration:** Integrates with tablet input stack, per-screen mapping, stylus modes, and application-defined button passthrough.
- **Risks:** Very high interaction complexity; mistranslated action types (keyboard/mouse/pen/scroll) can break workflow. Calibration warnings/timeouts are safety-critical.
- **Study notes:** Prioritize consistency for button/dial naming templates and detailed calibration guidance messages.

## `sources/desktop/plasma-desktop/po/nl/kcm_touchpad.po`
- **Purpose:** Dutch localization for touchpad KCM across Wayland/X11 backends.
- **Key symbols/config:** Backend error diagnostics, device presence state, extensive gesture/click/scroll/acceleration/tap-drag configuration UI strings.
- **Dependencies/integration:** Integrates with libinput/KWin Wayland and X11 backends, pointer device hotplug events.
- **Risks:** Many mutually dependent options (click methods, middle-click emulation, two/three-finger behavior) can become ambiguous if wording drifts.
- **Study notes:** Validate explanatory tooltips that encode behavioral tradeoffs (latency, gaming interference, natural scrolling, drag lock).

## `sources/desktop/plasma-desktop/po/nl/kcm_touchscreen.po`
- **Purpose:** Dutch localization for touchscreen mapping/enablement KCM.
- **Key symbols/config:** Device selection, enabled toggle, target display list, “Automatic” target and model-geometry formatted labels.
- **Dependencies/integration:** Integrates with display topology and touchscreen-to-output mapping.
- **Risks:** Minimal UI but high consequence if mapping labels are unclear on multi-monitor setups.
- **Study notes:** Check `%1 - (%2,%3 %4×%5)` formatting and target-display wording for precision on complex layouts.

