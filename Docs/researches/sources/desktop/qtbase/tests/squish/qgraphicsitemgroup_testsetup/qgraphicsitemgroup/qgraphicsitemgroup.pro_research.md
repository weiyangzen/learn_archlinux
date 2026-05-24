# Research: sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/qgraphicsitemgroup/qgraphicsitemgroup.pro

Source group: `group-017418-b678e67bd71d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/qgraphicsitemgroup/CMakeLists.txt`
- **Purpose:** Defines the Squish manual test binary `qgraphicsitemgroup` in Qt’s CMake-based test setup.
- **Important symbols/config:** `qt_internal_add_manual_test`, `GUI`, `SOURCES`, `NO_PCH_SOURCES`, `LIBRARIES`, `ENABLE_AUTOGEN_TOOLS uic`.
- **Dependencies:** `Qt::Gui`, `Qt::Widgets`, and UIC generation for `widget.ui`.
- **Integration role:** Build-system entry for the test app used to exercise `QGraphicsItemGroup` behavior through UI interactions.
- **Risks:** `widget.cpp` is excluded from PCH due to `#undef QT_NO_FOREACH`; future cleanup of legacy `foreach` could remove this special case.
- **Study notes:** Coexists with a `.pro` file, indicating dual build support (modern CMake + legacy qmake).

### `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/qgraphicsitemgroup/customitem.cpp`
- **Purpose:** Implements custom scene/item/group behavior used by the test UI.
- **Important symbols/config:** `CustomScene::selectedCustomGroups`, `CustomScene::selectedCustomItems`, `CustomGroup::paint`, `CustomGroup::boundingRect`, `CustomItem` ctor flags and transform origin.
- **Dependencies:** Qt Graphics View classes (`QGraphicsScene`, `QGraphicsItemGroup`, `QGraphicsRectItem`), painting APIs (`QPainter`, `QStyleOptionGraphicsItem`).
- **Integration role:** Supplies typed selection helpers and visual group rendering (dashed expanded group bounds with selected/non-selected opacity differentiation).
- **Risks:** `boundingRect()` inflation affects hit/selection/paint extents; visual behavior is intentional but can confuse assumptions about exact child geometry.
- **Study notes:** `qgraphicsitem_cast` ensures safe runtime type filtering from mixed `selectedItems()` results.

### `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/qgraphicsitemgroup/customitem.h`
- **Purpose:** Declares `CustomGroup`, `CustomItem`, and `CustomScene`.
- **Important symbols/config:** `CustomGroup : QGraphicsItemGroup` with overridden `paint`/`boundingRect`; `CustomItem : QGraphicsRectItem`; `CustomScene` with `Q_OBJECT` and typed-selection methods.
- **Dependencies:** `QGraphicsItem`, `QGraphicsScene`, `QBrush`; forward use of `QPainter`/`QStyleOptionGraphicsItem` signatures.
- **Integration role:** Public interface consumed by `widget.cpp` to create, group, and query scene objects.
- **Risks:** Virtual overrides use old-style `virtual` without `override`, so signature drift would be less compiler-visible.
- **Study notes:** Destructors are trivial; ownership/lifetime is expected to be handled by Qt parent-item/object relationships and explicit deletes in widget logic.

### `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/qgraphicsitemgroup/main.cpp`
- **Purpose:** Standard Qt Widgets app entrypoint.
- **Important symbols/config:** `QApplication`, `Widget w; w.show(); return a.exec();`.
- **Dependencies:** Qt Widgets runtime/event loop.
- **Integration role:** Boots the manual test UI for Squish interaction.
- **Risks:** None notable; minimal boilerplate.
- **Study notes:** Confirms this test setup is an interactive GUI app, not headless/unit-style.

### `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/qgraphicsitemgroup/qgraphicsitemgroup.pro`
- **Purpose:** qmake project definition for the same test application.
- **Important symbols/config:** `TARGET`, `QT += widgets`, `TEMPLATE = app`, `SOURCES`, `HEADERS`, `FORMS`.
- **Dependencies:** Qt Widgets module and UIC handling via `FORMS`.
- **Integration role:** Legacy/alternate build path matching CMake source set.
- **Risks:** Drift risk between `.pro` and `CMakeLists.txt` if one file is updated without the other.
- **Study notes:** Useful for historical compatibility and cross-validation of intended source inventory.

### `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/qgraphicsitemgroup/widget.cpp`
- **Purpose:** Core interaction logic for selecting, transforming, grouping, ungrouping, dismantling, and merging graphics items/groups.
- **Important symbols/config:** `Widget` ctor scene/UI wiring; `on_group_clicked`, `on_dismantle_clicked`, `on_merge_clicked`, `on_ungroup_clicked`; selection-driven `onSceneSelectionChanged`; `checkedItem`; fade animations (`QGraphicsOpacityEffect`, `QPropertyAnimation`).
- **Dependencies:** UI generated class (`ui_widget.h`), Qt signal/slot system, Graphics View framework, legacy `foreach` macro (`#undef QT_NO_FOREACH`).
- **Integration role:** Behavioral backbone of the manual test; exposes user flows Squish can automate for `QGraphicsItemGroup` semantics.
- **Risks:** Manual deletion patterns (`delete group`, deleting animations explicitly) rely on careful ownership expectations; mixed modern range-for and legacy `foreach` indicates technical debt; `checkedItem()` may return `nullptr` if radio-state assumptions break.
- **Study notes:** Grouping logic has two paths: append items to an already-selected single group, or create a new `CustomGroup` from current selection. UI state enablement is tightly coupled to current selection counts and group counts.

### `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/qgraphicsitemgroup/widget.h`
- **Purpose:** Declares `Widget` class API/state for the manual test UI.
- **Important symbols/config:** Slot methods mapped to UI controls; private helpers `updateUngroupButton`, `checkedItem`; member pointers for scene items, effects, animations, and `previousSelectionCount`.
- **Dependencies:** `customitem.h`, Qt widget/graphics headers, forward declarations (`QGraphicsOpacityEffect`, `QPropertyAnimation`).
- **Integration role:** Contract between generated UI signal wiring and implementation in `widget.cpp`.
- **Risks:** Raw pointer members increase lifetime-safety sensitivity; correctness depends on Qt ownership + destructor discipline.
- **Study notes:** Encodes two control domains: per-selected-item transforms and per-color “checked item” transforms.

### `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/qgraphicsitemgroup/widget.ui`
- **Purpose:** Designer-defined UI layout for item controls, selection controls, and graphics view canvas.
- **Important symbols/config:** `QGroupBox` sections (`Items`, `Selection`), radio buttons in `buttonGroup`, sliders (`rotateItem`, `scaleItem`, `rotate`, `scale`), action buttons (`group`, `merge`, `dismantle`, `ungroup`), `QGraphicsView view`.
- **Dependencies:** Qt Widgets UI XML consumed by UIC.
- **Integration role:** Provides object names that drive auto-connected slot handlers in `widget.cpp` (`on_<object>_<signal>` pattern).
- **Risks:** Logic depends on exact object names and default enabled/checked states; UI rename/regression would silently break slot coupling or behavior assumptions.
- **Study notes:** Initial disabled states mirror controller logic (selection-dependent actions off by default), reinforcing intended test workflow.

