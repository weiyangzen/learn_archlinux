# Research: sources/desktop/plasma-workspace/components/containmentlayoutmanager/abstractlayoutmanager.cpp

Source group: `group-012494-c2f86749a818`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/CMakeLists.txt`
- **Purpose**: Builds QML module/plugin `org.kde.plasma.private.containmentlayoutmanager` (v1.0) for Plasma containment layout behavior.
- **Important symbols/config**: `ecm_add_qml_module`, `ecm_target_qml_sources`, `target_link_libraries`, `ecm_qt_declare_logging_category`, `ecm_finalize_qml_module`.
- **Dependencies**: Qt Quick/QML, Plasma Core/Plasmoid APIs, `Plasma::PlasmaQuick`; QML files include public and `qml/private`.
- **Integration role**: Declares all C++ types and QML resources exported by this component and logging category `org.kde.plasma.containmentlayoutmanager`.
- **Risks / study notes**: Module URI/version stability matters for QML import compatibility; private QML file suggests internal API surface not intended for external consumers.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/abstractlayoutmanager.cpp`
- **Purpose**: Base runtime logic for placing items and reserving/releasing layout space.
- **Important symbols/config**: `candidateGeometry`, `positionItem`, `positionItemAndAssign`, `assignSpace`, `releaseSpace`, `cellAlignedContainingSize`.
- **Dependencies**: `AppletsLayout`, `ItemContainer`, virtuals implemented by subclasses (`nextAvailableSpace`, `assignSpaceImpl`, `releaseSpaceImpl`).
- **Integration role**: Common algorithm picks best candidate among 4 directional scans, biased by `preferredLayoutDirection`, then emits `layoutNeedsSaving` on space changes.
- **Risks / study notes**: Uses `QMap<int,QRectF>` keyed by score; equal scores overwrite prior entries (tie-loss behavior). Cell-size math assumes non-zero cell dimensions.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/abstractlayoutmanager.h`
- **Purpose**: Interface contract for layout-manager implementations.
- **Important symbols/config**: Required virtuals (`serializeLayout`, `parseLayout`, `resetLayout*`, `restoreItem`, `isRectAvailable`, `nextAvailableSpace`), signal `layoutNeedsSaving`.
- **Dependencies**: `AppletsLayout::PreferredLayoutDirection`, `ItemContainer`.
- **Integration role**: Decouples high-level layout workflow from concrete grid strategy.
- **Risks / study notes**: Comments indicate intended semantics for resize/config restore flows; typo in comments (`gid`, `crid`) only cosmetic.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/appletcontainer.cpp`
- **Purpose**: Specialized `ItemContainer` wrapper around `PlasmaQuick::AppletQuickItem`.
- **Important symbols/config**: `busyIndicatorComponent`, `configurationRequiredComponent`, `connectBusyIndicator`, `connectConfigurationRequired`.
- **Dependencies**: `Plasma::Applet`, `PlasmaQuick::AppletQuickItem`, dynamic QML component creation via `QQmlComponent`.
- **Integration role**: Adds overlay UI when applet is busy or requires configuration, layered with z-values (999 / 998).
- **Risks / study notes**: Overlay items are created when condition first becomes true; removal when condition turns false is not handled here (depends on external behavior/UI design).

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/appletcontainer.h`
- **Purpose**: QML-exposed container type for applets with optional status overlays.
- **Important symbols/config**: QML properties for applet pointer and two overlay components; `componentComplete` override.
- **Dependencies**: Inherits `ItemContainer`, interfaces `QQmlParserStatus`.
- **Integration role**: Entry point type for applet-specific container customization from QML.
- **Risks / study notes**: Uses raw `QQuickItem*` for instantiated overlays while components are `QPointer`; ownership/lifetime is parented but still worth tracing in async teardown paths.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/appletslayout.cpp`
- **Purpose**: Main layout surface managing applet containers, persistence, relayout on size/config/screen changes, and edit-mode interactions.
- **Important symbols/config**: Timers (`m_saveLayoutTimer`, `m_layoutChangeTimer`, `m_pressAndHoldTimer`), `setConfigKey`, `geometryChange`, `componentComplete`, `createContainerForApplet`.
- **Dependencies**: `GridLayoutManager`, Plasma containment/corona, `AppletContainer`, QML callback `acceptsAppletCallback`.
- **Integration role**: Orchestrates lifecycle: load serialized layout, create/manage containers, handle applet add/remove, persist layout after startup, react to resolution/screen changes.
- **Risks / study notes**:  
  - Save deferred during startup by design (performance/race control).  
  - Serialization re-parse after save is a consistency workaround (`FIXME` notes efficiency concern).  
  - Behavior depends on valid containment/corona presence; “applet mode” has guarded no-op branches.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/appletslayout.h`
- **Purpose**: Public QML API for the layout item.
- **Important symbols/config**: Many Q_PROPERTY knobs (config keys, min/default/cell sizes, placeholder, event filter target, edit mode), enums `PreferredLayoutDirection`, `EditModeCondition`, `LayoutChange`.
- **Dependencies**: `Plasma::Containment`, `PlasmaQuick::AppletQuickItem`, `AbstractLayoutManager`, `ItemContainer`.
- **Integration role**: Defines the controllable surface used by QML shell code and subordinate containers.
- **Risks / study notes**: `handleMoveEvent` declared private but not shown in provided cpp chunk; verify implementation presence elsewhere to avoid dead declaration drift.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/configoverlay.cpp`
- **Purpose**: Overlay item controlling config UI visibility and tracking free space around a target container.
- **Important symbols/config**: `setOpen` with delayed hide (600ms timer), `setItemContainer` and live recomputation of four available-space properties.
- **Dependencies**: `ItemContainer`, parent layout geometry.
- **Integration role**: Feeds resize/config controls with edge-space constraints and open/close state.
- **Risks / study notes**: On `setItemContainer`, early return when container/layout missing means `itemContainerChanged` is not emitted in that path; consumers may rely on signal timing.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/configoverlay.h`
- **Purpose**: QML element exposing overlay state and container-relative space metrics.
- **Important symbols/config**: `open`, `itemContainer`, `left/top/right/bottomAvailableSpace`, `touchInteraction`.
- **Dependencies**: `QQuickItem`, `QTimer`, `ItemContainer`.
- **Integration role**: Bridge between C++ interaction logic and QML overlay visuals/handles.
- **Risks / study notes**: `m_oldTouchPoints` exists but is unused in provided cpp, suggesting removed/unfinished touch logic.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/gridlayoutmanager.cpp`
- **Purpose**: Concrete grid-based placement engine implementing all abstract layout operations.
- **Important symbols/config**: `m_grid` cell occupancy map, `m_pointsForItem`, `m_parsedConfig`, `serializeLayout`/`parseLayout`, `nextAvailableSpace`, `assignSpaceImpl`, `adjustToItemSizeHints`.
- **Dependencies**: `AppletsLayout`, `ItemContainer`, cell size from base class.
- **Integration role**: Core algorithm deciding where widgets can go, restoring persisted geometry, and maintaining occupancy consistency during drag/resize/relayout.
- **Risks / study notes**:  
  - String serialization format is ad-hoc (`key:x,y,w,h,rot;`), no escaping for separators in keys.  
  - `cellBasedGeometry` uses rounding; edge snapping could shift occupancy unexpectedly around boundaries.  
  - Multiple connects in `assignSpaceImpl` for `sizeHintsChanged` are balanced by disconnect in `releaseSpaceImpl`, but connection churn is high during movement.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/gridlayoutmanager.h`
- **Purpose**: Declares grid layout manager internals and helper geometry/cell APIs.
- **Important symbols/config**: `Geom` struct, occupancy hashes, direction traversal helpers (`nextCell`, `nextAvailableCell`, `freeSpaceInDirection`).
- **Dependencies**: `AbstractLayoutManager`, `AppletContainer` include (indirectly for type ecosystem).
- **Integration role**: Encapsulates grid mechanics used by `AppletsLayout`.
- **Risks / study notes**: `cellBasedBoundingGeometry` and `nextTakenCell` are declared/defined but not used in shown paths; verify intended future use or stale API.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/itemcontainer.cpp`
- **Purpose**: Generic draggable/resizable/editable container with content/background composition and optional config overlay.
- **Important symbols/config**: edit-mode state machine (`setEditMode`, timers), pointer/hover/mouse event handlers, `contentData` default property handling, async `loadConfigOverlayItem`.
- **Dependencies**: `AppletsLayout`, `ConfigOverlay`, Qt Quick events, dynamic QML loading.
- **Integration role**: Primary interaction unit manipulated by layout manager; mediates user drag/edit actions and exposes size hints via detected `QQuickLayoutAttached`.
- **Risks / study notes**:  
  - Uses string-based SIGNAL/SLOT for layout-attached hints due private Qt type; fragile to property/signal name changes.  
  - Mixed scene/parent coordinate usage is intentional; study carefully before modifying drag math.  
  - `setConfigOverlayVisible` toggles `setVisible` for existing overlay instead of `setOpen`; verify expected hide-delay behavior.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/itemcontainer.h`
- **Purpose**: QML API for a reusable container control with edit/drag behavior and padding/content model.
- **Important symbols/config**: properties for layout/key/edit mode/overlay/padding/content size; signals like `userDrag`, `sizeHintsChanged`.
- **Dependencies**: `AppletsLayout`, `QQuickItem`, `QQmlListProperty`.
- **Integration role**: Base type for both generic items and `AppletContainer`.
- **Risks / study notes**: `Q_ENUMS(EditModeCondition)` is older macro style; modernization to `Q_ENUM` could improve tooling consistency but behavior is currently valid.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/plasmabackground.cpp`
- **Purpose**: Thin wrapper exposing Plasma theme background tuning values.
- **Important symbols/config**: `backgroundContrast`, `backgroundIntensity`, `backgroundSaturation`; relays `Plasma::Theme::themeChanged`.
- **Dependencies**: `Plasma::Theme`.
- **Integration role**: Supplies theme-dependent background parameters to QML consumers via singleton.
- **Risks / study notes**: Read-only pass-through; minimal logic/risk.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/plasmabackground.h`
- **Purpose**: Declares QML singleton `PlasmaBackground`.
- **Important symbols/config**: `QML_SINGLETON`, three read-only Q_PROPERTY values, `themeChanged` notifier.
- **Dependencies**: `QObject`, `Plasma::Theme`, QML registration macros.
- **Integration role**: Centralized theme value source for layout-related visuals.
- **Risks / study notes**: Singleton lifetime and theme object lifetime are coupled to QML engine usage; acceptable for shell context.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/resizehandle.cpp`
- **Purpose**: Resize handle behavior for config overlay, including cursor shape, drag resize, minimum-size enforcement, and blocked-edge feedback.
- **Important symbols/config**: `resizeCorner`, `resizeBlocked`, mouse event handlers, `setResizeBlocked`.
- **Dependencies**: `ConfigOverlay` -> `ItemContainer` -> `AppletsLayout`; uses `layout->isRectAvailable` and cell sizes.
- **Integration role**: Interactive resize endpoint coordinating with grid occupancy (`releaseSpace` before tentative resize, `positionItem` on release).
- **Risks / study notes**: Assumes a valid ancestor `ConfigOverlay`; null checks exist in move/release but press path dereferences `m_configOverlay` before guarding it.

## `sources/desktop/plasma-workspace/components/containmentlayoutmanager/resizehandle.h`
- **Purpose**: QML-exposed handle type with directional corner enum and pressed/blocked state.
- **Important symbols/config**: `Corner` enum, properties `resizeCorner`, `resizeBlocked`, `pressed`.
- **Dependencies**: `QQuickItem`, `ConfigOverlay`.
- **Integration role**: Declarative API used by overlay QML to instantiate drag handles.
- **Risks / study notes**: `Q_ENUMS(Corner)` legacy macro; similar modernization opportunity as above.

