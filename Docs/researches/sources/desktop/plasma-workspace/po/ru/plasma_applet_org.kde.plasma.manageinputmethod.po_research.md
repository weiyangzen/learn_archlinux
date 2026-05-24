# Research: sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012975-bd4eea421d43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/ru/libkicker.po`
- **Purpose:** Russian localization for Kicker (application launcher/menu models, recent/favorites/system actions).
- **Important symbols/config:** References to `actionlist.cpp`, `appsmodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`; includes contextualized strings (`msgctxt`) and Russian plural rules (`nplurals=4`).
- **Dependencies:** KDE i18n pipeline, Kicker models/actions in plasma-workspace, Lokalize-managed PO metadata.
- **Integration role:** Supplies visible launcher/menu labels and action text in Plasma shell UI.
- **Risks/study notes:** Contains `#, fuzzy` entries (`Forget Folder`, `Forget All Folders`, `Recent/Often Used Places`) and very large obsolete block (`#~`) indicating historical drift and potential untranslated/new semantics.

## `sources/desktop/plasma-workspace/po/ru/libkmpris.po`
- **Purpose:** Russian strings for libkmpris global media-control shortcuts.
- **Important symbols/config:** `kded/mprisservice.cpp` shortcut titles and category name (`Media Controller`), seek step labels (5s/30s), volume/playback actions.
- **Dependencies:** KDED MPRIS service and global shortcut registration.
- **Integration role:** User-facing names in shortcut settings and media control surfaces.
- **Risks/study notes:** Small file, but easy to regress terminology consistency with `plasma_applet_org.kde.plasma.mediacontroller.po`.

## `sources/desktop/plasma-workspace/po/ru/libkworkspace.po`
- **Purpose:** Russian localization for workspace/session display manager session descriptors.
- **Important symbols/config:** `kdisplaymanager.cpp` strings for TTY/X login states and session formatting (`%1: %2`, `%1 (%2)`).
- **Dependencies:** KDisplayManager session enumeration and formatting.
- **Integration role:** Session/user location labels in login/session-switch related UI.
- **Risks/study notes:** `PO-Revision-Date` (2022) is much older than `POT-Creation-Date` (2025), suggesting untranslated new strings may exist outside this excerpt.

## `sources/desktop/plasma-workspace/po/ru/libnotificationmanager.po`
- **Purpose:** Russian translations for notification manager core and file-job progress text.
- **Important symbols/config:** Heavy pluralized messages in `job_p.cpp`; DND summary (`Unread Notifications`) and action button (`Show Notifications`).
- **Dependencies:** Notification models (`abstractnotificationsmodel`, `jobsmodel`, `notifications.cpp`) and plural handling.
- **Integration role:** Drives runtime notification banners/history wording, especially transfer progress grammar.
- **Risks/study notes:** Plural-intensive strings are high-risk for grammatical errors; verify `%1/%2/%3` placeholder order remains aligned with source updates.

## `sources/desktop/plasma-workspace/po/ru/oom_notifier.po`
- **Purpose:** Russian localization for out-of-memory kill notifier.
- **Important symbols/config:** `module.cpp` title/body/action (`Memory Shortage Avoided`, kernel-terminated app/service, `Restart Application`).
- **Dependencies:** OOM notifier module and KUIT markup (`<command>%1</command>`).
- **Integration role:** Explains OOM events and remediation in Plasma notifications.
- **Risks/study notes:** Messaging is safety-critical; wording should avoid ambiguity about cause (kernel OOM kill vs app crash).

## `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Russian strings for Activity Bar applet.
- **Important symbols/config:** `qml/main.qml` entries for activity switching and activity manager/config actions.
- **Dependencies:** Plasma Activities subsystem and applet context menu actions.
- **Integration role:** Labels controls for switching/configuring activities (“комнаты” terminology).
- **Risks/study notes:** Terminology choice (“комнаты”) should stay consistent across all Activities-related modules.

## `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Russian localization for Analog Clock applet settings and tooltip.
- **Important symbols/config:** `configGeneral.qml` options (`Show seconds hand`, `Show time zone`) and tooltip template with `%1/%2`.
- **Dependencies:** Analog clock QML config UI and date/time formatting backend.
- **Integration role:** Localizes applet settings and live hover text.
- **Risks/study notes:** Large obsolete timezone legacy block indicates historical migrations; current active surface is small and should be kept clean.

## `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Russian localization for App Menu applet (global menu integration).
- **Important symbols/config:** Search labels, appearance settings, single-button/full-menu toggles, multi-screen option.
- **Dependencies:** `appmenumodel.cpp`, applet QML config, appmenu backend availability.
- **Integration role:** User controls for how per-window app menus are exposed in panel.
- **Risks/study notes:** Ellipsis consistency is mixed (`…` vs `...` in active strings); can cause UI inconsistency audits.

## `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Russian localization for compact calendar applet configuration.
- **Important symbols/config:** Options for week numbers and icon compact-mode display (`day of month` vs `week number`).
- **Dependencies:** Calendar applet QML config files.
- **Integration role:** Config text for panel calendar behavior.
- **Risks/study notes:** Very old `PO-Revision-Date` (2019) vs `POT` 2026 signals potential stale coverage.

## `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Russian strings for camera usage indicator applet.
- **Important symbols/config:** Device status enum labels (`Active/Idle/Error/...`), plural tooltip for number of active cameras.
- **Dependencies:** Camera portal/device-monitor state mapped into QML (`main.qml`, `FullRepresentation.qml`).
- **Integration role:** Privacy/awareness UI when camera devices are active.
- **Risks/study notes:** Status terms should remain short for constrained panel UI; plural forms for `%1 cameras` are correct but need regression checks.

## `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Russian localization for Clipboard (Klipper) applet.
- **Important symbols/config:** Active strings are minimal (`Clipboard Contents`, `Clear History`, `Configure Clipboard…`); massive `#~` history from classic Klipper UI.
- **Dependencies:** Clipboard applet QML and Klipper backend/history model.
- **Integration role:** Surface-level labels for panel popup and entry actions.
- **Risks/study notes:** Large obsolete block can obscure active maintenance; confirm no accidentally resurrected legacy terms.

## `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Russian localization for removable-device notifier and actions.
- **Important symbols/config:** Actions (`Mount`, `Open`, `Eject`, `Safely remove`, `Check for Errors`), detailed error/status messaging (`messageinfo.cpp`), pluralized app-blocking unmount text.
- **Dependencies:** Solid/UDisks-related actions, QML device lists, policy authorization failures.
- **Integration role:** Core UX for plugging, mounting, repairing, and safely removing devices.
- **Risks/study notes:** High complexity area with security/permission and data-loss implications; translation precision for “mount/remove/eject/repair” is critical.

## `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Russian localization for Digital Clock applet, calendar popup, timezone management, clipboard date exports.
- **Important symbols/config:** Extensive QML config labels (time/date format, timezone display modes, manual font), pluralized relative-time offsets, warning states (`Time zone is not set`).
- **Dependencies:** Calendar/events integration, regional settings KCM, timezone model/plugin C++ (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Integration role:** One of the most visible panel widgets; governs time/date display and calendar interactions.
- **Risks/study notes:** One active empty translation appears at `Tooltip.qml:182` (`Middle-click to open %1` has empty `msgstr`), likely causing fallback-to-English.

## `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Russian strings for Icon applet (desktop-file backed launcher icon widget).
- **Important symbols/config:** Error messages for folder/file creation/copy failures, context action `Open Containing Folder`, properties dialog title.
- **Dependencies:** `iconapplet.cpp` filesystem operations and launcher metadata handling.
- **Integration role:** User feedback for icon-widget creation and management.
- **Risks/study notes:** Old translation metadata (2017) suggests potential stale terminology against newer UI patterns.

## `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Russian localization for Lock/Logout applet action list.
- **Important symbols/config:** `data.js` action set (`Lock`, `Switch user`, `Shut down`, `Restart`, `Log out`, `Sleep`, `Hibernate`) plus descriptions/tooltips.
- **Dependencies:** Session management/power management capability checks reflected as `Unavailable`.
- **Integration role:** Panel quick actions for session/power lifecycle.
- **Risks/study notes:** Contains a `fuzzy` obsolete heading entry; active strings appear maintained and recent.

## `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Russian localization for virtual keyboard/input method management applet.
- **Important symbols/config:** State labels (`unavailable`, `disabled`, `visible`, show-on-non-mouse/all-devices) and settings entrypoint.
- **Dependencies:** Input method framework state and virtual keyboard backend availability.
- **Integration role:** Exposes runtime input-method visibility/control in panel.
- **Risks/study notes:** Two active strings are marked `#, fuzzy` (“Show on non-mouse input”, “Show with all input devices”), indicating likely provisional translations.

## `sources/desktop/plasma-workspace/po/ru/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Russian localization for media controller applet UI and tooltips.
- **Important symbols/config:** Playback controls, shuffle/repeat, playback rate menu, dynamic tooltip templates with artist/app and interaction hints.
- **Dependencies:** MPRIS player metadata/state, QML expanded/compact representations.
- **Integration role:** Primary panel media control surface; complements `libkmpris` shortcut naming.
- **Risks/study notes:** Ensure consistency between play/pause/open/quit wording and shortcut names; check symbol choice `%1⨯` for font/render compatibility in all locales.

