# Research: sources/desktop/plasma-workspace/po/ne/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012912-139cc03318e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ne/kfontinst.po`

- **Purpose:** Nepali localization for KDE Font Installer/Manager stack (`apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `viewpart/*`, `lib/*`), covering install/enable/disable/move/delete/print, duplicate scanning, preview, and Unicode block/script labels.
- **Important symbols/configuration:** Standard PO header (`Language: ne`, `Plural-Forms: nplurals=2; plural=n !=1`), many `#, fuzzy` entries, plural pairs (`msgid_plural`), contextual keys (`msgctxt`), and substantial obsolete (`#~`) history showing UI evolution.
- **Dependencies:** KDE i18n pipeline (`kde-format`), gettext PO tooling, and the referenced font-management modules in Plasma Workspace.
- **Integration role:** Supplies end-user UI text for font workflows and error handling across CLI helpers, KCM UI, KIO font backend, and font viewer components.
- **Risks:** Very old translator revision date (2007) vs modern POT date (2026) suggests drift; many untranslated/empty `msgstr`; fuzzy entries may ship low-quality or fallback-English UI; terminology inconsistencies (older KDE wording vs current Plasma terms).
- **Study notes:** Prioritize fuzzy/empty strings in operational/error paths (`JobRunner`, `KioFonts`, group actions), verify plural correctness, and review long technical strings (HTML/kuit, Unicode lists) for accuracy and readability.

## FILE: `sources/desktop/plasma-workspace/po/ne/kio_applications.po`

- **Purpose:** Nepali translation for KIO `applications:/` virtual folder labels and errors.
- **Important symbols/configuration:** Minimal catalog; includes “Applications”, “Programs”, and one fuzzy error string (“Unknown application folder”).
- **Dependencies:** KIO applications ioslave component (`kio_applications.cpp`) and KDE gettext/i18n runtime.
- **Integration role:** Affects file-manager and URL navigation UX when browsing app entries via KIO.
- **Risks:** Sparse file with fuzzy error text; stale PO revision (2007) vs POT (2025) likely leaves missing modern phrasing.
- **Study notes:** Easy high-impact cleanup target: resolve fuzzy, confirm consistent terminology for app-folder errors.

## FILE: `sources/desktop/plasma-workspace/po/ne/klipper.po`

- **Purpose:** Nepali localization for Klipper (clipboard manager), including config dialogs, action matching/commands, history UI, QML applet pages (edit, QR, filters), and kcfg option labels/tooltips.
- **Important symbols/configuration:** Rich use of `msgctxt` (`@info`, `@action`, `@title:column`), plural handling for entries/seconds, many `#, fuzzy` entries, and modern ellipsis/punctuation updates.
- **Dependencies:** Klipper C++ modules, declarative QML UI files, `klipper.kcfg` schema, KDE KUIT markup rendering.
- **Integration role:** Directly controls clipboard history management UX, automation action discoverability, and safety confirmations (clear history, delete action/command).
- **Risks:** Large translation surface with many untranslated/fuzzy strings; high chance of mixed English/Nepali in active clipboard workflows; stale base revision (2007) against 2026 POT.
- **Study notes:** Triage by user-frequency: main menu actions, history empty/no-match states, config labels/tooltips, and action/command editor dialogs; verify regex/help text remains semantically precise.

## FILE: `sources/desktop/plasma-workspace/po/ne/krdb.po`

- **Purpose:** Nepali catalog for `krdb` (Plasma-generated settings export text, notably GTK color override comment header).
- **Important symbols/configuration:** Very small active set; one current header message; larger old block moved to obsolete `#~`.
- **Dependencies:** `krdb.cpp` generation path and KDE translation system.
- **Integration role:** Localizes generated comment text in config output produced by Plasma styling sync.
- **Risks:** Minimal coverage means low volume but wording changes can confuse setting semantics (“non-Qt applications” policy note).
- **Study notes:** Confirm only current active string is needed; validate obsolete block is intentionally retired.

## FILE: `sources/desktop/plasma-workspace/po/ne/ksmserver.po`

- **Purpose:** Nepali localization for Plasma session manager (`ksmserver`) startup, logout, access checks, session-lock mode, and resource exhaustion notifications.
- **Important symbols/configuration:** Mix of old translated strings and new empty/fuzzy status/notification messages; includes CLI/help option texts from `main.cpp`.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`, KDE notification and i18n infrastructure.
- **Integration role:** User-facing messaging for session lifecycle reliability and failure diagnostics.
- **Risks:** Critical-path messages (startup failure, permissions, restore-resource exhaustion) are mostly untranslated; can degrade recovery/debug experience.
- **Study notes:** Prioritize translation of startup-error block and session resource exhaustion notifications; ensure security/lock-mode options are unambiguous.

## FILE: `sources/desktop/plasma-workspace/po/ne/libkworkspace.po`

- **Purpose:** Nepali localization for `libkworkspace` display/session labeling (TTY/X login states and session-location formatting).
- **Important symbols/configuration:** Context-rich strings (`user: …`, `… host`, `session (location)`), some fuzzy punctuation/context updates.
- **Dependencies:** `kdisplaymanager.cpp` and KDE i18n formatting.
- **Integration role:** Feeds session/display-manager UI labels used by workspace/session tooling.
- **Risks:** Small file but context markers are important; mistranslation can misidentify session source/location.
- **Study notes:** Verify context-sensitive phrasing for “Unused”, remote X login, and composed `%1/%2` labels.

## FILE: `sources/desktop/plasma-workspace/po/ne/plasma_applet_org.kde.plasma.analogclock.po`

- **Purpose:** Nepali translation for Plasma Analog Clock applet configuration and tooltip text.
- **Important symbols/configuration:** Active strings mainly in QML (`config.qml`, `configGeneral.qml`, `main.qml`); many old UI strings in obsolete section.
- **Dependencies:** QML applet UI and KDE localization runtime.
- **Integration role:** Controls clock settings labels (“Show seconds hand”, “Show time zone”) and runtime tooltip date/time sentence.
- **Risks:** Key visible labels are fuzzy/empty, so applet config may appear partially untranslated.
- **Study notes:** Fast-win file: complete current small active set, then ignore large historical obsolete timezone list unless reintroduced upstream.

## FILE: `sources/desktop/plasma-workspace/po/ne/plasma_applet_org.kde.plasma.devicenotifier.po`

- **Purpose:** Nepali localization for Device Notifier applet: mount/open/eject/remove/check/repair actions, status/error messaging, and QML list views.
- **Important symbols/configuration:** Header indicates auto-generated legacy origin; most `msgstr` are empty; includes pluralized blocked-app message and many concise status labels (“Accessing…”, “Removing…”).
- **Dependencies:** Action classes (`actions/*`), status composer (`messageinfo.cpp`), and QML frontend.
- **Integration role:** Drives removable-device UX and safety messaging during mount/unmount/repair flows.
- **Risks:** Extensive untranslated strings in high-frequency and safety-critical flows (“Don’t unplug yet”, authorization errors) can leave English fallback and weaken user guidance.
- **Study notes:** Highest-priority modernization candidate: complete action verbs, safety warnings, authorization failures, and device-empty states first.

## FILE: `sources/desktop/plasma-workspace/po/ne/soliduiserver.po`

- **Purpose:** Nepali translation for Solid UI server prompts, notably password-required access dialogs for devices/resources.
- **Important symbols/configuration:** Tiny active catalog; one essential runtime prompt translated; old autorun/autoopen flows are obsolete.
- **Dependencies:** `soliduiserver.cpp` and Solid/KDE i18n usage.
- **Integration role:** User prompt layer when secure access to a device requires credentials.
- **Risks:** Low volume but high impact on authentication UX; if additional active strings appear later, current sparse coverage could miss them.
- **Study notes:** Keep prompt wording clear and security-neutral; periodically sync for any newly added Solid UI messages.

