# Research: sources/desktop/plasma-desktop/po/sa/kcm_device_automounter.po

Source group: `group-012255-5a7da81678c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/sa/kaccess.po`
- **Purpose:** Sanskrit localization for the `kaccess` accessibility daemon UI/messages (AccessX state changes, confirmations, warnings, shortcuts).
- **Important symbols/configuration:** Modifier/toggle key state messages; AccessX feature labels (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`); gesture-confirmation dialog text; shortcut category `Accessibility`.
- **Dependencies/integration role:** Maps directly to strings from `kaccess.cpp` and `main.cpp`; used by Plasma accessibility runtime notifications and dialogs.
- **Risks:** Mixed terminology/transliteration consistency (`Meta/Super/Hyper/AltGraph`); some phrasing may be grammatically awkward for critical confirmation prompts.
- **Study notes:** High UX impact because these strings appear in immediate feedback and security-like confirmations.

### `sources/desktop/plasma-desktop/po/sa/kcm_access.po`
- **Purpose:** Sanskrit localization for Accessibility KCM (keyboard/mouse filters, bell, screen reader, zoom, invert, colorblind correction, shake pointer).
- **Important symbols/configuration:** `.kcfg` entries for feature toggles and timing values; QML sections (`ActivationShortcuts`, `Bell`, `ZoomMagnifier`, etc.); Orca setup error strings.
- **Dependencies/integration role:** Bridges C++ (`kcmaccess.cpp`) and many QML panels; tied to KWin effects and accessibility plugin settings.
- **Risks:** Many untranslated `msgstr ""` entries and many `#, fuzzy` markers; visible mixed old/new terminology (`Cursor` vs `Pointer`, `Visible` vs `Visual Bell`).
- **Study notes:** Prioritize filling empty/fuzzy entries first; this file appears to be in active upstream churn.

### `sources/desktop/plasma-desktop/po/sa/kcm_activities.po`
- **Purpose:** Localization for Activities KCM (create/edit/delete activity, behavior options, shortcut assignment).
- **Important symbols/configuration:** Activity editor labels (`Name`, `Description`, permissions while active), delete confirmation.
- **Dependencies/integration role:** Used by `activityconfig.cpp` and activities QML pages.
- **Risks:** Core label `Activity Manager` is untranslated; some fuzzy context updates may affect clarity.
- **Study notes:** Small file with high navigation visibility; easy candidate for completion sweep.

### `sources/desktop/plasma-desktop/po/sa/kcm_baloofile.po`
- **Purpose:** Localization for Baloo file indexing settings.
- **Important symbols/configuration:** Indexer control actions (`Pause/Resume`, `Delete Index Data`), indexing scope modes (none/names-only/names+contents), include/exclude folder workflow.
- **Dependencies/integration role:** QML UI for Baloo/KRunner search integration and metadata indexing status reporting.
- **Risks:** Several fuzzy entries; option “Nothing (disable indexing entirely)” left untranslated, which may confuse users for a destructive choice.
- **Study notes:** Strings are policy-heavy; translation accuracy matters for privacy/performance decisions.

### `sources/desktop/plasma-desktop/po/sa/kcm_desktoppaths.po`
- **Purpose:** Localization for default user folders KCM (Desktop/Documents/Downloads/etc.).
- **Important symbols/configuration:** Folder labels and accessibility tooltips; includes newer `Projects folder`.
- **Dependencies/integration role:** QML-based path chooser used to update standard directories behavior in apps.
- **Risks:** `Projects folder` entries are fuzzy and likely copied from another label.
- **Study notes:** Verify consistency across all “This folder will be used by default…” help texts.

### `sources/desktop/plasma-desktop/po/sa/kcm_device_automounter.po`
- **Purpose:** Localization for removable-media automount policy KCM.
- **Important symbols/configuration:** Per-device automount flags (`On Login`, `On Attach`), unknown-device policy, “Forget Device”.
- **Dependencies/integration role:** UI (`DeviceAutomounterKCM.ui`) + model (`DeviceModel.cpp`) around Solid device inventory.
- **Risks:** One fuzzy explanatory text changed from singular to plural semantics; mistranslation could alter user expectation.
- **Study notes:** Pay extra attention to remembered-vs-unknown device policy language.

### `sources/desktop/plasma-desktop/po/sa/kcm_gamecontroller.po`
- **Purpose:** Localization for game controller KCM (device detection, button/axis visualization, usage mode).
- **Important symbols/configuration:** Controller/device taxonomy, connection type, button naming, “Allow using as pointer and keyboard”.
- **Dependencies/integration role:** C++ models (`device.cpp`, `buttonmodel.cpp`, etc.) + QML panel.
- **Risks:** Large number of untranslated device/button type strings; some fuzzy replacements.
- **Study notes:** This file is structurally complete but linguistically incomplete; prioritize enum-like labels first.

### `sources/desktop/plasma-desktop/po/sa/kcm_kded.po`
- **Purpose:** Localization for background services manager (kded6) KCM.
- **Important symbols/configuration:** Service start/stop errors, filtering (`All/Running/Not Running`), startup/load-on-demand sections.
- **Dependencies/integration role:** `kcmkded.cpp` + QML service list/actions.
- **Risks:** Several fuzzy context-tag updates; critical error message has probable typo in source text (“saved changed”).
- **Study notes:** Operational/admin strings; precision is important for troubleshooting.

### `sources/desktop/plasma-desktop/po/sa/kcm_keyboard.po`
- **Purpose:** Localization for keyboard KCM (layouts, switching, repeat settings, key bindings, preview).
- **Important symbols/configuration:** Layout management (`Add/Remove/Preview`), repeat delay/rate, switching scope and shortcuts, legacy X11 shortcut guidance.
- **Dependencies/integration role:** C++ (`bindings.cpp`, models, preview app) + desktop and phone QML variants.
- **Risks:** Some fuzzy entries and mixed Hindi/Sanskrit register; translation quality variance across old/new strings.
- **Study notes:** Broad user-facing surface; keep terminology consistent for “layout/switching/shortcut”.

### `sources/desktop/plasma-desktop/po/sa/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (applications, commands, system services, common actions).
- **Important symbols/configuration:** Conflict resolution dialog, import/export shortcut scheme, custom command editor, shortcut delegate states.
- **Dependencies/integration role:** `kcm_keys.cpp`, shortcut models, and extensive QML UI.
- **Risks:** Translator identity fields still empty; multiple untranslated category labels (`Window Management`, `Plasma Workspace`) and some blank new strings.
- **Study notes:** Conflict dialogs are high-stakes; ensure `%1…%5` placeholders remain intact and understandable.

### `sources/desktop/plasma-desktop/po/sa/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings.
- **Important symbols/configuration:** Position (top/center), history mode (disabled/suggestions/autocomplete), per-activity history clearing, plugin settings entry.
- **Dependencies/integration role:** QML settings page feeding KRunner runtime behavior.
- **Risks:** Mostly fuzzy-tag churn from context updates; low untranslated volume.
- **Study notes:** Short file; cleanup is straightforward.

### `sources/desktop/plasma-desktop/po/sa/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing page quick controls (theme, animation speed, click behavior shortcuts).
- **Important symbols/configuration:** `.kcfg` for look-and-feel/day-night auto switch; quick-switch labels and appearance/behavior sections.
- **Dependencies/integration role:** Landing page QML + KDE globals settings.
- **Risks:** New strings around automatic theme switching and “global theme” are untranslated.
- **Study notes:** This page is an entrypoint; untranslated strings are very visible.

### `sources/desktop/plasma-desktop/po/sa/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management and plugin installer/uninstaller flow.
- **Important symbols/configuration:** Favorite/available plugins, “Configure KRunner”, “Get New Plugins”, installer risk confirmation dialogs, script/package install outcomes.
- **Dependencies/integration role:** Search KCM UI + plugin installer backend classes (`PackageKit`, script, RPM/Zypper paths).
- **Risks:** Security-warning text is long and sensitive; any ambiguity affects safe-install decisions.
- **Study notes:** Preserve technical tokens/markup (`<nl/>`, `<message>`, `%1`) exactly.

### `sources/desktop/plasma-desktop/po/sa/kcm_recentFiles.po`
- **Purpose:** Localization for activity/recent-files history retention and clearing.
- **Important symbols/configuration:** Retention period (`Forever`, months), selective forgetting presets, app allow/block policy.
- **Dependencies/integration role:** KCM UI and activity manager scoring plugin settings (`kactivitymanagerd` kcfg).
- **Risks:** Time/unit strings and policy toggles can be misread if wording is imprecise.
- **Study notes:** Check plural handling in Sanskrit for month units.

### `sources/desktop/plasma-desktop/po/sa/kcm_smserver.po`
- **Purpose:** Localization for session management (logout confirmation, session restore policy, ignored apps, firmware setup entry).
- **Important symbols/configuration:** `.kcfg` for logout and login-mode; QML options for restore strategy and firmware reboot.
- **Dependencies/integration role:** Session manager KCM with firmware-restart request integration.
- **Risks:** Firmware-related status strings are fuzzy/near-duplicate (`UEFI firmware settings` vs `firmware setup screen`), which may confuse users.
- **Study notes:** Validate wording distinctions between status message and action option.

### `sources/desktop/plasma-desktop/po/sa/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action rules editor.
- **Important symbols/configuration:** Predicate editing (`Property Match`, conjunction/disjunction, interface match), command expansion tokens (`%f`, `%d`, `%i`), add/edit/remove action flow.
- **Dependencies/integration role:** Qt Widgets UI (`.ui` forms) + action/predicate parser classes.
- **Risks:** Technical predicate text must stay semantically exact; invalid-rule messages are critical.
- **Study notes:** Terminology consistency for “property/value/match” is key for rule authoring.

### `sources/desktop/plasma-desktop/po/sa/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection and management.
- **Important symbols/configuration:** None-mode description, preview/remove actions, “Get New”.
- **Dependencies/integration role:** Splash KCM (`kcm.cpp`) + QML theme list actions.
- **Risks:** Some strings remain fuzzy; deletion constraints must be clearly understood.
- **Study notes:** Small file; quick to harden.

### `sources/desktop/plasma-desktop/po/sa/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet KCM (display mapping, stylus, pad buttons/rings/dials, calibration, tester).
- **Important symbols/configuration:** Input sequence labels, mapping modes (`Stretch and Fill`, `Keep Aspect Ratio and Fit`, `Map to Portion`), action assignment dialog types, calibration workflow text.
- **Dependencies/integration role:** C++ backend (`kcmtablet.cpp`, `inputsequence.cpp`) + many QML tabs/dialogs.
- **Risks:** Many newly added strings untranslated (dial/ring, mode descriptions, sync behavior); some fuzzy updates and UX-critical calibration instructions.
- **Study notes:** High complexity file; prioritize action-type and calibration messages first.

### `sources/desktop/plasma-desktop/po/sa/kcm_touchpad.po`
- **Purpose:** Localization for touchpad KCM (device enablement, buttons, scrolling, tapping, gestures, acceleration).
- **Important symbols/configuration:** Backend error messages (Wayland/X11), pointer speed/acceleration, scrolling method, click emulation options, tap-and-drag behavior.
- **Dependencies/integration role:** Multiple backends (`kwin_wayland`, `xlib`) + QML settings UI.
- **Risks:** Some new strings untranslated (`Enable device`, movement-option phrases); terminology drift from “touchpad” to “pointer device” could confuse.
- **Study notes:** Includes many deprecated (`#~`) historical strings; focus only active entries for current release quality.

### `sources/desktop/plasma-desktop/po/sa/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen assignment KCM.
- **Important symbols/configuration:** Device selection, enabled state, target display mapping, “Automatic” screen mapping.
- **Dependencies/integration role:** `kcmtouchscreen.cpp` + minimal QML UI.
- **Risks:** Mostly fuzzy tag updates, low functional risk.
- **Study notes:** Small and likely easy to finalize.

### `sources/desktop/plasma-desktop/po/sa/kcm_workspace.po`
- **Purpose:** Localization for general workspace behavior (tooltips/OSD, scrolling, click behavior, drag-drop policy, tablet mode, middle-click paste).
- **Important symbols/configuration:** Multiple `.kcfg` domains (`kdeglobals`, `kwinsettings`, `plasmasettings`), restart-required notice, double-click interval, tablet mode policy.
- **Dependencies/integration role:** Workspace options QML tied to Plasma and KWin settings backends.
- **Risks:** Many new UX strings currently untranslated (Plasma/tooltips/drag-drop/tablet mode), affecting core discoverability.
- **Study notes:** High-priority file due to breadth and prominence across desktop interaction defaults.

