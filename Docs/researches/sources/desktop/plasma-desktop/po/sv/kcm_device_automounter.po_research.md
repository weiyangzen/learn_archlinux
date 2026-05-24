# Research: sources/desktop/plasma-desktop/po/sv/kcm_device_automounter.po

Source group: `group-012303-200feb8ab430`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-desktop/po/sv/kaccess.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kaccess.po)
- **Purpose:** Swedish localization for the `kaccess` accessibility daemon UI/messages (AccessX gestures, sticky/slow/bounce/mouse keys, lock-key state feedback, screen reader toggle).
- **Important symbols/config:** Strings map to `kaccess.cpp` and `main.cpp`; includes shortcut category labels, confirmation dialogs, and runtime notifications with `%1..%4` placeholders.
- **Dependencies:** Runtime depends on KDE i18n lookup, kaccess accessibility logic, and shortcut/notification plumbing.
- **Integration role:** User-facing text for accessibility state changes and safety confirmation when features toggle via gestures or app requests.
- **Risks:** `PO-Revision-Date` is old vs POT date; many obsolete (`#~`) entries show UI evolution; placeholder/order mistakes could break dialog clarity.
- **Study notes:** Verify terminology consistency for modifier keys (`Meta/Super/Win/AltGraph`) and translation quality for accessibility-critical warnings.

### [sources/desktop/plasma-desktop/po/sv/kcm_access.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_access.po)
- **Purpose:** Swedish translation for Accessibility KCM (QML-based settings for bell, keyboard filters, mouse navigation, zoom/magnifier, screen reader, color-blindness correction, invert, shake pointer).
- **Important symbols/config:** Large set of `*.kcfg` keys and `ui/*.qml` contexts; many accessibility labels/tooltips; action texts for Orca setup and KWin effects.
- **Dependencies:** KCM backend (`kcmaccess.cpp`), KWin effects, Orca/gsettings integration, notifications KCM.
- **Integration role:** Localized control plane for accessibility policies across keyboard/mouse/visual aids and compositor plugins.
- **Risks:** Multiple `#, fuzzy` markers indicate potentially stale/unreviewed translations; some new strings currently empty/English in msgstr.
- **Study notes:** Prioritize fuzzy cleanup and check plural/value-suffix correctness (`ms`, `min`) and screen-reader phrasing quality.

### [sources/desktop/plasma-desktop/po/sv/kcm_activities.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_activities.po)
- **Purpose:** Swedish localization for Activities KCM editor/list (create, edit, delete activities, permissions while active, shortcut assignment).
- **Important symbols/config:** `ActivityEditor.qml`, `main.qml` dialog labels and destructive actions.
- **Dependencies:** Activity manager backend and QML UI.
- **Integration role:** Exposes activity lifecycle and behavior toggles with localized confirmation UX.
- **Risks:** Some `fuzzy` entries around newer context-rich strings; could weaken clarity in privacy/power-management options.
- **Study notes:** Check translation tone for irreversible action (“Delete Activity”) and activity-scoped permissions wording.

### [sources/desktop/plasma-desktop/po/sv/kcm_baloofile.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_baloofile.po)
- **Purpose:** Swedish text for File Search (Baloo) KCM: indexing mode, locations, pause/resume, delete index data.
- **Important symbols/config:** `ui/main.qml` messages for indexing scope and status (`Indexed/Not indexed`), include/exclude folder selectors.
- **Dependencies:** Baloo indexer service/state reporting; KRunner/launcher metadata usage.
- **Integration role:** Localized safety/perf guidance for enabling/disabling index and managing scope.
- **Risks:** `fuzzy` tags on critical destructive prompts; one new option (“Nothing (disable indexing entirely)”) appears untranslated.
- **Study notes:** Validate wording around data deletion/rebuild cost and indexing scope semantics.

### [sources/desktop/plasma-desktop/po/sv/kcm_desktoppaths.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_desktoppaths.po)
- **Purpose:** Swedish localization for standard user-folder path KCM (Desktop/Documents/Downloads/etc., now including Projects).
- **Important symbols/config:** `ui/main.qml` labels/tooltips and URL requester action.
- **Dependencies:** XDG user-dirs backend and folder chooser components.
- **Integration role:** Localized path-management UI for default save/open locations used across apps.
- **Risks:** Newly added “Projects folder” entries are fuzzy; mistranslation could confuse default project path behavior.
- **Study notes:** Confirm consistency of “folder” terminology and action wording (“Choose new location”).

### [sources/desktop/plasma-desktop/po/sv/kcm_device_automounter.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_device_automounter.po)
- **Purpose:** Swedish strings for removable-media automount KCM.
- **Important symbols/config:** Device override model columns (`On Login`, `On Attach`), remembered-vs-unknown-device policy text, forget-device action.
- **Dependencies:** Solid hardware model, automount policy storage, UI from `.ui` forms.
- **Integration role:** User policy layer for safe/automatic mounting decisions at login/attach.
- **Risks:** Old revision date; fuzzy long explanatory text may lag current behavior nuances.
- **Study notes:** Verify “remembered device” concept is accurately translated because it affects trust/autostart expectations.

### [sources/desktop/plasma-desktop/po/sv/kcm_gamecontroller.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_gamecontroller.po)
- **Purpose:** Swedish localization for game controller settings/testing KCM.
- **Important symbols/config:** Device/controller type enums, button/axis labels, pointer+keyboard emulation toggle.
- **Dependencies:** Controller input backend (device models), QML diagnostics UI.
- **Integration role:** Localized diagnostics and policy surface for non-game controller behavior in Plasma.
- **Risks:** Several fuzzy/new strings (Joy-Con naming, warnings, permission toggles) may be inconsistent or incomplete.
- **Study notes:** Check technical naming style (brand/device terms) and safety messaging about sleep/lock interaction.

### [sources/desktop/plasma-desktop/po/sv/kcm_kded.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_kded.po)
- **Purpose:** Swedish translation for background services manager KCM (`kded6` service control).
- **Important symbols/config:** Start/stop failure messages, service-state filters, startup toggle labels.
- **Dependencies:** kded service manager D-Bus interactions, QML service list UI.
- **Integration role:** Localized operational control for startup and runtime KDE services.
- **Risks:** Typo-like source text (“saved changed”) is mirrored; fuzzy entries on status/inlinemessage strings.
- **Study notes:** Review service-control wording for operational precision and error diagnosis.

### [sources/desktop/plasma-desktop/po/sv/kcm_keyboard.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_keyboard.po)
- **Purpose:** Swedish localization for keyboard KCM (layouts, repeat rate, switching policy, bindings, preview).
- **Important symbols/config:** `bindings.cpp`, `xkboptionsmodel.cpp`, `ui/main.qml`, `Switching.qml`, phone variant UI, preview app (`tastenbrett`).
- **Dependencies:** XKB layout/model data, global shortcuts, preview renderer.
- **Integration role:** Main localized keyboard behavior/layout configuration interface.
- **Risks:** Mix of legacy and new strings; some fuzzy labels in mobile UI could reduce clarity on small screens.
- **Study notes:** Validate terminology consistency for “layout/model/variant” and shortcut scopes (window/app/desktop/global).

### [sources/desktop/plasma-desktop/po/sv/kcm_keys.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_keys.po)
- **Purpose:** Swedish strings for global shortcuts KCM (apps/commands/services/common actions, conflict resolution, import/export schemes).
- **Important symbols/config:** Conflict dialogs with rich placeholders, export/import workflow, command editor dialogs.
- **Dependencies:** Global shortcuts daemon/service, KCM models for actions and schemes.
- **Integration role:** Localized governance layer for system-wide keybindings and custom command actions.
- **Risks:** Many fuzzy entries in core UI actions; ambiguous translations could cause accidental shortcut loss/reassignment.
- **Study notes:** Pay special attention to destructive/undo text and shortcut-capture accessibility labels.

### [sources/desktop/plasma-desktop/po/sv/kcm_krunnersettings.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_krunnersettings.po)
- **Purpose:** Swedish localization for KRunner behavior settings (position, history mode, plugin configuration entrypoint).
- **Important symbols/config:** Radio groups for history strategy and screen position; clear-history activity scope menu.
- **Dependencies:** KRunner config backend and plugin manager entry.
- **Integration role:** Thin localized settings page controlling search UX behavior.
- **Risks:** Multiple fuzzy labels around radio-group context; mislabeling can invert expected history behavior.
- **Study notes:** Ensure “suggestions” vs “auto-complete” distinctions remain clear in Swedish.

### [sources/desktop/plasma-desktop/po/sv/kcm_landingpage.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_landingpage.po)
- **Purpose:** Swedish localization for System Settings landing/quick settings (theme mode, animation speed, click behavior, common pages).
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` keys for color scheme, click policy, look-and-feel auto switching.
- **Dependencies:** KDE globals settings, look-and-feel packages, quick links to other KCMs.
- **Integration role:** High-visibility localized first-touch configuration surface.
- **Risks:** Fuzzy labels in key onboarding controls may degrade first-run comprehension.
- **Study notes:** Verify day/night theme tooltip and click-mode explanatory lines for novice clarity.

### [sources/desktop/plasma-desktop/po/sv/kcm_plasmasearch.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_plasmasearch.po)
- **Purpose:** Swedish translation for Plasma Search plugin management plus KRunner plugin installer messaging.
- **Important symbols/config:** Favorite/available plugin sections, add/remove favorite controls, installer confirmation/security dialogs.
- **Dependencies:** Search plugin model, KNewStuff/install pipeline, PackageKit/script-based installers.
- **Integration role:** Localized plugin prioritization and extension lifecycle UX.
- **Risks:** Security-warning text is long and critical; translation ambiguity could affect safe install decisions.
- **Study notes:** Cross-check consistency with `kcm_krunnersettings.po` to avoid diverging terminology for shared concepts.

### [sources/desktop/plasma-desktop/po/sv/kcm_recentFiles.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_recentFiles.po)
- **Purpose:** Swedish localization for recent-files/activity-history retention and clearing controls.
- **Important symbols/config:** KConfig keys for retention months, remember modes, app allow/block lists; “forget last hour/day/everything” actions.
- **Dependencies:** `kactivitymanagerd` scoring/history plugin settings and Qt UI form.
- **Integration role:** Privacy/history policy UI text for per-app and global tracking behavior.
- **Risks:** Message “Cleared the activity history.” translation appears imperative-like (“Rensa...”), potentially grammatical mismatch.
- **Study notes:** Re-check temporal phrasing and remember/do-not-remember options for privacy-sensitive correctness.

### [sources/desktop/plasma-desktop/po/sv/kcm_smserver.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_smserver.po)
- **Purpose:** Swedish localization for session manager KCM (logout confirm, restore mode, ignored apps, firmware reboot option).
- **Important symbols/config:** `smserversettings.kcfg` (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and QML status/actions.
- **Dependencies:** Session restore backend, power/restart integration, firmware setup request support.
- **Integration role:** Localized control of session continuity and shutdown/firmware behavior.
- **Risks:** Fuzzy entries in firmware/status strings; subtle distinction between UEFI settings and generic firmware screen must remain precise.
- **Study notes:** Validate ignored-app format guidance (`desktop file id` vs executable names on X11).

### [sources/desktop/plasma-desktop/po/sv/kcm_solid_actions.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_solid_actions.po)
- **Purpose:** Swedish translation for Solid device actions editor (rule predicates + command templates for device-triggered actions).
- **Important symbols/config:** Predicate types (`Property Match`, conjunction/disjunction, interface match), command expansion tokens `%f/%d/%i`, action CRUD dialogs.
- **Dependencies:** Solid hardware abstraction, desktop-file generation, predicate parser/editor.
- **Integration role:** Advanced localization for automations triggered by storage/device conditions.
- **Risks:** Very old revision date; mistranslating predicate logic terms can cause user misconfiguration with hard-to-debug behavior.
- **Study notes:** Confirm logical terms (conjunction/disjunction) and command-token help text accuracy.

### [sources/desktop/plasma-desktop/po/sv/kcm_splashscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_splashscreen.po)
- **Purpose:** Swedish localization for splash screen theme selection/removal/preview KCM.
- **Important symbols/config:** `splashscreensettings.kcfg` current theme key; QML actions for Get New, preview, remove constraints.
- **Dependencies:** Theme model, preview launcher, install source (KNewStuff).
- **Integration role:** Localized presentation preferences for startup UX.
- **Risks:** Fuzzy tooltip/action entries around remove/preview could invert user expectations.
- **Study notes:** Ensure prohibition messages (active/system-installed theme cannot be deleted) are explicit.

### [sources/desktop/plasma-desktop/po/sv/kcm_tablet.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/sv/kcm_tablet.po)
- **Purpose:** Swedish localization for drawing-tablet KCM (display mapping, pen mode/pressure/calibration, pad buttons/rings/dials, tester).
- **Important symbols/config:** Rich action taxonomy in `inputsequence.cpp`; orientation/mapping modes; calibration flow messages with timeout; extensive QML tabs/dialogs.
- **Dependencies:** Tablet input backend, display topology, calibration engine, shortcut/mouse/pen event mapping.
- **Integration role:** Localization for complex creative-input configuration with high interaction density.
- **Risks:** Some fuzzy labels in core controls (`Up/Down/Speed`, mapping labels, placeholders); ambiguity can directly impact input behavior setup.
- **Study notes:** Validate terminology for pad vs pen controls, “map to portion,” and calibration instructions since usability depends on precision.

