# Research: sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/dragdroprobot.pro

Source group: `group-013632-2454b61512de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/CMakeLists.txt)
- Purpose: CMake build/install definition for the `dragdroprobot` Qt Widgets example.
- Important symbols/configuration: `find_package(Qt6 ... Core Gui Widgets)`, `qt_add_executable(...)`, `qt_add_resources(...)` with `/images/head.png`, platform app flags (`WIN32_EXECUTABLE`, `MACOSX_BUNDLE`), deploy script via `qt_generate_deploy_app_script`.
- Dependencies: Qt6 Core/Gui/Widgets, CMake 3.16+, Qt deployment tooling.
- Integration role: Produces runnable example binary and embeds resource used at runtime (`:/images/head.png`).
- Risks: Resource list can drift from `robot.qrc`; deployment script behavior may vary by platform (`NO_UNSUPPORTED_PLATFORM_ERROR` suppresses hard failure).
- Study notes: Compare with `.pro` file for parity and identify any build-system divergence.

## [sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/coloritem.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/coloritem.cpp)
- Purpose: Implements draggable color swatches in the scene, including occasional image drag payload.
- Important symbols/configuration: `ColorItem::paint`, `mouseMoveEvent`, `QDrag`, `QMimeData`, `QApplication::startDragDistance`, random color initialization via `QRandomGenerator`.
- Dependencies: Qt Graphics View events, drag-and-drop API, painter API, resource image `:/images/head.png`.
- Integration role: Drag source for robot parts; emits either `colorData`/text or `imageData` payload consumed by `RobotPart`/`RobotHead`.
- Risks: `static int n` creates shared cross-instance state and nondeterministic behavior; image branch frequency is intentionally random; `QDrag` parent uses `event->widget()` (context-dependent lifetime/ownership assumptions).
- Study notes: MIME contract is central: color path (`hasColor`) and image path (`hasImage`) define interaction behavior.

## [sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/coloritem.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/coloritem.h)
- Purpose: Declares `ColorItem` graphics item API.
- Important symbols/configuration: Overrides `boundingRect`, `paint`, and mouse press/move/release handlers; private `QColor color`.
- Dependencies: `QGraphicsItem` base class and related paint/event types.
- Integration role: Public contract used by `main.cpp` to instantiate scene drag sources.
- Risks: Header does not expose MIME format constants, so behavior is defined implicitly in `.cpp`.
- Study notes: Minimal API surface; behavior understanding requires reading implementation.

## [sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/dragdroprobot.pro](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/dragdroprobot.pro)
- Purpose: qmake project definition for the same example.
- Important symbols/configuration: `QT += widgets`, source/header lists, `RESOURCES += robot.qrc`, install target under Qt examples path.
- Dependencies: qmake toolchain and Qt Widgets module.
- Integration role: Legacy/alternative build path alongside CMake.
- Risks: Dual build systems can diverge (files/resources/install rules not kept in sync).
- Study notes: Useful for migration/comparison work between qmake and CMake-based builds.

## [sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/main.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/main.cpp)
- Purpose: Application entry point; constructs scene, color items, robot, and view.
- Important symbols/configuration: Scene rect `(-200,-200,400,400)`, 10 `ColorItem`s arranged in circle via `sin/cos`, robot transform scale `1.2`, view antialiasing and background brush.
- Dependencies: `QApplication`, `QGraphicsScene`, `QGraphicsView`, local `ColorItem`/`Robot` classes.
- Integration role: Wires all components into the interactive demo.
- Risks: Empty `GraphicsView::resizeEvent` override suppresses base handling; magic numeric constants (`6.28`, positions/scales) reduce readability/tunability.
- Study notes: Good map of runtime composition and default visual setup.

## [sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/robot.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/robot.cpp)
- Purpose: Implements robot parts, drag/drop acceptance, custom painting, and continuous joint animation.
- Important symbols/configuration: `RobotPart` drag handlers (`hasColor`), `RobotHead` image override (`hasImage`, `pixmap`), hierarchical limb assembly in `Robot` ctor, `QParallelAnimationGroup` + multiple `QPropertyAnimation`s with `SineCurve`, `duration=2000`, infinite loop.
- Dependencies: Graphics scene drag events, MIME API, painter primitives, Qt animation framework.
- Integration role: Drop target for `ColorItem` payloads and main animated visual entity in scene.
- Risks: Root `Robot` has empty `boundingRect` and no paint (intentional container behavior but easy to misinterpret); hard-coded head pixmap scale/offset constants are brittle for different image sizes; QVariant conversion from image MIME to `QPixmap` depends on Qt type conversion.
- Study notes: Key architectural pattern is composition of many `QGraphicsObject` children under a non-rendering parent plus property animation.

## [sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/robot.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/robot.h)
- Purpose: Declares robot class hierarchy (`RobotPart`, `RobotHead`, `RobotTorso`, `RobotLimb`, `Robot`).
- Important symbols/configuration: Shared protected state `color` and `dragOver`; drag event overrides in base/head; per-part `boundingRect` and `paint` contracts.
- Dependencies: `QGraphicsObject`/`QGraphicsItem` and drag-drop event types.
- Integration role: Defines extensible structure used by `robot.cpp` and instantiated by `main.cpp`.
- Risks: No explicit semantic comments for MIME expectations or animation ownership, so behavior conventions live in implementation.
- Study notes: Clear inheritance split between shared DnD behavior and part-specific rendering.

## [sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/robot.qrc](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/graphicsview/dragdroprobot/robot.qrc)
- Purpose: Qt resource collection for robot image asset.
- Important symbols/configuration: Resource prefix `/` and file `images/head.png`.
- Dependencies: Qt Resource System (`RCC`) and corresponding runtime lookups.
- Integration role: Enables `:/images/head.png` access used during drag image payload generation.
- Risks: Resource path/name mismatch breaks image-drag branch silently at runtime if not validated.
- Study notes: qmake path uses this directly; CMake path mirrors it via `qt_add_resources`, so synchronization matters.

