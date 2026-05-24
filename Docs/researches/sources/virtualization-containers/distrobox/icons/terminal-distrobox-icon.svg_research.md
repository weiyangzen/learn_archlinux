# Research: sources/virtualization-containers/distrobox/icons/terminal-distrobox-icon.svg

Source group: `group-029509-2e0ee18eca89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/distrobox/icons/terminal-distrobox-icon.svg`

**Purpose**
- Static SVG icon asset representing a terminal window plus a Distrobox/container-like badge.
- Designed as a square app/icon graphic (`128x128`, `viewBox="0 0 128 128"`).

**Important symbols / configuration**
- Gradient defs:
  - `linearGradient#a`: outer frame shading (`#3d3846`/`#77767b`/`#5e5c64`/`#504e56`).
  - `linearGradient#b`: inner bezel shading (`#77767b`/`#9a9996`/`#68666f`).
- Main layered shapes:
  - Rounded terminal frame/background via multiple `<path>` elements.
  - Terminal glyphs: cyan command chevron and prompt line (`fill="#62c9ea"`).
  - Circular badge at bottom-right (two layered brown circles).
  - Complex light glyph inside badge (`<g fill="#f0e2d1">`) built from many paths (hex/cube-like emblem plus small accent strokes).

**Dependencies**
- Pure inline SVG; no external images, fonts, or scripts.
- Uses standard SVG features (`<linearGradient>`, `<path>`, `<g>`), so rendering depends only on SVG-capable UI/tooling.

**Integration role**
- Repo image asset under a Distrobox icon path; likely used in docs/UI/launchers/themes where a Distrobox terminal icon is needed.
- Self-contained and portable across platforms that support SVG.

**Risks / maintenance concerns**
- Geometry is fully hard-coded path data, so edits are difficult without a vector editor.
- Uses fixed pixel-oriented sizing (`128px`), which may need CSS/consumer-side scaling for other contexts.
- No semantic labels/metadata (e.g., `title`, `desc`) for accessibility tooling.

**Study notes**
- The icon composition is primarily layering + gradients; understanding z-order is key before modification.
- Badge detail is encoded as many tiny paths; preserving relative alignment is critical if recoloring or resizing manually.

