# Research: sources/desktop/qtbase/src/widgets/dialogs/qfilesystemmodel.h

Source group: `group-014753-ae830ca5581b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/dialogs/qfiledialog.cpp`
- **Purpose:** Main implementation of `QFileDialog` (widget and native-backed paths), including state persistence, filtering, navigation/history, selection semantics, and static convenience APIs (`getOpenFileName*`, `getSaveFileName*`, etc.).
- **Important symbols/configuration:** `QFileDialog`, `QFileDialogPrivate`, `QFileDialogArgs`, global `lastVisitedDir`; options (`DontUseNativeDialog`, `ShowDirsOnly`, `ReadOnly`, etc.); modes (`FileMode`, `AcceptMode`, `ViewMode`); platform gates (`Q_OS_UNIX`, `Q_OS_WIN`, `Q_OS_WASM`) and feature gates (`QT_CONFIG(settings|mimetype|proxymodel|fscompleter|menu|messagebox)`).
- **Dependencies:** Qt Widgets UI (`ui_qfiledialog.h`), `QFileSystemModel`, `QPlatformFileDialogHelper`, `QSettings`, `QMimeDatabase`, `QRegularExpression`, `QSidebar`, `QFSCompleter`, platform APIs (`getpwnam_r`, `pathconf`, Windows volume info, WASM local file access).
- **Integration role:** Central file-picker behavior layer bridging app code and platform dialog helpers; emits both local-path and URL signals; maintains UX consistency across native/non-native implementations; handles persistence and migration of dialog state/history.
- **Risks:** Large parser/input surface (paths, URLs, env var expansion, tilde expansion, filters); platform-divergent behavior; state-version compatibility (`saveState/restoreState` v3/v4); async WASM content APIs and size limit; overwrite/delete flows rely on UI confirmation and model validity after event loop re-entry.
- **Study notes:** Focus on `setVisible` native fallback path, `accept()` mode-specific validation, `typedFiles()/addDefaultSuffix*()`, filter application (`setNameFilters`, `useNameFilter`), and persistence (`saveSettings/restoreFromSettings/restoreWidgetState`).

## `sources/desktop/qtbase/src/widgets/dialogs/qfiledialog.h`
- **Purpose:** Public API contract for `QFileDialog`.
- **Important symbols/configuration:** Enums (`ViewMode`, `FileMode`, `AcceptMode`, `DialogLabel`, `Option`), `Q_PROPERTY` surface, signal set for file/url/current/directory/filter changes, static convenience functions including URL-aware and WASM content helpers.
- **Dependencies:** `QDialog`, `QDir`, `QUrl`, optional MIME/proxy features via compile flags.
- **Integration role:** Stable interface consumed by apps; maps directly to private implementation in `qfiledialog.cpp/_p.h`.
- **Risks:** Option semantics depend on call timing (before showing/changing properties); native dialog limitations can surprise API consumers.
- **Study notes:** Track API symmetry pairs (`file` vs `url`) and defaults (`ShowDirsOnly` for existing directory helpers).

## `sources/desktop/qtbase/src/widgets/dialogs/qfiledialog.ui`
- **Purpose:** Widget-layout definition for non-native file dialog.
- **Important symbols/configuration:** `QGridLayout` with `lookInCombo`, navigation toolbuttons, sidebar splitter, stacked list/detail views, filename/type controls, vertical `QDialogButtonBox`; tab order and accessibility labels.
- **Dependencies:** Custom widgets from private headers (`QFileDialogTreeView`, `QFileDialogListView`, `QSidebar`, `QFileDialogLineEdit`, `QFileDialogComboBox`).
- **Integration role:** Consumed by `Ui_QFileDialog::setupUi` in `createWidgets()`, then behavior wired in C++.
- **Risks:** UI-level defaults can drift from runtime option logic; accessibility/localization relies on later retranslation.
- **Study notes:** Map object names to runtime hookups in `createWidgets()` for signal/slot tracing.

## `sources/desktop/qtbase/src/widgets/dialogs/qfiledialog_p.h`
- **Purpose:** Private implementation declarations and inline helper bridge for `QFileDialog`.
- **Important symbols/configuration:** `QFileDialogPrivate`, `QFileDialogArgs`, `HistoryItem`, model/proxy/completer pointers, native-helper inline wrappers (`setDirectory_sys`, `selectedFiles_sys`, filter/name/mime selection), path conversion helpers.
- **Dependencies:** `QDialogPrivate`, `QFileSystemModel` internals, `QPlatformFileDialogHelper`, `QSidebar`, `QFSCompleter`.
- **Integration role:** Defines internal state machine and extension points (`initHelper`, `helperPrepareShow`, `helperDone`) used by the cpp implementation.
- **Risks:** Private API volatility by design; ownership/lifetime complexity across optional features and native/helper fallbacks.
- **Study notes:** Treat this as the index for all internal responsibilities before deep-diving cpp.

## `sources/desktop/qtbase/src/widgets/dialogs/qfilesystemmodel.h`
- **Purpose:** Local header forwarding to `QtGui/QFileSystemModel`.
- **Important symbols/configuration:** No new symbols; include shim only.
- **Dependencies:** `QtGui` module.
- **Integration role:** Compatibility/include convenience inside widgets dialogs area.
- **Risks:** Minimal; mostly include-path indirection.
- **Study notes:** No behavior here; actual logic is in QtGui’s `QFileSystemModel`.

## `sources/desktop/qtbase/src/widgets/dialogs/qfontdialog.cpp`
- **Purpose:** Full implementation of `QFontDialog`, including widget UI, option handling, native helper integration, and static convenience APIs.
- **Important symbols/configuration:** `QFontDialog`, `QFontDialogPrivate`, internal `QFontListView`, `QFontPolishFilter` (auto-enables non-native for subclasses unless explicitly set), option flags (`NoButtons`, font filtering flags), writing-system-driven family/style/size updates.
- **Dependencies:** `QFontDatabase` (+ private parser), `QPlatformFontDialogHelper`, standard widgets/layouts, style hints.
- **Integration role:** Standard dialog module peer to file/input dialogs; emits `currentFontChanged` and `fontSelected`; supports both native and widget implementations.
- **Risks:** Font matching heuristics/fallbacks may vary by platform database; option changes while visible may not fully reconfigure native dialogs.
- **Study notes:** Key flows are `init()`, `updateFamilies/styles/sizes`, `setCurrentFont`, and `done()` signal semantics.

## `sources/desktop/qtbase/src/widgets/dialogs/qfontdialog.h`
- **Purpose:** Public API for font selection dialog.
- **Important symbols/configuration:** `FontDialogOption` enum/flags, `currentFont` property, `selectedFont()`, static `getFont()` overloads, change and completion signals.
- **Dependencies:** `QDialog`, `QFont`.
- **Integration role:** Consumer-facing contract backed by `qfontdialog.cpp` and private helper.
- **Risks:** Native behavior differences for filtering options; signal timing (`current` vs `selected`) can be misused.
- **Study notes:** Distinguish live updates (`currentFontChanged`) from committed selection (`fontSelected`).

## `sources/desktop/qtbase/src/widgets/dialogs/qfontdialog_p.h`
- **Purpose:** Private declarations for `QFontDialog` internals.
- **Important symbols/configuration:** Widget pointers for family/style/size/effects/sample controls; state fields (`family`, `style`, `size`, `writingSystem`, `selectedFont`); native helper hooks.
- **Dependencies:** `QDialogPrivate`, `QPlatformDialogHelper`, `QFontDatabase`.
- **Integration role:** Internal state holder and orchestration API for the cpp implementation.
- **Risks:** Private ABI/API instability; many raw widget pointers require strict init/lifetime ordering.
- **Study notes:** Use as structure map when tracing update and event paths in cpp.

## `sources/desktop/qtbase/src/widgets/dialogs/qfscompleter_p.h`
- **Purpose:** Private `QCompleter` subclass tailored for filesystem path completion.
- **Important symbols/configuration:** `QFSCompleter`, overrides `pathFromIndex` and `splitPath`, stores `proxyModel` and `sourceModel`, Windows case-insensitive setup.
- **Dependencies:** `QCompleter`, `QFileSystemModel`, optional proxy model integration.
- **Integration role:** Used by non-native `QFileDialog` filename edit for context-aware completion and path tokenization.
- **Risks:** Path splitting edge cases (UNC, root, tilde expansion) are platform-sensitive.
- **Study notes:** Read with `QFileDialogPrivate::autoCompleteFileName` and completer wiring in `createWidgets()`.

## `sources/desktop/qtbase/src/widgets/dialogs/qinputdialog.cpp`
- **Purpose:** Implementation of `QInputDialog` supporting text/int/double inputs with dynamic widget switching and convenience statics.
- **Important symbols/configuration:** `QInputDialogPrivate`; specialized `QInputDialogSpinBox`/`QInputDialogDoubleSpinBox` (extra validity signaling); option flags (`NoButtons`, `UseListViewForComboBoxItems`, `UsePlainTextEditForTextInput`); signal-selection logic for `open(receiver, member)`.
- **Dependencies:** Core widgets (`QLineEdit`, `QPlainTextEdit`, `QComboBox`, `QListView`, spin boxes, button box), dialog private layer.
- **Integration role:** Generic scalar/string input dialog in widgets module, complementing file/font dialogs with consistent modal/static helper patterns.
- **Risks:** Runtime widget swapping complexity; acceptance behavior tied to validator state and mode; signal routing by member signature can be surprising if mismatched.
- **Study notes:** Follow `setInputMode`, `chooseRightTextInputWidget`, `done()`, and each static helper (`getText/getInt/getDouble/getItem`) for lifecycle patterns.

