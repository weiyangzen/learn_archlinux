# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/pipeline.html

Source group: `group-023745-89984293a279`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/index.html`

- **Purpose**
  - Main landing UI for live GStreamer pipeline graph listing/control.
  - Bootstraps search, websocket updates, URL-driven navigation, overlay closing, and pipeline dumping.

- **Important symbols / configuration**
  - Imports from `/js/gstdots.js`: `updateFromUrl`, `connectWs`, `connectSearch`, `removePipelineOverlay`, `dumpPipelines`.
  - DOM hooks: `#search`, `#dump-button`, `#svg-theme-btn`, `#pipelines`.
  - Keyboard behavior:
    - `Escape` closes overlay via `removePipelineOverlay()`.
    - `/` focuses search when not in input/textarea.
  - Theme persistence:
    - `localStorage['svg-theme']` with values `light|dark`.
    - Toggles `body.svg-light-theme` and button label text.
  - Heavy inline CSS defines dark theme, overlays/tooltips, collapsible blocks, graph sizing.

- **Dependencies**
  - Script/style assets: `/dist/bundle.js`, `/css/graphviz.svg.css`, `/js/tooltip.js`, `/js/pipeline-navigation.js`, `/js/text-ellipsizer.js`, `/js/svg-overlay-manager.js`, `/js/gstdots.js`.
  - Browser APIs: `window.popstate`, `DOMContentLoaded`, `localStorage`, keyboard events.

- **Integration role**
  - Acts as orchestration shell for pipeline list view; delegates graph/network logic to `gstdots.js` and related helpers.
  - Links to standalone viewer at `/pipeline.html`.

- **Risks / caveats**
  - Large inline script/style blocks reduce CSP strictness and maintainability.
  - Theme toggle IIFE accesses `#svg-theme-btn` immediately; if script ordering changes, null access could break startup.
  - No visible error handling around websocket/search init failures.
  - Very permissive CSS values (`max-height: 999999999px`, `max-height: 250000px` media query) look hacky and may hide layout issues.

- **Study notes**
  - Review `gstdots.js` for actual data flow (WS protocol, URL schema, dump behavior).
  - Confirm how `graphviz.svg.css` and `svg-light-theme` interact (class-based overrides).
  - Trace tooltip/overlay modules for event lifecycle and cleanup.

---

## `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/pipeline.html`

- **Purpose**
  - Standalone DOT-file viewer page for single-pipeline inspection (file upload, drag/drop, pasted DOT, linked auto-load).
  - Renders and explores graph via `PipelineViewer`.

- **Important symbols / configuration**
  - `PipelineViewer` imported from `/js/pipeline-viewer.js`; instantiated with:
    - `containerEl`, `detailEl`, `infoEl`, `breadcrumbEl`.
  - UI state containers:
    - Initial: `#drop-zone`
    - Active viewer: `#pipeline-view`
  - Input flows:
    - File input (`#file-input`)
    - Drag/drop on `#drop-zone`
    - Paste toggle (`#paste-btn`, `#dot-input`, `#load-dot-btn`)
  - Resizable detail panel:
    - `#detail-resize-handle` + `#detail-panel`
    - Width clamped to `[200px, 60vw]`.
  - URL handoff flow:
    - Reads `?pipeline=...`
    - Fetches DOT from `sessionStorage['dot-${pipelineParam}']`
    - Removes key after load.
  - Theme persistence same as index: `localStorage['svg-theme']`.

- **Dependencies**
  - Assets: `/css/pipeline.css`, `/css/graphviz.svg.css`, `/dist/bundle.js`, `/js/pipeline-viewer.js`.
  - Browser APIs: `FileReader`, Drag and Drop API, `localStorage`, `sessionStorage`, `URLSearchParams`, pointer/mouse events.

- **Integration role**
  - Complements index page by enabling deep inspection of one pipeline.
  - Supports navigation from pipeline list through sessionStorage transfer contract (`dot-<pipeline>`).

- **Risks / caveats**
  - `viewer.render(dotString)` is wrapped in `try/catch`, but async render errors may bypass this if thrown later.
  - Session storage transfer is ephemeral and size-limited; large DOT payloads may fail silently upstream.
  - No MIME/content validation beyond extension and text read; malformed/hostile DOT handling depends entirely on renderer.
  - Mouse-only resize handle lacks touch/keyboard accessibility by default.

- **Study notes**
  - Inspect `pipeline-viewer.js` for render pipeline, graph interactivity, and sanitization posture.
  - Verify how `bundle.js` contributes (likely d3/graphviz runtime) and whether load order assumptions exist.
  - Check upstream pipeline-list page code for how sessionStorage keys are populated and when they are cleared.

