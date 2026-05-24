# Research: sources/desktop/plasma-desktop/po/ms/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012154-5071200882f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/ms/kaccess.po`
- **Purpose:** Malay localization for the `kaccess` runtime accessibility helper (AccessX state changes, confirmation dialogs, keyboard gesture prompts, screen reader toggle shortcut).
- **Important symbols/config:** Modifier/locking key state strings (`Shift`, `Ctrl`, `Alt`, `Meta/Super/Hyper/AltGraph`, `Num/Caps/Scroll Lock`), AccessX feature names (`Slow/Bounce/Sticky/Mouse keys`), multi-variant activation/deactivation confirmation templates using `%1..%4`.
- **Dependencies/integration role:** Loaded by KDE i18n at runtime from `kaccess.cpp`/`main.cpp`; tightly coupled to shortcut category naming and notification text.
- **Risks:** Very old translation revision (2010) vs recent POT; several `fuzzy`/empty entries (e.g., screen reader toggle, category labels) can cause English fallback and inconsistent UI language.
- **Study notes:** Check placeholder fidelity and consistency for action verbs (`activate/deactivate`) across the many combinatorial dialog variants.

### `sources/desktop/plasma-desktop/po/ms/kcm_access.po`
- **Purpose:** Malay localization for Accessibility KCM UI (keyboard accessibility, bell, zoom/magnifier, invert, color-blindness correction, shake pointer, screen reader, shortcuts).
- **Important symbols/config:** Large set of `.kcfg` labels and QML UI texts; Orca-related errors (`gsettings`, `orca --setup`), KWin effect toggles, Wayland-specific zoom gesture notice.
- **Dependencies/integration role:** Bridges strings from `kcmaccess.cpp`, many `kcfg` schemas, and QML pages under `ui/`; used across System Settings accessibility sections.
- **Risks:** High untranslated surface area (`msgstr ""`) and multiple fuzzy legacy translations; accessibility copy quality directly affects usability for users who rely on these features.
- **Study notes:** Prioritize translating actionable controls/tooltips first (enable toggles, units `ms/min`, warnings, missing Orca guidance).

### `sources/desktop/plasma-desktop/po/ms/kcm_desktoppaths.po`
- **Purpose:** Localization for Desktop Paths KCM (standard user folders: Desktop/Documents/Downloads/Videos/Pictures/Music/Public/Templates/Projects).
- **Important symbols/config:** Folder label patterns, explanatory tooltips, and “Choose new location” action.
- **Dependencies/integration role:** Used by `ui/main.qml` and `ui/UrlRequester.qml`; affects path-management UI in System Settings.
- **Risks:** Mostly old/fuzzy wording from “path” era to newer “folder” terminology; outdated phrasing can reduce clarity.
- **Study notes:** Ensure consistent term choice (`folder` vs `path`) and natural Malay for “open or save” defaults.

### `sources/desktop/plasma-desktop/po/ms/kcm_device_automounter.po`
- **Purpose:** Localization for removable-media automount KCM.
- **Important symbols/config:** Per-device automount flags (`On Login`, `On Attach`), remembered/unknown device policy, “Forget Device”, device group labels (`All/Attached/Disconnected`), UDI text.
- **Dependencies/integration role:** Strings span `.ui` form and `DeviceModel.cpp`; integrated with Solid device tracking and policy controls.
- **Risks:** Many untranslated policy/help texts; these are high-impact because they explain security/behavior semantics.
- **Study notes:** Validate nuanced terms around “remembered devices” and “manually mounted before.”

### `sources/desktop/plasma-desktop/po/ms/kcm_kded.po`
- **Purpose:** Localization for background services manager KCM (`kded6` services control).
- **Important symbols/config:** Start/stop failure messages, service filter categories (`All Services`, `Running`, `Not Running`), startup toggle descriptions, inline manager-status warnings.
- **Dependencies/integration role:** Connected to `kcmkded.cpp` and `ui/main.qml`; reflects runtime service manager state and controls.
- **Risks:** Error strings include a typo-like source text (`saved changed`), plus many fuzzy translations; operational failures may be poorly communicated.
- **Study notes:** Preserve `%1` in failure details; align wording for “service” and “startup loading” actions.

### `sources/desktop/plasma-desktop/po/ms/kcm_keyboard.po`
- **Purpose:** Localization for keyboard KCM (layout management, switching policy, key repeat, bindings, preview).
- **Important symbols/config:** Layout switch actions from `bindings.cpp`, keyboard model/vendor formatting, layout dialog controls, switching scope (`All windows`/`Desktop`/`Application`/`Window`), repeat delay/rate units.
- **Dependencies/integration role:** Used by C++ backend and multiple QML pages (`main.qml`, `Switching.qml`, `LayoutDialog.qml`, etc.).
- **Risks:** Many fuzzy/outdated strings; shortcut and policy labels are easy to mistranslate and can alter user expectations.
- **Study notes:** Pay attention to accessibility labels and `%1` dynamic values in spinboxes/tooltips.

### `sources/desktop/plasma-desktop/po/ms/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, restore mode, ignored apps, firmware reboot options).
- **Important symbols/config:** `smserversettings.kcfg` entries; UI strings for “On login” restore behavior, ignored app identifiers, firmware/UEFI restart messaging.
- **Dependencies/integration role:** Drives session/leave preferences UI in `ui/main.qml`.
- **Risks:** Old fuzzy translations and newly added firmware strings mostly untranslated; incorrect wording can cause risky reboot misunderstandings.
- **Study notes:** Ensure distinction between “UEFI firmware settings” and generic “firmware setup screen.”

### `sources/desktop/plasma-desktop/po/ms/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (rule predicates + command actions for devices).
- **Important symbols/config:** Predicate types (`Property Match`, `Content Conjunction/Disjunction`, `Device Interface Match`), command macro help (`%f`, `%d`, `%i`), validation errors.
- **Dependencies/integration role:** Strings from `ActionEditor.*`, `SolidActions.*`, `PredicateItem.cpp`; used in advanced device-trigger automation UI.
- **Risks:** Complex technical text + many fuzzy translations; mistranslation can break user understanding of matching logic and command placeholders.
- **Study notes:** Keep terminology consistent for predicate logic (“all/any/must equal/contains”) and do not alter macro tokens.

### `sources/desktop/plasma-desktop/po/ms/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM.
- **Important symbols/config:** Automatic date/time toggle, timezone tab, privilege/error messages (`Unable to change NTP settings`, set time/timezone failures).
- **Dependencies/integration role:** Mixed `.ui` and C++ (`dtime.cpp`, `main.cpp`) strings for system clock operations.
- **Risks:** Permission/error texts are partially untranslated; user may not understand why operations fail.
- **Study notes:** Validate admin/root-context explanation text remains clear and current.

### `sources/desktop/plasma-desktop/po/ms/kcmmouse.po`
- **Purpose:** Localization for pointer/mouse KCM (device selection, acceleration, scrolling, extra button bindings).
- **Important symbols/config:** Backend and device-hotplug error messages, per-device toggles, left-handed mode, simultaneous-click middle button, scroll inversion, middle-button scrolling, extra-button binding workflow.
- **Dependencies/integration role:** Uses backend C++ (`kcm.cpp`, Wayland backend) + QML UI (`main.qml`, `bindings.qml`).
- **Risks:** Many newly added diagnostics untranslated; this weakens troubleshooting for device/backend failures.
- **Study notes:** Confirm clarity of warnings about behavior side effects (50ms latency, middle-drag conflicts).

### `sources/desktop/plasma-desktop/po/ms/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (`knetattach`) to create remote folder links (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** Connection-type-specific instructions, server/user/port/protocol/folder fields, encryption toggle, save/connect actions.
- **Dependencies/integration role:** Tied to `knetattach.cpp` and `knetattach.ui`; user-facing flow for remote mounts.
- **Risks:** Mostly old translation set; terminology errors (protocol names, secure shell phrasing) can confuse setup.
- **Study notes:** Keep action labels consistent (`Save & Connect`, `Connect`) and review typo-prone translated prose.

### `sources/desktop/plasma-desktop/po/ms/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop containment/folder view applet config and file-view interactions.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), sorting/arrangement/view mode labels, preview settings, desktop context menu items, folder/trash actions, warning about too many desktop files.
- **Dependencies/integration role:** Spans many QML files and folder plugin C++ (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Risks:** Very broad scope with mixed old/fuzzy/new strings; inconsistencies can fragment UX across config panels and context menus.
- **Study notes:** Verify sort/alignment vocabulary and high-frequency actions (`Open`, `Properties`, `Move to Trash`, `Refresh`).

### `sources/desktop/plasma-desktop/po/ms/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet (appearance and context actions).
- **Important symbols/config:** IM list orientation (`Vertical/Horizontal`), custom font controls, panel icon size modes, context menu actions (`Configure Input Method`, `Reload Config`, `Exit Input Method`).
- **Dependencies/integration role:** QML-only strings (`ConfigAppearance.qml`, `ContextMenu.qml`, `main.qml`).
- **Risks:** Sparse/old translation with many empty strings; input-method UI may appear mostly English.
- **Study notes:** Ensure concise terms for IM/Panel concepts and consistent capitalization.

### `sources/desktop/plasma-desktop/po/ms/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager widget.
- **Important symbols/config:** General options (show outlines/icons/current screen/wrap), layout modes, text display modes, behavior when selecting current desktop/activity, tooltip and context-menu desktop/activity actions.
- **Dependencies/integration role:** QML pager config + runtime UI.
- **Risks:** Significant untranslated modern strings; activity-vs-desktop distinctions are easy to blur.
- **Study notes:** Keep “activity” and “virtual desktop” translated distinctly to avoid conceptual overlap.

### `sources/desktop/plasma-desktop/po/ms/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (appearance, grouping/sorting behavior, context menu actions, media controls, recent items).
- **Important symbols/config:** Extensive behavior toggles (grouping, middle-click, wheel behavior, filtering by desktop/activity/screen), window management actions, pin/unpin, audio mute/unmute, tooltip badges/counts.
- **Dependencies/integration role:** C++ backend (`backend.cpp`) plus many QML files (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `Task`, `ToolTipInstance`).
- **Risks:** Very large untranslated surface; behavior labels are critical and ambiguity can cause misconfiguration.
- **Study notes:** Prioritize translating action-heavy context menu entries and sentence-fragment options that complete UI phrases.

### `sources/desktop/plasma-desktop/po/ms/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash widget status and menu actions.
- **Important symbols/config:** Status states (`Emptying…`, item count plural, `Empty`), menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies/integration role:** Simple QML applet (`main.qml`) with frequent visibility.
- **Risks:** Small file but includes untranslated new labels; status/action mismatch can be user-facing immediately.
- **Study notes:** Verify plural output reads naturally for `One item` vs `%1 items`.

### `sources/desktop/plasma-desktop/po/ms/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Localization for Window List widget (active app display mode, hover-open behavior, filtering/sorting open windows).
- **Important symbols/config:** Display choices (`Icon and name`/`Icon`/`Name`), open-on-hover delay, window filters (desktop/activity/screen/minimized), sort strategies.
- **Dependencies/integration role:** QML config + runtime list view (`main.qml`).
- **Risks:** Many empty translations; usability depends on correctly understanding filter/sort controls.
- **Study notes:** Preserve accessibility phrasing and numeric unit suffixes (`ms`).

### `sources/desktop/plasma-desktop/po/ms/plasma_runner_plasma-desktop.po`
- **Purpose:** Localization for KRunner keywords/actions opening Plasma/KWin interactive consoles.
- **Important symbols/config:** Trigger keywords (`desktop console`, `wm console`, `:q:` variants) and descriptions for launching consoles with script file paths.
- **Dependencies/integration role:** Used by runner plugin (`plasma-desktop-runner.cpp`) in KRunner command discovery.
- **Risks:** Keyword translations can impact discoverability; should generally preserve intended command tokens.
- **Study notes:** Confirm translated keywords remain practical for Malay users while not breaking expected runner matching patterns.

