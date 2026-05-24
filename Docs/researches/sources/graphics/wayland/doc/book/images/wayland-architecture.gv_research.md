# Research: sources/graphics/wayland/doc/book/images/wayland-architecture.gv

Source group: `group-022244-999b1d27581d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland/doc/book/images/wayland-architecture.gv`

**Purpose**
- Defines a Graphviz DOT diagram (`digraph arch_wayland`) for the Wayland architecture figure used in the docs/book images.
- Visually communicates client/compositor/kernel interaction flow with numbered steps `①`..`④`.

**Important Symbols / Configuration**
- Global `edge` style: bidirectional arrows (`dir="both"`), dot tail (`arrowtail="dot"`), small arrows (`arrowsize=.5`), large text (`fontsize="18"`), `DejaVu Sans`.
- Global `node` style: borderless (`color=none`), table-like HTML labels, no margins.
- Nodes:
  - `c1`, `c2`: “Wayland Client”.
  - `comp`: “Wayland Compositor”.
  - `impl`: `KMS` + `evdev` + `Kernel`.
- Step links/labels:
  - `impl -> comp` labeled `①` (`#step_1`)
  - `comp -> c1` labeled `②` (`#step_2`)
  - `c1 -> comp` labeled `③` (`#step_3`)
  - `comp -> impl` labeled `④` (`#step_4`)
- Uses invisible edges (`style=invis`) to force layout spacing/alignment.

**Dependencies**
- Graphviz DOT renderer with HTML-like label support.
- Font availability (`DejaVu Sans`) for consistent text and circled-number glyphs.
- Docs pipeline that preserves `URL` attributes (typically SVG/image-map outputs).

**Integration Role**
- Serves as a navigable architecture image in the Wayland book; node/edge `URL="#..."` anchors suggest tight coupling to same-page sections (`#c1`, `#step_3`, etc.).

**Risks**
- Layout is brittle due to invisible edges and manual spacing (`labeldistance`, fake label `"    "`).
- Rendering differences if fonts/circled glyphs are missing.
- Duplicate `fontname` in `edge` block is harmless but noisy.

**Study Notes**
- This file encodes both semantics (who talks to whom) and documentation navigation (anchor URLs), not just drawing aesthetics.
- Good reference for understanding Wayland’s direct compositor-centric model.

---

## `sources/graphics/wayland/doc/book/images/x-architecture.gv`

**Purpose**
- Defines a Graphviz DOT diagram (`digraph arch_x`) for X architecture, including separate `X Server` and `Compositor`.
- Shows a multi-step flow `①`..`⑥` with clients, server, compositor, and kernel path.

**Important Symbols / Configuration**
- Global `edge` style similar to Wayland diagram: `dir="both"`, `arrowtail="dot"`, `arrowsize=.5`, `DejaVu Sans`.
- Global `node` style includes `shape="none"` and HTML table labels.
- Rank grouping (`rank=same`) used to align:
  - `c1` + `c3` on one row,
  - `xserver` + `comp` on same row.
- Nodes:
  - `c1`, `c2`, `c3`: “X Client”.
  - `xserver`: “X Server”.
  - `comp`: “Compositor”.
  - `impl`: `KMS` + `evdev` + `Kernel`.
- Numbered flow edges with anchors:
  - `impl -> xserver` `①`
  - `xserver -> c1` `②`
  - `c1 -> xserver` `③`
  - `xserver -> comp` `④`
  - `comp -> xserver` `⑤`
  - `xserver -> impl` `⑥`
- Multiple invisible edges used for layout control.

**Dependencies**
- Graphviz with HTML-label support and robust rank/layout handling.
- Font/glyph support for circled numerals.
- Documentation rendering path that retains internal `URL="#..."` links.

**Integration Role**
- Companion architecture figure to contrast against Wayland; likely used in the same chapter to explain extra X-server/compositor interaction hops.

**Risks**
- Heavy manual layout tuning (`labeldistance`, `labelangle`, invisible edges) may break with Graphviz version differences.
- Anchor correctness (`#step_4`, `#xserver`, etc.) depends on matching doc IDs.
- Readability can degrade if rendered in formats that drop interactive URLs.

**Study Notes**
- Key structural distinction in this diagram is the explicit `xserver <-> compositor` exchange plus server mediation for clients.
- Useful as a “legacy path complexity” visual counterpart to the Wayland diagram.

