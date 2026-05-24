# Research: sources/desktop/qtbase/tests/manual/windowmodality/windowmodality.pro

Source group: `group-017397-54a0663ba1ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/windowmodality/CMakeLists.txt`
- Purpose: Defines the CMake build target for the manual `windowmodality` test app in QtBase.
- Important symbols/config:
  - `qt_internal_add_manual_test(windowmodality ...)`
  - `GUI` app type.
  - `SOURCES`: `main.cpp`, `widget.ui`, `dialog.ui`.
  - `LIBRARIES`: `Qt::Gui`, `Qt::Widgets`, `Qt::PrintSupport`.
  - `ENABLE_AUTOGEN_TOOLS uic` to generate `ui_*.h` from `.ui` files.
- Dependencies: Qt Widgets stack plus PrintSupport dialogs.
- Integration role: Hooks this test into Qt’s internal manual-test infrastructure (not an automated unit test).
- Risks: Internal Qt macro (`qt_internal_add_manual_test`) is repo/framework-specific; portability outside Qt’s build system is low.
- Study notes: Compare with `windowmodality.pro` to understand dual build support (CMake + qmake).

## `sources/desktop/qtbase/tests/manual/windowmodality/dialog.ui`
- Purpose: UI definition for `CustomDialog` test window that can spawn dialogs with different modality modes.
- Important symbols/config:
  - Core controls: `useThisAsParentCheckBox`, `createSiblingDialogCheckBox`, `applicationModalUseExecCheckBox`.
  - Action buttons grouped by modality:
    - Modeless: `modeless*Button`
    - Window modal: `windowModal*Button`
    - Application modal: `applicationModal*Button`
  - Built-in connections:
    - `okButton.clicked()` -> `Dialog.accept()`
    - `useThisAsParentCheckBox.toggled(bool)` -> `createSiblingDialogCheckBox.setDisabled(bool)`
- Dependencies: Consumed by `uic`; slot auto-connection relies on matching names in `main.cpp`.
- Integration role: Provides the dialog-side variant of the experiment, including parent/sibling parentage toggles.
- Risks: Behavior depends on naming conventions (`on_<object>_<signal>`); renaming widgets can silently break callbacks.
- Study notes: Track how parent-selection checkboxes map to `CustomDialog::newDialog()` branches.

## `sources/desktop/qtbase/tests/manual/windowmodality/main.cpp`
- Purpose: Implements the manual modality test logic and runtime behavior for both main `Widget` and nested `CustomDialog`.
- Important symbols/config:
  - `enum DialogType`: `CustomDialogType`, `ColorDialogType`, `FileDialogType`, `FontDialogType`, `PageSetupDialogType`, `PrintDialogType`.
  - Classes:
    - `CustomDialog : QDialog, Ui::Dialog`
    - `Widget : QWidget, Ui::Widget`
  - Slot families: `on_<mode><type>Button_clicked()` map UI buttons to `newDialog(...)`.
  - `newDialog(...)` decision points:
    - Parent selection (`this`, sibling parent, or `nullptr`).
    - Static native calls for some application-modal cases:
      - `QColorDialog::getColor`, `QFileDialog::getOpenFileName`, `QFontDialog::getFont`.
    - Instance-based dialogs otherwise.
    - Modality execution style:
      - Application modal + checkbox: `exec()`
      - Window modal: `open()`
      - Modeless: `show()`
  - Lifetime: `dialog->setAttribute(Qt::WA_DeleteOnClose)` for heap-created dialog instances.
  - Visual feedback: `event(QEvent*)` handles `WindowBlocked`/`WindowUnblocked` by palette changes.
- Dependencies: Generated UI headers (`ui_dialog.h`, `ui_widget.h`), Qt Widgets dialogs, PrintSupport dialogs, MOC (`#include "main.moc"`).
- Integration role: Core executable behavior behind both `.ui` forms; manual harness to observe modality and parenting semantics.
- Risks:
  - Manual test only; no assertions/automation.
  - `on_windowButton_clicked()` creates top-level `Widget` via `new` without explicit delete-on-close, so repeated creation may accumulate objects.
  - `exec()` introduces nested event loops; behavior can differ from `open()`/`show()`.
  - Static native dialog APIs bypass `WA_DeleteOnClose` path and reduce inspectable lifecycle hooks.
- Study notes:
  - Compare `Widget::newDialog` and `CustomDialog::newDialog` for parenting differences.
  - Test matrix should include parented vs unparented and exec vs non-exec branches on each platform.

## `sources/desktop/qtbase/tests/manual/windowmodality/widget.ui`
- Purpose: UI definition for the top-level `Widget` test window; includes launching additional top-level windows and dialogs of varying modality.
- Important symbols/config:
  - `windowButton` creates another top-level `Widget`.
  - `useThisAsParentCheckBox` and `applicationModalUseExecCheckBox`.
  - Button sets mirror the slot names in `Widget` (`modeless*`, `windowModal*`, `applicationModal*`).
  - Informational labels clarify expected API path (`open()` for window modal, static API note for native app modal).
- Dependencies: `uic` generation and auto-connected slots in `main.cpp`.
- Integration role: Main entry interaction surface for manual testing before opening nested `CustomDialog`.
- Risks: Same naming-coupling risk as `dialog.ui`; text notes can drift from actual implementation if code changes.
- Study notes: Validate row/label grouping against actual slot behavior to catch UI-code mismatch early.

## `sources/desktop/qtbase/tests/manual/windowmodality/windowmodality.pro`
- Purpose: qmake project definition for the same manual test.
- Important symbols/config:
  - `SOURCES = main.cpp`
  - `FORMS = widget.ui dialog.ui`
  - `QT += widgets printsupport`
- Dependencies: qmake toolchain and Qt modules listed.
- Integration role: Legacy/alternate build path parallel to CMake target.
- Risks: Dual build metadata can diverge over time (module list, files, flags).
- Study notes: When modifying sources/forms/modules, update both this file and `CMakeLists.txt` to avoid build skew.

