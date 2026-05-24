# Research: sources/desktop/plasma-desktop/po/hne/plasma_applet_org.kde.plasma.taskmanager.po

Source group: `group-012076-4da2eb13df16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/hne/kaccess.po`
- **Purpose:** Chhattisgarhi (`hne`) localization for the `kaccess` accessibility helper (keyboard accessibility gestures, state-change prompts, warnings, activation/deactivation dialogs).
- **Important symbols/config:** Header shows `POT-Creation-Date: 2026-05-09` vs `PO-Revision-Date: 2009-01-21`; `Plural-Forms: nplurals=2`. Key domains: modifier-key state announcements, AccessX feature names (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`), and confirmation flows with `%1..%4` placeholders.
- **Dependencies:** Depends on source strings in `kaccess.cpp` and `main.cpp`, KDE i18n context markers (`msgctxt`, `kde-format`), and runtime shortcut/category naming.
- **Integration role:** Supplies end-user text for accessibility toggles and gesture-triggered system dialogs in Plasma.
- **Risks:** Several untranslated entries (empty `msgstr`), fuzzy entries, and very old translation revision relative to current POT; this can create mixed-language UI and low-quality accessibility prompts.
- **Study notes:** Prioritize untranslated/fuzzy accessibility-critical strings and verify placeholder fidelity in multi-variable confirmation messages.

## `sources/desktop/plasma-desktop/po/hne/kcm_access.po`
- **Purpose:** `hne` localization for Accessibility KCM (keyboard, bell, mouse navigation, screen reader, zoom/magnifier, invert, shake pointer, colorblindness correction).
- **Important symbols/config:** Large coverage of `.kcfg` labels and QML UI contexts (`@label`, `@option:check`, `@title`). Many feature toggles map to config keys like `StickyKeys`, `SlowKeysDelay`, `Enabled` (screen reader), plugin flags (`Invert`, `Zoom`, `ShakeCursor`).
- **Dependencies:** Source from `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, and `ui/*.qml`; integrates with KWin effects and Orca setup paths/messages.
- **Integration role:** Localizes System Settings accessibility module, including both settings metadata and interactive UI controls.
- **Risks:** Very high untranslated volume and fuzzy legacy text; terminology drift between old and new UX wording; possible confusion in assistive-tech settings.
- **Study notes:** Triage by user impact: screen reader/bell/keyboard filters first, then effect plugin pages; review `msgctxt` consistency for accessibility labels.

## `sources/desktop/plasma-desktop/po/hne/kcm_desktoppaths.po`
- **Purpose:** `hne` localization for Desktop Paths KCM (XDG user directories like Desktop, Documents, Downloads, Videos, etc.).
- **Important symbols/config:** Mostly `ui/main.qml` labels/tooltips and one requester action (`Choose new location`); old strings show historical Konqueror-era leftovers in obsolete block.
- **Dependencies:** QML-based settings UI and path requester component.
- **Integration role:** Provides language layer for path/location management in Plasma System Settings.
- **Risks:** Many new strings are untranslated/fuzzy while obsolete legacy text is extensive; risk of inconsistent modern vs old wording.
- **Study notes:** Focus on current active strings only; ignore obsolete historical Konqueror content except as glossary reference.

## `sources/desktop/plasma-desktop/po/hne/kcm_kded.po`
- **Purpose:** `hne` localization for Background Services (`kded6`) management KCM.
- **Important symbols/config:** Runtime error/status messaging (`Failed to start/stop service`, notify `kded6` save changes), filter labels (`All Services`, `Running`, `Not Running`), startup toggle actions.
- **Dependencies:** `kcmkded.cpp` backend messages and `ui/main.qml` controls; relies on kded service manager behavior.
- **Integration role:** User-facing language for service lifecycle management and startup policy controls.
- **Risks:** Untranslated operational/error strings reduce diagnosability; fuzzy legacy strings may misrepresent state/action semantics.
- **Study notes:** Validate imperative verbs for start/stop and status texts to avoid ambiguity in service management UI.

## `sources/desktop/plasma-desktop/po/hne/kcm_keyboard.po`
- **Purpose:** `hne` localization for keyboard KCM (model/layout switching, repeat behavior, shortcuts, phone/desktop variants, preview app).
- **Important symbols/config:** Coverage across `bindings.cpp`, `keyboardmodel.cpp`, `tastenbrett`, and many QML pages (`Switching`, `LayoutDialog`, `KeyBindings`). Includes placeholders (`%1`) and unit suffixes (`ms`, `repeats/s`).
- **Dependencies:** XKB model/layout metadata, shortcut infrastructure, QML forms for desktop and mobile variants.
- **Integration role:** Translates core keyboard configuration workflows and layout switching UX.
- **Risks:** Heavy untranslated/fuzzy set; high chance of mixed-language controls in critical input settings; some older terminology may no longer fit current behavior.
- **Study notes:** Review strings tied to destructive/behavioral changes (layout switching scope, shortcuts) first; test `%1` interpolation in accessibility labels.

## `sources/desktop/plasma-desktop/po/hne/kcm_smserver.po`
- **Purpose:** `hne` localization for Session Management KCM (logout confirmation, restore policy, ignored apps, firmware reboot target).
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) plus QML UI for session restore and firmware entry toggles.
- **Dependencies:** Session manager settings backend and firmware-restart capability exposure.
- **Integration role:** Localizes policy UI controlling login restore behavior and restart-to-firmware actions.
- **Risks:** New firmware/session wording mostly untranslated; could confuse high-impact restart/login behavior options.
- **Study notes:** Check semantic precision for restore modes (“last logout” vs “manually saved”) and ignored-app identifier guidance.

## `sources/desktop/plasma-desktop/po/hne/kcmkclock.po`
- **Purpose:** `hne` localization for Date & Time KCM.
- **Important symbols/config:** UI tab labels (`Date and Time`, `Time Zone`), auto date-time toggle, explanatory help text, and backend error messages (`Unable to set current time/timezone/NTP settings`).
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`; integrates with privileged system time/NTP/timezone operations.
- **Integration role:** Presents localized text for system clock/timezone configuration and related failures.
- **Risks:** Core action/error strings untranslated; old translation date may not reflect current privileged workflow wording.
- **Study notes:** Prioritize translation of failure paths and privilege-sensitive guidance to reduce admin-support friction.

## `sources/desktop/plasma-desktop/po/hne/kcmmouse.po`
- **Purpose:** `hne` localization for Mouse/Pointer KCM.
- **Important symbols/config:** Backend error/reporting strings (`Not able to select backend`, device disconnect/connect events) and modern QML controls (pointer speed, acceleration, scrolling, extra button bindings).
- **Dependencies:** Wayland backend (`kwin_wl_backend.cpp`), `kcm.cpp` state management, and QML dialogs.
- **Integration role:** Translates device-level configuration UX, especially multi-device and extra button mapping flows.
- **Risks:** Many active strings untranslated; operational errors may appear in English while some old terms remain localized, causing mixed UX.
- **Study notes:** Verify technical terms around acceleration, scrolling inversion, and binding prompts for clarity in input-critical settings.

## `sources/desktop/plasma-desktop/po/hne/knetattach.po`
- **Purpose:** `hne` localization for Network Folder Wizard (`knetattach`) used to add remote locations (WebDAV, SSH/FISH, FTP, SMB).
- **Important symbols/config:** Wizard instructions per protocol, connection failure message, field labels (`Server`, `Port`, `Protocol`, `Folder`, `Encoding`), and connect/save actions.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, and desktop integration for remote bookmarks/icons.
- **Integration role:** Provides user guidance and form text during remote share setup.
- **Risks:** Core flow appears mostly translated, but some labels like `Protocol` remain untranslated; legacy phrasing may be dated.
- **Study notes:** Check protocol-specific wording consistency and error-message tone for troubleshooting usability.

## `sources/desktop/plasma-desktop/po/hne/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** `hne` localization for desktop containment/folder view applet (desktop icons, sorting, filtering, location, previews, context actions).
- **Important symbols/config:** Extensive QML config pages (`Location`, `Icons`, `Filter`) plus folder plugin menu actions (`Refresh`, `Empty Trash`, `Properties`, sorting modes, icon sizes).
- **Dependencies:** `package/contents/ui/*.qml`, `plugins/folder/*.cpp`; ties into desktop shell behavior and file actions.
- **Integration role:** Localizes both configuration dialog and live desktop context menus for folder-based desktop UI.
- **Risks:** Significant untranslated new strings and fuzzy entries in high-visibility desktop interactions; obsolete block is large and may hide active-string gaps.
- **Study notes:** Audit active context-menu/action vocabulary first; ensure consistency between config labels and runtime menu entries.

## `sources/desktop/plasma-desktop/po/hne/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** `hne` localization for Pager applet (virtual desktops/activities overview and navigation).
- **Important symbols/config:** General config toggles (outlines, icons, wrap), layout mode, text display mode, behavior when selecting current desktop/activity, and context menu actions.
- **Dependencies:** `qml/config*.qml` and `qml/main.qml`; integrates with virtual desktop and activity managers.
- **Integration role:** Supplies text for pager configuration and desktop/activity switching affordances.
- **Risks:** Many current strings untranslated; ambiguous mixed terms (`Activity` vs `Desktop`) can degrade navigation understanding.
- **Study notes:** Align terminology decisions for “activity” and “virtual desktop” consistently across all pager strings.

## `sources/desktop/plasma-desktop/po/hne/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** `hne` localization for Task Manager applet (task display, grouping/sorting behavior, context menu window actions, media controls, recent files/places).
- **Important symbols/config:** Large QML surface: appearance and behavior config pages, detailed context menu actions, tooltip/accessibility text, task badge counts, audio mute/unmute controls.
- **Dependencies:** `backend.cpp` recent-data categories and many `qml/*.qml` components tied to window manager/compositor/media sessions.
- **Integration role:** Core panel UX localization for running apps, launchers, window management, and quick actions.
- **Risks:** Very high untranslated coverage in active UX paths; can produce fragmented mixed-language panel behavior and reduce discoverability of advanced actions.
- **Study notes:** Prioritize menu/action verbs (`Move`, `Resize`, `Pin`, `Close`) and behavior-option sentences, since these directly affect user control.

## `sources/desktop/plasma-desktop/po/hne/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** `hne` localization for Trash widget applet.
- **Important symbols/config:** Status states (`Emptying…`, item count plural, `Empty`) and menu actions (`Open`, `Empty`, `Trash Settings…`).
- **Dependencies:** `main.qml` only; depends on trash backend state reporting.
- **Integration role:** Lightweight but frequent panel/desktop widget localization.
- **Risks:** Some new strings untranslated; status/action mismatch can appear in a very visible widget.
- **Study notes:** Ensure plural and state wording are short and clear; verify distinction between state “Empty” and action “Empty”.

