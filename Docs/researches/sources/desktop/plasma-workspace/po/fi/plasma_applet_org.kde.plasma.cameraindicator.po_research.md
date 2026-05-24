# Research: sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012800-1e37f43a2ab4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/fi/kfontinst.po`
- **Purpose**: Finnish localization for KDE Font Installer stack (`apps/*`, `kcmfontinst/*`, `kio/KioFonts`, `lib/Fc*`, `viewpart/*`), covering install/print/view/manage fonts.
- **Important symbols/config**: Rich pluralization (`nplurals=2`), many context-specific strings (`msgctxt`), HTML/KUIT-marked prompts, and Finnish grammar helpers (`|/|$[aseta ...]`) for inflection-aware output.
- **Dependencies**: Tied to many modules (`Installer`, `Printer`, `Viewer`, duplicate scanner, job runner, KIO fonts backend, Unicode block/script viewers).
- **Integration role**: Central i18n surface for almost all user-visible font-management flows in Plasma.
- **Risks**: Very large file increases drift risk; mixed technical/UI vocabulary must stay consistent across modules; grammar macro syntax is fragile if source placeholders change.
- **Study notes**: Includes many obsolete (`#~`) historical entries useful for migration history and feature deprecation tracking.

## `sources/desktop/plasma-workspace/po/fi/kio_applications.po`
- **Purpose**: Finnish strings for `kio_applications` KIO slave (“Applications/Programs”, unknown folder errors).
- **Important symbols/config**: Minimal catalog; old `PO-Revision-Date` (2013) vs newer POT (2025).
- **Dependencies**: `kio_applications.cpp`.
- **Integration role**: Labels/diagnostics for virtual applications directory browsing.
- **Risks**: Staleness risk due long-unupdated translation metadata.
- **Study notes**: Small footprint makes diff-based maintenance straightforward.

## `sources/desktop/plasma-workspace/po/fi/kio_desktop.po`
- **Purpose**: Finnish localization for `kio_desktop` (desktop folder naming).
- **Important symbols/config**: Single active message.
- **Dependencies**: `kio_desktop.cpp`.
- **Integration role**: Naming of virtual desktop folder in KIO contexts.
- **Risks**: Very old revision (2017) may miss later source additions.
- **Study notes**: Good candidate for quick completeness audit.

## `sources/desktop/plasma-workspace/po/fi/klipper.po`
- **Purpose**: Finnish localization for Klipper clipboard manager (classic dialogs + modern QML UI + settings schema).
- **Important symbols/config**: Extensive KUIT docs/tooltips; action/match-command workflow terminology; config keys mirrored from `klipper.kcfg`; plural handling for history counts/timeouts.
- **Dependencies**: `configdialog`, `editactiondialog`, `editcommanddialog`, `historymodel`, `klipper.cpp`, QML pages, KConfig schema.
- **Integration role**: Full user-facing language layer for clipboard behavior, history, popup actions, QR export/editing.
- **Risks**: Large semantic load (clipboard vs selection) can cause UX confusion if wording drifts; regex/help strings must stay precise; many obsolete entries indicate ongoing feature churn.
- **Study notes**: POT is very recent (2026-05-22), PO revision recent (2025-09), indicating active maintenance.

## `sources/desktop/plasma-workspace/po/fi/krdb.po`
- **Purpose**: Finnish text for `krdb` generated header comments.
- **Important symbols/config**: Multi-line comment template only.
- **Dependencies**: `krdb.cpp`.
- **Integration role**: Affects generated config/comment text, not interactive UI.
- **Risks**: Low runtime risk; mostly cosmetic/documentation output.
- **Study notes**: Obsolete block documents older GTK-color override guidance.

## `sources/desktop/plasma-workspace/po/fi/krunner.po`
- **Purpose**: Finnish localization for KRunner app/CLI and QML shell.
- **Important symbols/config**: CLI flags help (`-c`, plugin filtering/listing), placeholder search prompts, configuration/pinning UI text.
- **Dependencies**: `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role**: Covers both command-line and graphical query experience.
- **Risks**: PO revision (2023) lags POT (2026) and has fuzzy/obsolete markers; possible untranslated/new options.
- **Study notes**: Good file to inspect for missing entries tied to shortcut/category updates.

## `sources/desktop/plasma-workspace/po/fi/ksecretprompter.po`
- **Purpose**: Finnish localization for wallet/password prompt service.
- **Important symbols/config**: Unlock/create wallet dialogs, service metadata, “replace existing instance” CLI option.
- **Dependencies**: `src/ksecretprompter.cpp`, `src/main.cpp`.
- **Integration role**: Security-sensitive authentication prompt wording.
- **Risks**: One empty translation (copyright statement) visible; high clarity requirement due auth context.
- **Study notes**: Newly introduced module (2026 metadata), small but security-critical surface.

## `sources/desktop/plasma-workspace/po/fi/ksmserver.po`
- **Purpose**: Finnish localization for Plasma session manager (startup checks, logout/session resource errors).
- **Important symbols/config**: Startup filesystem permission diagnostics; options for remote connections/locked startup/no-lockscreen mode; resource exhaustion notifications.
- **Dependencies**: `logout.cpp`, `main.cpp`, `server.cpp`.
- **Integration role**: Core session lifecycle messaging (login, logout, restoration failure).
- **Risks**: Messages are operationally important; mistranslation can hinder troubleshooting; older obsolete entries show behavior evolution.
- **Study notes**: Recent PO update (2024) with modern resource-exhaustion messages included.

## `sources/desktop/plasma-workspace/po/fi/libkicker.po`
- **Purpose**: Finnish localization for launcher/menu library (app entries, favorites, recent items, system actions).
- **Important symbols/config**: Model labels (`appsmodel`, `rootmodel`, `recentusagemodel`, `systementry`), contextual actions (pin/uninstall/hide/forget), power/session commands.
- **Dependencies**: `actionlist.cpp`, `appentry.cpp`, multiple `*model.cpp`, `systementry.cpp`.
- **Integration role**: Shared text layer for Plasma app launcher ecosystems.
- **Risks**: Several `fuzzy` entries indicate uncertain translations (“Forget Folder”, “Recent Places” etc.); could surface inconsistent UX.
- **Study notes**: Good candidate for focused fuzzy-resolution pass.

## `sources/desktop/plasma-workspace/po/fi/libkmpris.po`
- **Purpose**: Finnish strings for global media-control service shortcuts (MPRIS).
- **Important symbols/config**: Shortcut category/title labels (play/pause/next/prev/seek/volume).
- **Dependencies**: `kded/mprisservice.cpp`.
- **Integration role**: User-facing shortcut labels in settings/global actions.
- **Risks**: Low; mostly static action naming, but consistency with other media UIs matters.
- **Study notes**: Recently revised (2026-01), compact and current.

## `sources/desktop/plasma-workspace/po/fi/libkworkspace.po`
- **Purpose**: Finnish localization for display/session descriptors from `kdisplaymanager`.
- **Important symbols/config**: Session location strings (TTY/X remote/unused), formatted user/session labels.
- **Dependencies**: `kdisplaymanager.cpp`.
- **Integration role**: Display manager/session listing text in workspace components.
- **Risks**: Old PO revision (2021) may miss later additions.
- **Study notes**: Small set, easy to validate exhaustively.

## `sources/desktop/plasma-workspace/po/fi/libnotificationmanager.po`
- **Purpose**: Finnish localization for notification/job progress framework.
- **Important symbols/config**: Complex plural/job progress templates (“n of m files/items”), unread notification summaries under DND, action button labels.
- **Dependencies**: `abstractnotificationsmodel`, `job_p.cpp`, `jobsmodel`, `notifications.cpp`.
- **Integration role**: Shared notification grammar for file jobs and generic notifications.
- **Risks**: Placeholder/plural accuracy is critical; one source string appears semantically mismatched (`items` plural branch translated as files), worth verification.
- **Study notes**: Recently maintained (2025), likely active due frequent UX polish.

## `sources/desktop/plasma-workspace/po/fi/oom_notifier.po`
- **Purpose**: Finnish localization for out-of-memory kill notifier.
- **Important symbols/config**: Distinguishes app vs background service killed by kernel; restart action text.
- **Dependencies**: `module.cpp`.
- **Integration role**: Post-OOM user guidance messaging.
- **Risks**: High clarity needed in low-memory incidents; misleading wording can cause wrong user response.
- **Study notes**: Small and focused, easy to keep accurate.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose**: Finnish strings for Activity Bar applet.
- **Important symbols/config**: Switch activity action, open activity manager/configure activities context-menu actions.
- **Dependencies**: `qml/main.qml`.
- **Integration role**: Minimal UI affordances for activity switching.
- **Risks**: Low; concise action labels.
- **Study notes**: Recently updated (2024), tiny catalog.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose**: Finnish localization for analog clock applet config/tooltip.
- **Important symbols/config**: Appearance panel, seconds hand toggle, timezone display, tooltip sentence with time/date placeholders.
- **Dependencies**: `qml/config*.qml`, `qml/main.qml`.
- **Integration role**: Applet configuration and hover feedback.
- **Risks**: Old PO revision (2022) vs 2026 POT suggests possible missing modern strings.
- **Study notes**: Contains obsolete legacy wording for older UI options.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose**: Finnish strings for global application menu applet.
- **Important symbols/config**: Search labels, appearance toggles (single button/full menu/multi-screen behavior), menu delegate usage tip.
- **Dependencies**: `appmenumodel.cpp`, QML config/delegate.
- **Integration role**: Global menu discoverability and behavior settings.
- **Risks**: One untranslated active string (“Show menus for apps on different screens”).
- **Study notes**: PO is older (2022), targeted refresh needed.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose**: Finnish localization for calendar applet settings.
- **Important symbols/config**: Week numbers toggle, compact icon mode (day/week number), calendar version selector.
- **Dependencies**: `qml/configGeneral.qml`.
- **Integration role**: Calendar applet configuration UX.
- **Risks**: PO revision (2019) is old relative to 2026 POT; likely incomplete/new-key lag.
- **Study notes**: Small file; good quick-win for modernization.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose**: Finnish localization for camera usage indicator applet.
- **Important symbols/config**: Device state labels (active/idle/error/creating/suspended/unknown), plural camera-in-use tooltip.
- **Dependencies**: `qml/main.qml`, `qml/FullRepresentation.qml`.
- **Integration role**: Privacy/status surface for camera activity.
- **Risks**: Status wording must remain unambiguous; includes advanced grammar transform for “Idle” that may be brittle.
- **Study notes**: Moderately small, security/privacy-adjacent visibility.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose**: Finnish localization for Clipboard applet shell actions.
- **Important symbols/config**: Empty-state, clear history, open clipboard config.
- **Dependencies**: `qml/main.qml`.
- **Integration role**: Lightweight applet wrapper around Klipper functionality.
- **Risks**: PO old (2023) vs 2026 POT; may miss newer applet features.
- **Study notes**: Many obsolete entries reflect migration of richer functionality into Klipper-side catalogs.

## `sources/desktop/plasma-workspace/po/fi/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose**: Finnish localization for device notifier applet (mount/eject/repair/status/errors).
- **Important symbols/config**: Action verbs for storage lifecycle; error/authorization diagnostics; device state text in QML lists; filtering sections (removable/non-removable/all devices).
- **Dependencies**: `actions/*`, `messageinfo.cpp`, `qml/*`.
- **Integration role**: Primary UX text for removable-media workflows and safety prompts.
- **Risks**: Contains `fuzzy` entries and at least one malformed plural translation (`”2%”` typo in app list message); safety-critical wording must be exact.
- **Study notes**: High-priority QA target due direct impact on data-loss-prevention flows.

