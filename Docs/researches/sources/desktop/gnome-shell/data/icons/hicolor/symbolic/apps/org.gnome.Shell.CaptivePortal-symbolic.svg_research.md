# Research: sources/desktop/gnome-shell/data/icons/hicolor/symbolic/apps/org.gnome.Shell.CaptivePortal-symbolic.svg

Source group: `group-010210-3d3b26b57777`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/data/icons/hicolor/symbolic/apps/org.gnome.Shell.CaptivePortal-symbolic.svg`
- Purpose: 16x16 symbolic app icon for GNOME Shell “Captive Portal” context; visual motif is Wi‑Fi arcs plus a center dot, matching network/login-gateway semantics.
- Important symbols/configuration: Root `<svg>` uses `width/height="16"` and `viewBox="0 0 16 16"`. One `<g fill="#5e5c64">` wraps three `<path>` elements (two arc bands, one circular dot).
- Dependencies: Standard SVG rendering support and GNOME icon-theme lookup by filename (`org.gnome.Shell.CaptivePortal-symbolic.svg`) under `hicolor/symbolic/apps`.
- Integration role: Theme asset consumed by shell/UI surfaces that request this symbolic icon name (likely app listing, system UI, or portal-related shell components).
- Risks: Hard-coded fill color can reduce dynamic theming flexibility; no `<title>/<desc>` metadata; path data is hand-authored and not very maintainable without source design files.
- Study notes: Geometry is intentionally pixel-grid-sized for crisp 16px rendering; icon style follows GNOME symbolic conventions (single-color, simplified shapes).

### `sources/desktop/gnome-shell/data/icons/hicolor/symbolic/apps/org.gnome.Shell.Extensions-symbolic.svg`
- Purpose: 16x16 symbolic app icon for GNOME Shell “Extensions”; single complex path suggests a stylized extensions/add-on emblem.
- Important symbols/configuration: Minimal SVG wrapper with one `<path>` and `fill="#474747"`. Uses `width="16" height="16"` (no explicit `viewBox`, so it relies on default viewport behavior with path coordinates in the 16-unit space).
- Dependencies: SVG renderer plus GNOME icon discovery by symbolic app icon filename (`org.gnome.Shell.Extensions-symbolic.svg`) in the hicolor symbolic app directory.
- Integration role: Provides the visual identifier for extension-related shell entry points where this icon name is requested.
- Risks: Single long path is hard to edit/review; hard-coded color may not fully adapt to theme color pipelines; missing accessibility metadata (`<title>/<desc>`).
- Study notes: File is compact/minified compared with the captive-portal icon; likely exported directly from a vector tool with path-only representation for lightweight runtime loading.

