# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/js/svg-overlay-manager.js

Source group: `group-023749-d476d17d5ec2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/js/gstdots.js`
- **Purpose:** Main page controller for pipeline list lifecycle: WebSocket sync (`NewDot`/`DotRemoved`), lazy preview rendering, fuzzy search/sort, overlay open/close, URL state (`?pipeline=`), and snapshot trigger.
- **Important symbols/configuration:** `ws`, `pendingObservers`, `OBSERVER_DEBOUNCE_MS=300`, `createOverlayElement()`, `createNewDotDiv()`, `updateFromUrl()`, `connectWs()`, `updateSearch()`, `removePipelineOverlay()`, `dumpPipelines()`.
- **Dependencies:** Browser APIs (`WebSocket`, `IntersectionObserver`, `history.pushState`), `d3-graphviz` for preview rendering, global `Fuse`, global `SvgOverlayManager`.
- **Integration role:** Entry point that bridges backend stream of DOT metadata to DOM cards and launches the full interactive viewer overlay.
- **Risks:** `ws.onclose` calls `ws.close()` inside close handler (redundant/reconnect edge behavior); `updateFromUrl(noHistoryUpdate)` ignores its parameter; repeated overlay sessions rely on manager cleanup correctness; IDs include path-like chars from DOT names (works with `getElementById` but can complicate CSS/query usage).
- **Study notes:** Start tracing from `connectWs()`; then follow `createNewDotDiv()` lazy preview path; finally overlay path `div.onclick -> createOverlayElement() -> SvgOverlayManager.init()`.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/js/pipeline-navigation.js`
- **Purpose:** Detects `pipeline-dot=...dot` text in SVG and turns it into navigable links to other pipeline views.
- **Important symbols/configuration:** `PipelineNavigationManager`, `isPipelineDotReference()`, `extractPipelineDotFilename()`, `makePipelineDotClickable()`, `navigateToPipeline()`.
- **Dependencies:** DOM event handling, optional `tooltipManager` contract (`isInteractive()`, `hideTooltip()`).
- **Integration role:** Used by overlay processing to enable cross-pipeline jumps directly from rendered graph labels.
- **Risks:** Navigation rewrites URL to `origin + "/?pipeline=..."` (drops existing path/query/hash state); assumes parent window is same-origin/reachable.
- **Study notes:** Verify expected text formats (`pipeline-dot="x.dot"` and `pipeline-dot=x.dot`) and test behavior from iframe vs top-level context.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/js/pipeline-viewer.js`
- **Purpose:** Alternative/standalone d3-graphviz viewer with side panels: parses rendered SVG into cluster/node/edge models, supports selection/highlighting, detail rendering, and zoom-to-cluster.
- **Important symbols/configuration:** `PipelineViewer` class, maps (`clusterDataMap`, `nodeDataMap`, `edgeDataMap`), `_extractInfo()`, `_setupClickHandlers()`, `_show*Detail()`, `_zoomToCluster()`.
- **Dependencies:** Global `d3` + `d3-graphviz`; expected Graphviz SVG structure (`.cluster/.node/.edge`, child `<title>` and `<text>` conventions).
- **Integration role:** Encapsulated viewer component likely for richer pane-based UI; conceptually overlaps with `SvgOverlayManager` but with different UX model.
- **Risks:** Parsing depends on Graphviz text ordering/schema; `breadcrumbEl` and `truncate()` are currently unused; HTML is string-built (escaped, but maintenance-sensitive).
- **Study notes:** Focus on SVG data extraction assumptions and cluster/node naming conventions (`cluster_<id>`, `<id>_<pad>`) since multiple features depend on them.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/js/svg-overlay-manager.js`
- **Purpose:** Core overlay orchestrator: render DOT, attach interaction systems (tooltip, ellipsis, pipeline navigation, highlight, zoom/pan, keyboard shortcuts, SVG export), and derive edge caps metadata.
- **Important symbols/configuration:** `SvgOverlayManager`, `init()` single-layout flow (`dot -> xdot`, then `xdot -> json` via `nop2`), `_capsMap`, `_buildCapsMap()`, `setupNodeHighlighting()`, `_setupScrollBehavior()`, `setupKeyboardShortcuts()`.
- **Dependencies:** Globals `d3`, `Graphviz`, `TooltipManager`, `PipelineNavigationManager`, `TextEllipsizerManager`, `GstCaps`, `valueToStringBare`.
- **Integration role:** Engine behind overlay created in `gstdots.js`; central coordination point for most interactive behavior.
- **Risks:** Cleanup is partial: `destroy()` aborts only listeners bound with `AbortController`; other document/element listeners and tooltip instances can accumulate across repeated overlays. Behavior heavily depends on Graphviz title semantics for edge/node keys.
- **Study notes:** The performance-critical design is the “single layout then reuse xdot/json with `nop2`” path; preserve this if refactoring.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/js/text-ellipsizer.js`
- **Purpose:** Truncates long SVG text labels and wires hover/interactive tooltip behavior, with special handling for pipeline-dot links.
- **Important symbols/configuration:** `TextEllipsizerManager`, `maxLength=80`, `ellipsizeLongText()`, `setupRegularTooltipHandlers()`, `setupPipelineDotTooltipHandlers()`, optional `capsHtmlFormatter`.
- **Dependencies:** `TooltipManager` and `PipelineNavigationManager` APIs; DOM events on `text/tspan`.
- **Integration role:** Readability layer applied after SVG render; enables compact graph labels without losing full-text access.
- **Risks:** Mutates original SVG text content (can affect search/copy semantics unless using `dataset.originalText`); pipeline-dot handler composes multiple listeners from both navigation and tooltip paths.
- **Study notes:** Interaction model differs by content type (normal vs pipeline-dot); test hover/click/dblclick/contextmenu combinations.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/js/tooltip.js`
- **Purpose:** Implements reusable custom tooltip with transient hover mode and interactive mode for text selection/copy.
- **Important symbols/configuration:** `TooltipManager`, `showTooltip()`, `showHtmlTooltip()`, `makeTooltipInteractive()`, `hideTooltip()`, `isInteractive()`.
- **Dependencies:** DOM APIs (`Range`, `Selection`, global click handling), CSS classes (`custom-tooltip`, `show`, `interactive`).
- **Integration role:** Shared UX primitive used by ellipsized text and caps tooltips in overlay managers.
- **Risks:** `showHtmlTooltip()` injects HTML directly (safe only if upstream formatting is trusted/escaped); no explicit teardown for global click listener or tooltip element lifecycle if many manager instances are created.
- **Study notes:** Interactive mode intentionally removes element mouseleave behavior and relies on outside click dismissal; verify this with overlapping clickable SVG elements.

