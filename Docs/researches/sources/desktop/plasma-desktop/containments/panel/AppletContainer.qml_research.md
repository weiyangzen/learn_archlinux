# Research: sources/desktop/plasma-desktop/containments/panel/AppletContainer.qml

Source group: `group-011778-bea96f9c52d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `AppletContainer.qml`
- **Purpose**: Lightweight wrapper `Loader` for a panel applet item; centralizes per-applet state used by layout, drag/drop, visibility, and margin logic.
- **Important symbols/config**:
  - Required: `applet`, `index`.
  - State: `temporarySpacer`, `dragging`, `appletIndex`, `inThickArea`, `movingForResize`.
  - Derived flags: `isMarginSeparator` from `Plasmoid.MarginAreasSeparator`; `wantsToFillWidth/Height` from child `Layout`.
  - Visibility rule mirrors panel edit/configuration policy (`HiddenStatus` overridden in config/edit mode).
  - Sizing context: `availWidth`, `availHeight`.
- **Dependencies**: `QtQuick`, `QtQuick.Layouts`, `org.kde.plasma.core`, `org.kde.plasma.plasmoid`.
- **Integration role**: Delegate container instantiated from `main.qml` repeater; manipulated by `LayoutManager.js` and `ConfigOverlay.qml`.
- **Risks**:
  - Heavy reliance on optional chaining into `applet.Plasmoid`; null timing issues can cause transient layout/visibility inconsistencies.
  - `movingForResize` is heuristic and may hide real motion bugs.
- **Study notes**: Track how `index`/`appletIndex` are consumed during model mutations; this container is the contract surface for drag logic.

## `CMakeLists.txt`
- **Purpose**: Build registration for the panel containment applet plugin.
- **Important symbols/config**:
  - `plasma_add_applet(org.kde.panel ...)`.
  - Bundles QML (`AppletContainer.qml`, `ConfigOverlay.qml`, `main.qml`, `LayoutManager.js`) and config schema (`main.xml`).
  - `GENERATE_CONTAINMENT_CLASS` indicates containment plugin class generation.
- **Dependencies**: KDE Plasma CMake macros/tooling.
- **Integration role**: Declares packaging boundary for runtime assets.
- **Risks**: Missing file entries here will silently break runtime features.
- **Study notes**: Use this as authoritative manifest for panel containment source set.

## `ConfigOverlay.qml`
- **Purpose**: Edit-mode interaction layer for selecting applets, drag-reordering, drag-out transfer, and contextual actions popup.
- **Important symbols/config**:
  - Required wiring: `layoutManager`, `appletsModel`, `currentLayout`, `dropArea`, `appletContainerComponent`, orientation flags, sentinel items (`lastSpacer`, `addWidgetsButton`).
  - Drag state: `currentApplet`, `draggedItemIndex`, `startDragOffset`, `dragAndDropping`, `placeHolder`.
  - Core handlers: `onPositionChanged`, `onPressed`, `onReleased`, `onCanceled`, `finishDragOperation()`.
  - DnD export MIME: `"text/x-plasmoidinstanceid"` with containment/app id pair.
  - Tooltip window (`PopupPlasmaWindow`) exposes remove/configure/alternatives and spacer settings (`length`, `expanding`).
- **Dependencies**: Qt Quick/Layouts/Window, KDE DragDrop, PlasmaCore/Plasmoid/Components/Extras, Kirigami.
- **Integration role**: Created/destroyed by `main.qml` on `Plasmoid.userConfiguring`; mutates `appletsModel` and calls `layoutManager.move/save`.
- **Risks**:
  - Complex index mutation sequence during drag (`insert/remove/move`) is fragile to off-by-one and racey UI events.
  - Focus/visibility timer interplay can cause unexpected popup closure.
  - Uses runtime casts (`as AppletContainer`) and parent assumptions.
- **Study notes**: Verify placeholder lifecycle and model index semantics first when debugging reorder bugs.

## `LayoutManager.js`
- **Purpose**: Model/order controller for panel applets: insertion, restore/save ordering, coordinate-to-index mapping, separator-driven margin area state, and move animation prep.
- **Important symbols/config**:
  - Globals injected from QML: `layout`, `root`, `plasmoid`, `marginHighlights`, `appletsModel`.
  - `addApplet(applet, x, y)`: placement policy; special-case icon launcher insertion near panel center.
  - `restore()/save()`: persist `AppletOrder` string in config.
  - `childAtCoordinates()/indexAtCoordinates()`: drop/reorder hit-testing.
  - `updateMargins()`: toggles `inThickArea` across applets by `isMarginSeparator`.
  - `move(applet, end)`: model move + animation seed via `oldX/oldY`.
- **Dependencies**: QML runtime objects (`currentLayout`, `PlasmaCore.Types`, `root.itemFor`, model APIs).
- **Integration role**: Imported by `main.qml`; called from containment events and overlay drag operations.
- **Risks**:
  - Uses numeric `formFactor === 3` in one path (less readable/robust than enum constant).
  - Global mutable module state makes reuse/testing harder.
  - `for..in` over object in `restore()` depends on insertion behavior; ordering edge cases possible.
- **Study notes**: Persistence format is simple semicolon-delimited IDs; mismatches self-heal via `save()` rewrite.

## `Messages.sh`
- **Purpose**: i18n extraction script for this containment.
- **Important symbols/config**:
  - Runs `$XGETTEXT` over `*.js`, `*.qml`, `*.cpp`.
  - Outputs pot: `$podir/plasma_applet_org.kde.panel.pot`.
- **Dependencies**: gettext tooling + KDE translation pipeline env vars.
- **Integration role**: Localization maintenance hook.
- **Risks**: `find` expression is broad; path/layout changes can alter extraction coverage.
- **Study notes**: Keep translatable strings in supported source extensions to be picked up.

## `main.qml`
- **Purpose**: Primary panel containment UI/controller: applet layout, drop handling, edit-mode overlay lifecycle, margin computation, spacer behavior, and accessibility/config affordances.
- **Important symbols/config**:
  - Root `ContainmentItem` with dynamic `Layout.preferred*` and fill behavior based on spacer applets.
  - State: orientation (`isHorizontal`), fixed sizes during DnD, `hasSpacer`, `appletRequestsInhibitDnD`, RTL `reverse`.
  - Functions: `checkLastSpacer()`, `plasmoidLocationString()`.
  - Connections: `Containment.onAppletAdded/Removed`, `Plasmoid.onUserConfiguringChanged`.
  - `DropArea` handles add/reorder drop events; temporary `dndSpacer`.
  - `appletContainerComponent` defines per-applet margins/sizing/animation/margin highlights.
  - `GridLayout + Repeater` over `appletsModel`; `lastSpacer` enforces left/top alignment when no expanding spacer.
  - Edit-mode click surface and empty-panel `addWidgetsButton`.
- **Dependencies**: Qt Quick/Layouts, Plasma core/plasmoid/components, DragDrop, Kirigami, KSvg, local `LayoutManager.js`.
- **Integration role**: Central orchestrator tying together config schema (`AppletOrder`), overlay interactions, and runtime containment APIs.
- **Risks**:
  - Dense binding graph and dynamic object creation can produce subtle binding breakages.
  - Multiple bug-workaround sections (`BUG 454095`) indicate historical fragility in layout bindings.
  - DnD paths must coordinate with overlay drag state and model consistency.
- **Study notes**: Start debugging from `appletsModel` transitions; most behavior is model-driven and reflected through delegate bindings.

## `main.xml`
- **Purpose**: KConfig schema for containment settings.
- **Important symbols/config**:
  - Group `General`, entry `AppletOrder` (`String`), label “encoded order of items”.
- **Dependencies**: KDE KConfigXT schema consumption.
- **Integration role**: Backing store used by `LayoutManager.restore/save`.
- **Risks**: Single-string order encoding is simple but not self-validating.
- **Study notes**: Any migration of ordering logic must keep compatibility with this key.

## `metadata.json`
- **Purpose**: Plasma plugin metadata for the panel containment.
- **Important symbols/config**:
  - Plugin id context: built as `org.kde.panel` (from CMake).
  - `KPlugin` fields: authors, bug URL, translated name, license, website.
  - Behavior flags: `NoDisplay: true`, `X-Plasma-API-Minimum-Version: "6.0"`, `X-Plasma-ContainmentType: "Panel"`.
- **Dependencies**: Plasma plugin loader/metadata parser.
- **Integration role**: Declares containment identity/capabilities to Plasma shell and tooling.
- **Risks**: API minimum/version metadata drift can break loading on mismatched runtimes.
- **Study notes**: `NoDisplay` and containment type confirm this is system-facing infrastructure, not a user-addable widget.

