# Research: sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012768-bb85e37208c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/el/kcm_style.po`
- **Purpose:** Greek localization for the Plasma “Application Style” KCM, including Qt style, GTK theme bridge UI, toolbar/icon behavior, and style preview strings.
- **Important symbols/config:** `stylesettings.kcfg` keys (`widgetStyle`, `iconsOnButtons`, `iconsInMenus`, toolbar label modes); UI strings from `ui/main.qml`, `GtkStylePage.qml`, `EffectSettingsPopup.qml`.
- **Dependencies/integration:** Binds to style KCM C++/QML (`kcmstyle.cpp`, `gtkpage.cpp`, `styleconfdialog.cpp`) and GTK theme archive handling.
- **Risks/study notes:** Contains multiple obsolete/fuzzy legacy entries; check for stale wording and untranslated drift when upstream UI/option labels change.

## `sources/desktop/plasma-workspace/po/el/kcm_users.po`
- **Purpose:** Greek strings for Users KCM: account creation/editing, password/wallet flows, avatars, fingerprint enrollment, deletion safety dialogs.
- **Important symbols/config:** Fingerprint status/error messages (`fingerprintmodel.cpp`), account safety constraints in `UserDetailsPage.qml`, KWallet prompt copy.
- **Dependencies/integration:** Integrates with user management backend (`user.cpp`, `usermodel.cpp`), PAM/fingerprint stack UI, and QML pages for CRUD operations.
- **Risks/study notes:** Several empty/untranslated entries and fuzzy markers in high-impact dialogs (deleting logged-in user, tooltips, crop error); verify before release.

## `sources/desktop/plasma-workspace/po/el/kcminit.po`
- **Purpose:** Greek localization for `kcminit`, the startup initializer for control modules.
- **Important symbols/config:** CLI/help text from `main.cpp` (list modules, run module).
- **Dependencies/integration:** Used at session startup when KCM init hooks are invoked.
- **Risks/study notes:** Very old PO revision date vs newer POT; likely missing modern strings and style consistency.

## `sources/desktop/plasma-workspace/po/el/kded_devicenotifications.po`
- **Purpose:** Greek notifications for display/USB connect/disconnect events.
- **Important symbols/config:** Titles and bodies in `devicenotifications.cpp` for “Detected/Removed” states.
- **Dependencies/integration:** KDED device notification daemon; hardware hotplug event pipeline.
- **Risks/study notes:** Multiple fuzzy entries around “connected/disconnected” wording; semantic inversion risk if not reviewed carefully.

## `sources/desktop/plasma-workspace/po/el/kded_donationmessage.po`
- **Purpose:** Greek system notification copy for KDE donation prompt.
- **Important symbols/config:** Notification title/body and short action labels (“Donate…”, “No Thanks”).
- **Dependencies/integration:** KDED donation message component (`donationmessage.cpp`).
- **Risks/study notes:** One fuzzy action label; keep translation concise due to button space constraints.

## `sources/desktop/plasma-workspace/po/el/kfontinst.po`
- **Purpose:** Large Greek catalog for font management stack (installer, printer, viewer, KCM, KIO backend, Unicode/preview metadata).
- **Important symbols/config:** Operational verbs/states (install/move/enable/disable/delete), error mappings in `JobRunner.cpp`/`KioFonts.cpp`, grouping/filtering labels, Unicode block/script names.
- **Dependencies/integration:** Cross-cuts apps (`Installer`, `Printer`, `Viewer`), KCM UI (`KCmFontInst`), backend daemon/KIO, fontconfig engine (`FcEngine`), preview part.
- **Risks/study notes:** Very broad surface with many legacy obsolete/fuzzy strings; high regression risk in destructive confirmations and backend error messaging.

## `sources/desktop/plasma-workspace/po/el/kio_applications.po`
- **Purpose:** Greek localization for `applications:/` KIO worker labels and error text.
- **Important symbols/config:** Root labels (“Applications”, “Programs”) and unknown-folder error.
- **Dependencies/integration:** KIO virtual filesystem used by launchers/file dialogs/menu systems.
- **Risks/study notes:** Old revision; small file but should be checked for consistency with current shell terminology.

## `sources/desktop/plasma-workspace/po/el/kio_desktop.po`
- **Purpose:** Greek label for `desktop:/` KIO worker.
- **Important symbols/config:** “Desktop Folder” display name.
- **Dependencies/integration:** KIO desktop virtual location in file pickers and shell components.
- **Risks/study notes:** Minimal surface; low risk.

## `sources/desktop/plasma-workspace/po/el/klipper.po`
- **Purpose:** Greek localization for Klipper core + QML applet UI + action-command editors.
- **Important symbols/config:** Clipboard/selection policy text, history controls, action popup behavior, regex command substitution docs (`%s`, `%0..%9`), new star/filter UI strings.
- **Dependencies/integration:** C++ config dialogs, history model, QML delegates/pages, klipper `.kcfg` settings.
- **Risks/study notes:** Several new entries are empty/fuzzy (e.g., starred-item flows, some QML buttons/tooltips); this affects discoverability and safety prompts.

## `sources/desktop/plasma-workspace/po/el/krdb.po`
- **Purpose:** Greek translation of generated GTK/X resource header comments written by `krdb`.
- **Important symbols/config:** Template lines for “created by KDE Plasma” metadata.
- **Dependencies/integration:** Theme/color export path to non-Qt apps.
- **Risks/study notes:** Mostly informational comments; older removed block hints behavior changes (“Apply colors to non-Qt apps”).

## `sources/desktop/plasma-workspace/po/el/krunner.po`
- **Purpose:** Greek strings for KRunner executable and QML frontend.
- **Important symbols/config:** CLI flags (`-c`, plugin listing/filtering), search placeholders, pin/keep-open/configure actions, recent query management.
- **Dependencies/integration:** `main.cpp`, `view.cpp`, QML `RunCommand.qml`, plugin ecosystem.
- **Risks/study notes:** Generally complete; check command-line phrasing accuracy since it impacts scripting/help output.

## `sources/desktop/plasma-workspace/po/el/ksmserver.po`
- **Purpose:** Greek localization for Plasma session manager (startup diagnostics, logout/session notifications, XSMP-related messaging).
- **Important symbols/config:** Access checks in `main.cpp`, logout cancellation/status, session-resource exhaustion notifications in `server.cpp`.
- **Dependencies/integration:** Core session lifecycle, restore management, lock/logout flows.
- **Risks/study notes:** At least one empty active string (`"Session is exiting"`); many obsolete historical entries indicate long-term API/UI churn.

## `sources/desktop/plasma-workspace/po/el/libkicker.po`
- **Purpose:** Greek strings for launcher/menu models and actions (Kickoff/Kicker backend library).
- **Important symbols/config:** Context actions (pin, desktop/panel add, uninstall/manage add-ons), recent/frequent models, hide/unhide app controls, system power/session entries.
- **Dependencies/integration:** `actionlist`, `rootmodel`, `recentusagemodel`, `systementry`; consumed by app launcher applets.
- **Risks/study notes:** Some fuzzy items in newer “folders/places” terminology; ensure consistency between “Recent” vs “Often Used” semantics.

## `sources/desktop/plasma-workspace/po/el/libkmpris.po`
- **Purpose:** Greek shortcuts/category strings for global media control service.
- **Important symbols/config:** Shortcut labels for play/pause, next/prev, stop, volume, and seek ±5s/±30s.
- **Dependencies/integration:** KDED MPRIS service global shortcut registration.
- **Risks/study notes:** Several seek-related entries marked fuzzy; verify directional wording to avoid inverted controls.

## `sources/desktop/plasma-workspace/po/el/libkworkspace.po`
- **Purpose:** Greek session/display manager descriptors (TTY/X login states).
- **Important symbols/config:** Session formatting templates in `kdisplaymanager.cpp`.
- **Dependencies/integration:** User/session switcher and display manager UI.
- **Risks/study notes:** Small stable surface; mostly formatting-sensitive placeholders.

## `sources/desktop/plasma-workspace/po/el/libnotificationmanager.po`
- **Purpose:** Greek localization for notification/job models (copy progress phrases, unread summary).
- **Important symbols/config:** Plural-heavy job text in `job_p.cpp`, app crash notice, unread-notification aggregation and action button.
- **Dependencies/integration:** Notification center backend models and Do-Not-Disturb summary logic.
- **Risks/study notes:** Unread notification title/body/button entries are empty; this is user-visible and should be prioritized.

## `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Greek strings for Activity Bar applet interactions.
- **Important symbols/config:** Switch activity action, context menu entries for activity manager/config.
- **Dependencies/integration:** Activity manager UI and applet context menu.
- **Risks/study notes:** Compact and current; low risk.

## `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Greek localization for analog clock applet settings and tooltip.
- **Important symbols/config:** Appearance/general settings, seconds hand, timezone visibility, tooltip time/date template.
- **Dependencies/integration:** Applet config QML and clock display QML.
- **Risks/study notes:** Stable; only ensure punctuation/date-time style matches locale expectations.

## `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Greek strings for global application menu applet.
- **Important symbols/config:** Search placeholders, single-button mode, full menu display, cross-screen menu option.
- **Dependencies/integration:** `appmenumodel.cpp` + QML config/delegate.
- **Risks/study notes:** One currently empty entry (“Show menus for apps on different screens”); impacts settings clarity.

## `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Greek localization for calendar applet configuration.
- **Important symbols/config:** Week numbers, compact icon mode (day vs week number), calendar version setting.
- **Dependencies/integration:** Calendar applet config QML.
- **Risks/study notes:** Small and mostly complete; ensure terminology consistency for “compact version”.

## `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Greek strings for camera privacy/status indicator applet.
- **Important symbols/config:** Per-camera in-use status, device lifecycle states (Active/Idle/Error/Creating/Suspended/Unknown), tooltip plurals.
- **Dependencies/integration:** QML UI bound to camera usage backend state.
- **Risks/study notes:** Good coverage; state labels are safety-sensitive and should remain unambiguous.

## `sources/desktop/plasma-workspace/po/el/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Greek wrapper applet strings for clipboard plasmoid (front-end to Klipper features).
- **Important symbols/config:** Main status text, clear history action, configure action.
- **Dependencies/integration:** QML applet delegates to Klipper backend/history.
- **Risks/study notes:** Core strings present; many older barcode-related entries are obsolete (kept as historical context).

