# Research: sources/desktop/xdg-desktop-portal-kde/src/region-select/RegionSelectOverlay.qml

Source group: `group-017739-8d0713bfaa42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal-kde/src/region-select/FloatingBackground.qml`
- **Purpose**: Reusable visual container for floating overlays/tooltips in region selection UI.
- **Important symbols/config**:
  - `Kirigami.ShadowedRectangle` base.
  - Rounded corners via `radius: Kirigami.Units.mediumSpacing / 2`.
  - Soft shadow (`shadow.color` alpha 0.2, `size: 9`, `yOffset: 2`).
- **Dependencies**: `QtQuick`, `org.kde.kirigami`.
- **Integration role**: Used by higher-level components (`FloatingTextBox`) to keep visual style consistent across instruction/size labels.
- **Risks**:
  - Hardcoded shadow values may not adapt perfectly to all DPI/theme contexts.
- **Study notes**:
  - Pure presentation component; no behavior/state.

### `sources/desktop/xdg-desktop-portal-kde/src/region-select/FloatingTextBox.qml`
- **Purpose**: Reusable padded text box wrapper for overlay labels/instructions.
- **Important symbols/config**:
  - `required property FontMetrics fontMetrics` enforces caller-provided metrics.
  - `padding` from `Kirigami.Units.mediumSpacing * 2`.
  - `verticalPadding` subtracts `fontMetrics.descent` for better optical centering.
  - Embedded `FloatingBackground` with semi-transparent themed fill/border.
- **Dependencies**: `QtQuick`, `Kirigami`, local `FloatingBackground`.
- **Integration role**: Common shell for all textual helper overlays in `RegionSelectOverlay.qml`.
- **Risks**:
  - Tight coupling to font metrics; incorrect/missing font metrics would break sizing/alignment.
  - Alpha-tinted theme colors could reduce contrast depending on theme.
- **Study notes**:
  - Good example of encapsulating style and spacing policy in one reusable QML unit.

### `sources/desktop/xdg-desktop-portal-kde/src/region-select/RegionSelectOverlay.qml`
- **Purpose**: Full-screen interactive selection layer handling mouse drag selection and user instructions.
- **Important symbols/config**:
  - Root `MouseArea` captures left/right buttons, hover, crosshair cursor.
  - Input handlers call `SelectionEditor.dragStart/setMousePosition/dragRelease/dragReset`.
  - Internal `Overlay` component dims non-selected areas using 4 rectangles + top/fullscreen behavior.
  - `selectionRectangle` visualizes current selected region from `SelectionEditor.rect` adjusted by `Screen.virtualX/Y`.
  - Uses `FontMetrics` + hidden `QQC2.Label` to stabilize text layout.
  - Three `FloatingTextBox` usages:
    - Dynamic size (`WxH`) in selection center.
    - Dragging instructions at bottom.
    - Idle instructions in center.
  - Text is localized with `KI18n.i18n/i18nc`.
- **Dependencies**: `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`, `Kirigami`, `org.kde.ki18n`, local `FloatingTextBox`, context object `SelectionEditor`.
- **Integration role**: Main QML surface loaded per screen by C++ `SelectionEditor`; translates UI input into C++ selection state and reflects state back.
- **Risks**:
  - Relies on screen-name-based mapping in backend; any mismatch impacts coordinate correctness.
  - `visible` logic for tooltips can cause edge cases on very small selections.
  - Comment typo (“orcer”) suggests low-risk polish issue but worth cleanup.
- **Study notes**:
  - Multi-screen correctness is handled by backend global coordinates; QML subtracts per-screen virtual offsets for rendering.

### `sources/desktop/xdg-desktop-portal-kde/src/region-select/SelectionEditor.cpp`
- **Purpose**: Backend controller/state manager for region selection, multi-screen overlay window lifecycle, and accept/reject completion.
- **Important symbols/config**:
  - `SelectionEditorPrivate`: holds drag state (`startPosition`, `dragging`, `selectedRegion`) and core drag math.
  - `showViews()`: recreates one fullscreen transparent `QQuickView` per screen, loads `RegionSelectOverlay` from module `org.kde.xdgdesktopportal`.
  - Context export: `SelectionEditor` object exposed to QML root context.
  - Screen/focus signals:
    - Rebuild overlays on screen add/remove/primary change.
    - Reject on focus change to non-overlay window.
  - Drag API (`dragStart`, `setMousePosition`, `dragRelease`, `dragReset`) converts per-screen local coords to global using matching `QScreen::name()`.
  - `eventFilter` handles Escape cancellation via `keyPressEvent`.
  - Emits `finished(DialogResult::Accepted/Rejected)`.
- **Dependencies**: KDE localization (`KLocalizedQmlContext`), Qt GUI/QML/Quick (`QGuiApplication`, `QQmlApplicationEngine`, `QQuickView`, `QScreen`), generated MOC.
- **Integration role**: Bridges portal workflow and QML overlay; authoritative source of selected rectangle and drag lifecycle.
- **Risks**:
  - **Potential crash risk**: screen lookup uses `std::find_if` then dereferences without checking `screenIt != end()`.
  - Manual deletion pattern is mixed (`QObject` parenting + explicit `delete m_engine`; `deleteLater` on views) and should be audited for ownership clarity.
  - `eventFilter` always returns `false`; Escape handling depends on propagation behavior.
  - `rect().toRect()` truncates float precision.
- **Study notes**:
  - `selectedRegion` computation normalizes direction (supports drag any direction via `qMin`/`qAbs`).
  - Acceptance is intentionally gated by `rect().isValid()` to avoid invalid portal stream regions.

### `sources/desktop/xdg-desktop-portal-kde/src/region-select/SelectionEditor.h`
- **Purpose**: Public QObject interface for selection editor state and QML-callable control methods.
- **Important symbols/config**:
  - `Q_PROPERTY`:
    - `rect` (selected region).
    - `isDragging`.
  - `Q_SCRIPTABLE` methods exposed to QML: `dragStart`, `setMousePosition`, `dragRelease`, `dragReset`, `reject`.
  - Signals: `rectChanged`, `isDraggingChanged`, `finished(DialogResult)`, plus `emptyChanged` (declared but not used in provided implementation).
  - Internal helpers: `eventFilter`, `keyPressEvent`, `showViews`, private `accept`.
- **Dependencies**: Qt event/object/Quick headers, local `utils.h` for `DialogResult`.
- **Integration role**: Contract between QML overlay and C++ logic; defines observable state and completion signal for caller workflow.
- **Risks**:
  - `emptyChanged` appears stale/unused, indicating API drift.
  - Includes (`QMouseEvent`, `QQuickItem`) seem unused in this header snippet; minor maintainability noise.
- **Study notes**:
  - Design is event-driven and QML-facing; backend exposes minimal state + imperative drag hooks.

