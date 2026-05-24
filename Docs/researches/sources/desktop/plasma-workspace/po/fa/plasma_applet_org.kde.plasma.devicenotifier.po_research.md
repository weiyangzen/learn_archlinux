# Research: sources/desktop/plasma-workspace/po/fa/plasma_applet_org.kde.plasma.devicenotifier.po

Source group: `group-012798-b918abedc553`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/fa/klipper.po`
- **Purpose:** Persian localization for Klipper (Plasma clipboard manager), including config UI, clipboard history UI, action system dialogs, and QML applet views.
- **Important symbols/config:** Header has `Plural-Forms: nplurals=2; plural=(n > 1);`; many `kde-format`/`kde-kuit-format` strings; key config concepts visible from `klipper.kcfg` entries (`SyncClipboards`, `IgnoreSelection`, `IgnoreImages`, `MaxClipItems`, `TimeoutForActionPopups`, action-related flags).
- **Dependencies:** Tied to C++ (`configdialog.cpp`, `historymodel.cpp`, `klipper.cpp`, `edit*dialog.cpp`) and QML (`ClipboardMenu.qml`, `Device*`-style delegates, edit/barcode pages); depends on KDE i18n handling of contexts, plurals, and markup.
- **Integration role:** Provides end-user fa translations for clipboard behavior, popup actions, regex-based command execution UX, and history management.
- **Risks:** Many entries are `fuzzy` or empty `msgstr`, with very old `PO-Revision-Date` (2007) against 2026 POT updates; high chance of English fallback and inconsistent terminology. Placeholder/markup safety (`%1`, `%v`, `<interface>`, `<shortcut>`, `<link>`) is critical.
- **Study notes:** Prioritize translating non-empty new UI strings, validate plural forms and placeholder preservation, and standardize “selection/clipboard/history/action” Persian terms.

## FILE: `sources/desktop/plasma-workspace/po/fa/krdb.po`
- **Purpose:** Persian localization for `krdb` text emitted around Plasma-generated settings output.
- **Important symbols/config:** Single active string from `krdb.cpp:262` (“# created by KDE Plasma, %1”); plural rule header present.
- **Dependencies:** Minimal; consumed by `krdb` runtime output generation.
- **Integration role:** Localizes metadata/comment text written by Plasma tooling.
- **Risks:** Almost entirely untranslated and stale (PO date 2006 vs POT 2025); low volume but easy to miss.
- **Study notes:** Ensure `%1` placeholder remains intact and comment-style formatting is preserved.

## FILE: `sources/desktop/plasma-workspace/po/fa/ksmserver.po`
- **Purpose:** Persian localization for Plasma session manager (`ksmserver`) startup, logout, restore, and resource-exhaustion notifications.
- **Important symbols/config:** Strings from `main.cpp`, `logout.cpp`, `server.cpp`; includes command-line/help text and user-visible recovery/error notices.
- **Dependencies:** Session manager core and notification paths; uses `kde-format` and `kde-kuit-format` with placeholders and `<application>`.
- **Integration role:** Localizes session lifecycle UX and failure diagnostics in fa locale.
- **Risks:** Mixed translated/untranslated state; several modern error strings are empty while old legacy strings are obsolete. Mis-translation of safety/error text could confuse recovery actions.
- **Study notes:** Focus on new startup-failure and session-resource-exhaustion messages; verify `%1` and KUIT tags.

## FILE: `sources/desktop/plasma-workspace/po/fa/libkworkspace.po`
- **Purpose:** Persian localization for `libkworkspace` display/session descriptors (TTY/X login labels).
- **Important symbols/config:** Context-sensitive labels (`"user: …"`, `"… location"`, `"… host"`) and combined session formatting (`%1 (%2)`).
- **Dependencies:** `kdisplaymanager.cpp` session listing/display code.
- **Integration role:** Supplies localized labels for login/session source presentation.
- **Risks:** Some entries marked `fuzzy`; contextual strings can be mistranslated if context ignored.
- **Study notes:** Preserve concise format and placeholders; verify context-based wording consistency.

## FILE: `sources/desktop/plasma-workspace/po/fa/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Persian localization for Plasma analog clock applet config and tooltip text.
- **Important symbols/config:** QML config strings (`config.qml`, `configGeneral.qml`, `main.qml`), including “Show seconds hand”, “Show time zone”, and tooltip with `%1/%2`.
- **Dependencies:** Applet QML configuration UI and runtime tooltip rendering.
- **Integration role:** Localizes clock settings and status text for Persian users.
- **Risks:** Mostly untranslated; older terminology in obsolete strings may diverge from current UI naming.
- **Study notes:** Translate short config labels first, then tooltip sentence, keeping `%1/%2` intact.

## FILE: `sources/desktop/plasma-workspace/po/fa/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Persian localization for removable-device notifier actions, status, and error flows.
- **Important symbols/config:** Action labels (`Mount`, `Eject`, `Safely remove`, `Check for Errors`), transient statuses (`Checking…`, `Repairing…`, `Accessing…`, `Removing…`), and authorization/error strings with plural handling.
- **Dependencies:** C++ action/message logic (`actions/*`, `messageinfo.cpp`) plus QML views (`DeviceItem.qml`, `main.qml`, `FullRepresentation.qml`).
- **Integration role:** Critical user-facing localization for storage safety operations and diagnostics.
- **Risks:** Many untranslated/fuzzy strings; safety-critical ambiguity (“remove/unmount/eject/repair”) can cause user mistakes. Must preserve `%1/%2` and plural forms.
- **Study notes:** Prioritize operational verbs and warning messages; keep short status strings compact for UI constraints.

## FILE: `sources/desktop/plasma-workspace/po/fa/plasma_containmentactions_contextmenu.po`
- **Purpose:** Persian localization for desktop/context-menu containment actions plugin.
- **Important symbols/config:** Menu entries from `menu.cpp` (KRunner, terminal, lock/logout screen, display config, separators and plugin config labels) with specific msgctxt namespace.
- **Dependencies:** Plasma containment action plugin menu construction.
- **Integration role:** Localizes right-click desktop contextual action labels.
- **Risks:** Partial/fuzzy coverage; plugin/config labels may appear inconsistent with other Plasma modules.
- **Study notes:** Respect context-specific wording (`plasma_containmentactions_contextmenu`) and keep menu labels concise.

## FILE: `sources/desktop/plasma-workspace/po/fa/plasma_runner_locations.po`
- **Purpose:** Persian localization for KRunner “locations” runner (files/dirs/network/URLs/email actions).
- **Important symbols/config:** Runner description and action strings (`Open %1`, `Launch with %1`, `Go to %1`, `Send email to %1`).
- **Dependencies:** `locationrunner.cpp` action generation.
- **Integration role:** Localizes search result action text in KRunner.
- **Risks:** Description and email action currently untranslated; potential English fallback in core runner UX.
- **Study notes:** Ensure action verbs remain parallel and placeholders preserved.

## FILE: `sources/desktop/plasma-workspace/po/fa/plasma_runner_webshortcuts.po`
- **Purpose:** Persian localization for KRunner web shortcuts runner (search-provider queries, bang syntax, private/incognito actions).
- **Important symbols/config:** `Search %1 for %2`, runner description with `:q:`, and dual strings for private/incognito windows.
- **Dependencies:** `webshortcutrunner.cpp` and browser-integration behavior.
- **Integration role:** Localizes web search invocation text in launcher workflows.
- **Risks:** Untranslated modern strings; phrase quality matters for provider/query clarity.
- **Study notes:** Keep `%1/%2` ordering correct and preserve technical terms (`DuckDuckGo bang syntax`) consistently.

## FILE: `sources/desktop/plasma-workspace/po/fa/plasmashell.po`
- **Purpose:** Persian localization for core Plasma Shell UI: desktop banners, edit mode, OSD messages, panel actions, startup failures, screen/power/network/touchpad status.
- **Important symbols/config:** Large modern string set across `desktopview.cpp`, `main.cpp`, `osd.cpp`, `panelview.cpp`, `shellcorona.cpp`, etc.; includes many short OSD strings and KUIT confirmation dialogs.
- **Dependencies:** Broad integration with shell runtime, panel management, notifications, and user feedback modules.
- **Integration role:** Central fa localization for shell-level interactions and system overlays.
- **Risks:** Mixed quality: some translations present, many empty; potential inconsistency in release-banner strings and OSD brevity requirements. Placeholder/tag integrity (`%1`, `%2`, `<icode>`, `<filename>`) is high-impact.
- **Study notes:** Prioritize frequently seen OSD and action items; verify short-string fit and consistent technical vocabulary across shell modules.

## FILE: `sources/desktop/plasma-workspace/po/fa/soliduiserver.po`
- **Purpose:** Persian localization for Solid UI server prompt when device/resource access requires a password.
- **Important symbols/config:** Single active prompt string from `soliduiserver.cpp:63` with `%1`.
- **Dependencies:** Solid device access/auth prompt pipeline.
- **Integration role:** Localizes authentication prompt for storage/device access.
- **Risks:** Low volume but sensitive wording; placeholder mishandling would break target identification.
- **Study notes:** Keep wording clear and polite; retain `%1` exactly.

