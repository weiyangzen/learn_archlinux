# Research: sources/desktop/plasma-desktop/po/az/kcm_device_automounter.po

Source group: `group-011946-87fec1d8dbd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/az/kaccess.po`
- **Purpose:** Azerbaijani localization for the `kaccess` accessibility helper (AccessX state changes, confirmations, keyboard gesture prompts, lock-key notifications).
- **Important symbols/config:** Strings tied to `kaccess.cpp` and `main.cpp`; heavy use of `%1..%4` placeholders in activation/deactivation confirmation dialogs; accessibility shortcut category and screen reader toggle label.
- **Dependencies:** Runtime text for KDE accessibility daemon/UI paths, AccessX gesture logic, notification/dialog layers.
- **Integration role:** User-facing messaging for sticky/slow/bounce/mouse keys and lock-key status in Plasma accessibility workflows.
- **Risks:** PO is old (`PO-Revision-Date: 2021-01-04`) vs `POT-Creation-Date: 2026-05-09`; visible typos and grammar issues; some punctuation inconsistencies; high chance of outdated/misaligned translations.
- **Study notes:** Verify placeholder fidelity and plural/context correctness first; prioritize fuzzy/awkward strings affecting confirmation safety prompts.

## `sources/desktop/plasma-desktop/po/az/kcm_access.po`
- **Purpose:** Azerbaijani localization for Accessibility KCM (keyboard filters, bell, screen reader, zoom/magnifier, invert, shake pointer, color-blindness correction, mouse navigation).
- **Important symbols/config:** Covers many `.kcfg` keys and `ui/*.qml`; includes Orca setup errors (`orca --setup`, gsettings); Wayland-specific zoom gesture text.
- **Dependencies:** KCM backend (`kcmaccess.cpp`), KWin effects/plugins, Orca, notification KCM, QML forms.
- **Integration role:** Primary language layer for Plasma System Settings accessibility pages and related shortcut/button labels.
- **Risks:** One untranslated active msgstr (`"Sharpen screen content while zoomed in"` empty); many historical obsolete entries; some wording/typo issues may reduce UX clarity.
- **Study notes:** Audit untranslated/empty strings and accelerator markers (`&`) carefully; check consistency of “Enable” variants and technical terms across tabs.

## `sources/desktop/plasma-desktop/po/az/kcm_activities.po`
- **Purpose:** Azerbaijani localization for Activities KCM (create/edit/delete activity, permissions while activity is active).
- **Important symbols/config:** `activityconfig.cpp` title; `ui/ActivityEditor.qml` options for tracking and power-related allowances; delete confirmation dialogs.
- **Dependencies:** Plasma Activities manager, QML editor pages.
- **Integration role:** Localized control surface for activity lifecycle and per-activity behavior settings.
- **Risks:** Several entries flagged `fuzzy`; wording quality uneven; potential mistranslation around policy toggles.
- **Study notes:** Revalidate fuzzy strings first because they often lag upstream intent changes.

## `sources/desktop/plasma-desktop/po/az/kcm_baloofile.po`
- **Purpose:** Azerbaijani localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** Indexer pause/resume/delete data actions; indexing scope modes (nothing/names/names+contents); include/exclude folder controls; progress state text.
- **Dependencies:** Baloo indexer service, KRunner/launcher integration, QML UI.
- **Integration role:** User messaging for indexing policy, storage impact, and status visualization.
- **Risks:** PO revision is old (`2023-02-19`) while POT is 2026; multiple new strings are still empty in msgstr (e.g., “Data to index”, “Locations”, radio labels), so UI may fall back to English.
- **Study notes:** This file likely needs a full refresh pass due to schema/UI modernization.

## `sources/desktop/plasma-desktop/po/az/kcm_desktoppaths.po`
- **Purpose:** Azerbaijani localization for standard user folders KCM (Desktop/Documents/Downloads/etc).
- **Important symbols/config:** `ui/main.qml` labels/tooltips for XDG-like folders and chooser button text.
- **Dependencies:** Desktop paths KCM backend + QML.
- **Integration role:** Guides users mapping default content folders.
- **Risks:** Several newer strings appear untranslated (empty msgstr for new tooltip texts, “Music folder” etc.); old revision date suggests lag.
- **Study notes:** Validate consistency of “folder/path” terminology and ensure accessibility tooltip clarity.

## `sources/desktop/plasma-desktop/po/az/kcm_device_automounter.po`
- **Purpose:** Azerbaijani localization for removable device automount KCM.
- **Important symbols/config:** Per-device automount toggles (login/attach), unknown-device policy, “Forget Device,” device categories and status tooltips.
- **Dependencies:** UI `.ui`, `DeviceModel.cpp`, Solid/hardware device enumeration.
- **Integration role:** Controls automatic mount behavior and per-device overrides in Plasma storage flow.
- **Risks:** Some translated phrases are semantically loose (“tanınacaq” vs mount behavior); minor grammar issues in explanatory text.
- **Study notes:** Confirm terms distinguish “remembered device” vs “known device” vs “attached device” accurately.

## `sources/desktop/plasma-desktop/po/az/kcm_kded.po`
- **Purpose:** Azerbaijani localization for background services (`kded6`) KCM.
- **Important symbols/config:** Service start/stop failures, status messages when manager is not running, filtering (all/running/not running), startup toggle actions.
- **Dependencies:** `kcmkded.cpp`, `ui/main.qml`, kded6 service manager.
- **Integration role:** Language layer for service lifecycle management UI.
- **Risks:** PO revision is from 2021; many strings updated from kded5→kded6 and may be partially stale/fuzzy.
- **Study notes:** Check all references for version correctness and action polarity (“enable/disable autoload”) clarity.

## `sources/desktop/plasma-desktop/po/az/kcm_keyboard.po`
- **Purpose:** Azerbaijani localization for keyboard model/layout/switching/repeat KCM and preview app.
- **Important symbols/config:** Global layout switching actions, layout dialog labels, spare-layout logic, switching policy options, legacy shortcuts guidance.
- **Dependencies:** `bindings.cpp`, keyboard model/xkb options models, QML views (`main.qml`, `Switching.qml`, etc.), preview tool.
- **Integration role:** Core localization for keyboard hardware and multi-layout workflows.
- **Risks:** PO revised 2024 while POT 2026; multiple currently-empty msgstr entries for new UI text (“Reset”, “Configure Switching…”, etc.) likely causing mixed-language UI.
- **Study notes:** High-value QA on accessibility labels and shortcut-related technical phrasing.

## `sources/desktop/plasma-desktop/po/az/kcm_keys.po`
- **Purpose:** Azerbaijani localization for global shortcuts KCM (applications/commands/system services/common actions).
- **Important symbols/config:** Conflict resolution dialog with rich text tags (`<shortcut>`, `<interface>`, `<application>`), import/export scheme dialogs, command/script entry flows.
- **Dependencies:** `globalaccelmodel`, `kcm_keys`, QML delegates, global shortcuts daemon.
- **Integration role:** Critical language support for defining, resolving, and migrating shortcut schemes.
- **Risks:** Old PO revision (2023) vs recent POT (2026); several modern labels empty; conflict messages must preserve rich tags and placeholders exactly.
- **Study notes:** Prioritize tag-safe translation validation and destructive-action wording (“Remove all shortcuts”, export/import constraints).

## `sources/desktop/plasma-desktop/po/az/kcm_krunnersettings.po`
- **Purpose:** Azerbaijani localization for KRunner settings (position, history behavior, plugin config entry point).
- **Important symbols/config:** Radio options for history modes; per-activity/all-activities history clearing.
- **Dependencies:** KRunner settings QML and plugin settings launcher.
- **Integration role:** Small but central control text for search UX behavior.
- **Risks:** Some entries marked fuzzy; terminology drift possible between “enable suggestions” vs “auto-complete”.
- **Study notes:** Keep wording short and distinct between suggestion and completion modes.

## `sources/desktop/plasma-desktop/po/az/kcm_landingpage.po`
- **Purpose:** Azerbaijani localization for System Settings landing/quick settings page.
- **Important symbols/config:** kcfg entries for color scheme, click behavior, global theme switching (incl. automatic day/night), animation speed, behavior links.
- **Dependencies:** `landingpage_kdeglobalssettings.kcfg`, `ui/*.qml`.
- **Integration role:** First-touch UX strings for appearance/behavior quick toggles.
- **Risks:** Very old PO revision (2022) against 2026 POT; many new strings currently empty.
- **Study notes:** This file likely needs comprehensive update; focus on short, natural labels due to dashboard-like UI density.

## `sources/desktop/plasma-desktop/po/az/kcm_plasmasearch.po`
- **Purpose:** Azerbaijani localization for Plasma search plugins KCM and KRunner plugin installer dialogs.
- **Important symbols/config:** Favorite/available plugin group names; plugin install/uninstall risk confirmations; package/script installer error paths.
- **Dependencies:** `plasmasearch` KCM, plugin installer components, PackageKit/script execution flows.
- **Integration role:** Governs plugin enablement wording and security confirmation messaging.
- **Risks:** Security-sensitive dialog text must remain precise; mixed legacy entries and duplicated historical strings can cause maintenance confusion.
- **Study notes:** Validate consistency with `kcm_krunnersettings.po` terminology to avoid user-facing mismatch.

## `sources/desktop/plasma-desktop/po/az/kcm_recentFiles.po`
- **Purpose:** Azerbaijani localization for recent files/activity history retention KCM.
- **Important symbols/config:** kcfg for retention duration and app allow/block lists; clear-history actions and period choices.
- **Dependencies:** `kcm_recentFiles.cpp`, `kactivitymanagerd` plugin settings, Qt `.ui`.
- **Integration role:** Privacy/history management wording across activity logging controls.
- **Risks:** Minimal, mostly up to date; ensure plural/month phrasing remains natural.
- **Study notes:** Check consistency between “history,” “activity journal,” and “remember” language for user trust.

## `sources/desktop/plasma-desktop/po/az/kcm_smserver.po`
- **Purpose:** Azerbaijani localization for session management KCM (logout confirmation, restore mode, ignored apps, firmware reboot setting).
- **Important symbols/config:** Inline status messages for firmware/UEFI restart requests; session restore radio modes including manual save behavior.
- **Dependencies:** `smserversettings.kcfg`, QML UI, session manager integration.
- **Integration role:** Communicates potentially disruptive system/session behaviors.
- **Risks:** Firmware/UEFI wording must be exact; some entries fuzzy and older phrasing variants remain in obsolete block.
- **Study notes:** Recheck “session” terminology for technical accuracy and user comprehensibility.

## `sources/desktop/plasma-desktop/po/az/kcm_solid_actions.po`
- **Purpose:** Azerbaijani localization for Solid device action editor (conditional actions on device events).
- **Important symbols/config:** Predicate parameter types (property/content/interface match), command variable expansions (`%f`, `%d`, `%i`), validation errors.
- **Dependencies:** Qt `.ui` forms, `ActionEditor`, `PredicateItem`, Solid device interfaces.
- **Integration role:** Enables advanced rule-based automations for attached devices.
- **Risks:** Old revision (2021) + technical strings; mistranslation here can mislead power users and break rule understanding.
- **Study notes:** Preserve technical placeholders and condition semantics exactly; audit terminology for logic operators (conjunction/disjunction).

## `sources/desktop/plasma-desktop/po/az/kcm_splashscreen.po`
- **Purpose:** Azerbaijani localization for splash screen theme selection KCM.
- **Important symbols/config:** “None” pseudo-theme, preview/remove actions, deletion constraints (active/system-installed themes).
- **Dependencies:** Splash KCM backend and QML.
- **Integration role:** User-facing controls for startup visual theme management.
- **Risks:** Old revision and fuzzy markers; some tooltip distinctions are subtle and should remain clear.
- **Study notes:** Confirm uninstall/remove wording differentiates user-installed vs system-installed themes.

## `sources/desktop/plasma-desktop/po/az/kcm_tablet.po`
- **Purpose:** Azerbaijani localization for graphics tablet KCM (display mapping, stylus, pad buttons/rings/dials, calibration, tester).
- **Important symbols/config:** Orientation/mapping modes, input sequence labels, action dialog options (keyboard/mouse/pen/scroll/do-nothing), calibration lifecycle messages, tester event logs.
- **Dependencies:** `kcmtablet.cpp`, multiple QML tabs (`DisplayTab`, `StylusTab`, `PadTab`, `Calibration`, `Tester`), tablet driver stack.
- **Integration role:** Rich configuration language for professional tablet workflows.
- **Risks:** Many newer strings still empty (notably in stylus pressure/mode/calibration states); this can severely degrade UX for advanced settings.
- **Study notes:** High-priority completion for untranslated strings; keep action labels short because they appear in dense button UIs.

## `sources/desktop/plasma-desktop/po/az/kcm_touchpad.po`
- **Purpose:** Azerbaijani localization for touchpad KCM and backend error messaging (Wayland/X11).
- **Important symbols/config:** Device selection, enable/disable modes, typing-disable behavior, click emulation choices, scrolling/tapping options, pointer speed/acceleration.
- **Dependencies:** Backend implementations (`kwin_wayland`, `xlibbackend`), KCM controller, QML UI.
- **Integration role:** Main localization for laptop pointer behavior and gesture settings.
- **Risks:** Old PO revision (2022) vs 2026 POT; some terminology now generalized to “pointer device,” so stale translations may mismatch backend behavior.
- **Study notes:** Review wording changes from touchpad-specific to generic pointer-device states to avoid confusing placeholders/messages.

## `sources/desktop/plasma-desktop/po/az/kcm_touchscreen.po`
- **Purpose:** Azerbaijani localization for touchscreen KCM (device enablement and target display mapping).
- **Important symbols/config:** Automatic target display option, model/geometry listing, no-device placeholder text.
- **Dependencies:** `kcmtouchscreen.cpp`, QML frontend.
- **Integration role:** Simple mapping/enablement UI for external touch displays.
- **Risks:** Minor; a few fuzzy markers present, but overall compact scope.
- **Study notes:** Ensure consistency with tablet display-mapping vocabulary (`target display`, geometry format).

