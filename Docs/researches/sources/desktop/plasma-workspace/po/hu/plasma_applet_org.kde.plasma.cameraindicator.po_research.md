# Research: sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012830-cc4ce25ae8cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/hu/kfontinst.po`
- **Purpose:** Hungarian localization for KDE Font Installer stack (installer, printer, viewer, KCM, KIO fonts, font viewpart).
- **Important symbols/config:** Heavy use of `%1/%2` placeholders, plural blocks (`msgid_plural`), `kde-format`, `msgctxt`, and rich-text/KUIT fragments (`<p>`, `<h3>`, `<interface>`, `<i>`).
- **Dependencies & integration role:** Maps UI/error strings referenced from `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/FcEngine.cpp`, `viewpart/*`; loaded by KI18n for `hu` locale in Plasma font-management flows.
- **Risks:** Very large catalog with many sensitive placeholders and markup; POT is 2026-01 while PO revision is 2024-05; legacy `#~` obsolete entries indicate translation drift/debt.
- **Study notes:** Validate placeholder order, plural correctness, and long Unicode/script naming consistency; review potentially awkward Hungarian terms in status/error dialogs.

### `sources/desktop/plasma-workspace/po/hu/kio_applications.po`
- **Purpose:** Localization for the `applications:/` KIO worker labels/errors.
- **Important symbols/config:** Minimal catalog (Applications/Programs/Unknown folder); simple `kde-format`.
- **Dependencies & integration role:** Used by `kio_applications.cpp` to name virtual application folders in file dialogs and file managers.
- **Risks:** PO revision is very old (2009) vs POT 2025-11, high chance of stale wording.
- **Study notes:** Recheck terminology consistency between “Applications” and “Programs” in current Plasma UX.

### `sources/desktop/plasma-workspace/po/hu/kio_desktop.po`
- **Purpose:** Hungarian string for desktop KIO folder naming.
- **Important symbols/config:** Single core message (`Desktop Folder`).
- **Dependencies & integration role:** Bound to `kio_desktop.cpp`; appears where desktop virtual folder is exposed.
- **Risks:** PO revision 2017 vs POT 2025-11 suggests likely untouched legacy translation.
- **Study notes:** Confirm modern Hungarian naming matches current Plasma file-manager terminology.

### `sources/desktop/plasma-workspace/po/hu/klipper.po`
- **Purpose:** Full localization for Klipper (clipboard manager) including config UI, QML popup/history UI, action-command editor, and KConfig schema labels.
- **Important symbols/config:** Extensive `kde-kuit-format` help text, regex-related docs, shortcut placeholders, plural forms, and many action labels.
- **Dependencies & integration role:** Strings referenced from `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.kcfg`, and `declarative/qml/*`; drives both widget and settings UX.
- **Risks:** Dense instructional text makes markup/placeholder errors costly; POT 2026-05 with PO 2025-11 is recent but still needs regression checks for new features.
- **Study notes:** Prioritize accuracy of selection-vs-clipboard explanations, regex placeholders (`%s`, `%0..%9`), and command output handling semantics.

### `sources/desktop/plasma-workspace/po/hu/krdb.po`
- **Purpose:** Localization of generated header text written by `krdb` (resource/database sync tooling).
- **Important symbols/config:** Multi-line literal with `%1` version placeholder and required newline structure.
- **Dependencies & integration role:** Used by `krdb.cpp` when producing config-related output/comments.
- **Risks:** Formatting-sensitive; accidental newline/punctuation changes can degrade generated file readability.
- **Study notes:** Keep literal structure exact; verify updated explanatory obsolete block is intentionally removed.

### `sources/desktop/plasma-workspace/po/hu/krunner.po`
- **Purpose:** Hungarian localization for KRunner app name, CLI options, plugin listing output, and main QML UI actions.
- **Important symbols/config:** Command-line option descriptions, placeholder-driven search prompts (`Search '%1'…`), and menu actions.
- **Dependencies & integration role:** Referenced by `main.cpp`, `view.cpp`, and `qml/RunCommand.qml`; affects launcher UX and terminal help text.
- **Risks:** PO revision 2024-01 vs POT 2026-03 may miss newer strings or behavior nuances.
- **Study notes:** Validate CLI flag descriptions (`-c` behavior, plugin filtering) and consistency of pinned/keep-open wording.

### `sources/desktop/plasma-workspace/po/hu/ksmserver.po`
- **Purpose:** Localization for Plasma session manager startup checks, logout/session status, and resource exhaustion notifications.
- **Important symbols/config:** Error/status messaging with executable lists and app-name placeholders in notifications.
- **Dependencies & integration role:** Tied to `main.cpp`, `logout.cpp`, `server.cpp`; shown in high-impact session lifecycle paths.
- **Risks:** One visible semantic issue: “Session is exiting” appears translated as “A munkamenet létezik” (“exists”), likely incorrect.
- **Study notes:** Re-audit critical failure/status lines first; these messages drive user trust during session termination/startup failures.

### `sources/desktop/plasma-workspace/po/hu/libkicker.po`
- **Purpose:** Localization for launcher/menu library (`libkicker`): app actions, favorites, recent usage, system actions.
- **Important symbols/config:** Many context-specific labels (`Recent/Often Used`, `Forget`, `Pin`, power/session actions), plus plural/history categories.
- **Dependencies & integration role:** Used by `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`; feeds Kickoff/Kicker menu models.
- **Risks:** Contains `#, fuzzy` entries (e.g., folder/place forgetting labels), indicating unresolved translations; POT 2026-05 vs PO 2025-01.
- **Study notes:** Resolve fuzzy strings and ensure “Recent Places/Folders/Files” distinctions are preserved across models.

### `sources/desktop/plasma-workspace/po/hu/libkmpris.po`
- **Purpose:** Hungarian shortcuts category/actions for global MPRIS media control service.
- **Important symbols/config:** Shortcut titles for play/pause/seek/volume/stop.
- **Dependencies & integration role:** Referenced by `kded/mprisservice.cpp`; exposed in global shortcut settings and media key handling UX.
- **Risks:** Seek-forward/backward entries are marked `fuzzy`, likely copied from previous/next labels.
- **Study notes:** Fix fuzzy seek labels first; these are user-facing in shortcut configuration and should be explicit about `5s` vs `30s`.

### `sources/desktop/plasma-workspace/po/hu/libkworkspace.po`
- **Purpose:** Localization for display/session identification text (TTY/X login status).
- **Important symbols/config:** Context-heavy format strings (`%1: %2`, `%1 (%2)`) and host/session descriptors.
- **Dependencies & integration role:** Used by `kdisplaymanager.cpp` for session/user display metadata.
- **Risks:** Formatting mixups can scramble user/session attribution in UI.
- **Study notes:** Verify punctuation and ordering in composite labels with translated session types/locations.

### `sources/desktop/plasma-workspace/po/hu/libnotificationmanager.po`
- **Purpose:** Localization for notification center summaries and file-operation progress text.
- **Important symbols/config:** Complex pluralized progress templates with `msgctxt` variations (“files/items”, with/without destination), plus unread summary notifications.
- **Dependencies & integration role:** Used by `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel*`, `notifications.cpp`; central to transfer/job notifications.
- **Risks:** Some plural/item translations appear semantically mismatched (e.g., item context translated as file in plural branch), which can show incorrect nouns.
- **Study notes:** Audit all `job_p.cpp` variants by context, not just msgid text, to avoid false friend reuse.

### `sources/desktop/plasma-workspace/po/hu/oom_notifier.po`
- **Purpose:** Localization for low-memory kill notifications and restart action.
- **Important symbols/config:** Uses `<command>%1</command>` markup and separate wording for app vs background service termination.
- **Dependencies & integration role:** Bound to `module.cpp`; displayed when Linux OOM logic terminates processes.
- **Risks:** High-stress user moment; unclear translation can cause panic or wrong recovery behavior.
- **Study notes:** Keep guidance concise and action-oriented; ensure restart action label matches actual capability.

### `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Localization for Activity Bar widget actions.
- **Important symbols/config:** Activity-switch command and context-menu entries.
- **Dependencies & integration role:** Used by `qml/main.qml` in activity bar applet.
- **Risks:** Small file, low technical risk; mainly consistency with other Activity-related modules.
- **Study notes:** Confirm “Activity Manager” and configuration wording align with System Settings terminology.

### `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Analog Clock applet settings and tooltip.
- **Important symbols/config:** Appearance/general options and live tooltip with `%1/%2` time/date placeholders.
- **Dependencies & integration role:** Used by `qml/config*.qml` and `qml/main.qml`.
- **Risks:** Tooltip placeholder or punctuation errors can degrade readability every hover.
- **Study notes:** Ensure concise wording and consistent time-zone terminology with digital clock/calendar widgets.

### `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Localization for global application menu widget (search and appearance options).
- **Important symbols/config:** Search labels and menu presentation toggles.
- **Dependencies & integration role:** Referenced from `appmenumodel.cpp` and QML config/delegate files.
- **Risks:** One untranslated string appears (`Show menus for apps on different screens` has empty `msgstr`), causing fallback English in Hungarian UI.
- **Study notes:** Fill missing translation and check consistency of “single button/full menu” options.

### `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Localization for Calendar applet configuration labels.
- **Important symbols/config:** Week-number/day-of-month compact icon options.
- **Dependencies & integration role:** Used by `qml/configGeneral.qml` in calendar applet settings.
- **Risks:** Very old PO revision (2019) vs POT 2026-01 suggests probable missing modernization.
- **Study notes:** Re-verify naming of “compact version” and icon-information options against current UI copy style.

### `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Localization for camera privacy indicator applet status and tooltip text.
- **Important symbols/config:** Status states (`Active/Idle/Error/...`) and plural tooltip for cameras in use.
- **Dependencies & integration role:** Used by `qml/FullRepresentation.qml` and `qml/main.qml`.
- **Risks:** Privacy-related indicator; incorrect state wording could mislead users about camera usage.
- **Study notes:** Validate state adjectives for clarity and consistency with other hardware indicator applets.

### `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Localization for clipboard applet shell UI (title, empty-state, clear/configure actions).
- **Important symbols/config:** Small set of high-frequency labels.
- **Dependencies & integration role:** Used in `qml/main.qml` for clipboard plasmoid; complements (not replaces) larger `klipper.po`.
- **Risks:** Terminology drift between this file and `klipper.po` can create inconsistent UI language.
- **Study notes:** Keep shared labels (“Clear History”, “Clipboard is empty”) synchronized with Klipper translations.

### `sources/desktop/plasma-workspace/po/hu/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for removable device notifier applet actions, device statuses, permission/errors, and filtering UI.
- **Important symbols/config:** Rich set of action labels (`Mount/Open/Eject/Remove`), status text, pluralized app-blocking messages, and short progress states.
- **Dependencies & integration role:** Used by `actions/*`, `messageinfo.cpp`, and `qml/*`; critical for storage mount/unmount and safety prompts.
- **Risks:** Contains `fuzzy` markers in short status strings (`Checking…`, `Repairing…`); terminology must distinguish “eject”, “remove”, “unmount” consistently.
- **Study notes:** Prioritize correctness of safety/authorization/error texts and app-blocking plural message formatting (`%2` app list).

