# Research: sources/desktop/plasma-desktop/po/sq/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012282-23519a6980e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/sq/kaccess.po`
- **Purpose:** Albanian localization for `kaccess` (KDE accessibility daemon/tool), mainly runtime notifications and confirmation dialogs for AccessX features (Sticky/Slow/Bounce/Mouse keys, modifier/lock key state).
- **Important symbols/config:** Heavy use of `%1..%4` placeholders in multi-feature activation/deactivation prompts; keyboard gesture strings (Shift 5x, hold Shift 8s) and shortcut category naming (`Accessibility`).
- **Dependencies/integration role:** Binds to `kaccess.cpp` and `main.cpp` UI/notification text; feeds translated strings to accessibility prompts and global shortcut labels.
- **Risks:** Many `msgstr ""` untranslated entries and `fuzzy` markers; old revision metadata (2009) vs recent POT date suggests incomplete modern coverage and potential mixed-language UX.
- **Study notes:** Validate placeholder ordering and plural/grammar in complex confirm sentences before translation updates.

## `sources/desktop/plasma-desktop/po/sq/kcm_access.po`
- **Purpose:** Albanian localization for the Accessibility KCM (System Settings module), including QML pages for bell, keyboard filters, mouse navigation, screen reader, zoom/magnifier, invert, shake pointer, and color-blindness correction.
- **Important symbols/config:** Mirrors many `.kcfg` keys (e.g., `StickyKeys`, `VisibleBell`, `Enabled` screen reader) and rich QML contexts (`@label`, `@option:check`, pluralized `%1 ms/min` suffixes).
- **Dependencies/integration role:** Text layer for `kcmaccess.cpp`, numerous `kcmaccessibility*.kcfg`, and `ui/*.qml`; integrates with KWin effects and Orca setup/error messaging.
- **Risks:** Large untranslated surface and fuzzy legacy mappings; accessibility-facing wording quality directly affects usability for assistive features.
- **Study notes:** Prioritize high-impact pages (ActivationShortcuts, ScreenReader, KeyboardFilters) and consistency of units (`ms`, `min`, `px`) and action verbs.

## `sources/desktop/plasma-desktop/po/sq/kcm_kded.po`
- **Purpose:** Albanian localization for KDED service manager KCM (start/stop background services, startup behavior).
- **Important symbols/config:** Error paths for start/stop failures and save-notify failures to `kded6`; filter categories (`All Services`, `Running`, `Not Running`).
- **Dependencies/integration role:** Used by `kcmkded.cpp` and `ui/main.qml`; tied to runtime state of `kded6`.
- **Risks:** Untranslated operational/error messages reduce diagnosability when service actions fail.
- **Study notes:** Keep service-action strings precise and imperative; verify wording for automatic restart/start-stop notices.

## `sources/desktop/plasma-desktop/po/sq/kcm_keyboard.po`
- **Purpose:** Albanian localization for Keyboard KCM: layout management, switching behavior, key repeat, model selection, shortcuts, and preview tooling.
- **Important symbols/config:** Strings map to `bindings.cpp`, `xkboptionsmodel.cpp`, and many QML views (`LayoutDialog`, `Switching`, phone variant); includes plural shortcuts (`%1 shortcut(s)`).
- **Dependencies/integration role:** Bridges XKB options/model UI and layout-switching actions; integrates with keyboard preview app (`tastenbrett`).
- **Risks:** Some fuzzy/untranslated entries in core flows (`Switch to Next`, preview errors) can confuse setup; mixed old/new wording across desktop and mobile QML.
- **Study notes:** Validate consistent terminology for layout/variant/model and policy scope (window/app/desktop/global).

## `sources/desktop/plasma-desktop/po/sq/kcm_smserver.po`
- **Purpose:** Albanian localization for session management KCM (logout confirmation, session restore policy, ignored apps, firmware reboot-to-setup).
- **Important symbols/config:** Tracks `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and firmware-specific UI options.
- **Dependencies/integration role:** Used in `ui/main.qml` for session restore UX and restart-to-UEFI messaging.
- **Risks:** Untranslated explanatory text around ignored app identifiers and firmware behavior may cause misconfiguration.
- **Study notes:** Pay attention to technical wording distinction between “UEFI settings” and generic “firmware setup screen.”

## `sources/desktop/plasma-desktop/po/sq/kcm_solid_actions.po`
- **Purpose:** Albanian localization for Solid device action editor KCM (custom actions triggered by device predicates).
- **Important symbols/config:** Predicate terminology (`Property Match`, conjunction/disjunction, interface match), command expansion tokens (`%f`, `%d`, `%i`), action validation errors.
- **Dependencies/integration role:** Connected to `ActionEditor`, `PredicateItem`, `SolidActions` C++/UI; influences rule-authoring UX for hardware-triggered actions.
- **Risks:** Many missing translations in validation and predicate explanations can make advanced rule editing error-prone.
- **Study notes:** Preserve technical meaning of predicate logic and placeholder tokens exactly.

## `sources/desktop/plasma-desktop/po/sq/kcm_splashscreen.po`
- **Purpose:** Albanian localization for Splash Screen KCM (theme selection, preview, install/remove constraints).
- **Important symbols/config:** `None`/no-splash option, delete restrictions for active/system themes, `splashscreensettings.kcfg` theme key.
- **Dependencies/integration role:** Strings used by `kcm.cpp` and `ui/main.qml` for appearance management workflow.
- **Risks:** A few fuzzy entries around actions/tooltips; could blur meaning between preview/remove.
- **Study notes:** Ensure destructive-action tooltips clearly distinguish “remove allowed” vs “cannot delete active/system-installed.”

## `sources/desktop/plasma-desktop/po/sq/kcm_tablet.po`
- **Purpose:** Albanian localization for Drawing Tablet KCM: device mapping, stylus/pad actions, calibration, tester, orientation, pressure curves.
- **Important symbols/config:** Rich action taxonomy (keyboard/mouse/pen/scroll/app-defined/disabled), mapping modes (`Stretch and Fill`, `Map to Portion`), event log formats (`X=%1 Y=%2 P=%3%`).
- **Dependencies/integration role:** Covers `kcmtablet.cpp`, `inputsequence.cpp`, and many QML tabs/dialogs (`DisplayTab`, `StylusTab`, `PadTab`, `Calibration`, `Tester`).
- **Risks:** Several core action labels remain untranslated; technical calibration guidance must be accurate for safe usability.
- **Study notes:** Verify consistency across “button/dial/ring” terminology and left-handed/mode explanations.

## `sources/desktop/plasma-desktop/po/sq/kcmkclock.po`
- **Purpose:** Albanian localization for Date & Time KCM (date/time, timezone, NTP/clock setting failures).
- **Important symbols/config:** Includes legacy Qt UI (`dateandtime.ui`) and runtime error strings (`Unable to set current time/timezone/NTP settings`).
- **Dependencies/integration role:** Used by `dtime.cpp` and `main.cpp`; interfaces with privileged system time services.
- **Risks:** Missing translations in critical error/help text weaken troubleshooting when privileged operations fail.
- **Study notes:** Keep admin/permission guidance explicit since module behavior differs for non-root users.

## `sources/desktop/plasma-desktop/po/sq/kcmmouse.po`
- **Purpose:** Albanian localization for Mouse/Pointer KCM: device enablement, handedness, acceleration, scroll behavior, extra button bindings.
- **Important symbols/config:** Backend failure messages (`kwin_wl_backend`, backend selection/load/save errors), binding workflow strings (`Add Binding…`, press button prompts).
- **Dependencies/integration role:** Frontend text for `kcm.cpp` and `ui/*.qml`; depends on pointer backend/device hotplug events.
- **Risks:** Many untranslated runtime errors and settings labels; this affects recoverability when backend/device state is invalid.
- **Study notes:** Prioritize translating safety/tooltip text about latency/interference (`middle-button drag`, simultaneous buttons).

## `sources/desktop/plasma-desktop/po/sq/knetattach.po`
- **Purpose:** Albanian localization for Network Folder Wizard (WebDAV, SSH/FISH, FTP, SMB connection presets).
- **Important symbols/config:** Instructional wizard text for required fields (server/port/folder/user/protocol/encryption), connect/save actions.
- **Dependencies/integration role:** Used by `knetattach.cpp`, `knetattach.ui`, and `main.cpp`; drives remote-location setup in file manager context.
- **Risks:** Untranslated setup instructions increase connection failure likelihood; protocol-specific guidance needs clarity.
- **Study notes:** Ensure consistency of terminology for “folder,” “server,” and “secure shell connection.”

## `sources/desktop/plasma-desktop/po/sq/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Albanian localization for desktop containment/folder view applet configuration and desktop icon view context menus.
- **Important symbols/config:** Extensive configuration vocabulary (location source, filtering, arrangement, sort, previews, rename, typing behavior) plus folder operations (`Restore`, `Show Target`, `Empty Trash`, `Properties`).
- **Dependencies/integration role:** Spans QML config pages and C++ folder model/menu classes (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Risks:** Partial/fuzzy translations across many frequently used desktop interactions; mislabeled file operations could be high-impact.
- **Study notes:** Verify action verbs for filesystem operations and ensure menu terminology is consistent with Dolphin/Plasma conventions.

## `sources/desktop/plasma-desktop/po/sq/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Albanian localization for Input Method Panel applet configuration and context menu.
- **Important symbols/config:** Appearance settings (orientation, font, panel icon scaling), runtime actions (`Configure Input Method`, `Reload Config`, `Exit Input Method`).
- **Dependencies/integration role:** Strings in `qml/*.qml` for kimpanel widget behavior and menu interactions.
- **Risks:** Mostly untranslated modern UI text; users may struggle to configure IM display behavior.
- **Study notes:** Keep IM-specific terms concise; ensure “vertical/horizontal” orientation wording matches panel paradigms.

## `sources/desktop/plasma-desktop/po/sq/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Albanian localization for Pager applet (virtual desktops/activities overview and switching).
- **Important symbols/config:** Layout modes, text-display modes, wrap navigation, current desktop/activity selection behavior, context actions (add/remove desktop, configure activities).
- **Dependencies/integration role:** QML config/runtime strings for pager interaction and accessibility labels/tooltips.
- **Risks:** Untranslated control labels and tooltip grammar may reduce discoverability of activity/desktop features.
- **Study notes:** Distinguish clearly between “virtual desktop” and “activity” in Albanian to avoid conceptual conflation.

## `sources/desktop/plasma-desktop/po/sq/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Albanian localization for Show Desktop / Minimize All applet, including “peek” mode.
- **Important symbols/config:** Dual-state actions (`Minimize All Windows` vs `Restore Windows`; `Peek` vs `Stop Peeking`) and descriptive tooltips.
- **Dependencies/integration role:** Text for controller QML components and accessibility indicator naming.
- **Risks:** Some fuzzy strings; if state labels are unclear, users can misinterpret toggle behavior.
- **Study notes:** Confirm stateful verb consistency so tooltip/action pairs read as opposites.

## `sources/desktop/plasma-desktop/po/sq/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Albanian localization for Task Manager applet (appearance, grouping, sorting, filtering, context menu window controls, media controls, recents/places).
- **Important symbols/config:** Very large option surface: grouping mode, click/scroll behavior, per-desktop/activity filters, pin/unpin, window management actions, audio mute/volume controls, numeric badges.
- **Dependencies/integration role:** Used across backend C++ (`backend.cpp`) and many QML files (`ConfigAppearance`, `ConfigBehavior`, `ContextMenu`, `ToolTipInstance`, `Task`).
- **Risks:** Broad untranslated area in high-traffic UI; incorrect/missing wording can cause operational mistakes (close/move/desktop/activity actions).
- **Study notes:** Prioritize translation QA for context menu verbs and sentence-fragment options that rely on concatenation semantics.

## `sources/desktop/plasma-desktop/po/sq/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Albanian localization for Trash applet status and context menu.
- **Important symbols/config:** Core state machine text (`Emptying…`, item count pluralization, `Open`, `Empty`, settings action).
- **Dependencies/integration role:** Single QML applet (`main.qml`) with status and actions tied to trash backend state.
- **Risks:** Mixed legacy/fuzzy remnants and missing modern strings can produce inconsistent status/action language.
- **Study notes:** Validate plural forms and ensure destructive action wording is unmistakable.

## `sources/desktop/plasma-desktop/po/sq/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Albanian localization for Window List applet configuration and main view.
- **Important symbols/config:** Active-app display mode, open-on-hover delay (`%1 ms`), window filtering by desktop/activity/screen/minimized state, sort modes.
- **Dependencies/integration role:** QML-only integration (`config.qml`, `ConfigGeneral.qml`, `main.qml`) for task/window listing behavior.
- **Risks:** Mostly untranslated modern labels/options; can hinder fine-grained behavior tuning.
- **Study notes:** Keep sorting/filtering terminology aligned with Task Manager wording to reduce cognitive friction.

