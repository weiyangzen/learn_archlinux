# Research: sources/desktop/plasma-desktop/po/be@latin/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-011951-5755f4e3da9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/be@latin/kcm_desktoppaths.po`
- **Purpose:** Belarusian Latin (`be@latin`) localization for the Desktop Paths KCM (desktop/documents/downloads/media/public/templates/projects folder settings).
- **Important symbols/config:**
  - PO header shows very old translation revision (`2008-11-04`) vs modern POT (`2026-04-30`).
  - `Plural-Forms` for Belarusian Latin is defined (4 forms).
  - Many entries marked `#, fuzzy`; several new strings are empty (`msgstr ""`), e.g., tooltips and button text.
  - Contains many `#~` obsolete messages from older Konqueror-era UI.
- **Dependencies:** KDE i18n/gettext pipeline; strings referenced from `ui/main.qml` and `ui/UrlRequester.qml`.
- **Integration role:** Supplies localized labels/tooltips in the System Settings module that controls XDG user directories.
- **Risks:**
  - Fuzzy/empty translations can produce mixed-language UI (English fallback).
  - Old inherited translations may be semantically off after wording/context changes (e.g., “path” -> “folder”).
  - Large obsolete tail increases maintenance noise.
- **Study notes:** Prioritize untranslated/fuzzy active entries; verify terminology consistency for folder vs path; confirm accessibility-context strings (`@info:tooltip`, `@action:button`) are translated.

## `sources/desktop/plasma-desktop/po/be@latin/kcm_keyboard.po`
- **Purpose:** Localization for Keyboard KCM (layouts, switching, key repeat, model selection, shortcuts, preview).
- **Important symbols/config:**
  - Header is similarly stale (`PO-Revision-Date: 2008`) with POT `2026-04-30`.
  - Includes `msgctxt`-rich modern UI strings across QML and C++ (`bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `tastenbrett/main.cpp`).
  - Many fuzzy and empty strings, especially accessibility text, new behavior descriptions, and pluralized shortcut labels.
- **Dependencies:** KDE Frameworks i18n, QML UI (`ui/*.qml`, including phone variant), keyboard backend/XKB-related code paths.
- **Integration role:** User-facing text for configuring keyboard behavior on Plasma (X11/Wayland wording included in strings).
- **Risks:**
  - Missing translations in high-frequency controls (Enable/Layout/Bindings) reduce usability.
  - Technical explanatory strings (legacy shortcuts, geometry failures) are untranslated, impacting troubleshooting.
  - Plural entries exist with empty `msgstr[n]` in active strings (potential runtime fallback).
- **Study notes:** Audit active untranslated strings first (not obsolete `#~`), then validate terminology for “layout/switching/repeat/model” across desktop and phone QML.

## `sources/desktop/plasma-desktop/po/be@latin/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM (date/time editing, timezone, NTP error messaging).
- **Important symbols/config:**
  - POT is newer (`2026-05-18`), but PO revision remains from 2008.
  - Active strings include privileged-operation error messages (`Unable to set current time/timezone/NTP settings`) and explanatory help text.
  - Several current strings are empty or fuzzy.
- **Dependencies:** Qt UI (`dateandtime.ui`), C++ logic (`dtime.cpp`, `main.cpp`), KDE i18n.
- **Integration role:** Localized messaging for system time configuration, including permission-sensitive operations.
- **Risks:**
  - Untranslated error/permission text can block user understanding in admin workflows.
  - Obsolete legacy strings remain; may distract from active translation gaps.
- **Study notes:** Validate active error/help strings for clarity and admin-context accuracy; check punctuation/wording consistency in timezone labels.

## `sources/desktop/plasma-desktop/po/be@latin/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for Desktop Containment/Folder View applet (desktop icon layout, sorting, filtering, location, previews, context actions).
- **Important symbols/config:**
  - Very broad string surface across many QML/C++ files (`Config*.qml`, `FolderView*.qml`, `foldermodel.cpp`, `viewpropertiesmenu.cpp`).
  - Modern contexts (`@title:group`, `@action:inmenu`, accessibility/tooltips) are present.
  - Many active strings still fuzzy/empty; very large obsolete section from older UX.
- **Dependencies:** Plasma containment package UI and folder plugin backend; KDE i18n and notifications.
- **Integration role:** Core desktop shell text for icon view behavior and file interaction menus.
- **Risks:**
  - High-impact untranslated actions (trash, open/show target, sorting/arrangement controls) can degrade core desktop usability.
  - Context-sensitive actions may mistranslate if old strings are reused without context checks.
  - Notification strings (broken symlink warning) need accurate localization to avoid data-loss confusion.
- **Study notes:** Triage by user-critical paths first: context menu actions, config labels, warnings; ensure consistency between Config UI and runtime context menu terms.

## `sources/desktop/plasma-desktop/po/be@latin/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for Pager applet (virtual desktops/activities overview and navigation).
- **Important symbols/config:**
  - Strings concentrated in `qml/configGeneral.qml` and `qml/main.qml`.
  - Includes plural tooltip forms (`…and %1 other window(s)`, `%1 Window(s)`), plus behavior toggles and context menu actions.
  - Multiple fuzzy/empty active entries.
- **Dependencies:** Plasma pager QML frontend and KDE i18n plural handling.
- **Integration role:** Text for desktop/activity switching UI and pager configuration.
- **Risks:**
  - Missing translations in navigation/menu actions (“Add/Remove Virtual Desktop”, “Configure Activities”) weaken discoverability.
  - Pluralized tooltip quality matters due to frequent hover exposure.
- **Study notes:** Verify plural forms for Belarusian Latin in pager tooltip contexts; align “desktop/activity” terminology across config and main UI.

## `sources/desktop/plasma-desktop/po/be@latin/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Localization for Task Manager applet (task grouping/sorting/filtering, context menus, media/volume controls, tooltip content).
- **Important symbols/config:**
  - Large, modern QML surface (`ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`) plus backend recent-files/place strings.
  - Many new interaction strings, usage tips, and accessibility-like hints.
  - Active plural entries and several untranslated/fuzzy strings remain.
- **Dependencies:** Plasma Task Manager backend + QML UI, KDE i18n/plural system, integrations with activities/desktops/media controls.
- **Integration role:** Localized text for one of the most frequently used Plasma widgets.
- **Risks:**
  - Untranslated behavior settings can cause misconfiguration (grouping, scrolling, filtering).
  - Context menu action ambiguity (pin/move/activities/window ops) can lead to user mistakes.
  - Empty plural/message-count strings affect notification clarity.
- **Study notes:** Prioritize translation of configuration labels and destructive actions (`Close`, grouping toggles, filtering); then verify consistency between tooltip, context menu, and settings terminology.

## `sources/desktop/plasma-desktop/po/be@latin/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Localization for Trash applet widget status and menu actions.
- **Important symbols/config:**
  - Smaller PO surface (`main.qml` only).
  - Includes status states (`Emptying…`, `One item/%1 items`, `Empty`) and actions (`Open`, `Empty`, `Trash Settings…`).
  - POT (`2025-11-27`) is much newer than PO revision (2008); some strings still fuzzy/empty.
- **Dependencies:** Plasma Trash applet QML and KDE i18n pluralization.
- **Integration role:** User-visible trash state/action text in panel/desktop widget.
- **Risks:**
  - Status/action mistranslation can be confusing around destructive operation (“Empty” as state vs verb).
  - Plural status needs correct forms to avoid awkward/inaccurate counts.
- **Study notes:** Ensure clear distinction between noun/state/action for “Trash/Empty”; validate plural outputs for 1/2-4/other patterns in Belarusian Latin.

