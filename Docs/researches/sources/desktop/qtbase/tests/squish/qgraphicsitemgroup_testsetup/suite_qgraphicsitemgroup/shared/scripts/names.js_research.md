# Research: sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/shared/scripts/names.js

Source group: `group-017420-5011aa2c8763`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/shared/scripts/names.js`

**Purpose**
- Squish object map module defining reusable selector objects for the `qgraphicsitemgroup` test suite.
- Encodes how tests locate top-level widgets, controls, `QGraphicsRectItem`s, and nested `QGraphicsItemGroup`s in the AUT.

**Important symbols / configuration**
- Top-level anchors:
  - `widgetWidget` (`Widget` main window)
  - `widgetViewQGraphicsView` (`QGraphicsView` scene host)
  - `widgetGroupBoxQGroupBox`, `widgetGroupBox2QGroupBox` (control panels)
- UI controls by semantic names:
  - Buttons: `group`, `merge`, `dismantle`, `ungroup`
  - Sliders: `rotate`, `scale`, `rotateItem`, `scaleItem`
  - Color radio buttons: `red`, `green`, `yellow`, `blue`
- Graphics scene objects:
  - Multiple `QGraphicsRectItem` entries distinguished mostly by `fillColor` (`#50c850`, `#c85050`, `#c8c814`, `#5050c8`) and container.
  - Group objects: `viewQGraphicsItemGroup`, nested `qGraphicsItemGroup` (`occurrence: 2`), and child `qGraphicsRectItem`.
- Matching style is property-based (`type`, `name`, `container`, `visible`, `movable`, etc.), with chained container relationships to express hierarchy.

**Dependencies**
- Imports `{ RegularExpression, Wildcard }` from `objectmaphelper.js`; not referenced in this file, likely a shared/generated convention for map files.
- Consumed by Squish JS test scripts via exported vars.

**Integration role**
- Shared locator contract for the suite under `shared/scripts`; test cases should reference these exports instead of hardcoding selectors.
- Supports validating grouping/ungrouping behavior in `QGraphicsView` by identifying both scene items and control widgets.

**Risks**
- Selector brittleness:
  - Hard dependency on visual/scene properties (`fillColor`, `lineColor`, `movable`, `visible`) that may change with UI/theme/rendering adjustments.
  - `occurrence: 2` is order-sensitive and fragile if scene composition changes.
- Potential ambiguity where multiple items share many identical properties; matching relies on container and a small set of differentiators.
- Mixed boolean encodings (`1` vs `"yes"/"no"`) could be error-prone across tooling expectations.

**Study notes**
- Treat as generated/maintained object map; update this file first when AUT object names/properties change.
- For failures around grouped graphics items, inspect:
  - Container chain (`widgetViewQGraphicsView` -> `viewQGraphicsItemGroup` -> nested group/item)
  - Property drift (`fillColor`, `occurrence`, `visible`)
- If stabilizing tests, prefer stronger identifiers (e.g., objectName) over appearance/state-derived properties where possible.

