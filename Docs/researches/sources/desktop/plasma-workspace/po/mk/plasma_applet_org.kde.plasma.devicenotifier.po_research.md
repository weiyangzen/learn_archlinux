# Research: sources/desktop/plasma-workspace/po/mk/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012899-1dfd4bc25b43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/mk/klipper.po`
- **Purpose:** Macedonian localization catalog for Klipper (Plasma clipboard manager), covering config dialogs, QML UI, actions/commands, history, and `klipper.kcfg` option text.
- **Important symbols/config:** Heavy use of `msgctxt` (`@info`, `@action`, `@title`, plural/unit contexts), many `#, fuzzy` entries, and pluralized `%v`/`%1` forms; header has `Plural-Forms: nplurals=3` and very old `PO-Revision-Date` (2010) vs `POT-Creation-Date` (2026-05-22).
- **Dependencies:** Binds to strings from C++ (`configdialog.cpp`, `editactiondialog.cpp`, `historymodel.cpp`, `klipper.cpp`) plus QML (`declarative/qml/*`) and KConfig schema (`klipper.kcfg`), using KDE i18n/kde-format conventions.
- **Integration role:** User-facing text for clipboard history behavior, selection/clipboard sync semantics, popup actions, regex-command actions, QR-code flow, and safety confirmations.
- **Risks:** High drift risk: many new untranslated/fuzzy strings, technical wording (selection vs clipboard) can be mistranslated, regex/tooltips are long and easy to truncate semantically.
- **Study notes:** Prioritize clearing fuzzy entries in settings and destructive-confirmation dialogs first; validate plural rendering for `%v entry/entries` and `%v second/seconds`; review obsolete (`#~`) block only for historical terminology consistency.

## `sources/desktop/plasma-workspace/po/mk/krdb.po`
- **Purpose:** Macedonian localization for `krdb` (Plasma-to-non-Qt theme/settings propagation messaging).
- **Important symbols/config:** Minimal active catalog; key active string is generated comment header `# created by KDE Plasma, %1`.
- **Dependencies:** Text referenced from `krdb.cpp`; older obsolete guidance text shows prior GTK/color override messaging.
- **Integration role:** Mostly affects generated config file comments/readability rather than interactive UI.
- **Risks:** Sparse catalog means regressions can hide; obsolete instructions reference renamed settings terminology, so stale translations may mislead if reactivated.
- **Study notes:** Keep active string aligned with current “Plasma / non-Qt applications” terminology if old help text returns.

## `sources/desktop/plasma-workspace/po/mk/ksmserver.po`
- **Purpose:** Localization for Plasma session manager (`ksmserver`): startup errors, logout/session-exit status, CLI descriptions, and session-resource exhaustion notifications.
- **Important symbols/config:** Newer strings include `@info:status`, `@label notification`, and `%1` executable lists; header shows 2009 translation date with 2025 POT.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`; uses KDE KUIT markup in notification text.
- **Integration role:** Critical UX for boot/session failure paths and resource-exhaustion diagnostics; directly impacts troubleshooting clarity.
- **Risks:** Empty/new strings in failure paths can degrade recovery UX; fuzzy legacy KDE→Plasma rename can leave mixed branding.
- **Study notes:** Validate all startup-failure and “unable to restore app” messages first; these are high-impact and should be precise, not literal-only.

## `sources/desktop/plasma-workspace/po/mk/libkworkspace.po`
- **Purpose:** Localization for `libkworkspace` display/session descriptors (TTY/X login labels and session formatting).
- **Important symbols/config:** Context-sensitive labels like `user: …`, `… host`, and format combinators `%1: %2`, `%1 (%2)`.
- **Dependencies:** `kdisplaymanager.cpp` string assembly logic.
- **Integration role:** Used in session/login listings where concise disambiguation is required.
- **Risks:** Context loss can produce ambiguous session labels; punctuation/ellipsis context markers matter for translators.
- **Study notes:** Keep strings short and structured; verify output combinations read naturally in list UIs.

## `sources/desktop/plasma-workspace/po/mk/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Localization for Plasma analog clock applet config and tooltip text.
- **Important symbols/config:** Config keys around `Appearance`, `Show seconds hand`, `Show time zone`, and tooltip `Current time is %1; Current date is %2`.
- **Dependencies:** QML files `config.qml`, `configGeneral.qml`, `main.qml`.
- **Integration role:** Small but visible desktop widget text; affects configuration discoverability.
- **Risks:** Several untranslated/fuzzy entries; stale 2007 translation base vs 2026 template.
- **Study notes:** Prioritize config labels and tooltip sentence because they are frequently seen.

## `sources/desktop/plasma-workspace/po/mk/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Localization for Device Notifier applet: mount/eject/remove/repair actions, status text, and error reporting.
- **Important symbols/config:** Rich action/status contexts (`@action:button`, `@info:status`, short imperative progress labels “Checking…”, “Removing…”), pluralized blocking-app messages.
- **Dependencies:** C++ action/message classes plus QML (`DeviceItem.qml`, `FullRepresentation.qml`, `main.qml`).
- **Integration role:** Core removable-media UX and safety messaging (don’t unplug, authorization failures, busy device diagnostics).
- **Risks:** High safety risk if terms for mount/unmount/remove are inconsistent; many fuzzy/new strings can confuse users during error handling.
- **Study notes:** Validate translation consistency for technical pairs (`mount/access`, `unmount/remove`, `eject`); ensure plural blocking-app sentence reads correctly.

## `sources/desktop/plasma-workspace/po/mk/plasma_applet_org.kde.plasma.lock_logout.po`
- **Purpose:** Localization for lock/logout applet actions and descriptions.
- **Important symbols/config:** Action catalog in `data.js` (`Lock`, `Switch user…`, `Shut down`, `Restart`, `Log out`, `Sleep`, `Hibernate`) plus tooltip text.
- **Dependencies:** QML config (`config.qml`, `ConfigGeneral.qml`) and JS action metadata (`data.js`).
- **Integration role:** Presents system power/session actions in panel widget.
- **Risks:** Mixed translated/untranslated strings and fuzzy tooltip can lead to inconsistent command labels.
- **Study notes:** Keep verbs consistent with session runner and ksmserver catalogs to avoid cross-component terminology mismatch.

## `sources/desktop/plasma-workspace/po/mk/plasma_runner_locations.po`
- **Purpose:** Localization for KRunner locations runner (files/dirs/URLs/email targets).
- **Important symbols/config:** Descriptive runner text and action labels: `Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`.
- **Dependencies:** `locationrunner.cpp` (runner metadata and actions).
- **Integration role:** Query-result action text in KRunner.
- **Risks:** Untranslated description string reduces discoverability of runner purpose.
- **Study notes:** Ensure imperative verbs stay concise because they appear in compact result rows.

## `sources/desktop/plasma-workspace/po/mk/plasma_runner_recentdocuments.po`
- **Purpose:** Localization for KRunner recent-documents runner.
- **Important symbols/config:** `Open Containing Folder` and runner description (“Looks for documents recently used…”).
- **Dependencies:** `recentdocuments.cpp`.
- **Integration role:** Recent-file search result actions and plugin description.
- **Risks:** Untranslated core strings make feature appear partially localized.
- **Study notes:** Low volume file; easy high-value completion target.

## `sources/desktop/plasma-workspace/po/mk/plasma_runner_sessions.po`
- **Purpose:** Localization for KRunner session/power commands and trigger keywords.
- **Important symbols/config:** Keyword lists in `msgctxt` (semicolon-separated, no spaces between tokens) for logout/shutdown/restart/lock/save/switch; action labels (`Log Out`, `Shut Down`, etc.).
- **Dependencies:** `sessionrunner.cpp`; ties into session/power backends.
- **Integration role:** Natural-language command matching and action display in KRunner.
- **Risks:** Keyword mistranslation can break discoverability/function (not just UI text); old fuzzy translations may not match current command semantics.
- **Study notes:** Treat keyword entries as functional configuration; verify separators and token choices carefully.

## `sources/desktop/plasma-workspace/po/mk/plasma_runner_shell.po`
- **Purpose:** Localization for shell command runner in KRunner.
- **Important symbols/config:** `Run in Terminal Window`, description about shell syntax matching `:q:`, and `Run %1`.
- **Dependencies:** `shellrunner.cpp`.
- **Integration role:** Command execution UX in launcher search results.
- **Risks:** Fuzzy translation on terminal-run option may cause wording inconsistency with modern UI.
- **Study notes:** Keep command verbs short and unambiguous; this runner is action-heavy and space-constrained.

## `sources/desktop/plasma-workspace/po/mk/plasma_runner_webshortcuts.po`
- **Purpose:** Localization for web shortcuts runner (search providers and DuckDuckGo bang syntax).
- **Important symbols/config:** Dynamic pattern `Search %1 for %2`, plugin description, and privacy-mode action variants (`private` vs `incognito` window).
- **Dependencies:** `webshortcutrunner.cpp`.
- **Integration role:** Converts typed queries into browser search actions.
- **Risks:** New untranslated strings reduce clarity of privacy-specific actions.
- **Study notes:** Preserve provider/query placeholder order and ensure privacy-window wording matches browser conventions in mk locale.

## `sources/desktop/plasma-workspace/po/mk/plasma_wallpaper_org.kde.image.po`
- **Purpose:** Large localization catalog for image wallpaper plugin, slideshow UI, wallpaper CLI tool, and file-manager “Set as Wallpaper” actions.
- **Important symbols/config:** Many QML labels/actions (`Positioning`, dynamic wallpaper switching modes, slideshow order/interval, folder management), CLI messages in `plasma-apply-wallpaperimage.cpp`, and menu contexts for Desktop/Lockscreen/Both.
- **Dependencies:** QML UI (`imagepackage/*`, `slideshowpackage/*`), backend/plugin C++, CLI utility, and file item action plugin.
- **Integration role:** End-to-end wallpaper selection, slideshow behavior, and shell/file-manager integration.
- **Risks:** Very high stale-rate (2008 revision vs 2026 POT), numerous untranslated/fuzzy entries, plural forms for time units currently empty, and error-path strings untranslated.
- **Study notes:** Prioritize: 1) action buttons/dialog titles, 2) error messages from wallpaper apply tool, 3) time-unit plurals, 4) dynamic-wallpaper mode labels.

## `sources/desktop/plasma-workspace/po/mk/soliduiserver.po`
- **Purpose:** Localization for Solid UI server prompt requiring password for device/resource access.
- **Important symbols/config:** Single active runtime prompt with `%1` device/resource name.
- **Dependencies:** `soliduiserver.cpp`.
- **Integration role:** Authentication prompt text during device access workflows.
- **Risks:** Small file but security-adjacent wording; needs clear and trustworthy phrasing.
- **Study notes:** Keep imperative polite form consistent with system auth dialogs; obsolete entries are historical only.

