# Research: sources/desktop/plasma-workspace/klipper/org.kde.klipper.desktop

Source group: `group-012620-d9d9bdd0c7b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/klipper/CMakeLists.txt`
- Purpose: Builds and installs the `klipper` shared library and related subcomponents.
- Important symbols/config: `KLIPPER_VERSION_STRING`, `TRANSLATION_DOMAIN`, logging category `org.kde.klipper`, generated `config-klipper.h`, generated `KlipperSettings` from `klippersettings.kcfgc`.
- Dependencies: Qt (`Concurrent/DBus/Sql/Widgets`), KF6 modules, Plasma Wayland/QML libs, `LayerShellQt`, `ZLIB`; optional `XCB` when `HAVE_X11`.
- Integration role: Central build manifest wiring core sources, declarative UI, tests, kconf update scripts, desktop file install.
- Risks/study notes: Platform split (`HAVE_X11`) can hide regressions; broad linkage footprint.

## FILE: `sources/desktop/plasma-workspace/klipper/Messages.sh`
- Purpose: Extracts translatable strings into `klipper.pot`.
- Important symbols/config: Uses `$EXTRACTRC` for `.ui/.kcfg`, `$XGETTEXT` over `.js/.qml/.cpp`.
- Dependencies: KDE translation tooling and shell `find`.
- Integration role: Localization pipeline helper.
- Risks/study notes: Backtick `find` expansion can be brittle with unusual paths.

## FILE: `sources/desktop/plasma-workspace/klipper/actionstreewidget.cpp`
- Purpose: Implements `ActionsTreeWidget` change-tracking behavior for config dialogs.
- Important symbols/config: `m_actionsChanged` sentinel (`-1` default), `m_modified` one-shot guard, `changed()` signal.
- Dependencies: `QTreeWidget`, model signals (`rowsInserted/rowsRemoved`), `itemChanged`.
- Integration role: Makes action-list edits visible to `KConfigDialog` apply logic.
- Risks/study notes: Intentional “toggle int 0/1” hack is subtle and easy to break.

## FILE: `sources/desktop/plasma-workspace/klipper/actionstreewidget.h`
- Purpose: Declares custom tree widget used as a config-notify bridge.
- Important symbols/config: `Q_PROPERTY(int actionsChanged ... USER true)` with non-boolean semantics.
- Dependencies: Qt object/property system.
- Integration role: Supports `KConfigDialogManager` by exposing a writable “changed” property.
- Risks/study notes: Relies on undocumented-feeling behavior of config manager + custom property semantics.

## FILE: `sources/desktop/plasma-workspace/klipper/clipcommandprocess.cpp`
- Purpose: Runs configured action commands and applies stdout to clipboard/history.
- Important symbols/config: Macro map for `%s`, `%u/%U`, `%f/%F`, `%0..%9`; `ClipCommand::output` modes.
- Dependencies: `KProcess`, `KMacroExpander`, `HistoryModel`, `SystemClipboard`, `QMimeData`.
- Integration role: Execution backend for user/custom actions chosen via URLGrabber popup.
- Risks/study notes: Shell command execution is user-config driven; stdout decoded via local 8-bit; stderr ignored.

## FILE: `sources/desktop/plasma-workspace/klipper/clipcommandprocess.h`
- Purpose: Declares `ClipCommandProcess` process wrapper.
- Important symbols/config: Stores model/clipboard singletons and optional original history item for replace behavior.
- Dependencies: `KProcess`, `QProcess`, `std::shared_ptr`.
- Integration role: Slot-based process lifecycle used by `URLGrabber::execute`.
- Risks/study notes: Lifetime/ownership depends on `deleteLater()` in finish slot.

## FILE: `sources/desktop/plasma-workspace/klipper/config-klipper.h.cmake`
- Purpose: Template for generated build-time version macro.
- Important symbols/config: `#define KLIPPER_VERSION_STRING "..."`
- Dependencies: CMake `configure_file`.
- Integration role: Used by runtime save-settings version stamping.
- Risks/study notes: Pure build metadata.

## FILE: `sources/desktop/plasma-workspace/klipper/configdialog.cpp`
- Purpose: Implements configuration UI pages (General, Action Menu, Actions, Shortcuts).
- Important symbols/config: `kcfg_*` object names bind widgets to `KlipperSettings`; `GeneralWidget`, `PopupWidget`, `ActionsWidget`.
- Dependencies: Qt Widgets, `KConfigDialog`, `KShortcutsEditor`, `KWindowConfig`, `URLGrabber`, `ClipAction`.
- Integration role: Main settings editor; applies settings back into `Klipper`, URLGrabber action list, and persistent state.
- Risks/study notes: Complex inter-widget state coupling (sync selection/clipboard vs radio options); change tracking mixes manager-driven and manual paths.

## FILE: `sources/desktop/plasma-workspace/klipper/configdialog.h`
- Purpose: Declares dialog/page classes and their signals/slots.
- Important symbols/config: `ConfigDialog` overrides `hasChanged`, `updateWidgets`, `updateSettings`, `updateWidgetsDefault`.
- Dependencies: `KConfigDialog`, action model types from `urlgrabber.h`.
- Integration role: Public surface for opening/saving Klipper config.
- Risks/study notes: `ActionsWidget` stores raw `ClipAction*` list; ownership discipline is important.

## FILE: `sources/desktop/plasma-workspace/klipper/editactiondialog.cpp`
- Purpose: UI to edit one `ClipAction` and its command list.
- Important symbols/config: Internal `ActionDetailModel` (`Command/Output/Description` columns), `output2text()`.
- Dependencies: Qt MVC widgets, `KWindowConfig`, `KMessageBox`, `EditCommandDialog`.
- Integration role: Invoked from Actions page add/edit flow.
- Risks/study notes: No regex validation here; relies on later runtime matching behavior.

## FILE: `sources/desktop/plasma-workspace/klipper/editactiondialog.h`
- Purpose: Declares `EditActionDialog`.
- Important symbols/config: `setAction(ClipAction*, commandIdxToSelect)` and private `saveAction()`.
- Dependencies: Qt dialog widgets, forward-declared `ActionDetailModel`.
- Integration role: Writes edited fields back into in-memory `ClipAction`.
- Risks/study notes: `m_action` must be set before use; guarded but easy misuse point.

## FILE: `sources/desktop/plasma-workspace/klipper/editcommanddialog.cpp`
- Purpose: UI to edit one `ClipCommand`.
- Important symbols/config: Output mode radios (`IGNORE/REPLACE/ADD`), icon chooser/reset, `%s/%0..%9` usage hint text.
- Dependencies: Qt widgets, `KIconButton`, `KWindowConfig`, `ConfigDialog` hint helper.
- Integration role: Nested editor used by `EditActionDialog`.
- Risks/study notes: Validation only enforces non-empty command/description, not command safety.

## FILE: `sources/desktop/plasma-workspace/klipper/editcommanddialog.h`
- Purpose: Declares `EditCommandDialog`.
- Important symbols/config: `command()` getter returns updated `ClipCommand`.
- Dependencies: `urlgrabber.h` (`ClipCommand`), Qt dialog controls.
- Integration role: Encapsulates per-command edit/confirm flow.
- Risks/study notes: Stores mutable copy of command state until accepted.

## FILE: `sources/desktop/plasma-workspace/klipper/historycycler.cpp`
- Purpose: Implements clipboard history cycling (next/prev) semantics.
- Important symbols/config: `CycleBlocker` static counter, `m_cycleStartUuid` cycle boundary marker.
- Dependencies: `HistoryModel` move helpers and role data.
- Integration role: Used by global shortcuts in `Klipper` to rotate top item.
- Risks/study notes: Logic depends on model ordering invariants and UUID role correctness.

## FILE: `sources/desktop/plasma-workspace/klipper/historycycler.h`
- Purpose: Declares `HistoryCycler` API.
- Important symbols/config: `nextInCycle`, `prevInCycle`, `cycleNext`, `cyclePrev`.
- Dependencies: `HistoryModel`, `HistoryItem`.
- Integration role: Lightweight controller layered over `HistoryModel`.
- Risks/study notes: Stateful behavior (`m_cycleStartUuid`) must reset correctly on top changes.

## FILE: `sources/desktop/plasma-workspace/klipper/historyitem.cpp`
- Purpose: Implements `HistoryItem` type detection and DB-row construction.
- Important symbols/config: Type inference from MIME list (`text/*`, `text/uri-list`, `image/*`/`application/x-qt-image`).
- Dependencies: Qt SQL query/value access.
- Integration role: Immutable history entry object consumed by model/UI/actions.
- Risks/study notes: Type priority (`Url` over `Text` over `Image`) affects downstream UI/action behavior.

## FILE: `sources/desktop/plasma-workspace/klipper/historyitem.h`
- Purpose: Declares clipboard history entry data model.
- Important symbols/config: `HistoryItemType` flags, `uuid()`, `text()`, `create(QSqlQuery)`.
- Dependencies: Qt flags, shared pointers.
- Integration role: Core payload object passed through model, popup, URL actions.
- Risks/study notes: `Unknown` is initial default; callers should handle fallback typing.

## FILE: `sources/desktop/plasma-workspace/klipper/historymodel.cpp`
- Purpose: Main clipboard history model with persistence and clipboard synchronization.
- Important symbols/config: Singleton `self()`, roles (`Uuid/Type/Image/Starred`), SQLite tables `main/aux/version`, WAL mode, `UpdateDatabaseJob`.
- Dependencies: Qt model + SQL + mime/image, KIO delete jobs, `SystemClipboard`, `KlipperSettings`, `KMessageBox`.
- Integration role: Central state engine for Klipper history, persistence, clear/remove/star/move semantics, and top-item clipboard replay.
- Risks/study notes: Frequent per-item SQL lookups (`isItemStarred`/`data`) may scale poorly; mixed prepared and string-composed SQL; `TransactionGuard` destructor always commits even after rollback path; `clearHistory()` currently clears non-starred items (naming can mislead).

## FILE: `sources/desktop/plasma-workspace/klipper/historymodel.h`
- Purpose: Declares `HistoryModel` public API and settings-driven behavior.
- Important symbols/config: `changed(bool isTop)`, `actionInvoked`, insert/remove/move/load/save methods.
- Dependencies: `QAbstractListModel`, `QBindable`, clipboard types.
- Integration role: Shared model for UI, DBus methods, popup, and action execution.
- Risks/study notes: Exposes many mutators; call ordering with clipboard locks is critical.

## FILE: `sources/desktop/plasma-workspace/klipper/klipper.cpp`
- Purpose: Top-level Klipper controller/service.
- Important symbols/config: Registers DBus service/object (`org.kde.klipper`), global actions/shortcuts, notification updates, Wayland/X11 platform hooks.
- Dependencies: `HistoryModel`, `HistoryCycler`, `URLGrabber`, `KlipperPopup`, `SystemClipboard`, KGlobalAccel/KNotification/KWayland/KWindowSystem.
- Integration role: Orchestrates settings, user actions, popup visibility, history updates, and DBus API.
- Risks/study notes: Constructor is side-effect heavy; mixed raw/smart ownership (manual `delete m_myURLGrabber`); platform-specific paths can diverge.

## FILE: `sources/desktop/plasma-workspace/klipper/klipper.h`
- Purpose: Declares core `Klipper` class and DBus-callable slots.
- Important symbols/config: Scriptable clipboard/history methods, `clipboardHistoryUpdated` signal, popup/action slots.
- Dependencies: Qt DBus context, clipboard, URLGrabber types.
- Integration role: Public API boundary for external automation and internal UI wiring.
- Risks/study notes: DBus methods directly mutate clipboard/history; consumers should consider race with active clipboard changes.

## FILE: `sources/desktop/plasma-workspace/klipper/klipper.kcfg`
- Purpose: Defines persistent settings schema for Klipper.
- Important symbols/config: General + Actions groups; history size, sync behavior, image/text selection policy, URL/action popup behavior, dummy `ActionList` change entry.
- Dependencies: KDE `kconfig_compiler` schema format.
- Integration role: Source of generated `KlipperSettings` used throughout UI/model/controller.
- Risks/study notes: Several settings are interdependent (`SyncClipboards`, `IgnoreSelection`, `SelectionTextOnly`, `IgnoreImages`) and enforced in code/UI.

## FILE: `sources/desktop/plasma-workspace/klipper/klipperpopup.cpp`
- Purpose: Popup window implementation for clipboard history UI (QML-backed).
- Important symbols/config: Loads module `org.kde.plasma.private.clipboard` / `KlipperPopup`; dynamic calls (`updateContentSize`, `editClipboardContent`, `showBarcode`).
- Dependencies: `PlasmaQuick::PlasmaWindow`, SharedQmlEngine, KWayland/KX11/KWindowSystem, DBus KWin query.
- Integration role: Visual frontend for selecting/editing/history actions.
- Risks/study notes: Runtime dependence on QML object method names and compositor/platform behavior.

## FILE: `sources/desktop/plasma-workspace/klipper/klipperpopup.h`
- Purpose: Declares popup window class.
- Important symbols/config: `show`, `hide`, `resizePopup`, `setPlasmaShell`.
- Dependencies: PlasmaQuick windowing and shared engine.
- Integration role: Owned by `Klipper` and invoked by shortcuts/actions.
- Risks/study notes: Wayland shell integration pointer (`m_plasmashell`) is optional and stateful.

## FILE: `sources/desktop/plasma-workspace/klipper/klippersettings.kcfgc`
- Purpose: Config-compiler generation directives.
- Important symbols/config: `ClassName=KlipperSettings`, `Singleton=true`, mutators/accessors enabled.
- Dependencies: `kconfig_compiler`.
- Integration role: Generates the `KlipperSettings` API consumed by many files.
- Risks/study notes: Schema/key changes ripple into generated method names and object-name bindings.

## FILE: `sources/desktop/plasma-workspace/klipper/org.kde.klipper.desktop`
- Purpose: Desktop metadata/translations for Klipper identity.
- Important symbols/config: `Icon=klipper`, `NoDisplay=true`, `Exec=/usr/bin/false`, `X-AppStream-Ignore=true`.
- Dependencies: Desktop entry specification.
- Integration role: App identity for docs/notifications/packaging without duplicating software-center listing.
- Risks/study notes: Non-launchable entry is intentional; metadata drift is a maintenance concern.

## FILE: `sources/desktop/plasma-workspace/klipper/systemclipboard.cpp`
- Purpose: Clipboard abstraction/filter around `KSystemClipboard`.
- Important symbols/config: Lock RAII (`Ignore`), X11 round-trip and overflow throttling, pending check timers, `ClipboardUpdateReason`.
- Dependencies: `KSystemClipboard`, Qt mime/clipboard, KIO file jobs, SQL (for history item reconstruction), X11 conditionals.
- Integration role: Emits validated clipboard events to `HistoryModel`; applies clipboard/selection writes safely.
- Risks/study notes: X11 heuristics (`blockFetchingNewData`) are complex/timing-sensitive; asynchronous DB-to-mime job can delay set operations.

## FILE: `sources/desktop/plasma-workspace/klipper/systemclipboard.h`
- Purpose: Declares `SystemClipboard` API and lock helper.
- Important symbols/config: `SelectionMode` bit flags (intentionally not boolean-compatible), `newClipData/ignored/receivedEmptyClipboard`.
- Dependencies: Qt clipboard/timers, `KSystemClipboard`.
- Integration role: Shared singleton for all clipboard IO paths.
- Risks/study notes: Correct lock-level use is essential to avoid re-entrant loops.

## FILE: `sources/desktop/plasma-workspace/klipper/updateclipboardjob.cpp`
- Purpose: Persists new clipboard entries into DB + data files.
- Important symbols/config: `updateClipboard()` MIME filtering/hash packing; async `mkdir` + `storedPut`; `main`/`aux` inserts.
- Dependencies: Qt SQL/mime/image/hash, KIO jobs.
- Integration role: Write path called from `HistoryModel::insert`.
- Risks/study notes: Partial failure handling is limited; accepted MIME formats are intentionally constrained (and payloads >20MB skipped).

## FILE: `sources/desktop/plasma-workspace/klipper/updateclipboardjob.h`
- Purpose: Declares persistence composite job and MIME constants.
- Important symbols/config: `s_imageFormat`, `s_plainTextPrefix`, `s_plainUtf8Text`, `MimeData` struct.
- Dependencies: `KCompositeJob`, Qt SQL/mime types.
- Integration role: Shared constants/contract used by history and clipboard layers.
- Risks/study notes: Constants must stay consistent with read-side logic (`HistoryModel`/`SystemClipboard`).

## FILE: `sources/desktop/plasma-workspace/klipper/urlgrabber.cpp`
- Purpose: Matches clipboard content to actions and executes selected command/app.
- Important symbols/config: `matchingActions`, `matchingMimeActions`, popup timeout timer, command mapper by UUID, `ClipAction`/`ClipCommand` persistence.
- Dependencies: Regex, MIME database, KApplicationTrader, KIO app launch/job UI, `ClipCommandProcess`, `KlipperSettings`.
- Integration role: Action automation layer between history updates and user-invoked operations.
- Risks/study notes: User-defined shell commands run directly; menu lifecycle and auto-timeout behavior can be edge-casey across platforms.

## FILE: `sources/desktop/plasma-workspace/klipper/urlgrabber.h`
- Purpose: Declares URL/action matching engine and action/command data structures.
- Important symbols/config: `ClipCommand::Output`, `ClipAction` regex/captured text/automatic flag, `ActionList` alias.
- Dependencies: Qt containers, `KSharedConfig`, `HistoryItem`.
- Integration role: Shared model used by config UI, runtime matching, and serialization.
- Risks/study notes: `ActionList` uses raw pointers; ownership is manual.

## FILE: `sources/desktop/plasma-workspace/klipper/utils.cpp`
- Purpose: Implements whitespace-simplifying truncation helper.
- Important symbols/config: `Utils::simplifiedText(text, maxLength)`.
- Dependencies: `QString/QChar`.
- Integration role: Utility for concise display text rendering.
- Risks/study notes: Truncates by UTF-16 code-unit length, not grapheme cluster.

## FILE: `sources/desktop/plasma-workspace/klipper/utils.h`
- Purpose: Declares `Utils` helper class.
- Important symbols/config: Exported static `simplifiedText`.
- Dependencies: `QString`, `klipper_export.h`.
- Integration role: Small shared utility surface.
- Risks/study notes: Minimal; behavior expectations should align with UI truncation needs.

