# Research: sources/desktop/plasma-desktop/po/hsb/plasma_applet_org.kde.plasma.showdesktop.po

Source group: `group-012079-ffa977d74add`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/hsb/kaccess.po`
- **Purpose:** Upper Sorbian localization for the `kaccess` accessibility helper (AccessX gestures, sticky/slow/bounce/mouse keys, lock-key notifications, confirmation dialogs).
- **Important symbols/config:** `msgid/msgstr` pairs tied to `kaccess.cpp` and `main.cpp`; plural rule (`nplurals=4`); action strings like “Toggle Screen Reader On and Off”.
- **Dependencies:** Runtime strings consumed by KDE i18n (`kde-format`) in `kaccess` codepaths and shortcut categories.
- **Integration role:** User-facing prompts/warnings for enabling/disabling accessibility keyboard features and gesture-triggered state transitions.
- **Risks:** Many untranslated entries (`msgstr ""`) and `#, fuzzy` markers; very old `PO-Revision-Date` (2008) vs recent POT date (2026) suggests drift and mixed-era terminology.
- **Study notes:** Prioritize untranslated/fuzzy items around new shortcut/category wording and screen reader toggle; verify consistency of modifier-key naming (`Meta`, `Super`, `AltGraph`).

## `sources/desktop/plasma-desktop/po/hsb/kcm_access.po`
- **Purpose:** Upper Sorbian translations for Accessibility KCM UI (QML + `.kcfg`), covering bell, keyboard filters, mouse navigation, screen reader, zoom/magnifier, invert, shake pointer, colorblindness correction.
- **Important symbols/config:** Extensive `.kcfg` entry labels, QML control labels/tooltips, pluralized unit suffixes (`ms`, `min`, `px`), action labels (“Configure Shortcuts…”, “Launch Orca…”).
- **Dependencies:** KCM backend (`kcmaccess.cpp`), QML pages under `ui/`, KWin-related actions (invert), Orca integration strings.
- **Integration role:** Localization layer for almost all accessibility configuration surfaces in Plasma System Settings.
- **Risks:** Large untranslated surface area; numerous fuzzy carryovers from older phrasing; legacy terminology from older KDE-era strings still present in obsolete section.
- **Study notes:** High-value pass should focus first on active QML panels and `.kcfg` labels (these drive discoverability and accessibility clarity).

## `sources/desktop/plasma-desktop/po/hsb/kcm_desktoppaths.po`
- **Purpose:** Translations for Desktop Paths KCM (default folders like Desktop/Documents/Downloads/Videos/etc.).
- **Important symbols/config:** Labels/tooltips from `ui/main.qml` and `ui/UrlRequester.qml`; modern “folder” wording replaces older “path” wording.
- **Dependencies:** KCM UI that maps to XDG user directories and location pickers.
- **Integration role:** Localized text for default content-location management in Plasma settings.
- **Risks:** Many new strings untranslated/fuzzy; old translations reflect deprecated UX and may mismatch current QML wording.
- **Study notes:** Ensure consistent noun forms for all standard folders and align tooltip phrasing across media/document categories.

## `sources/desktop/plasma-desktop/po/hsb/kcm_kded.po`
- **Purpose:** Localization for Background Services (`kded6`) KCM: listing services, start/stop, startup auto-load toggles, runtime status messaging.
- **Important symbols/config:** Error/status strings from `kcmkded.cpp` and `ui/main.qml`; list filters (“All Services”, “Running”, “Not Running”).
- **Dependencies:** Service manager backend + QML frontend; interaction with `kded6`.
- **Integration role:** Communicates service control outcomes and caveats to users configuring Plasma daemon services.
- **Risks:** Critical failure strings partly untranslated/fuzzy; typo-like source phrase appears (`saved changed`) and should be tracked upstream, not “fixed” in PO alone.
- **Study notes:** Verify imperative button strings (“Start/Stop %1”) and status labels are unambiguous and consistent with other KCMs.

## `sources/desktop/plasma-desktop/po/hsb/kcm_keyboard.po`
- **Purpose:** Keyboard KCM localization: layouts, switching behavior, key repeat, NumLock startup policy, preview app, key bindings.
- **Important symbols/config:** Strings linked to `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, and multiple QML dialogs (`LayoutDialog`, `Switching`, `KeyBindings`).
- **Dependencies:** XKB models/options, keyboard preview tool (`tastenbrett`), global shortcut integration.
- **Integration role:** User-visible layer for keyboard model/layout orchestration and interaction tuning.
- **Risks:** Heavy untranslated/fuzzy content in new QML UI; old legacy translations may not match revised semantics (e.g., “spare layouts”, modern switching scopes).
- **Study notes:** Prioritize completeness in switching/shortcut flows and accessibility labels; these are high-frequency controls.

## `sources/desktop/plasma-desktop/po/hsb/kcm_smserver.po`
- **Purpose:** Session Management KCM localization (logout confirmation, restore policy, ignored apps, firmware/UEFI restart behavior).
- **Important symbols/config:** `.kcfg` labels (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) plus QML group labels and inline status messages.
- **Dependencies:** Session manager settings backend and firmware-restart capabilities.
- **Integration role:** Guides user choices for session restore and system leave/restart UX.
- **Risks:** New firmware/UEFI strings mostly untranslated; old obsolete translations indicate behavior/UI evolution.
- **Study notes:** Clarify distinction between “UEFI firmware settings” and generic “firmware setup screen” in translation for technical accuracy.

## `sources/desktop/plasma-desktop/po/hsb/kcmkclock.po`
- **Purpose:** Date & Time KCM localization (manual/automatic time setup, timezone UI, privilege/error messaging).
- **Important symbols/config:** `dateandtime.ui` labels, explanatory text in `dtime.cpp`, backend error strings in `main.cpp`.
- **Dependencies:** NTP settings backend, timezone setting backend, root/admin privilege model.
- **Integration role:** Displays operational status/errors for system-wide time configuration.
- **Risks:** Key failure messages untranslated (“Unable to set current time/timezone”); historical text references older control-center context.
- **Study notes:** Validate admin/root wording against current privilege escalation UX in System Settings.

## `sources/desktop/plasma-desktop/po/hsb/kcmmouse.po`
- **Purpose:** Mouse/pointing-device KCM localization (device selection, handedness, speed/acceleration, scroll behavior, extra button bindings).
- **Important symbols/config:** Backend error/status strings (`kcm.cpp`, Wayland backend), QML labels/tooltips in `ui/main.qml` and `ui/bindings.qml`.
- **Dependencies:** Multiple input backends (notably Wayland/KWin backend), device hotplug events.
- **Integration role:** User communication for per-device input tuning and failure handling.
- **Risks:** Many modern strings untranslated; technical warnings/tooltips (latency/interference) need precise translation to avoid misconfiguration.
- **Study notes:** High-priority translation targets are error states and extra-button binding workflow prompts.

## `sources/desktop/plasma-desktop/po/hsb/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (`knetattach`) handling WebDAV/SSH/FTP/SMB mounts.
- **Important symbols/config:** Wizard page text (`knetattach.ui`), protocol-specific guidance strings (`knetattach.cpp`), action labels (`Save && Connect`).
- **Dependencies:** KIO network protocols and wizard UI flow.
- **Integration role:** Helps users create named remote-location entries and connect/save them.
- **Risks:** Header translator placeholders still empty; many active strings untranslated, including core instructions/errors.
- **Study notes:** Ensure protocol names and field labels (`Server`, `Port`, `Folder`, `Use encryption`) are consistent with other network tools.

## `sources/desktop/plasma-desktop/po/hsb/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Desktop containment/folder view applet localization (desktop icons, sorting, filtering, location source, previews, context actions).
- **Important symbols/config:** Config pages (`Location/Icons/Filter`), folder model context actions, preview plugin dialog, desktop warning notifications.
- **Dependencies:** QML package UI + folder plugin backend (`foldermodel.cpp`, `viewpropertiesmenu.cpp`), trash actions, activity/place integration.
- **Integration role:** Core desktop-shell text for icon view behavior and desktop file operations.
- **Risks:** Large mixed-quality set: fuzzy entries, many untranslated modern strings, and substantial obsolete tail from legacy UI.
- **Study notes:** Prioritize active config and context-menu strings; obsolete translations should not be used as trusted terminology without review.

## `sources/desktop/plasma-desktop/po/hsb/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Kickoff launcher applet localization (favorites, sidebar, app display style, launcher icon/label config, leave buttons, places/history tabs).
- **Important symbols/config:** JS action strings (`code/tools.js`) and QML configuration/runtime labels (`ConfigGeneral.qml`, `Header.qml`, delegates).
- **Dependencies:** Launcher model, search plugins KCM, user settings action, panel orientation logic.
- **Integration role:** Localization for primary app-launch experience and launcher customization.
- **Risks:** Some newer strings untranslated while older 2021 translations exist; potential inconsistency between old/new naming conventions.
- **Study notes:** Check accessibility text (`@info:whatsthis`, icon-only actions) and badge language (“New!”) for brevity/clarity.

## `sources/desktop/plasma-desktop/po/hsb/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Pager applet localization for virtual desktop/activity switching and display behavior.
- **Important symbols/config:** General options (layout, text display mode, wrap navigation), context menu actions (add/remove/configure desktops/activities), window-count tooltips.
- **Dependencies:** Virtual desktop manager, activity manager, compositor-related display behavior.
- **Integration role:** Provides localized controls for workspace navigation widget.
- **Risks:** New strings largely untranslated/fuzzy; older translations may refer to earlier desktop concepts.
- **Study notes:** Validate activity-vs-desktop wording consistency; this file heavily mixes both concepts.

## `sources/desktop/plasma-desktop/po/hsb/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Show Desktop / Minimize All applet localization (peek mode and restore/minimize toggles).
- **Important symbols/config:** Controller action/tooltips in `MinimizeAllController.qml` and `PeekController.qml`; accessibility indicator label.
- **Dependencies:** Window management actions for minimize/restore and temporary “peek”.
- **Integration role:** Small but user-visible panel control text for desktop reveal behavior.
- **Risks:** Accessibility and tooltip strings partially fuzzy; semantic distinction between “peek” and “minimize all” must remain clear.
- **Study notes:** Keep verbs consistent across button, tooltip, and menu contexts to avoid mode confusion.

## `sources/desktop/plasma-desktop/po/hsb/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Task Manager applet localization for appearance/behavior config, task context menus, media controls, grouping/sorting, tooltips.
- **Important symbols/config:** Backend recents/place actions, `ConfigAppearance.qml`, `ConfigBehavior.qml`, extensive `ContextMenu.qml` and `ToolTipInstance.qml` strings.
- **Dependencies:** Window/task model, activities/desktops, recent documents/places, media session controls, audio stream controls.
- **Integration role:** Central translation surface for panel task workflow and window operations.
- **Risks:** Very large untranslated set; dense action grammar increases chance of inconsistent phrasing; many context-sensitive sentences require careful completion wording.
- **Study notes:** Triage by user impact: context menu verbs, grouping behavior descriptions, and tooltip controls first; then secondary explanatory text.

## `sources/desktop/plasma-desktop/po/hsb/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Trash applet localization (state display, open/empty actions, settings entry).
- **Important symbols/config:** Main status strings in `main.qml` including pluralized item count and “Emptying…”.
- **Dependencies:** Trash backend state and empty operation.
- **Integration role:** Localized panel widget feedback and quick actions for trash management.
- **Risks:** Some modern action/status strings still fuzzy/untranslated; tiny file but high-visibility UI.
- **Study notes:** Confirm plural forms for item counts are complete and natural in Upper Sorbian.

