# Research: sources/desktop/qtbase/tests/manual/gestures/graphicsview/mousepangesturerecognizer.cpp

Source group: `group-017188-a36e477ca992`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/gestures/graphicsview/CMakeLists.txt`
- **Purpose:** Defines the Qt manual test binary `tst_manual_graphicsview` for gesture behavior in `QGraphicsView`.
- **Important config/symbols:** Uses `qt_internal_add_manual_test(...)` with `GUI`, explicit source list, and links `Qt::Gui` + `Qt::Widgets`.
- **Dependencies:** Qt internal CMake API (`qt_internal_add_manual_test`), Widgets/GUI modules.
- **Integration role:** Primary modern build-system entrypoint for this manual test.
- **Risks:** Manual test is not part of automated validation by default; behavior regressions can slip without human execution.
- **Study notes:** Compare this with `graphicsview.pro` to track parity between CMake and qmake-era definitions.

### `sources/desktop/qtbase/tests/manual/gestures/graphicsview/gestures.cpp`
- **Purpose:** Implements custom gesture recognizers, mainly a three-finger slide recognizer.
- **Important symbols/configuration:**  
  - `ThreeFingerSlideGesture::Type` static gesture id.  
  - `ThreeFingerSlideGestureRecognizer::{create,recognize,reset}` state machine.  
  - `RotateGestureRecognizer` stub (returns `Ignore`).
- **Dependencies:** `QGestureRecognizer`, `QTouchEvent`, `QEventPoint`, gesture state transitions (`TriggerGesture`, `FinishGesture`, etc.).
- **Integration role:** Provides a custom gesture type registered in `main.cpp` and consumed by view/item gesture grabs.
- **Risks:**  
  - `gestureFired` is not initialized in `ThreeFingerSlideGesture` constructor; first-use behavior can be undefined until `reset()`.  
  - `RotateGestureRecognizer` is effectively dead/stub code.  
  - Uses Manhattan threshold `>20` hardcoded; device-dependent sensitivity.
- **Study notes:** Focus on event-type branching and `QGestureRecognizer::Result` flags to understand how Qt arbitration accepts/cancels competing recognizers.

### `sources/desktop/qtbase/tests/manual/gestures/graphicsview/gestures.h`
- **Purpose:** Declares custom gesture object and recognizer classes.
- **Important symbols/configuration:**  
  - `class ThreeFingerSlideGesture : QGesture` with static `Type` and mutable `gestureFired`.  
  - `ThreeFingerSlideGestureRecognizer` overrides `create/recognize/reset`.  
  - `RotateGestureRecognizer` declaration includes constructor plus overrides.
- **Dependencies:** Qt gesture framework headers (`QGesture`, `QGestureRecognizer`), `Q_OBJECT` for meta-object support.
- **Integration role:** Shared contract between recognizer implementation and gesture consumers (`main.cpp`, `imageitem.cpp`).
- **Risks:** Declared `RotateGestureRecognizer()` has no visible definition in provided sources; harmless unless instantiated, but a latent linkage trap.
- **Study notes:** This file defines the extensibility seam for adding richer custom gesture payload/state.

### `sources/desktop/qtbase/tests/manual/gestures/graphicsview/graphicsview.pro`
- **Purpose:** Legacy qmake project definition for the same manual test.
- **Important config/symbols:** `QT += widgets`, `TARGET = tst_manual_graphicsview`, explicit `SOURCES`/`HEADERS`.
- **Dependencies:** qmake toolchain, Qt Widgets module.
- **Integration role:** Backward-compatible build path for environments still using qmake.
- **Risks:** CMake/pro divergence risk if one file is updated without the other.
- **Study notes:** Useful for historical context in Qt transition from qmake to CMake.

### `sources/desktop/qtbase/tests/manual/gestures/graphicsview/imageitem.cpp`
- **Purpose:** Implements image-backed `QGraphicsObject` and a gesture-aware subclass.
- **Important symbols/configuration:**  
  - `ImageItem::setImage` scales images to max `400x400` (`Qt::KeepAspectRatio`).  
  - `GestureImageItem` grabs `Qt::PanGesture` and `ThreeFingerSlideGesture::Type`.  
  - `GestureImageItem::event` intercepts `QEvent::Gesture` and logs.
- **Dependencies:** `QGraphicsObject`, `QPainter`, `QPixmap`, custom gesture type from `gestures.h`.
- **Integration role:** Scene items used in tabs to compare item-level gesture handling vs view-level handling.
- **Risks:**  
  - Gesture event handler returns `true` without inspecting/accepting specific gestures, potentially masking nuanced behavior.  
  - Image scaling on load may hide high-resolution edge cases.
- **Study notes:** Good entry point for understanding where gesture delivery lands in item vs viewport event paths.

### `sources/desktop/qtbase/tests/manual/gestures/graphicsview/imageitem.h`
- **Purpose:** Declares base image graphics item and gesture-enabled derived item.
- **Important symbols/configuration:**  
  - `ImageItem` overrides `boundingRect()` and `paint()`.  
  - Keeps `QImage`, `QPixmap`, and an unused `QTransform transform` member.  
  - `GestureImageItem` overrides `event`.
- **Dependencies:** Qt graphics/view classes and paint types.
- **Integration role:** Data/render primitive for all three test tabs.
- **Risks:** Unused `transform` member suggests stale/abandoned behavior and can mislead readers.
- **Study notes:** Compare with implementation to see minimal contract needed for gesture-aware `QGraphicsObject`.

### `sources/desktop/qtbase/tests/manual/gestures/graphicsview/main.cpp`
- **Purpose:** Manual test app entrypoint; sets up three gesture scenarios in tabs and loads images.
- **Important symbols/configuration:**  
  - `GraphicsView::viewportEvent` handles `QPanGesture` by scrolling bars using `delta`.  
  - Tabs: `StandardGestures`, `GlobalViewGestures`, `GraphicsItemGestures`.  
  - Registers recognizers: `MousePanGestureRecognizer`, `ThreeFingerSlideGestureRecognizer`.  
  - `setDirectory(...)` loads all readable images from selected folder and adds per-tab items.
- **Dependencies:** Qt Widgets stack (`QApplication`, `QMainWindow`, `QGraphicsView`, `QTabWidget`, dialogs), image I/O (`QImageReader`), custom recognizers/items.
- **Integration role:** Orchestrator tying recognizers, view/item gesture subscriptions, and UI comparison harness.
- **Risks:**  
  - Recognizers allocated with `new` and registered globally; lifecycle is framework-managed but easy to misuse in copied patterns.  
  - Many gesture paths only log; no assertions, so regression detection is manual/subjective.  
  - Directory load adds every image at `(0,0)`, causing overlap and limited multi-item inspection.
- **Study notes:** The three-tab setup is the key experimental matrix: default item movement, viewport-global gesture handling, and item-grabbed gestures.

### `sources/desktop/qtbase/tests/manual/gestures/graphicsview/mousepangesturerecognizer.cpp`
- **Purpose:** Implements a custom recognizer mapping mouse drags to `QPanGesture`.
- **Important symbols/configuration:**  
  - `create()` returns `QPanGesture`.  
  - Stores transient recognizer state in gesture dynamic properties: `"startPos"` and `"pressed"`.  
  - Emits `TriggerGesture` on press/move, `FinishGesture` on release, with `ConsumeEventHint`.
- **Dependencies:** Mouse/graphics-scene mouse events, `QPanGesture` offsets, `QVariant` dynamic properties.
- **Integration role:** Lets desktop mouse input exercise pan-gesture paths similarly to touch, improving manual testability on non-touch setups.
- **Risks:**  
  - Uses dynamic `QVariant` properties for state, which is flexible but type-fragile and less explicit than dedicated gesture subclass fields.  
  - Press/release matching is simplistic; multi-button or interrupted sequences may produce odd transitions.
- **Study notes:** Useful example of adapting non-touch events into gesture framework semantics.

### `sources/desktop/qtbase/tests/manual/gestures/graphicsview/mousepangesturerecognizer.h`
- **Purpose:** Declares `MousePanGestureRecognizer` interface.
- **Important symbols/configuration:** Public overrides `create`, `recognize`, `reset`; explicit constructor.
- **Dependencies:** `QGestureRecognizer`.
- **Integration role:** Header consumed by `main.cpp` for recognizer registration and by cpp implementation.
- **Risks:** Minimal; straightforward declaration-only file.
- **Study notes:** Pair with cpp to understand Qt recognizer contract shape and required override set.

