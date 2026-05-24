# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/css/graphviz.svg.css

Source group: `group-023746-aa6a819d0048`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/css/graphviz.svg.css`

- **Purpose:** Styles Graphviz-rendered SVGs in the dots viewer, especially text usability, node/cluster click affordance, tooltip formatting, and dark-theme rendering behavior.
- **Important symbols/configuration:**
  - `.graphviz-svg { position: relative; }` enables absolute tooltip positioning against the SVG wrapper.
  - `.graphviz-svg text { user-select: text; ... }` restores selectable/copyable SVG text with vendor-prefixed compatibility.
  - `.preview svg text`, `#graph svg text`, `#pipeline-container svg text` force a modern sans font stack for graph labels.
  - `.node, .cluster { cursor: pointer; }` communicates interactive/double-click behavior.
  - `body:not(.svg-light-theme) ... .graph { filter: invert(1) hue-rotate(180deg); }` drives dark-mode transformation without darkening the container background.
  - `.graph > polygon:first-child` is forced transparent to avoid an opaque graph background in dark mode.
  - `[fill="white"], [fill="#ffffff"]` are remapped to `#c0c0c0` before inversion to avoid overly harsh blacks after filtering.
  - `.caps-tooltip*` classes define monospace, compact caps tooltip formatting.
- **Dependencies:**
  - Assumes Graphviz DOM conventions: `.graph`, `.node`, `.cluster`, first background polygon, `fill="white"` attributes.
  - Assumes app containers/IDs: `.preview`, `#graph`, `#pipeline-container`.
  - `.tooltip-inner` suggests compatibility with Bootstrap-like tooltip markup.
- **Integration role:** Shared SVG/theming layer used by pipeline and graph preview views; provides baseline interaction and dark-theme behavior that other CSS/JS logic builds on.
- **Risks / edge cases:**
  - Heavy `!important` usage can make downstream overrides difficult.
  - Inversion-based dark mode can distort non-semantic colors or embedded assets.
  - Fill remap only catches exact `white/#ffffff`; misses `rgb(255,255,255)` or inherited fills.
  - Font stack relies on `Inter` availability; fallback may shift label metrics.
- **Study notes:**
  - Verify where `.svg-light-theme` is toggled (JS/theme state).
  - Confirm tooltip implementation path (`.tooltip-inner` vs `.custom-tooltip`) to avoid duplicate styling models.
  - Check Graphviz output variants across versions to ensure selectors remain stable.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/css/pipeline.css`

- **Purpose:** Main UI stylesheet for pipeline viewer: drop/load flow, app shell layout, side panels, detail tables, SVG interaction states, and tooltip/scrollbar presentation.
- **Important symbols/configuration:**
  - `:root` design tokens (`--bg`, `--surface`, `--accent`, `--sidebar-w`, `--detail-w`, `--edge-highlight`) centralize dark theme and sizing.
  - Full-height app framing via `body { overflow: hidden; height: 100vh; }` and `.pipeline-view` flex column.
  - Load UX: `.drop-zone`, `.drop-content`, `.dot-input`, `#load-dot-btn`, `.error-msg`.
  - Navigation and controls: `.breadcrumb*`, `.header*`, `.filename`, button/link button styles.
  - Split-pane layout: `.main-layout`, `.sidebar`, `.detail-panel`, `.detail-resize-handle`.
  - Detail rendering: `.detail-*`, `.info-*`, `.caps-text`, fixed-layout `.detail-table`.
  - Graph interaction states tied to Graphviz classes:
    - `.cluster.selected`, `.node.selected`, `.edge.selected` for active highlighting.
    - `:hover` rules for discoverability.
  - Tooltip system: `.custom-tooltip` and modifier classes `.show`, `.interactive`.
- **Dependencies:**
  - Requires DOM class/ID contract from viewer HTML/JS (`.drop-zone`, `.pipeline-container`, `.detail-panel`, etc.).
  - Requires Graphviz-generated classes/elements (`.cluster`, `.node`, `.edge`, `polygon`, `ellipse`, `path`).
  - WebKit scrollbar pseudo-elements are browser-specific.
- **Integration role:** Core presentation layer for interactive pipeline analysis UI; coordinates with JS that toggles classes (`selected`, `active`, `show`, `hidden`, drag-over states) and injects SVG/tooltip content.
- **Risks / edge cases:**
  - `100vh` + hidden overflow can misbehave on mobile browser UI chrome changes.
  - `table-layout: fixed` and small font sizes may reduce readability for long caps/property values.
  - Wide use of `!important` in selection states may conflict with theme-specific overrides.
  - WebKit-only scrollbar styling yields inconsistent cross-browser appearance.
- **Study notes:**
  - Track JS ownership of interactive classes (selection, resize handle active state, tooltip interactivity).
  - Validate accessibility: contrast for dim text, keyboard focus visibility (focus styles are minimal), and small text sizes.
  - Compare with `graphviz.svg.css` to avoid duplicated/competing SVG text and tooltip rules.

