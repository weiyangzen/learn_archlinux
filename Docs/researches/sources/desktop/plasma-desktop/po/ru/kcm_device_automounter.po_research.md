# Research: sources/desktop/plasma-desktop/po/ru/kcm_device_automounter.po

Source group: `group-012233-49f01839d98c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-desktop/po/ru/kaccess.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kaccess.po)
- **Purpose:** Russian localization for the `kaccess` accessibility helper (AccessX state changes, gesture confirmations, screen reader toggle, modifier/lock key feedback).
- **Important symbols/config:** Key state strings from `kaccess.cpp`, AccessX feature names (`Slow/Bounce/Sticky/Mouse keys`), activation/deactivation confirmation templates with `%1..%4`.
- **Dependencies:** Consumed by KDE i18n runtime for `kaccess`; tied to shortcut/category metadata and notifications/dialog flows.
- **Integration role:** User-facing messaging layer for runtime accessibility behavior and safety confirmations.
- **Risks:** `PO-Revision-Date` (2021) is much older than `POT-Creation-Date` (2026); one translation has broken quoting (`«%1» и %2"`), and one sentence misses final punctuation.
- **Study notes:** Large obsolete block (`#~`) shows legacy UI/history; useful for migration context but not active.

### [sources/desktop/plasma-desktop/po/ru/kcm_access.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_access.po)
- **Purpose:** Russian localization for Accessibility KCM (keyboard/mouse/screen reader/zoom/invert/color-blindness/shake-pointer pages).
- **Important symbols/config:** Many `.kcfg` keys (e.g., `StickyKeys`, `SlowKeysDelay`, `MouseKeys`, `Enabled` for screen reader/effects), QML labels/tooltips, KWin shortcut names, Orca setup error strings.
- **Dependencies:** KCM C++ (`kcmaccess.cpp`), multiple QML pages, KWin effects/plugins, Orca (`gsettings`, `orca --setup`), KDE notification settings.
- **Integration role:** Text layer across the full accessibility settings UI and its effect toggles.
- **Risks:** At least one untranslated active string (`"Sharpen screen content while zoomed in"` empty `msgstr`); some copied translations appear semantically mismatched (several effect-status labels translated as “Поиск курсора”).
- **Study notes:** Good coverage of plural forms and accessibility context tags (`@label`, `@option`, `@info`) for QA focus.

### [sources/desktop/plasma-desktop/po/ru/kcm_activities.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_activities.po)
- **Purpose:** Russian localization for Activities KCM (create/edit/delete activity, permissions, switching shortcut).
- **Important symbols/config:** Activity editor fields (`Icon`, `Name`, `Description`), per-activity permission toggles, deletion confirmation with `%1`.
- **Dependencies:** `activityconfig.cpp` and QML activity editor/main pages; Activity Manager backend semantics.
- **Integration role:** UI copy for managing activity lifecycle and behavior overrides.
- **Risks:** Terminology choice “комната” for “Activity” is consistent here but may differ from other KDE modules; possible cross-module vocabulary drift.
- **Study notes:** Active set is compact; large obsolete section preserves older privacy/history features no longer active in this KCM.

### [sources/desktop/plasma-desktop/po/ru/kcm_baloofile.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_baloofile.po)
- **Purpose:** Russian localization for Baloo file indexing KCM.
- **Important symbols/config:** Indexer actions (`Pause/Resume`, delete index data), modes (`Nothing`, `File names only`, `File names and contents`), include/exclude folder UI, progress/status strings.
- **Dependencies:** QML UI for file search KCM; Baloo indexer service and KRunner/launcher integration messaging.
- **Integration role:** Explains indexing scope, impact, and control actions to end users.
- **Risks:** Status translations (“Indexed/Not indexed”) are verb-like imperatives in Russian, which may read ambiguously as state labels.
- **Study notes:** Strong warning text about disabling indexing impact is present and should be preserved exactly for UX safety.

### [sources/desktop/plasma-desktop/po/ru/kcm_desktoppaths.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_desktoppaths.po)
- **Purpose:** Russian localization for desktop/XDG user folder paths KCM.
- **Important symbols/config:** Path labels for Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects plus “Choose new location”.
- **Dependencies:** QML `main.qml` and reusable URL requester component; likely backed by XDG user-dirs settings.
- **Integration role:** User guidance for default filesystem locations used by apps and shell.
- **Risks:** New “Projects folder” entries are marked fuzzy and currently mistranslated as “Pictures folder”; tooltip also appears copied from documents text.
- **Study notes:** `PO-Revision-Date` (2024) predates 2026 POT; this file needs targeted translation refresh.

### [sources/desktop/plasma-desktop/po/ru/kcm_device_automounter.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_device_automounter.po)
- **Purpose:** Russian localization for removable-device automount settings.
- **Important symbols/config:** Global unknown-device automount option, per-device flags (`On Login`, `On Attach`), device list categories, “Forget Device”.
- **Dependencies:** Qt UI (`DeviceAutomounterKCM.ui`), `DeviceModel.cpp`, Solid hardware stack metadata (UDI).
- **Integration role:** Maps automount policy and per-device overrides into understandable UI text.
- **Risks:** Mostly stable; terminology mixes “устройства” and “носители информации,” which may reduce consistency.
- **Study notes:** WhatisThis blocks are long and policy-critical; good candidates for regression checks after source changes.

### [sources/desktop/plasma-desktop/po/ru/kcm_gamecontroller.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_gamecontroller.po)
- **Purpose:** Russian localization for Game Controller KCM (device detection, state visualization, desktop input mode).
- **Important symbols/config:** Device/controller type enums, connection type (`USB/Bluetooth`), button/axis labels, pointer+keyboard usage toggle.
- **Dependencies:** Backend models (`axesmodel`, `buttonmodel`, `device`, `devicemodel`) and QML diagnostics UI.
- **Integration role:** Presents low-level controller metadata/state in human-readable form for setup/testing.
- **Risks:** Typo in active translation (`"Виртульный"`); minor terminology accuracy issues can confuse hardware classification.
- **Study notes:** Includes safety/usability warning about sleep/lock behavior while controller is active.

### [sources/desktop/plasma-desktop/po/ru/kcm_kded.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_kded.po)
- **Purpose:** Russian localization for KDED background services manager KCM.
- **Important symbols/config:** Start/stop failure strings, service filters (`All/Running/Not Running`), startup vs load-on-demand groups, toggle captions.
- **Dependencies:** `kcmkded.cpp` service control paths, QML list/filter/status UI, kded6 runtime.
- **Integration role:** Communicates service state and control actions for daemon-managed Plasma services.
- **Risks:** Source contains typo (“saved changed”); translation inherits semantics but upstream source quality may affect user trust.
- **Study notes:** Inline warnings correctly explain that some services may self-disable depending on environment.

### [sources/desktop/plasma-desktop/po/ru/kcm_keyboard.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_keyboard.po)
- **Purpose:** Russian localization for keyboard hardware/layout/switching/repeat settings KCM.
- **Important symbols/config:** Layout switch actions, model/vendor formatting, repeat delay/rate units, spare layouts concept, switching scope options, legacy X11 shortcut notes.
- **Dependencies:** C++ models (`bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`), preview app (`tastenbrett`), multiple QML pages (`main`, `Switching`, dialogs).
- **Integration role:** Core text for configuring multilingual input behavior across X11/Wayland contexts.
- **Risks:** High complexity and many contextual strings increase mismatch risk; cross-page consistency (e.g., “layout/main layouts/spare layouts”) should be validated.
- **Study notes:** Good example of modern context-rich localization (`@info`, `@option`, pluralized units) and migration from older UI.

### [sources/desktop/plasma-desktop/po/ru/kcm_keys.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_keys.po)
- **Purpose:** Russian localization for global shortcuts KCM (apps, commands, services, common actions).
- **Important symbols/config:** Conflict-resolution prompts, import/export scheme flow (`*.kksrc`), add/edit command dialogs, shortcut delegate states.
- **Dependencies:** `globalaccel` daemon communication, model layer (`basemodel`, `globalaccelmodel`, `standardshortcutsmodel`), QML management UI.
- **Integration role:** Enables shortcut governance, portability (scheme export/import), and conflict handling.
- **Risks:** Translation must preserve `%1..%5` placeholders in conflict dialogs precisely; any mismatch can break actionable context.
- **Study notes:** Good coverage of accessibility labels for icon-only and dynamic controls.

### [sources/desktop/plasma-desktop/po/ru/kcm_krunnersettings.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_krunnersettings.po)
- **Purpose:** Russian localization for KRunner behavior settings (position, history mode, cleanup, plugin settings entrypoint).
- **Important symbols/config:** Position radio group, history behavior (`Disabled`, `suggestions`, `auto-complete`), per-activity/all-activity history clearing.
- **Dependencies:** QML KCM and activity-aware history backend behavior.
- **Integration role:** Defines user-facing controls for KRunner interaction model rather than plugin-level enablement.
- **Risks:** Functional overlap with search plugin KCM can confuse users if wording diverges; ensure consistent “plugins/modules” terminology.
- **Study notes:** Compact active file; many older strings moved to obsolete section.

### [sources/desktop/plasma-desktop/po/ru/kcm_landingpage.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_landingpage.po)
- **Purpose:** Russian localization for “quick settings” landing page (theme, animation speed, click behavior, links to frequent pages).
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` entries (`colorScheme`, `singleClick`, `automaticLookAndFeel`, `animationDurationFactor`), day/night theme auto mode text.
- **Dependencies:** QML landing page widgets and KDE globals/look-and-feel settings.
- **Integration role:** Cross-KCM entry layer exposing high-impact desktop behavior/theme toggles.
- **Risks:** Some related strings in obsolete/fuzzy blocks indicate ongoing UI churn; watch for drift when quick links/pages change.
- **Study notes:** Distinguishes “select on single click” vs “open on single click,” which is behavior-critical wording.

### [sources/desktop/plasma-desktop/po/ru/kcm_plasmasearch.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_plasmasearch.po)
- **Purpose:** Russian localization for Plasma search plugin management and plugin installer flows.
- **Important symbols/config:** Favorite vs available plugins, add/remove favorite actions, installer/uninstaller warnings, confirmation dialogs, script/package risk messaging.
- **Dependencies:** KRunner/launcher/overview plugin ecosystem, plugin installer jobs (`PackageKit`, script jobs, copy/remove file operations).
- **Integration role:** User trust/safety layer for enabling search providers and handling third-party plugin install paths.
- **Risks:** Security-sensitive prompts must remain exact; wording errors can misrepresent risk when running install scripts or binary packages.
- **Study notes:** Complements `kcm_krunnersettings.po` by handling plugin inventory/prioritization instead of launcher behavior.

### [sources/desktop/plasma-desktop/po/ru/kcm_recentFiles.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_recentFiles.po)
- **Purpose:** Russian localization for recent files/activity history retention and purge controls.
- **Important symbols/config:** `kactivitymanagerd_plugins_settings.kcfg` entries (`keepHistoryFor`, `whatToRemember`, allow/block app lists), purge presets (hour/day/all), retention pluralization.
- **Dependencies:** `kactivitymanagerd` scoring plugin settings, Qt Widgets UI (`RecentFiles.ui`), C++ formatter logic.
- **Integration role:** Privacy/history policy interface for document/app usage retention.
- **Risks:** Header appears malformed (`Plural-Forms` duplicated with stray line), which can break tooling/parsing in strict pipelines.
- **Study notes:** PO is older (`2025-02`) and should be sanity-checked against current source for newly added strings.

### [sources/desktop/plasma-desktop/po/ru/kcm_smserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_smserver.po)
- **Purpose:** Russian localization for session manager KCM (logout confirmation, restore mode, excluded apps, firmware-setup reboot flag).
- **Important symbols/config:** `smserversettings.kcfg` (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and QML messaging for one-time firmware setup on next reboot.
- **Dependencies:** Session management backend, launcher integration for “Save Session,” firmware restart request path.
- **Integration role:** Controls startup/session continuity policy and exposes firmware-entry convenience action.
- **Risks:** High-impact settings; translation accuracy is important for destructive/system-level actions (restart, logout, firmware entry).
- **Study notes:** Includes dual wording for UEFI-specific and generic firmware setup paths, suggesting backend capability branching.

### [sources/desktop/plasma-desktop/po/ru/kcm_solid_actions.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/kcm_solid_actions.po)
- **Purpose:** Russian localization for Solid device actions editor (rule-based actions on hardware events).
- **Important symbols/config:** Predicate/rule types (property match, conjunction/disjunction, interface match), command template placeholders (`%f`, `%d`, `%i`), action add/edit/remove flow.
- **Dependencies:** Qt Widgets UI, Solid `DeviceInterface` classes, predicate parser, desktop file generator utility.
- **Integration role:** Advanced automation layer binding device properties/interfaces to user commands.
- **Risks:** `PO-Revision-Date` (2021) vs `POT` (2026) indicates likely stale translations; rule-logic terminology is complex and easy to mistranslate.
- **Study notes:** Placeholder semantics are explicitly documented in strings; preserve exactly to avoid broken command templates.

