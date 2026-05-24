# Research: sources/desktop/plasma-desktop/po/ml/kcm_device_automounter.po

Source group: `group-012150-9c0627d20f6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ml/kaccess.po`
- **Purpose:** Malayalam localization for `kaccess` (keyboard accessibility daemon/tool) user prompts, notifications, and action confirmations.
- **Important symbols/config:** Modifier/locking key state messages (`Shift`, `Control`, `Alt`, `Meta`, `Num Lock`, etc.), AccessX feature labels (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), gesture-triggered confirmation text, shortcut category naming.
- **Dependencies/integration:** Strings map to `kaccess.cpp` and `main.cpp`; consumed at runtime by KDE i18n (`kde-format`) in Plasma accessibility workflows.
- **Risks:** Several untranslated/fuzzy entries; old `PO-Revision-Date` vs newer `POT-Creation-Date`; potential semantic mismatch (e.g., AltGraph line appears translated like Hyper).
- **Study notes:** Prioritize reviewing fuzzy/untranslated strings and consistency of technical terms across modifier keys and AccessX behavior text.

## `sources/desktop/plasma-desktop/po/ml/kcm_access.po`
- **Purpose:** Malayalam localization for the Accessibility KCM UI (keyboard, bell, mouse nav, zoom/magnifier, screen reader, invert, shake cursor, color correction).
- **Important symbols/config:** `.kcfg` entries for behavior flags/timeouts/beeps/effects; QML labels for each accessibility panel; Orca and KWin-related actions (`Toggle Invert Effect`, Orca setup errors).
- **Dependencies/integration:** Used by `kcmaccess.cpp`, many `ui/*.qml`, and KConfigXT schema files; integrates with KWin effects and notification settings.
- **Risks:** Large untranslated surface; many fuzzy entries; stale translation date vs 2026 templates; accessibility wording quality directly impacts usability.
- **Study notes:** Audit all `@option/@label/@info` strings first (screen-reader critical), then align terminology for “Enable/Disable”, “bell”, and gesture semantics.

## `sources/desktop/plasma-desktop/po/ml/kcm_activities.po`
- **Purpose:** Malayalam strings for Activities KCM (create/edit/delete activity, policy toggles, shortcut assignment).
- **Important symbols/config:** Activity editor fields (icon/name/description), permissions-like toggles (tracking, screen sleep, shutdown/sleep), deletion confirmation.
- **Dependencies/integration:** Bound to `activityconfig.cpp` and `ui/*.qml`; interfaces with Plasma Activity Manager.
- **Risks:** Essentially untranslated; old auto-generated translator metadata.
- **Study notes:** Keep consistent vocabulary for “Activity”, “tracking”, and lifecycle actions (“Create”, “Delete”, “Save”).

## `sources/desktop/plasma-desktop/po/ml/kcm_baloofile.po`
- **Purpose:** Malayalam localization for file indexing/search KCM (Baloo/File Search).
- **Important symbols/config:** Indexer control actions (pause/resume/delete index), indexing scope radios, hidden-files toggle, include/exclude location list, indexing status/progress lines.
- **Dependencies/integration:** QML-driven UI (`ui/main.qml`); affects KRunner/launcher metadata/search behavior.
- **Risks:** Major untranslated strings include warning text explaining feature impact; misunderstanding could cause accidental disabling/data deletion.
- **Study notes:** Verify long warning messages for clarity and technical accuracy (index rebuild cost, freed space, scope semantics).

## `sources/desktop/plasma-desktop/po/ml/kcm_desktoppaths.po`
- **Purpose:** Malayalam strings for standard user folder path configuration (Desktop/Documents/Downloads/etc.).
- **Important symbols/config:** Folder labels and explanatory tooltips; path chooser action.
- **Dependencies/integration:** QML UI (`ui/main.qml`, `ui/UrlRequester.qml`), likely XDG user-dir path settings.
- **Risks:** Many fuzzy entries and legacy terminology (“path” vs “folder”); old revision date.
- **Study notes:** Ensure each folder description matches modern KDE behavior and uses consistent Malayalam phrasing for default-location semantics.

## `sources/desktop/plasma-desktop/po/ml/kcm_device_automounter.po`
- **Purpose:** Malayalam localization for removable-device automount KCM.
- **Important symbols/config:** Per-device automount columns (`On Login`, `On Attach`), remembered/unknown-device policy, “Forget Device”, device groups/status text, UDI tooltips.
- **Dependencies/integration:** `DeviceAutomounterKCM.ui`, `DeviceModel.cpp`; integrates with Solid hardware detection and mount policy.
- **Risks:** Most strings untranslated, including explanatory policy text; user misconfiguration risk is high.
- **Study notes:** Translate policy descriptions carefully to preserve distinctions: remembered vs unknown devices, attach vs login behavior.

## `sources/desktop/plasma-desktop/po/ml/kcm_kded.po`
- **Purpose:** Malayalam strings for background services manager KCM (`kded6`).
- **Important symbols/config:** Start/stop failure messages, service filter states (all/running/not running), startup autoload toggles, status/inlinemessage guidance.
- **Dependencies/integration:** `kcmkded.cpp`, `ui/main.qml`; communicates with KDE Service Manager daemon.
- **Risks:** Some fuzzy strings and wording issues (“saved changed” typo originates source-side); poor translation can obscure service-state operations.
- **Study notes:** Focus on action verbs for operational safety (start/stop/enable/disable) and daemon-not-running diagnostics.

## `sources/desktop/plasma-desktop/po/ml/kcm_keyboard.po`
- **Purpose:** Malayalam localization for keyboard KCM (layouts, switching, repeat, model/options, previews, shortcuts).
- **Important symbols/config:** Global actions in `bindings.cpp`, layout dialog strings, switching scope options, key repeat delay/rate units, spare-layout concept, legacy shortcut notes.
- **Dependencies/integration:** C++ (`bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, preview app) + rich QML UI (`ui/*.qml`); integrates with XKB/Plasma OSD/keybindings.
- **Risks:** Mixed translated/untranslated/fuzzy state on core controls; many accessibility strings missing can degrade discoverability.
- **Study notes:** Normalize terms for layout/switching/shortcut; verify pluralized unit strings (`ms`, `repeats/s`) and shortcut-context phrasing.

## `sources/desktop/plasma-desktop/po/ml/kcm_krunnersettings.po`
- **Purpose:** Malayalam strings for KRunner behavior settings (position/history/plugin config entrypoint).
- **Important symbols/config:** Position (top/center), history modes (disabled/suggestions/autocomplete), history-clearing scope per activity.
- **Dependencies/integration:** `ui/main.qml`; linked to KRunner plugin configuration UI.
- **Risks:** Mostly untranslated; history mode distinctions may be unclear if left English.
- **Study notes:** Keep “suggestions” vs “auto-complete” clearly differentiated in Malayalam.

## `sources/desktop/plasma-desktop/po/ml/kcm_plasmasearch.po`
- **Purpose:** Malayalam localization for Plasma Search plugin management and KRunner plugin installer flows.
- **Important symbols/config:** Favorite/available plugin sections, toolbar actions, install/uninstall success/failure, security confirmation dialogs for scripts/binary packages.
- **Dependencies/integration:** `plasmasearch` KCM UI plus `plugininstaller/*` C++ jobs/dialogs; interacts with PackageKit/scripts/zypper.
- **Risks:** Security-critical warnings currently untranslated; users may accept risky installs without understanding prompts.
- **Study notes:** Prioritize translating all risk/confirmation copy (“Accept Risk And Continue”, script warnings) before cosmetic UI labels.

## `sources/desktop/plasma-desktop/po/ml/kcm_smserver.po`
- **Purpose:** Malayalam strings for session management KCM (logout confirmation, session restore policy, firmware reboot options).
- **Important symbols/config:** KConfig labels (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), QML options for restore modes and ignored apps syntax, firmware entry toggles.
- **Dependencies/integration:** `smserversettings.kcfg` + `ui/main.qml`; ties into session restore logic and reboot-to-firmware support.
- **Risks:** Old translations + fuzzy updates may misrepresent nuanced restore modes; ignored-app syntax instructions are complex.
- **Study notes:** Validate terminology for “session”, “logout”, “restore”, and firmware actions; ensure examples for excluded apps remain unambiguous.

## `sources/desktop/plasma-desktop/po/ml/kcm_solid_actions.po`
- **Purpose:** Malayalam localization for Solid device action editor/manager.
- **Important symbols/config:** Action add/edit/remove flow, predicate/parameter model terms (property match, conjunction/disjunction, interface match), command expansion placeholders (`%f`, `%d`, `%i`).
- **Dependencies/integration:** `ActionEditor.*`, `PredicateItem.cpp`, `SolidActions.*`, generator utility metadata.
- **Risks:** Technical predicate language partly untranslated/fuzzy; incorrect translation can break admin understanding of device-rule logic.
- **Study notes:** Maintain precise terminology for logical operators and matching semantics; preserve placeholder docs exactly.

## `sources/desktop/plasma-desktop/po/ml/kcm_splashscreen.po`
- **Purpose:** Malayalam localization for splash screen KCM.
- **Important symbols/config:** “None” theme behavior, delete restrictions, preview/remove actions, KConfig theme keys.
- **Dependencies/integration:** `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`; interacts with theme management/Get New flow.
- **Risks:** Mostly untranslated, including failure/constraint messages.
- **Study notes:** Translate actionable error text first (“cannot delete active/system-installed”).

## `sources/desktop/plasma-desktop/po/ml/kcm_touchpad.po`
- **Purpose:** Malayalam strings for touchpad configuration KCM (Wayland/X11 backend errors + full interaction settings).
- **Important symbols/config:** Backend error diagnostics, device selection and enablement, gesture/click/tap/scroll/acceleration options, multi-finger behaviors, UX hints.
- **Dependencies/integration:** C++ backend layers (`kwin_wayland`, `x11`) and QML UI (`ui/main.qml`).
- **Risks:** Many operational and troubleshooting strings untranslated; can block users from recovering from device/backend issues.
- **Study notes:** Translate all error and placeholder text first, then advanced interaction labels (tap-drag, middle-click emulation, natural scroll).

## `sources/desktop/plasma-desktop/po/ml/kcm_workspace.po`
- **Purpose:** Malayalam localization for global workspace behavior settings (tooltips/OSD, scrolling, click behavior, DnD, tablet mode).
- **Important symbols/config:** QML options + backing `.kcfg` entries for click mode, smooth scrolling, scrollbar behavior, double-click interval, tablet mode, middle-click paste.
- **Dependencies/integration:** `ui/main.qml`, `workspaceoptions_*settings.kcfg`; affects Plasma shell and KWin behavior.
- **Risks:** Most UI untranslated; mixed technical phrasing for behavior options can cause mistaken global UX changes.
- **Study notes:** Ensure mutually exclusive radio options read clearly as full sentences in Malayalam.

## `sources/desktop/plasma-desktop/po/ml/kcmkclock.po`
- **Purpose:** Malayalam localization for Date & Time KCM.
- **Important symbols/config:** Date/time tab labels, auto time setting (NTP), timezone tab, explanatory/system-permission text, runtime errors (`Unable to set timezone/time`).
- **Dependencies/integration:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`; integrates with system time service and timezone settings.
- **Risks:** Critical failure messages partly untranslated; old translation era may lag current NTP/privilege behavior text.
- **Study notes:** Verify consistency for “automatic time” wording and admin-permission guidance; prioritize all error-path strings.

## `sources/desktop/plasma-desktop/po/ml/kcmmouse.po`
- **Purpose:** Malayalam strings for mouse configuration KCM (device behavior + extra button key bindings).
- **Important symbols/config:** Backend/load/save error paths, per-device controls (enable, handedness, acceleration, scrolling), extra-button binding dialog flows.
- **Dependencies/integration:** C++ backend + QML UI (`ui/main.qml`, `ui/bindings.qml`); parallels touchpad architecture.
- **Risks:** Large untranslated core UI and diagnostics; user confusion likely for button-binding workflow.
- **Study notes:** Keep terminology aligned with touchpad KCM where settings overlap (pointer speed, acceleration, invert scroll).

## `sources/desktop/plasma-desktop/po/ml/kcmqtquicksettings.po`
- **Purpose:** Malayalam localization for advanced QtQuick rendering settings used by Plasma.
- **Important symbols/config:** Scene graph backend (`Automatic/OpenGL/Software/Vulkan`), render loop (`Automatic/Basic/Threaded`), force GL core profile warning.
- **Dependencies/integration:** `kcmqtquicksettingswidget.ui`; influences Plasma QtQuick runtime rendering behavior.
- **Risks:** Warning text untranslated despite high-impact settings that can destabilize desktop rendering.
- **Study notes:** Translate cautionary banner and backend labels with maximum clarity; avoid ambiguous technical loanwords.

## `sources/desktop/plasma-desktop/po/ml/knetattach.po`
- **Purpose:** Malayalam localization for Network Folder Wizard (`knetattach`) to create remote places/bookmarks.
- **Important symbols/config:** Protocol-specific guidance (WebDAV/SSH/FTP/SMB), server/user/port/folder/protocol fields, save+connect actions, encryption/icon options, connect error.
- **Dependencies/integration:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`; integrates with KDE network kioslaves/remote location handling.
- **Risks:** Mostly translated but legacy terminology may be dated; ensure modern protocol naming consistency.
- **Study notes:** Recheck protocol labels and field help text for current KDE UX wording and clarity.

## `sources/desktop/plasma-desktop/po/ml/org.kde.plasma.emojier.po`
- **Purpose:** Malayalam localization for Emoji Selector app/applet.
- **Important symbols/config:** Search/history controls, skin tone menu items, variant-selection UI, copy actions/feedback, category names.
- **Dependencies/integration:** `app/emojier.cpp`, `app/ui/*.qml`, `emojicategory.cpp`; integrates with clipboard and Plasma app launcher.
- **Risks:** Nearly all user-facing strings untranslated; untranslated category/navigation text harms discoverability.
- **Study notes:** Prioritize high-frequency actions (“Search”, “Copy”, “Recent”, “Clear History”) and category names, then tone/variant labels.

