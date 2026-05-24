# Research: sources/desktop/qtbase/src/widgets/dialogs/qprogressdialog.cpp

Source group: `group-014754-a46559e02325`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/dialogs/qinputdialog.h`

- **Purpose:** Public API for `QInputDialog`, a `QDialog` subclass for text/int/double input via either instance configuration or static one-shot helpers (`getText`, `getInt`, etc.).
- **Important symbols/configuration:** `InputMode` (`TextInput`, `IntInput`, `DoubleInput`), `InputDialogOption` flags (`NoButtons`, `UseListViewForComboBoxItems`, `UsePlainTextEditForTextInput`), many property-style setters/getters, value-changed/value-selected signals, `open(receiver, member)` async pattern, `done(int)` override.
- **Dependencies:** `QDialog`, `QLineEdit::EchoMode`, `QStringList`, Qt property/meta-object system, private d-pointer (`QInputDialogPrivate`).
- **Integration role:** Standard Qt Widgets dialog surface used by apps and other widgets code for lightweight user input prompts.
- **Risks/notes:** Behavior details (validation, widget swapping, signal timing) are not visible here; must inspect implementation file for runtime semantics. `QDOC_PROPERTY(int doubleValue ...)` appears doc-only and type-mismatched with actual `double` API, worth verifying in generated docs.
- **Study notes:** Next read target is `qinputdialog.cpp` plus private header to understand mode switching and option effects.

---

## `sources/desktop/qtbase/src/widgets/dialogs/qmessagebox.cpp`

- **Purpose:** Full implementation of `QMessageBox`: layouting, button management, modality behavior, native dialog bridge, compatibility APIs, and static convenience dialogs.
- **Important symbols/configuration:**  
  - `QMessageBoxPrivate` owns labels, icon, button box, details widget/button, checkbox, clicked/default/escape tracking, and `QMessageDialogOptions`.  
  - `detectEscapeButton()` rules and `execReturnCode()` mapping (standard buttons vs opaque custom-button codes).  
  - `setOption`/`setOptions` + `Option::DontUseNativeDialog`.  
  - Native helper path (`initHelper`, `helperPrepareShow`, `helperClicked`, `canBeNativeDialog`).  
  - Legacy Qt4/Qt5 compatibility paths (`showOldMessageBox`, old/new button bitmask conversion).
- **Dependencies:** `QDialogButtonBox`, `QLabel`, `QPushButton`, `QCheckBox`, `QStyle`, `QPlatformDialogHelper`/`QPlatformMessageDialogHelper`, optional `QTextEdit`/`QMenu`, clipboard/shortcut/accessibility, OS-specific code (`Q_OS_WIN`, `Q_OS_MACOS`).
- **Integration role:** Central user-notification/question dialog engine in Qt Widgets; also used for framework-level fatal version mismatch path (`qRequireVersion`).
- **Risks/edge cases:**  
  - Native dialogs may ignore custom button mutations unless forced non-native.  
  - Rich text auto-detection can misclassify plain text with XML-like content.  
  - Modal key handling and close/escape behavior depend on inferred escape button.  
  - High complexity from deprecated compatibility code increases maintenance risk.
- **Study notes:** Pay attention to native-vs-nonnative divergence and to `open()` signal auto-disconnect behavior when auditing callback safety.

---

## `sources/desktop/qtbase/src/widgets/dialogs/qmessagebox.h`

- **Purpose:** Public declaration for `QMessageBox` API and enums.
- **Important symbols/configuration:**  
  - `Option` (`DontUseNativeDialog`).  
  - `Icon`, `ButtonRole`, `StandardButton` enums with explicit “keep in sync” constraints.  
  - Property API (`text`, `icon`, `informativeText`, `detailedText`, `options`, etc.), static factories (`information`, `question`, `warning`, `critical`, `about`, `aboutQt`), signal `buttonClicked`.
  - Deprecated int/old-signature overloads guarded by `QT_DEPRECATED_SINCE(6,2)` and Qt 7 compatibility typedef guard.
- **Dependencies:** `QDialog`, `QDialogButtonBox`, `QAbstractButton`, `QCheckBox`, Qt flags/meta-object macros.
- **Integration role:** Stable ABI/API contract consumed by applications; bridges old and modern calling styles.
- **Risks/notes:** Enum synchronization with `QDialogButtonBox`/platform helper is critical; mismatch would break runtime mapping (reinforced by cpp static_asserts).
- **Study notes:** Header is mostly API surface; implementation semantics live in `qmessagebox.cpp`.

---

## `sources/desktop/qtbase/src/widgets/dialogs/qprogressdialog.cpp`

- **Purpose:** Implements `QProgressDialog` with delayed-show heuristics, cancel flow, and customizable child widgets.
- **Important symbols/configuration:**  
  - Timing constants: `defaultShowTime = 4000ms`, `minWaitTime = 50ms`.  
  - `QProgressDialogPrivate` fields: label/bar/cancel, force timer, cancellation state, autoClose/autoReset, progress timing.  
  - `setValue()` heuristic estimates remaining time before showing dialog; modal path calls `QCoreApplication::processEvents()`.  
  - `open(receiver, member)` wires `canceled()` and disconnects on close via `_q_disconnectOnClose`.
- **Dependencies:** `QDialogPrivate`, `QProgressBar`, `QLabel`, `QPushButton`, `QTimer`, `QElapsedTimer`, optional `QShortcut`, style metrics.
- **Integration role:** Standard long-task feedback dialog for both modal loops and modeless background operations in Widgets apps.
- **Risks/edge cases:**  
  - `processEvents()` in modal `setValue()` can cause re-entrancy hazards.  
  - Auto-close/reset interplay can surprise callers when `maximum == value` after range changes.  
  - Ownership transfer APIs (`setLabel`, `setBar`, `setCancelButton`) require heap allocation discipline.
- **Study notes:** If behavior bugs appear, inspect transitions among `shownOnce`, `setValueCalled`, `forceTimer`, and `cancellationFlag`.

---

## `sources/desktop/qtbase/src/widgets/dialogs/qprogressdialog.h`

- **Purpose:** Public API declaration for progress dialog.
- **Important symbols/configuration:** Exposes properties (`minimum`, `maximum`, `value`, `autoReset`, `autoClose`, `minimumDuration`, `labelText`), slots (`setValue`, `cancel`, `reset`, range setters), and `canceled()` signal.
- **Dependencies:** `QDialog`, forward declarations for child widgets and private class.
- **Integration role:** Defines contract for embedding progress UX with optional cancel control and asynchronous `open()`.
- **Risks/notes:** Public slots encourage cross-thread misuse if called incorrectly; callers should ensure GUI-thread invocation.
- **Study notes:** Semantics for delayed visibility and cancellation are implementation-driven (`qprogressdialog.cpp`).

---

## `sources/desktop/qtbase/src/widgets/dialogs/qsidebar.cpp`

- **Purpose:** Internal file-dialog sidebar implementation (`QSidebar`) plus URL-backed model (`QUrlModel`) and delegate.
- **Important symbols/configuration:**  
  - `QUrlModel::Roles` (`UrlRole`, `EnabledRole`).  
  - Drag/drop MIME type `"text/uri-list"` and directory-only acceptance logic.  
  - `setUrl()` refreshes display name/icon and marks invalid paths disabled.  
  - Watches `QFileSystemModel` signals (`dataChanged`, `layoutChanged`, `rowsRemoved`) to keep sidebar entries current.  
  - Context menu and Delete-key removal path for entries.
- **Dependencies:** `QFileSystemModel`, `QStandardItemModel`, `QListView`, `QStyledItemDelegate`, DnD/menu/event APIs, `QFileDialog` translations.
- **Integration role:** Drives bookmark/location list in file dialog UI, synchronizing visible sidebar entries with filesystem state.
- **Risks/edge cases:**  
  - Uses stored `QModelIndex` watchers (not persistent) and compensates via `layoutChanged`; still a delicate area for model reset behavior.  
  - Filters to local `file:` URLs and directories only; other schemes ignored.  
  - Icon scaling logic assumes fallback provider availability.
- **Study notes:** Good candidate for tests around invalid/moved directories, DnD reordering, and model relayout churn.

---

## `sources/desktop/qtbase/src/widgets/dialogs/qsidebar_p.h`

- **Purpose:** Private/internal declarations for sidebar stack (`QSideBarDelegate`, `QUrlModel`, `QSidebar`) used by file dialog implementation.
- **Important symbols/configuration:**  
  - Explicit warning: not public API, may change/remove without notice.  
  - `QT_REQUIRE_CONFIG(filedialog)` gate.  
  - `QUrlModel` API for URL list management, drag/drop, filesystem model binding, and full-path display toggle.  
  - `QSidebar` signal `goToUrl`, URL mutation helpers, and event overrides.
- **Dependencies:** Private widgets global header, item-view/model classes, `QFileSystemModel`.
- **Integration role:** Internal contract between `qsidebar.cpp` and file dialog internals; also exposed as `Q_AUTOTEST_EXPORT` for testing.
- **Risks/notes:** Private header instability is intentional; downstream code should not depend on it.
- **Study notes:** Pair with `qfiledialog` internals to understand how sidebar URL persistence is loaded/saved.

