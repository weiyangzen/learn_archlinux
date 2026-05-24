# Research: sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012803-15312696623c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/fr/kfontinst.po`
- **Purpose:** French localization for KDE Font Installer stack (`apps/*`, `kcmfontinst/*`, `kio/*`, `lib/*`, `viewpart/*`), covering install/print/view/manage fonts and Unicode preview UI.
- **Important symbols/config:** Rich use of `%1/%2` placeholders, plural forms (`nplurals=2; plural=(n > 1);`), HTML/KUIT fragments (`<p>`, `<i>`, `<resource>`), and many `msgctxt` entries for disambiguation.
- **Dependencies:** Tied to strings from C++ and QML in font management modules; depends on KDE i18n (`kde-format`) and correctness of markup/placeholder ordering.
- **Integration role:** User-facing text layer for font workflows in Plasma System Settings and helper apps (installer/viewer/printer/kio font protocol).
- **Risks:** Very large catalog increases drift risk; mixed old/new typography punctuation and a few likely awkward/typo translations can degrade UX consistency.
- **Study notes:** Run placeholder/markup validation (`msgfmt --check`), then spot-review high-impact dialogs (delete/move/enable/disable, backend errors, Unicode block names).

## `sources/desktop/plasma-workspace/po/fr/kio_applications.po`
- **Purpose:** French strings for KIO `applications:/` virtual location.
- **Important symbols/config:** Minimal catalog; key labels are “Applications”, “Programs”, and unknown folder error.
- **Dependencies:** Bound to `kio_applications.cpp`.
- **Integration role:** Naming and error text in file dialogs/file manager when browsing application entries.
- **Risks:** `PO-Revision-Date` is old relative to `POT-Creation-Date`, so untranslated/new strings may appear in English.
- **Study notes:** Verify runtime for untranslated additions and consistency of “Applications/Programmes” usage.

## `sources/desktop/plasma-workspace/po/fr/kio_desktop.po`
- **Purpose:** French localization for `desktop:/` KIO worker label.
- **Important symbols/config:** Single visible message (“Desktop Folder”).
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Friendly naming of desktop virtual folder.
- **Risks:** Small file but old PO revision suggests potential lag for future string additions.
- **Study notes:** Low priority; just ensure no missing new msgids.

## `sources/desktop/plasma-workspace/po/fr/klipper.po`
- **Purpose:** Major French localization for Klipper (clipboard manager), including config dialogs, action system, history model, and QML applet pages.
- **Important symbols/config:** Heavy KUIT markup, regex/help text, command substitution tokens (`%s`, `%0..%9`), many action labels and shortcut-driven descriptions.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.kcfg`, and `declarative/qml/*`.
- **Integration role:** Defines behavior discoverability and safety prompts for clipboard history/actions.
- **Risks:** High risk of placeholder or terminology inconsistency across C++/QML; some legacy obsolete entries indicate long-lived churn.
- **Study notes:** Prioritize checks around action-command semantics, clipboard/selection wording, and KCFG option clarity.

## `sources/desktop/plasma-workspace/po/fr/krdb.po`
- **Purpose:** French translation for KRDB-generated header comment text.
- **Important symbols/config:** Simple format string with `%1` KDE Plasma version/date token.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Metadata comment in generated resources/config snapshots.
- **Risks:** Minimal; mostly formatting correctness.
- **Study notes:** Ensure newline/comment formatting preserved exactly.

## `sources/desktop/plasma-workspace/po/fr/krunner.po`
- **Purpose:** French localization for KRunner executable/UI.
- **Important symbols/config:** CLI option text (`-c`, plugin filters/list), QML search placeholders, recent queries, configure/pin/keep-open actions.
- **Dependencies:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role:** User guidance for command/search launcher and plugin-focused flows.
- **Risks:** Older PO revision than POT; possible untranslated new features; “Pin/Code” semantic choice may confuse users.
- **Study notes:** Validate command-line help output in French and plugin-only search phrasing.

## `sources/desktop/plasma-workspace/po/fr/ksecretprompter.po`
- **Purpose:** French text for wallet unlock/create password prompt service.
- **Important symbols/config:** Context-specific titles/labels using `<resource>%1</resource>`, plus app metadata and “replace instance” CLI option.
- **Dependencies:** `src/ksecretprompter.cpp`, `src/main.cpp`.
- **Integration role:** Authentication UX for wallet operations in Plasma.
- **Risks:** Security-sensitive prompts must stay precise; any mistranslation affects trust and user decisions.
- **Study notes:** Verify imperative tone consistency between unlock and create flows.

## `sources/desktop/plasma-workspace/po/fr/ksmserver.po`
- **Purpose:** French localization for Plasma session manager (logout/startup/session recovery/resource exhaustion notices).
- **Important symbols/config:** Startup diagnostics, CLI flags, XSMP/session restoration messages, notifications naming top resource consumers.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`.
- **Integration role:** Critical system/session-state messaging during startup, logout, restore, and failure scenarios.
- **Risks:** High impact if wording unclear; outdated or awkward wording may obscure troubleshooting steps.
- **Study notes:** Review all failure paths and administrator-facing diagnostics for clarity and technical accuracy.

## `sources/desktop/plasma-workspace/po/fr/libkicker.po`
- **Purpose:** French localization for app launcher/menu library (`libkicker`): favorites, recent usage, app actions, system actions.
- **Important symbols/config:** Action labels (“Pin to Task Manager”, “Forget All”, “Power / Session”), model category names, contextual variants (recent vs often used).
- **Dependencies:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `computermodel.cpp`, `recentusagemodel.cpp`, `rootmodel.cpp`, `systementry.cpp`.
- **Integration role:** Text backbone for application launcher UX across Plasma menu widgets.
- **Risks:** Large surface with mixed old/modern wording; mistranslation in power actions can be user-critical.
- **Study notes:** Check consistency between action labels and tooltips, especially session/power and “forget” semantics.

## `sources/desktop/plasma-workspace/po/fr/libkmpris.po`
- **Purpose:** French strings for global media control service shortcuts.
- **Important symbols/config:** Shortcut titles for play/pause/next/previous/seek/volume and category name (“Media Controller”).
- **Dependencies:** `kded/mprisservice.cpp`.
- **Integration role:** Names shown in global shortcuts settings and related UI.
- **Risks:** Low; mostly terminology consistency for media controls.
- **Study notes:** Ensure verb style consistency (“Démarrer/Mettre en pause”, seek forward/backward phrasing).

## `sources/desktop/plasma-workspace/po/fr/libkworkspace.po`
- **Purpose:** French localization for display/session descriptor strings in workspace library.
- **Important symbols/config:** Session label patterns (`%1: TTY login`, `%1 (%2)`), remote X login messages.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** Session/user display naming in login/session-management contexts.
- **Risks:** Old PO revision; potential mismatch with newer session types not translated.
- **Study notes:** Verify formatting placeholders and typography around colons/parentheses in list displays.

## `sources/desktop/plasma-workspace/po/fr/libnotificationmanager.po`
- **Purpose:** French localization for notification manager and file-job summaries.
- **Important symbols/config:** Many pluralized transfer progress templates and unread-notification summaries under Do Not Disturb.
- **Dependencies:** `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel.cpp`, `notifications.cpp`.
- **Integration role:** Core wording for notifications and progress jobs across Plasma shell.
- **Risks:** Notable grammatical/semantic inconsistencies in progress strings can misreport direction/count meaning.
- **Study notes:** Prioritize plural/message QA for copy/move templates and `%1/%2/%3` ordering validation.

## `sources/desktop/plasma-workspace/po/fr/oom_notifier.po`
- **Purpose:** French messages for low-memory (OOM) notifier module.
- **Important symbols/config:** Notification title, process/service termination explanation, restart action.
- **Dependencies:** `module.cpp`.
- **Integration role:** User guidance after kernel OOM kills.
- **Risks:** High UX impact during stress events; wording must be clear and actionable.
- **Study notes:** Validate distinctions between foreground command vs background service messages.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** French localization for Activity Bar applet.
- **Important symbols/config:** Activity switch action text and context-menu entries for activity manager/configuration.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Navigation and settings discoverability for Plasma Activities.
- **Risks:** Low; but accelerator/context text should remain consistent with global Activities terminology.
- **Study notes:** Check shortcut marker rendering (`&Configurer...`) in French locale.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** French strings for Analog Clock applet and config page.
- **Important symbols/config:** Appearance/general settings, second hand and time zone toggles, tooltip with `%1/%2`.
- **Dependencies:** `qml/config*.qml`, `qml/main.qml`.
- **Integration role:** Clock widget configuration and hover information.
- **Risks:** PO is older than POT; new options may be untranslated.
- **Study notes:** Validate compact tooltip punctuation and consistency with digital/calendar clock wording.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** French localization for Application Menu applet.
- **Important symbols/config:** Search labels, appearance options (single button/full menu/multi-screen menu display), usage tip.
- **Dependencies:** `appmenumodel.cpp`, `qml/config*.qml`, `qml/MenuDelegate.qml`.
- **Integration role:** Appmenu widget configuration and interaction hints.
- **Risks:** Low-medium; option wording needs to be unambiguous for multi-screen behavior.
- **Study notes:** Confirm consistency of ellipsis style (`…` vs `...`) and “menu de l’application” phrasing.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** French localization for Calendar applet configuration.
- **Important symbols/config:** Calendar version selection, week numbers, compact icon content mode.
- **Dependencies:** `qml/config.qml`, `qml/configGeneral.qml`.
- **Integration role:** User control over calendar display and icon semantics.
- **Risks:** Older PO revision suggests translation lag if UI expanded.
- **Study notes:** Check “version synthétique”/“version calendrier” wording against current UX vocabulary.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** French strings for camera usage indicator applet.
- **Important symbols/config:** Device status states (Active/Idle/Error/etc.), singular/plural tooltip for cameras in use.
- **Dependencies:** `qml/FullRepresentation.qml`, `qml/main.qml`.
- **Integration role:** Privacy/status visibility for camera activity.
- **Risks:** Low; status labels must remain short for panel constraints.
- **Study notes:** Verify plural behavior and concise phrasing under narrow layouts.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** French localization for clipboard applet shell text.
- **Important symbols/config:** Main labels (content empty/history clear/configure).
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Thin applet layer over Klipper functionality.
- **Risks:** PO revision notably older than POT; new applet strings may fall back to English.
- **Study notes:** Cross-check overlap with `klipper.po` to avoid divergent terminology.

## `sources/desktop/plasma-workspace/po/fr/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** French localization for device notifier applet and storage actions (mount/eject/repair/safely remove).
- **Important symbols/config:** Rich state/action/error vocabulary, authorization failures, busy-device diagnostics with app list pluralization.
- **Dependencies:** `actions/*.cpp`, `messageinfo.cpp`, `qml/*.qml`.
- **Integration role:** Primary removable-device UX and safety messaging in Plasma panel.
- **Risks:** High operational impact; mistranslation can cause unsafe unplugging or misunderstanding of failures/permissions.
- **Study notes:** Validate short in-progress labels, `%1/%2` substitution in blocker-app messages, and consistency of “remove” vs “unmount” wording.

