# Research: sources/desktop/gnome-shell/data/icons/hicolor/scalable/apps/org.gnome.Shell.CaptivePortal.svg

Source group: `group-010209-6b4592b18b03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/data/icons/hicolor/scalable/apps/org.gnome.Shell.CaptivePortal.svg`

- **Purpose**
  - 128×128 scalable app icon asset for GNOME Shell’s “CaptivePortal” component.
  - Visual motif is a rounded hex/tile base with concentric wireless arcs and center dot (network/captive-portal signaling).

- **Important symbols/configuration**
  - Root `<svg>` sets fixed `width/height="128px"` and `viewBox="0 0 128 128"`.
  - Gradients:
    - `a`: metallic gray base shading (`fill="url(#a)"`) for outer tile.
    - `b`: orange highlight for center dot.
    - `c`: shared orange ramp; reused via `xlink:href` by `d` and `e`.
    - `d`, `e`: orange gradients for inner/outer wireless arcs.
  - Layering:
    - Two nearly identical outer tile paths (shadow/base + light face).
    - Orange arc/dot paths, then a final flat orange overlay path (`fill="#ffa348"`) for crisp foreground definition.

- **Dependencies**
  - Standard SVG rendering support plus `xlink` namespace usage for gradient reuse.
  - GNOME icon-theme lookup via file naming/path convention (`hicolor/scalable/apps/org.gnome.Shell.*`).

- **Integration role**
  - Static UI asset consumed by GNOME Shell packaging/theme install; no runtime code logic, but referenced by icon name/path.

- **Risks**
  - Manual path/gradient editing is error-prone due to dense numeric path data.
  - `xlink:href` is legacy-style reuse; generally still supported, but modern SVG tooling may prefer `href`.
  - No embedded metadata/title/desc, so accessibility/asset provenance is external.

- **Study notes**
  - Good example of multi-layer icon construction: neutral base + warm semantic accent.
  - Gradient reuse (`c` → `d/e`) reduces duplication and keeps color family consistent.

---

### `sources/desktop/gnome-shell/data/icons/hicolor/scalable/apps/org.gnome.Shell.Extensions.svg`

- **Purpose**
  - 128×128 scalable app icon for GNOME Shell “Extensions”.
  - Uses green palette and organic/complex silhouette to represent the extensions app identity.

- **Important symbols/configuration**
  - Root `<svg>` with `width="128" height="128"`; no XML declaration (valid SVG).
  - `<defs>` contains one linear gradient `id="a"` with many stops for nuanced green shading.
  - Two very large `<path>` elements:
    - First path filled with `url(#a)` (gradient shading).
    - Second path filled with `#33d17a` (flat overlay/secondary layer), similar geometry with variations to shape depth.

- **Dependencies**
  - Standard SVG features only (paths + linear gradient); no external assets.
  - GNOME icon-theme naming/path conventions for discovery and packaging.

- **Integration role**
  - Static icon resource used by shell/extensions UI surfaces and app launchers where this icon name is mapped.

- **Risks**
  - File is effectively minified/compact, making review and manual edits difficult.
  - Complex freeform path geometry increases chance of subtle visual regressions during edits.
  - Many gradient stops can render slightly differently across tools/rasterizers when exported.

- **Study notes**
  - Demonstrates two-layer shading strategy (gradient body + flat-color reinforcement).
  - If future edits are needed, round-tripping through a vector editor (then re-export) is safer than hand-editing path coordinates.

