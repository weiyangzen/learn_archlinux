# Research: sources/desktop/qtbase/src/widgets/doc/snippets/splitterhandle/splitter.cpp

Source group: `group-014815-17fdb040b9db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/doc/snippets/splitterhandle/splitter.cpp`

- **Purpose**
  - Implements a custom `QSplitterHandle` paint routine and a `QSplitter` subclass that installs that custom handle.

- **Important symbols / configuration**
  - `SplitterHandle::SplitterHandle(...)`: initializes `QLinearGradient` color stops (`darkGreen -> white -> darkGreen`).
  - `SplitterHandle::paintEvent(QPaintEvent *event)`: sets gradient direction based on `orientation()`:
    - horizontal splitter: left-to-right gradient across handle mid-height.
    - vertical splitter: top-to-bottom gradient across handle mid-width.
  - `painter.fillRect(event->rect(), QBrush(gradient))`: paints only the invalidated region.
  - `Splitter::createHandle()`: override returning `new SplitterHandle(orientation(), this)`.

- **Dependencies**
  - Qt GUI/Widgets painting stack: `QPainter`, `QBrush`, `QLinearGradient`, `QPaintEvent`.
  - Splitter framework: `QSplitter`, `QSplitterHandle`, `Qt::Orientation`.

- **Integration role**
  - Demonstrates the extension point for splitter visuals: subclass `QSplitter`, override `createHandle()`, and provide a custom `QSplitterHandle` implementation.

- **Risks / caveats**
  - Hardcoded colors reduce theme adaptability/accessibility.
  - No call to base `QSplitterHandle::paintEvent`; this is full custom painting (intentional, but replaces default style behavior).
  - Uses broad include `<QtGui>` in a snippet context (fine for docs, less ideal for strict include hygiene).

- **Study notes**
  - Snippet markers `//! [0]` and `//! [1]` indicate extractable documentation examples.
  - Good minimal pattern for custom widget chrome: geometry-aware gradient setup done per paint.

## FILE: `sources/desktop/qtbase/src/widgets/doc/snippets/splitterhandle/splitter.h`

- **Purpose**
  - Declares two classes used by the snippet:
    - `Splitter`: `QSplitter` subclass that provides custom handles.
    - `SplitterHandle`: `QSplitterHandle` subclass with custom painting state (`QLinearGradient`).

- **Important symbols / configuration**
  - `Splitter::createHandle() override`: key hook for custom handle injection.
  - `SplitterHandle::paintEvent(...) override`: custom render entry point.
  - `QLinearGradient gradient` member stores reusable gradient object.
  - `Splitter` constructor takes `Qt::Orientation` and optional parent.

- **Dependencies**
  - Includes: `<QLinearGradient>`, `<QSplitter>`, `<QSplitterHandle>`.
  - Forward declaration: `class QPaintEvent;` avoids full include in header.

- **Integration role**
  - Defines the API boundary used by the `.cpp` example; designed to be dropped into a widget app to replace default splitter handle visuals.

- **Risks / caveats**
  - No `Q_OBJECT`; acceptable here since no signals/slots/properties are declared.
  - Public API is minimal and tightly tied to Qt Widgets splitter internals.

- **Study notes**
  - Demonstrates clean header hygiene for a small subclassing example (specific includes + forward declaration).
  - `//! [0]` block in header aligns with Qt docs extraction tooling.

