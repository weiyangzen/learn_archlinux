# Research: sources/desktop/qtbase/src/printsupport/widgets/qprintpreviewwidget.cpp

Source group: `group-014684-7eaebc573f04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/printsupport/widgets/qcupsjobwidget.cpp`
- **Purpose**: Implements `QCupsJobWidget`, an internal Qt PrintSupport widget that exposes CUPS-specific job options (hold/schedule, billing, priority, banner pages) for print dialogs.
- **Important symbols/configuration**:
  - `setupPrinter()` writes UI state into `QPrinter` via `QCUPSSupport::setJobHold/setJobBilling/setJobPriority/setBannerPages`.
  - Init methods (`initJobHold/initJobBilling/initJobPriority/initBannerPages`) read defaults from `QPrintDevice` properties such as `PDPK_CupsJobHoldUntil`, `PDPK_CupsJobBilling`, `PDPK_CupsJobPriority`, `PDPK_CupsJobSheets`.
  - `updateSavedValues()` + `revertToSavedValues()` implement dialog cancel/revert semantics.
  - `toggleJobHoldTime()` enables/disables time editor only for `SpecificTime`.
- **Dependencies**:
  - UI generated from `ui_qcupsjobwidget.h`.
  - `QCUPSSupport` enums/parsers/setters from private CUPS support (`qcups_p.h`).
  - `QPrintDevice` private property channel for printer capability/default retrieval.
- **Integration role**:
  - Bridge layer between Qt widgets and CUPS option encoding on `QPrinter`.
  - Works as an extension panel inside print dialog flow, then commits into print engine state through `setupPrinter()`.
- **Risks/edge cases**:
  - If combo `findData()` fails, `setCurrentIndex(-1)` is possible; behavior depends on Qt combo handling.
  - `SpecificTime` with null `QTime` is coerced to `NoHold`, which may silently override unexpected backend values.
  - Property parse failures fall back to defaults (priority -> `50`), potentially masking misconfiguration.
- **Study notes**:
  - Saved-state handling suggests dialog lifecycle dependency (apply vs cancel).
  - Parsing helpers (`parseJobHoldUntil`, `parseJobSheets`) are key for backend string<->enum mapping correctness.

### FILE: `sources/desktop/qtbase/src/printsupport/widgets/qcupsjobwidget.ui`
- **Purpose**: Designer UI definition for `QCupsJobWidget`.
- **Important symbols/configuration**:
  - Two groups: `jobControlGroupBox` and `bannerPagesGroupBox`.
  - Controls: `jobHoldComboBox`, `jobHoldTimeEdit`, `jobBillingLineEdit`, `jobPrioritySpinBox` (max 100, default 50), `startBannerPageCombo`, `endBannerPageCombo`.
  - Label buddies are set for keyboard/accessibility navigation.
- **Dependencies**:
  - Consumed by `uic` to generate `ui_qcupsjobwidget.h`.
  - Runtime values/options are populated in C++ (not statically in UI XML).
- **Integration role**:
  - Structural/layout contract for the C++ logic in `qcupsjobwidget.cpp`.
- **Risks/edge cases**:
  - Text typo-like label `"Scheduled &printing:"` appears unusual.
  - Geometry is fixed in XML, but layout managers mostly mitigate resizing concerns.
- **Study notes**:
  - Business logic is intentionally absent here; all option population/validation happens in C++.

### FILE: `sources/desktop/qtbase/src/printsupport/widgets/qcupsjobwidget_p.h`
- **Purpose**: Private header for internal `QCupsJobWidget` implementation (explicitly non-public API).
- **Important symbols/configuration**:
  - `QT_REQUIRE_CONFIG(cupsjobwidget)` compile-time feature gating.
  - Declares setters/getters/init methods for all CUPS options.
  - Stores saved state in:
    - `QCUPSSupport::JobHoldUntilWithTime m_savedJobHoldWithTime`
    - `QString m_savedJobBilling`
    - `int m_savedPriority`
    - `QCUPSSupport::JobSheets m_savedJobSheets`
  - `Q_DISABLE_COPY_MOVE(QCupsJobWidget)` prevents accidental copy/move.
- **Dependencies**:
  - Private Qt headers: `qtprintsupportglobal_p.h`, `qcups_p.h`, generated `ui_qcupsjobwidget.h`.
  - Forward-declared `QPrinter`, `QPrintDevice`, `QTime`, `QString`.
- **Integration role**:
  - Defines the internal contract used by print dialog internals; not for external app developers.
- **Risks/edge cases**:
  - Private header volatility: downstream code must not depend on it.
  - Relies on CUPS private enums/types; feature unavailability disables class via config gate.
- **Study notes**:
  - Security/maintenance posture is “internal-only”; API stability is intentionally not guaranteed.

### FILE: `sources/desktop/qtbase/src/printsupport/widgets/qprintpreviewwidget.cpp`
- **Purpose**: Full implementation of `QPrintPreviewWidget`, including scene/page rendering, pagination layout, zoom/fit behavior, and preview generation lifecycle.
- **Important symbols/configuration**:
  - `QtPrivate::PageItem` (`QGraphicsItem`) paints page content with paper/shadow/margin washout effects from `QPicture`.
  - `QtPrivate::GraphicsView` emits `resized()` and blocks vertical scrollbar signals during resize (`QTBUG-14517` guard).
  - `QPrintPreviewWidgetPrivate` state:
    - view: `viewMode`, `zoomMode`, `zoomFactor`, `fitting`
    - content: `pictures`, `pages`, `curPage`, `scene`, `graphicsView`
    - lifecycle: `initialized`, printer ownership flags
  - Core methods: `_q_fit`, `_q_updateCurrentPage`, `calcCurrentPage`, `populateScene`, `layoutPages`, `generatePreview`, `setCurrentPage`, `setZoomFactor`.
  - Uses `QPrinterPrivate::previewMode()` / `setPreviewMode()` / `previewPages()` to avoid recursive “previewing a preview”.
- **Dependencies**:
  - Public `QPrinter`, private `qprinter_p.h`.
  - Graphics stack: `QGraphicsView/QGraphicsScene/QGraphicsItem`, scrollbars, transforms.
  - Emits public signals `paintRequested(QPrinter*)` and `previewChanged()`.
- **Integration role**:
  - Central rendering engine for print preview UI; `QPrintPreviewDialog` can wrap this widget.
  - Consumer code supplies paint logic by connecting to `paintRequested` and drawing on the provided printer.
- **Risks/edge cases**:
  - `PageItem` casts use `static_cast<PageItem*>` on scene items; assumes scene contains only `PageItem` entries.
  - Uses `QPicture` replay; heavy/complex page drawings can increase memory/CPU.
  - Fit/page tracking logic is mode-sensitive and can produce subtle navigation behavior in mixed zoom/view modes.
  - `print()` emits `paintRequested` directly; comment indicates potential unoptimized path (doesn’t reuse generated preview pages).
- **Study notes**:
  - DPI conversion in zoom (`printer logicalDpiY` vs widget logical DPI) is critical for “paper-size-like” scaling semantics.
  - `setVisible()` triggers lazy first `updatePreview()` via `initialized` flag.

### FILE: `sources/desktop/qtbase/src/printsupport/widgets/qprintpreviewwidget.h`
- **Purpose**: Public API declaration for `QPrintPreviewWidget`.
- **Important symbols/configuration**:
  - `QT_REQUIRE_CONFIG(printpreviewwidget)` feature gate.
  - Enums:
    - `ViewMode`: `SinglePageView`, `FacingPagesView`, `AllPagesView`
    - `ZoomMode`: `CustomZoom`, `FitToWidth`, `FitInView`
  - Key API:
    - State accessors: `zoomFactor`, `orientation`, `viewMode`, `zoomMode`, `currentPage`, `pageCount`
    - Slots for printing, zoom, orientation/view switching, page navigation, and `updatePreview()`
    - Signals: `paintRequested`, `previewChanged`
  - Private slots wired through `Q_PRIVATE_SLOT` to d-pointer internals.
- **Dependencies**:
  - Exported from Qt PrintSupport (`Q_PRINTSUPPORT_EXPORT`), depends on `QWidget` + `QPrinter`.
- **Integration role**:
  - Public extension point for embedding print preview into custom UIs instead of only using `QPrintPreviewDialog`.
- **Risks/edge cases**:
  - Requires consumer to implement correct painting on `paintRequested`; otherwise preview remains blank.
  - Behavior depends on printer/page-layout state supplied externally.
- **Study notes**:
  - Clear separation of public API and private mechanics via d-pointer makes ABI/API stability manageable while keeping rendering internals flexible.

