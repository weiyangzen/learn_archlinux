# Research: sources/desktop/qtbase/src/printsupport/dialogs/qpagesetupdialog_unix.cpp

Source group: `group-014673-e0ed96246a13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/printsupport/dialogs/qabstractprintdialog.cpp`
- Purpose: Core shared implementation for print-dialog behavior (`QAbstractPrintDialog`) plus common `QPrintDialog` option/range plumbing independent of platform UI.
- Important symbols/config: `setOption/testOption/setOptions`, `setMinMax`, `setFromTo`, `printRange`, `setOptionTabs`, `QAbstractPrintDialogPrivate::setPrinter`; `QT_REQUIRE_CONFIG(printdialog)` implied via headers.
- Dependencies: `QDialog`, `QPrinter`/`QPrinterPrivate`, `QCoreApplication::translate`, platform-specific `QPrintDialog` subclasses relying on this state.
- Integration role: Provides canonical dialog state (options, page limits, owned printer lifecycle) consumed by Unix/macOS/Windows dialog backends.
- Risks: Option default mismatch risk (private ctor enables several options while docs mention disabled-by-default); lambda connection in `done()` timing-sensitive; ownership toggles (`ownsPrinter`) must stay consistent.
- Study notes: `done(Accepted)` intentionally emits `accepted(QPrinter*)` via one-shot connection before `finished()`, and `open(receiver, member)` auto-disconnects on close.

### `sources/desktop/qtbase/src/printsupport/dialogs/qabstractprintdialog.h`
- Purpose: Public API contract for abstract print dialog.
- Important symbols/config: `PrintRange`, `PrintDialogOption`, `PrintDialogOptions` flags, range/page setters/getters, `setOptionTabs`, `printer()`.
- Dependencies: `QDialog`, forward-declared `QPrinter`, Qt metaobject (`Q_ENUM`, `Q_FLAG`).
- Integration role: Base class inherited by `QPrintDialog`; keeps enum compatibility with `QPrinter::PrintRange`.
- Risks: Enum sync requirement with `QPrinter` is manual (“Keep in sync” comment).
- Study notes: Only exposes behavioral knobs; platform behaviors are implemented elsewhere.

### `sources/desktop/qtbase/src/printsupport/dialogs/qabstractprintdialog_p.h`
- Purpose: Private state container for `QAbstractPrintDialog`/`QPrintDialog`.
- Important symbols/config: `printer`, `pd` (`QPrinterPrivate*`), option flags default, `minPage/maxPage`, receiver/member for temporary signal connection, virtual `setTabs`.
- Dependencies: `QDialogPrivate`, `QPointer`, private QtPrintSupport headers.
- Integration role: Shared mutable state used by all print dialog implementations.
- Risks: Private API instability by design; default `options` includes several enabled bits, which can surprise code assuming public-doc defaults.
- Study notes: `setPrinter(nullptr)` creates internal `QPrinter` and flips `ownsPrinter=true`.

### `sources/desktop/qtbase/src/printsupport/dialogs/qpagesetupdialog.cpp`
- Purpose: Cross-platform common pieces for `QPageSetupDialog` (printer ownership, `open`, `done`, warnings for non-native printers).
- Important symbols/config: `QPageSetupDialogPrivate::setPrinter`, `open(receiver, member)`, `done(int)`.
- Dependencies: `QPrinter`, `QDialog`.
- Integration role: Shared behavior around lifecycle and signal hookup; platform-specific UI in `_mac.mm`, `_unix.cpp`, `_win.cpp`.
- Risks: Non-native printer use only warned, not always hard-failed at this layer.
- Study notes: `open()` uses `accepted()` signal and disconnects automatically in `done()`.

### `sources/desktop/qtbase/src/printsupport/dialogs/qpagesetupdialog.h`
- Purpose: Public API for page setup dialog.
- Important symbols/config: constructors with/without printer, `exec`, `setVisible` override on macOS/Windows, `open(receiver, member)`, `done`, `printer()`.
- Dependencies: `QDialog`, `QPrinter`.
- Integration role: Entry point used by apps and `QPrintPreviewDialog` page setup action.
- Risks: Platform divergence (`setVisible` behavior differs).
- Study notes: Guarded by `QT_REQUIRE_CONFIG(printdialog)`.

### `sources/desktop/qtbase/src/printsupport/dialogs/qpagesetupdialog_mac.mm`
- Purpose: macOS native page setup integration via `NSPageLayout`/`NSPrintInfo`.
- Important symbols/config: `QCocoaPageLayoutDelegate`, `QMacPageSetupDialogPrivate::openCocoaPageLayout/closeCocoaPageLayout`, `WA_DontShowOnScreen`, modality coercion.
- Dependencies: AppKit, `QMacPrintEngine`, PM APIs (`PMGetUnadjustedPaperRect`, `PMGetOrientation`), `QPlatformNativeInterface`.
- Integration role: Bridges native panel results back to `QPrinter` properties (`PPK_CustomPaperSize`, orientation) and dialog result.
- Risks: Manual retain/release lifecycle; relies on PM API conversions and assumptions about Cocoa modal behavior.
- Study notes: Non-modal requests are coerced to window/app modal since NS print panels are modal-only.

### `sources/desktop/qtbase/src/printsupport/dialogs/qpagesetupdialog_p.h`
- Purpose: Private declaration for shared `QPageSetupDialog` state.
- Important symbols/config: `printer`, `ownsPrinter`, disconnect bookkeeping (`receiverToDisconnectOnClose`, `memberToDisconnectOnClose`), `setPrinter`.
- Dependencies: `QDialogPrivate`, `QPointer`, `QByteArray`.
- Integration role: Base private class extended by Unix/macOS private subclasses.
- Risks: Private header with no compatibility guarantees.
- Study notes: Centralizes printer ownership policy used by all platform implementations.

### `sources/desktop/qtbase/src/printsupport/dialogs/qpagesetupdialog_unix.cpp`
- Purpose: Unix/CUPS page setup UI and logic (`QPageSetupDialog`, `QPageSetupWidget`, preview rendering).
- Important symbols/config: `QPagePreview`, `QPageSetupWidget::{setPrinter,updateWidget,setupPrinter,pageSizeChanged,hasPpdConflict}`, CUPS pages-per-sheet and PPD option handling.
- Dependencies: Qt Widgets/UI forms, `QPlatformPrinterSupport`, `QPrintDevice`, optional CUPS (`QCUPSSupport`, `ppd_*`), `qpagesetupwidget.ui`.
- Integration role: Implements editable page size/orientation/margins/n-up for Unix print stack; reused inside Unix print-properties dialog.
- Risks: Complex signal choreography (`m_blockSignals`) prone to update loops/regressions; encoding fallback for PPD text; custom size/orientation interactions can be subtle.
- Study notes: Supports server capabilities dynamically (printer-specific page sizes, custom size index, conflict warning icon updates).

### `sources/desktop/qtbase/src/printsupport/dialogs/qpagesetupdialog_unix_p.h`
- Purpose: Private declarations for Unix page setup widget/dialog internals.
- Important symbols/config: `QPageSetupWidget` slots, saved-state fields, CUPS conflict signal `ppdOptionChanged`, `friend class QUnixPrintWidgetPrivate`.
- Dependencies: `QPageLayout`, `QPrinter`, `QPrintDevice`, generated `Ui::QPageSetupWidget`.
- Integration role: Interface between UI form and Unix print dialog/property dialogs.
- Risks: Friend coupling with print dialog internals increases maintenance surface.
- Study notes: Saved-value mechanism enables cancel/revert semantics across embedded usage.

### `sources/desktop/qtbase/src/printsupport/dialogs/qpagesetupdialog_win.cpp`
- Purpose: Windows native page setup dialog integration (`PAGESETUPDLG`).
- Important symbols/config: `exec()`, `PSD_*` flags, DEVMODE copy/restore path, orientation/paper-size extraction, margin unit conversion.
- Dependencies: Win32 printing APIs, `QWin32PrintEngine`, `QPlatformNativeInterface`.
- Integration role: Transfers user choices from native dialog into `QPrinter::pageLayout`.
- Risks: Manual global memory handling (`GlobalAlloc/Lock/Free`), fallback paper-size heuristics when DM_PAPERSIZE unavailable.
- Study notes: Non-native format is rejected early; `setVisible(true)` delegates to `exec()`.

### `sources/desktop/qtbase/src/printsupport/dialogs/qpagesetupwidget.ui`
- Purpose: Designer layout for Unix page setup widget.
- Important symbols/config: controls for units, page size/custom width-height, orientation radios, margins spinboxes, preview area, pages-per-sheet controls.
- Dependencies: Bound in code by `Ui::QPageSetupWidget` and slot connections set in C++.
- Integration role: Presentation layer used by Unix page setup dialog and print properties dialog.
- Risks: Includes hidden controls (`reverse*`, paper source) that depend on compile/runtime flags; accessibility relies on buddy wiring and labels.
- Study notes: Signal/slot auto-connections are minimal here; most behavior wired in C++.

### `sources/desktop/qtbase/src/printsupport/dialogs/qprintdialog.h`
- Purpose: Public API for print dialog.
- Important symbols/config: `options` property, `setOption(s)/testOption`, `accepted(QPrinter*)` signal, platform-gated overrides (`accept`, `setVisible`).
- Dependencies: Inherits `QAbstractPrintDialog`; uses Qt private slots for Unix implementation.
- Integration role: Unified public class with platform-specific backends.
- Risks: Behavior portability limits documented in implementation (especially native dialogs).
- Study notes: `using QDialog::accepted` coexists with overloaded `accepted(QPrinter*)`.

### `sources/desktop/qtbase/src/printsupport/dialogs/qprintdialog.qdoc`
- Purpose: Documentation stub file.
- Important symbols/config: License-only content.
- Dependencies: qdoc build system.
- Integration role: Placeholder; real API docs are embedded mostly in source comments elsewhere.
- Risks: Minimal direct value; docs drift if not maintained in source comments.
- Study notes: No functional code.

### `sources/desktop/qtbase/src/printsupport/dialogs/qprintdialog_mac.mm`
- Purpose: macOS native print panel backend for `QPrintDialog`.
- Important symbols/config: `QPrintDialogPrivate` with `NSPrintInfo/NSPrintPanel`, delegate callback handling destination/range/orientation/page size, `openCocoaPrintPanel`.
- Dependencies: AppKit + PM APIs, `QMacPrintEngine`, `QPlatformPrintDevice`, `QTemporaryDir`, GCD for deferred Preview launch.
- Integration role: Maps Qt dialog options to `NSPrintPanelOptions`, then maps native choices back to `QPrinter`.
- Risks: Complex destination handling (file/preview/printer), manual Obj-C memory management, custom-size unit inference based on locale/rounding heuristics.
- Study notes: For non-native output it synthesizes `NSPrintInfo` from Qt page layout instead of printer engine state.

### `sources/desktop/qtbase/src/printsupport/dialogs/qprintdialog_unix.cpp`
- Purpose: Full Unix print dialog implementation, including top printer-selection pane, lower options pane, and CUPS advanced properties.
- Important symbols/config: `QPrintDialogPrivate`, `QUnixPrintWidgetPrivate`, `QPrintPropertiesDialog`; CUPS page-set/page-range/PPD conflict logic; duplex explicit-mode tracking.
- Dependencies: Multiple UI forms (`qprintwidget`, `qprintsettingsoutput`, `qprintpropertieswidget`), `QPlatformPrinterSupport`, `QPrintDevice`, optional CUPS and optional `QCupsJobWidget`.
- Integration role: Main non-native-dialog print UX on Unix/X11; writes final selections into `QPrinter` and CUPS options.
- Risks: High complexity and feature-flag branching (`cups`, `messagebox`, `filedialog`, etc.); validation paths split across accept/checkFields/properties; PPD conflict states can be easy to regress.
- Study notes: Has careful separation between “widget state update” and “commit to printer” (`updateWidgets` vs `setupPrinter`), plus reversible advanced options state.

### `sources/desktop/qtbase/src/printsupport/dialogs/qprintdialog_win.cpp`
- Purpose: Windows native print dialog backend using `PrintDlgEx`.
- Important symbols/config: `qt_win_setup_PRINTDLGEX`, `qt_win_read_back_PRINTDLGEX`, `QPrintDialogPrivate::openWindowsPrintDialogModally`, `warnIfNotNative`.
- Dependencies: Win32 `PRINTDLGEX`/DEVMODE APIs, `QWin32PrintEngine`, `QPrinterPrivate`.
- Integration role: Encodes Qt options/range flags into native dialog, then decodes result back to `QPrinter` and dialog state.
- Risks: Manual HGLOBAL lifecycle and repeated modal loop for invalid ranges; compatibility with native-only printer output.
- Study notes: Supports Apply vs Print result actions; only returns accepted when actual print action chosen (`PD_RESULT_PRINT`).

### `sources/desktop/qtbase/src/printsupport/dialogs/qprintpreviewdialog.cpp`
- Purpose: Print preview dialog implementation with toolbar/actions/navigation/zoom and links to print/page setup dialogs.
- Important symbols/config: `QPrintPreviewDialogPrivate`, custom `ZoomFactorValidator` and `LineEdit`, actions (`fit`, zoom, nav, orientation, mode), lazy init on first show.
- Dependencies: `QPrintPreviewWidget`, `QPrintDialog`, `QPageSetupDialog`, Qt Widgets actions/toolbars/layouts, print resource icons.
- Integration role: Interactive preview front-end that emits `paintRequested(QPrinter*)` and can execute real print/export workflows.
- Risks: State synchronization across preview/action groups can drift; platform-specific PDF export branch for non-native formats on Win/macOS.
- Study notes: `open(receiver, member)` uses `finished(int)` bridging and manual auto-disconnect in `done()`.

### `sources/desktop/qtbase/src/printsupport/dialogs/qprintpreviewdialog.h`
- Purpose: Public API for preview dialog.
- Important symbols/config: constructors (with/without external printer), `open(receiver, member)`, `printer()`, `paintRequested` signal, private-slot hooks to d-pointer.
- Dependencies: `QDialog`, `QPrinter`.
- Integration role: External entry point for preview workflows.
- Risks: Caller must implement `paintRequested` drawing correctly; otherwise preview/print output empty.
- Study notes: Feature is separately guarded by `QT_REQUIRE_CONFIG(printpreviewdialog)`.

### `sources/desktop/qtbase/src/printsupport/dialogs/qprintpropertieswidget.ui`
- Purpose: UI form for printer properties popup (Page + Advanced tabs).
- Important symbols/config: `QTabWidget` with `pageSetup` custom widget and `cupsPropertiesPage` scroll area; red `conflictsLabel`.
- Dependencies: Custom widget declaration `QPageSetupWidget` from `qpagesetupdialog_unix_p.h`.
- Integration role: Container used by Unix `QPrintPropertiesDialog`.
- Risks: Advanced tab usefulness depends on CUPS/PPD availability; conflict label visibility controlled in code.
- Study notes: Built for dynamic insertion of advanced option controls at runtime.

### `sources/desktop/qtbase/src/printsupport/dialogs/qprintsettingsoutput.ui`
- Purpose: UI form for lower half of Unix print dialog (Copies/Options tabs).
- Important symbols/config: print range radios, from/to spins, CUPS “Pages” line edit, page-set combo, copies/collate/reverse, duplex/color groups.
- Dependencies: Wired by `QPrintDialogPrivate` logic and conditional compile features.
- Integration role: Captures job-level options before commit to `QPrinter`/CUPS.
- Risks: Some controls are always present in UI but conditionally removed/hidden in code, so UI/code drift is possible.
- Study notes: Contains built-in signal connections (`printRange` toggles from/to, `pagesRadioButton` toggles page list edit).

### `sources/desktop/qtbase/src/printsupport/dialogs/qprintwidget.ui`
- Purpose: UI form for upper half of Unix print dialog (printer selection + output file).
- Important symbols/config: printer combo, properties button, location/type labels, preview checkbox (hidden/unused), output filename + browse button.
- Dependencies: Driven by `QUnixPrintWidgetPrivate` (populating printers, PDF pseudo-printer row, browse action).
- Integration role: Selects target printer or PDF output destination and launches properties dialog.
- Risks: PDF pseudo-printer insertion/removal logic depends on option flags and index bookkeeping.
- Study notes: “Preview” checkbox is currently disabled in implementation (feature not supported there).

