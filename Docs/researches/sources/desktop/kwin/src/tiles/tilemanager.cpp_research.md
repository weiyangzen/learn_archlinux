# Research: sources/desktop/kwin/src/tiles/tilemanager.cpp

Source group: `group-011449-0c44637f6eb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/tiles/customtile.cpp`
- **Purpose:** Implements editable custom tiling tree behavior (split, resize, move floating tiles, remove tiles, neighbor lookup) plus `RootTile` helpers (`pick`, `tileForWindow`, model access).
- **Important symbols/configuration:** `CustomTile::setRelativeGeometry()` is the core constraint solver; clamps to `[0,1]`, enforces `minimumSize`, resizes adjacent siblings via `nextTileAt()`, and propagates child adjustments based on `layoutDirection`.
- **Important symbols/configuration:** `m_geometryLock` prevents recursive geometry feedback loops during multi-tile resize propagation.
- **Important symbols/configuration:** `split()` has two modes: add sibling into parent linear layout, or turn current tile into a layout and create children; floating splits create offset bounded rectangles.
- **Dependencies:** `Tile` base APIs, `TileManager`, `RootTile`/`TileModel` insertion-removal notifications, `Window`, `Output`, Qt edge enums/signals.
- **Integration role:** Bridge between UI/script operations (invokable `split`, `remove`, `moveByPixels`) and persistent model-backed tree updates (`beginInsertTile`, `beginRemoveTile`, `tileRemoved`).
- **Risks:** Geometry coupling logic is complex; edge cases around min-size rejection can silently ignore user resize.
- **Risks:** `nextTileAt()` assumes parent linearized children; floating neighbor search is explicitly TODO.
- **Risks:** `remove()` redistributes geometry and rehomes windows by `pick(center)`; overlapping/floating layouts may produce surprising reassignment.
- **Study notes:** Track call path `resizeByPixels()/resizeFromGravity -> setRelativeGeometry`; this is where most layout behavior and bugs will surface.

## FILE: `sources/desktop/kwin/src/tiles/customtile.h`
- **Purpose:** Declares `CustomTile` and `RootTile`, extending `Tile` with mutable layout direction and custom-tree operations.
- **Important symbols/configuration:** `Q_PROPERTY layoutDirection` enables QML/script access; `layoutModified` signal is used by `TileManager` save debounce.
- **Important symbols/configuration:** `Q_INVOKABLE` APIs (`split`, `remove`, `moveByPixels`, `pick`) are script-facing control points.
- **Dependencies:** `tile.h`, `scripting/tilemodel.h`, forward refs for `Window`, `VirtualDesktop`, `TileManager`.
- **Integration role:** Defines the contract used by manager persistence logic and scripting model exposure (`RootTile::model`).
- **Risks:** Default `m_layoutDirection = Floating` means callers must set direction explicitly for linear layouts.
- **Study notes:** Keep `layoutDirection` semantics aligned with serialization strings in `tilemanager.cpp` (`horizontal`, `vertical`, `floating`).

## FILE: `sources/desktop/kwin/src/tiles/quicktile.cpp`
- **Purpose:** Implements fixed quick-tiling topology (left/right/top/bottom + 4 corners) and synchronized split control.
- **Important symbols/configuration:** Constructor builds 8 child tiles with predefined relative geometries and `QuickTileMode` flags.
- **Important symbols/configuration:** `relayoutToFit()` maps a resized tile back into shared horizontal/vertical split values to keep all quick tiles consistent.
- **Important symbols/configuration:** `setHorizontalSplit()` / `setVerticalSplit()` clamp by `minimumSize` and update all affected tiles.
- **Dependencies:** `Tile`, `TileManager`, `VirtualDesktop`, `QuickTileMode`, `ElectricBorder`.
- **Integration role:** Serves snap/quick-tiling features and lookup by mode/border/window ownership.
- **Risks:** Symmetry assumptions are hardcoded; any new quick mode requires touching multiple switch/update sites.
- **Risks:** `tryReset()` only recenters splits when quadrant tiles are empty and paired half tiles are empty; stale non-default splits can persist in mixed occupancy states.
- **Study notes:** Treat this as a constrained parallel model separate from custom tile tree, coordinated by `TileManager::tileForWindow()` precedence.

## FILE: `sources/desktop/kwin/src/tiles/quicktile.h`
- **Purpose:** Declares `QuickRootTile`, a `Tile` subclass managing fixed quick-tiling regions.
- **Important symbols/configuration:** Public API focuses on lookup (`tileForMode`, `tileForBorder`, `tileForWindow`) and split control (`horizontalSplit`, `verticalSplit` setters/getters).
- **Dependencies:** `tile.h`, `utils/common.h` (borders/modes), Qt object system.
- **Integration role:** Interface used by `TileManager` for quick-tile assignment and ownership checks.
- **Risks:** Raw member pointers rely on child lifecycle owned by QObject parentage; safe in current pattern but easy to misuse if construction changes.
- **Study notes:** Header shows the class is intentionally small; behavior complexity lives in `.cpp` synchronization logic.

## FILE: `sources/desktop/kwin/src/tiles/tile.cpp`
- **Purpose:** Core generic tile implementation: geometry transforms, window management, tree structure operations, and resizing primitives.
- **Important symbols/configuration:** Geometry pipeline: `relativeGeometry` (0..1) -> `absoluteGeometry` (workspace maximize area) -> `windowGeometry` (padding-adjusted).
- **Important symbols/configuration:** Default constraints: `m_minimumSize = QSizeF(0.15, 0.15)`, `m_padding = 4.0`, `m_quickTileMode = None`.
- **Important symbols/configuration:** `manage()` enforces single owner across all outputs and both root types by evacuating window from all tiles before add.
- **Important symbols/configuration:** Destructor performs window evacuation/unmanage, with custom-tile-specific reassignment via `root->pick(center)`.
- **Dependencies:** `Output`, `Workspace`, `VirtualDesktopManager`, `Window`, `TileManager`, Qt signals/containers.
- **Integration role:** Base class for both custom and quick tile systems; central signal source for UI/model updates and window reflow.
- **Risks:** Cross-output evacuation in `manage()` is broad and potentially expensive; correctness depends on consistent `tileManager(output)` availability.
- **Risks:** Geometry rounding in absolute conversions can introduce pixel-level drift on repeated operations.
- **Study notes:** Understand ownership events (`windowAdded/Removed`, `childTilesChanged`, `isLayoutChanged`) before touching scripting/model layers.

## FILE: `sources/desktop/kwin/src/tiles/tile.h`
- **Purpose:** Declares `Tile` API and data model shared by all tiling modes.
- **Important symbols/configuration:** Q_PROPERTIES expose geometry, hierarchy, windows, layout-state, and mutators to QML/scripting.
- **Important symbols/configuration:** `LayoutDirection` enum (`Floating`, `Horizontal`, `Vertical`) is core layout axis abstraction.
- **Important symbols/configuration:** Template `createChildAt<T>()` creates typed children inheriting manager/parent context, sets geometry, inserts at position.
- **Dependencies:** `core/rect.h`, `effect/globals.h` (`QuickTileMode`), virtual desktop types, Qt object system.
- **Integration role:** Contract consumed by `CustomTile`, `QuickRootTile`, `TileManager`, and scripting model layers.
- **Risks:** `createChildAt<T>()` uses `static_cast<T *>(this)` for parent ctor argument; safe only where inheritance expectations hold.
- **Study notes:** Use this header as the authoritative signal/property map when tracing UI-facing behavior.

## FILE: `sources/desktop/kwin/src/tiles/tilemanager.cpp`
- **Purpose:** Orchestrates per-output tiling lifecycle across desktops, including root creation, quick-root creation, persistence load/save, and window-to-tile lookup.
- **Important symbols/configuration:** Debounced persistence via `m_saveTimer` (2s) triggered by `paddingChanged` and `layoutModified`.
- **Important symbols/configuration:** `readSettings()` loads from `KConfig` under `Tiling/<desktop>/<output-uuid>`, with fallback to legacy generated output id.
- **Important symbols/configuration:** Default layout creation when no valid config: horizontal 3-column setup with middle widened.
- **Important symbols/configuration:** JSON codec: `parseTilingJSon()` builds tree from `layoutDirection` + `tiles`; `tileToJSon()` serializes child extents based on parent direction.
- **Dependencies:** `RootTile`, `QuickRootTile`, `VirtualDesktopManager`, `Workspace`, KDE config classes, `QJson*`, `QTimer`.
- **Integration role:** Main glue between runtime tile operations and persisted state, plus desktop-switch signals (`rootTileChanged`, `modelChanged`).
- **Risks:** Parser trusts numeric fields with minimal validation; malformed but syntactically valid values can produce odd geometry.
- **Risks:** `parseTilingJSon()` for array final-adjustment always sets `right` on last child even for vertical layouts (likely intentional via `setRelativeGeometry`, but easy to misread/fragile).
- **Study notes:** Serialization schema is direction-dependent; any schema change must maintain backward compatibility with existing config keys and legacy output-id fallback.

## FILE: `sources/desktop/kwin/src/tiles/tilemanager.h`
- **Purpose:** Declares `TileManager` public API for per-output tiling services and exposes current root/model to QML.
- **Important symbols/configuration:** Dual root systems per desktop: `m_rootTiles` (`RootTile`) and `m_quickRootTiles` (`QuickRootTile`).
- **Important symbols/configuration:** `tearingDown()` flag coordinates safe destruction behavior in `Tile` destructor logic.
- **Dependencies:** `customtile.h`, `quicktile.h`, `tile.h`, `scripting/tilemodel.h`, `utils/common.h`, Qt containers/object macros.
- **Integration role:** Entry point used by workspace/output code for tile lookup, quick-tile access, and window forgetting.
- **Risks:** Raw pointers in desktop hash maps require strict desktop add/remove lifecycle correctness to avoid dangling references.
- **Study notes:** Header makes clear manager owns policy, while geometry semantics remain in `Tile`/`CustomTile`/`QuickRootTile`.

