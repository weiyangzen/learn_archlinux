# Research: sources/desktop/qtbase/examples/widgets/gestures/imagegestures/doc/src/imagegestures.qdoc

Source group: `group-013623-4c86da4578b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/widgets/gestures/imagegestures/doc/src/imagegestures.qdoc`

### Purpose
This is the Qt documentation page (`.qdoc`) for the **Image Gestures Example** (`gestures/imagegestures`). It explains how a `QWidget`-based UI enables and handles standard gestures (pan, pinch, swipe), focusing on `ImageWidget` behavior rather than full app structure.

### Important Symbols / Configuration
- QDoc metadata:
  - `\example gestures/imagegestures`
  - `\title Image Gestures Example`
  - `\examplecategory {User Interface Components}`
  - `\ingroup examples-user-input`
  - `\brief ...`
- Referenced classes/functions:
  - `MainWidget`, `ImageWidget`
  - `QWidget::grabGesture()`
  - `QWidget::event()`
  - helper/handlers: `gestureEvent()` (text also says `gestureHandler()`), `panTriggered()`, `pinchTriggered()`, `swipeTriggered()`, `paintEvent()`
- Referenced gesture APIs:
  - `QGestureEvent::gesture()`
  - `QPinchGesture` properties: `scaleFactor()`, `totalScaleFactor()`, `rotationAngle()`, `lastRotationAngle()`, (mentions `totalRotationAngle()` conceptually)

### Dependencies
- Qt Widgets + Qt gesture framework documentation concepts.
- Snippet-linked source files:
  - `gestures/imagegestures/imagewidget.h`
  - `gestures/imagegestures/imagewidget.cpp`
- QDoc toolchain for extracting snippet blocks and generating docs.

### Integration Role
- Acts as explanatory documentation for a runnable example in `qtbase/examples/widgets/gestures/imagegestures`.
- Connects API-level gesture concepts to concrete example code via `\snippet` anchors.
- Serves both as learning material and as validation that code snippets remain consistent with docs.

### Risks / Maintenance Concerns
- Naming inconsistency in prose: `gestureEvent()` vs `gestureHandler()` could confuse readers if only one exists in code.
- Heavy reliance on snippet anchors; if snippet markers change in source files, doc generation/readability degrades.
- Gesture-behavior explanation is stateful; future refactors to scaling/rotation accumulation logic can silently desync prose from implementation.

### Study Notes
- The doc emphasizes a key gesture-state pattern:
  - Zoom: combine persisted pre-gesture scale with in-progress `totalScaleFactor()`.
  - Rotation: apply incremental delta (`rotationAngle - lastRotationAngle`) to persisted rotation.
- It explicitly contrasts alternative accumulation strategies, useful for understanding gesture lifecycle semantics in Qt.
- Good reference for why gesture handling is centralized in overridden `event()` for `QWidget` subclasses.

