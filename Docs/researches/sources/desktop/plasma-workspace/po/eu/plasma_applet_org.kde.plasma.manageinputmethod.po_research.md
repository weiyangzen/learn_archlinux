# Research: sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.manageinputmethod.po

Source group: `group-012795-af0ef09d86c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/eu/kfontinst.po`
- **Purpose:** Basque localization for KDE font management stack (installer, printer, viewer, KCM, KIO fonts backend, font engine/viewpart).
- **Important symbols/config:** Heavy use of `%1/%2` placeholders, plural forms, and rich text (`<p>`, `<i>`, `<b>`, `<qt>`, `<nl/>`); includes command-line/help strings and many status/error paths.
- **Dependencies/integration:** Tied to `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/Fc*`, and `viewpart/*`; impacts both GUI dialogs and backend failure reporting.
- **Risks:** Very large catalog increases drift risk; old/fuzzy historical entries show terminology churn; mistranslating placeholders or HTML-like markup can break runtime text rendering.
- **Study notes:** Prioritize QA on destructive actions (delete/move/enable/disable), backend error strings, and Unicode block/script naming consistency.

### FILE: `sources/desktop/plasma-workspace/po/eu/kio_applications.po`
- **Purpose:** Localization for `applications:/` KIO worker UI labels/errors.
- **Important symbols/config:** Minimal set (`Applications`, `Programs`, unknown folder error).
- **Dependencies/integration:** Bound to `kio_applications.cpp`; affects file manager navigation labels.
- **Risks:** `PO-Revision-Date` (2014) is much older than `POT-Creation-Date` (2025), so new upstream strings may be untranslated elsewhere.
- **Study notes:** Quick file but good candidate for freshness sweep across old eu KIO catalogs.

### FILE: `sources/desktop/plasma-workspace/po/eu/kio_desktop.po`
- **Purpose:** Basque translation for desktop-folder KIO worker label.
- **Important symbols/config:** Single user-facing string: “Desktop Folder”.
- **Dependencies/integration:** Used by `kio_desktop.cpp`.
- **Risks:** Very old revision (2018) vs newer POT (2025) indicates potential latent untranslated additions.
- **Study notes:** Low complexity; mostly maintenance/coverage check.

### FILE: `sources/desktop/plasma-workspace/po/eu/klipper.po`
- **Purpose:** Localization for Klipper core, config dialogs, QML clipboard UI, action/command editor, and kcfg option text.
- **Important symbols/config:** Extensive `%1/%v` placeholders, plural forms, regex/help text, keyboard shortcut placeholders, and kcfg metadata (`entry`, `tooltip`, `whatsthis`).
- **Dependencies/integration:** Spans C++ (`configdialog`, `historymodel`, `klipper`) + QML (`declarative/qml/*`) + config schema (`klipper.kcfg`).
- **Risks:** Complex behavior text (selection vs clipboard semantics) is easy to mistranslate; old obsolete blocks suggest evolving UX and potential inconsistency.
- **Study notes:** Validate translation precision for action popup logic, regex substitution tokens (`%s`, `%0-%9`), and destructive confirmations.

### FILE: `sources/desktop/plasma-workspace/po/eu/krdb.po`
- **Purpose:** Localization for krdb-generated header comment text.
- **Important symbols/config:** Static comment template with `%1`.
- **Dependencies/integration:** Used by `krdb.cpp` when writing generated resource/config files.
- **Risks:** Small scope, but incorrect wording propagates into generated files.
- **Study notes:** Legacy obsolete block documents removed GTK-color override guidance.

### FILE: `sources/desktop/plasma-workspace/po/eu/krunner.po`
- **Purpose:** Basque strings for KRunner app metadata, CLI options, and main QML UI.
- **Important symbols/config:** Command-line option descriptions (`-c`, plugin filtering), “Available plugins” header, UI controls (configure/pin/recent queries).
- **Dependencies/integration:** `main.cpp`, `view.cpp`, and `qml/RunCommand.qml`.
- **Risks:** `PO-Revision-Date` (2023) behind `POT` (2026) may leave newer UI/CLI strings untranslated.
- **Study notes:** Check consistency between KRunner and libkicker “Show KRunner” wording.

### FILE: `sources/desktop/plasma-workspace/po/eu/ksecretprompter.po`
- **Purpose:** Localization for wallet unlock/create secret prompt service.
- **Important symbols/config:** Security-sensitive prompt labels with `<resource>%1</resource>` and app about metadata.
- **Dependencies/integration:** `src/ksecretprompter.cpp` and `src/main.cpp`.
- **Risks:** Ambiguous auth wording can confuse users in credential flows.
- **Study notes:** Newer file (2026) with good freshness; verify terminology aligns with KWallet translations.

### FILE: `sources/desktop/plasma-workspace/po/eu/ksmserver.po`
- **Purpose:** Session manager localization (startup diagnostics, logout state, restore/resource exhaustion notifications).
- **Important symbols/config:** Error/status strings, startup failure multi-line diagnostics, notifications naming executables/apps.
- **Dependencies/integration:** `main.cpp`, `logout.cpp`, `server.cpp`; core Plasma session lifecycle.
- **Risks:** Misleading system diagnostics can hurt supportability; messages include actionable operational info.
- **Study notes:** Focus QA on resource exhaustion notifications and installation-problem startup messages.

### FILE: `sources/desktop/plasma-workspace/po/eu/libkicker.po`
- **Purpose:** Localization for launcher/menu library (apps, favorites, recent usage, system actions).
- **Important symbols/config:** Action labels (pin/add/hide/forget), section names (“Recent Places/Files/Applications”), power/session entries.
- **Dependencies/integration:** `actionlist`, `appentry`, `appsmodel`, `rootmodel`, `recentusagemodel`, `systementry`.
- **Risks:** Contains `fuzzy` markers and mixed singular/plural semantic variants (“Folder/File” forget actions) that can surface inconsistent UI.
- **Study notes:** Review fuzzy entries and menu taxonomy consistency with kickoff/kicker applets.

### FILE: `sources/desktop/plasma-workspace/po/eu/libkmpris.po`
- **Purpose:** Global media-control shortcut labels localization.
- **Important symbols/config:** Shortcut titles for play/pause/next/seek/volume and category name.
- **Dependencies/integration:** `kded/mprisservice.cpp`; shows in global shortcuts settings.
- **Risks:** Terminology consistency across media applet and global actions is important.
- **Study notes:** Compare phrasing with `plasma_applet_org.kde.plasma.mediacontroller.po`.

### FILE: `sources/desktop/plasma-workspace/po/eu/libkworkspace.po`
- **Purpose:** Localization for display/session listing labels (TTY/X login states).
- **Important symbols/config:** Context-sensitive `%1: %2`, “Unused”, remote host login labels.
- **Dependencies/integration:** `kdisplaymanager.cpp`.
- **Risks:** Incorrect session-location labels can confuse multi-user/admin debugging.
- **Study notes:** Small file; verify context mappings (`user:`, `session (location)`).

### FILE: `sources/desktop/plasma-workspace/po/eu/libnotificationmanager.po`
- **Purpose:** Localization for notification model/job progress/unread summaries.
- **Important symbols/config:** Pluralized transfer progress patterns, unread notification summary, DND recap action.
- **Dependencies/integration:** `abstractnotificationsmodel`, `jobsmodel/_p`, `notifications.cpp`.
- **Risks:** Progress-string grammar and plural correctness are critical for clarity.
- **Study notes:** Validate `%1/%2/%3` ordering against Basque grammar in all copy/move variants.

### FILE: `sources/desktop/plasma-workspace/po/eu/oom_notifier.po`
- **Purpose:** Localization for out-of-memory termination notifications and restart action.
- **Important symbols/config:** Kernel-termination explanations, `<command>%1</command>`, restart CTA.
- **Dependencies/integration:** `module.cpp` OOM notifier module.
- **Risks:** High-stakes messaging; must clearly distinguish app vs background service kill.
- **Study notes:** Ensure tone/actionability remains user-friendly during failure states.

### FILE: `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Activity bar applet localization.
- **Important symbols/config:** Switch activity action and activity manager/config menu entries.
- **Dependencies/integration:** `qml/main.qml`.
- **Risks:** Minimal, mostly menu discoverability.
- **Study notes:** Keep wording aligned with system activities KCM.

### FILE: `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Analog clock applet localization (appearance and tooltip).
- **Important symbols/config:** Options for seconds hand/time zone display and current time/date tooltip.
- **Dependencies/integration:** `qml/config*.qml`, `qml/main.qml`.
- **Risks:** Old revision (2022) vs 2026 POT may miss newer strings.
- **Study notes:** Confirm parity with digital clock terminology for shared concepts.

### FILE: `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** App menu widget localization.
- **Important symbols/config:** Search strings, appearance toggles, menu behavior toggles.
- **Dependencies/integration:** `appmenumodel.cpp`, `qml/configGeneral.qml`, `qml/MenuDelegate.qml`.
- **Risks:** One visible untranslated string (`Show menus for apps on different screens`) suggests fallback to English.
- **Study notes:** Quick fix candidate: fill missing `msgstr` and check for other recent additions.

### FILE: `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Calendar applet settings localization (compact icon/week numbers).
- **Important symbols/config:** Calendar version, week-number toggles, compact icon mode.
- **Dependencies/integration:** `qml/configGeneral.qml`.
- **Risks:** Very old revision (2019) vs 2026 POT likely means incomplete coverage.
- **Study notes:** Audit against current calendar applet features; file looks historically minimal.

### FILE: `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Camera usage indicator applet localization.
- **Important symbols/config:** Per-camera status states (Active/Idle/Error/etc.) and tooltip pluralization.
- **Dependencies/integration:** `qml/main.qml`, `qml/FullRepresentation.qml`.
- **Risks:** Status precision matters for privacy expectations.
- **Study notes:** Good to align “in use” language with microphone/privacy indicators if present elsewhere.

### FILE: `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Clipboard applet shell localization (title/empty state/clear/configure).
- **Important symbols/config:** Minimal active string set; many older QR/history strings now obsolete.
- **Dependencies/integration:** `qml/main.qml`.
- **Risks:** Old revision (2023) vs 2026 POT may hide missing newer UI strings.
- **Study notes:** Applet seems slimmed; most rich clipboard UI text lives in `klipper.po`.

### FILE: `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Device notifier applet localization for mount/eject/repair flows and statuses.
- **Important symbols/config:** Action buttons, authorization and busy-device errors, pluralized app blockers, short state labels (“Accessing…”, “Removing…”).
- **Dependencies/integration:** `actions/*`, `messageinfo.cpp`, `qml/*`; integrates with removable/non-removable device views and automount settings.
- **Risks:** Safety-critical wording (“Don’t unplug yet”, repair/remove semantics) must be unambiguous.
- **Study notes:** Validate punctuation/grammar in blocked-unmount plural sentence and ensure consistency of technical vs user-friendly terms.

### FILE: `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.digitalclock.po`
- **Purpose:** Digital clock/calendar/time-zone applet localization.
- **Important symbols/config:** Extensive config UI (time/date format, zones, font/style), calendar/events, tooltip, clipboard menu extras.
- **Dependencies/integration:** Multiple QML views + plugin C++ (`clipboardmenu.cpp`, `timezonemodel.cpp`).
- **Risks:** Contains newly added untranslated offset strings (`later/earlier`) with empty `msgstr`; user-facing regression likely.
- **Study notes:** High-priority translation freshness pass; also verify many placeholder-rich strings and links remain valid.

### FILE: `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.icon.po`
- **Purpose:** Icon widget localization (folder/file creation/copy failures, properties/open containing folder).
- **Important symbols/config:** `%1/%2` paths in error messages.
- **Dependencies/integration:** `iconapplet.cpp`, `qml/main.qml`.
- **Risks:** Old revision (2017) implies likely stale/incomplete if new strings were added.
- **Study notes:** Low-volume file, easy to modernize quickly.

### FILE: `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Lock/logout applet localization for power/session actions and descriptions.
- **Important symbols/config:** Action catalog in `data.js` (lock, switch user, shutdown, restart, logout, sleep, hibernate) plus config labels.
- **Dependencies/integration:** `ConfigGeneral.qml`, `data.js`; overlaps with session/system action vocab in other modules.
- **Risks:** Some historical fuzzy/obsolete entries indicate evolving UI labels; consistency with `libkicker`/`ksmserver` matters.
- **Study notes:** Good freshness (2025 revision); verify tooltip text (“show logout screen”) wording accuracy.

### FILE: `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.manageinputmethod.po`
- **Purpose:** Virtual keyboard management applet localization.
- **Important symbols/config:** States (unavailable/disabled/visible), show/configure actions, non-mouse/all-device behavior toggles.
- **Dependencies/integration:** `qml/main.qml`; ties into input method and system settings module.
- **Risks:** Two entries marked `fuzzy`, likely requiring review (“Show on non-mouse input”, “Show with all input devices”).
- **Study notes:** Small file with clear QA target: resolve fuzzy strings.

### FILE: `sources/desktop/plasma-workspace/po/eu/plasma_applet_org.kde.plasma.mediacontroller.po`
- **Purpose:** Media controller applet localization (compact tooltip + expanded transport controls).
- **Important symbols/config:** Playback controls, rate/shuffle/repeat labels, context tooltips with artist/app placeholders.
- **Dependencies/integration:** `main.qml`, `ExpandedRepresentation.qml`, `AlbumArtStackView.qml`.
- **Risks:** Minor typo-like translation issue (“No title” rendered as “Tituluri ez”) and nuanced transport wording consistency.
- **Study notes:** Cross-check with `libkmpris` terminology for coherent media UX.

