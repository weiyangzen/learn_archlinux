# Research: sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/images/house.png

Source group: `group-013617-c299d0869809`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/images/boat.png`

- **Purpose**
  - Seed icon image for the draggable-icons demo; instantiated as the initial `QLabel` pixmap in `DragWidget::DragWidget` via `QPixmap(":/images/boat.png")`.
- **Important symbols/config**
  - Runtime load path: `:/images/boat.png` (in [`dragwidget.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/dragwidget.cpp)).
  - Build/resource registration:
    - qmake: [`draggableicons.qrc`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/draggableicons.qrc)
    - CMake: `set(draggableicons_resource_files ...)` + `qt_add_resources(...)` in [`CMakeLists.txt`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/CMakeLists.txt).
- **Dependencies**
  - Qt resource system (RCC) and Qt image plugin support for PNG decoding (`QPixmap` load).
- **Integration role**
  - One of three canonical starter assets; once loaded, its pixmap is serialized into DnD MIME payload (`application/x-dnditemdata`) and reused during drag/drop.
- **Risks**
  - Path/prefix mismatch between code (`:/images/...`) and resource declarations breaks startup visuals silently (null pixmap label).
  - Binary asset replacement with incompatible dimensions may affect visual spacing/hit expectations in fixed initial positions.
- **Study notes**
  - File metadata: PNG, `75x54`, RGB, non-interlaced; same dimensions as sibling icons, suggesting intentional layout consistency.

---

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/images/car.png`

- **Purpose**
  - Second starter draggable icon; loaded in constructor as `QPixmap(":/images/car.png")`.
- **Important symbols/config**
  - Referenced in:
    - [`dragwidget.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/dragwidget.cpp) constructor setup.
    - [`draggableicons.qrc`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/draggableicons.qrc) `<file>images/car.png</file>`.
    - [`CMakeLists.txt`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/CMakeLists.txt) resource file list.
- **Dependencies**
  - Same as other icons: Qt RCC embedding and PNG decode path through `QPixmap`.
- **Integration role**
  - Participates in demonstrating intra-widget move and inter-widget copy semantics; asset content itself is not logic-bearing but is the visible payload.
- **Risks**
  - If removed from either qmake or CMake resource path, one build system may work while the other regresses (split-build inconsistency).
  - No explicit runtime validation/logging on pixmap load failure in example code.
- **Study notes**
  - `75x54` RGB PNG; size parity with other icons reduces per-icon behavior variance during drag hotspot calculations.

---

### FILE: `sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/images/house.png`

- **Purpose**
  - Third starter draggable icon; loaded with `QPixmap(":/images/house.png")` for initial scene population.
- **Important symbols/config**
  - Explicitly listed in both resource manifests and CMake resource list, then consumed in widget constructor:
    - [`dragwidget.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/dragwidget.cpp)
    - [`draggableicons.qrc`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/draggableicons.qrc)
    - [`CMakeLists.txt`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/draganddrop/draggableicons/CMakeLists.txt)
- **Dependencies**
  - Qt Widgets example runtime; Qt GUI image handling for PNG.
- **Integration role**
  - Completes the small icon set used to visualize DnD behavior; demonstrates that arbitrary pixmaps can be packed/unpacked through the custom MIME format.
- **Risks**
  - Asset corruption or unsupported encoding would manifest as empty `QLabel` content but not fail compilation.
  - Any rename requires synchronized updates across code + qrc + CMake resource list.
- **Study notes**
  - `75x54` RGB PNG, non-interlaced; uniform geometry across `boat/car/house` is likely deliberate for stable demo presentation and drag feel.

