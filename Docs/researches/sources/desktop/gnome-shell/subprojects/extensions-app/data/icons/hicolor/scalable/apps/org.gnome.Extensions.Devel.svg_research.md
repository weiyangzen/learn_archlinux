# Research: sources/desktop/gnome-shell/subprojects/extensions-app/data/icons/hicolor/scalable/apps/org.gnome.Extensions.Devel.svg

Source group: `group-010325-e87b2585d85d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/subprojects/extensions-app/data/icons/hicolor/scalable/apps/org.gnome.Extensions.Devel.svg](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/subprojects/extensions-app/data/icons/hicolor/scalable/apps/org.gnome.Extensions.Devel.svg)
- **Purpose**: Scalable app icon asset for the *devel* variant of GNOME Extensions (`org.gnome.Extensions.Devel`), sized at `128x128` vector coordinates.
- **Important symbols/configuration**:
  - Multiple `defs` blocks: `clipPath` (`a,c,g,i`), `filter` (`d`), `mask` (`k,n`), grouped reusable nodes (`e,f,j,m`), and gradients (`b,l,h`).
  - Main icon silhouette is drawn twice with near-identical long `path` data: one gradient fill (`url(#l)`), one flat green overlay (`#33d17a`) for depth/contrast.
  - Distinct devel marker is the lower-band composition (`g/j/m` + `mask n`) with yellow gradient `#f9f06b -> #f5c211` and diagonal stripe geometry.
  - Uses `xlink:href`-based reuse heavily (`use` nodes), so IDs are part of functional structure.
- **Dependencies**:
  - SVG renderer support for gradients, masks, filters, clip paths, and `xlink`.
  - Desktop icon lookup via filename/app ID alignment (`org.gnome.Extensions.Devel.svg`) in `hicolor/scalable/apps`.
- **Integration role**:
  - Theme/runtime icon resource for development build identity; visually differentiates devel app from stable icon while reusing the same base silhouette.
- **Risks**:
  - High complexity and duplicated path data increase maintenance cost and chance of accidental visual regression.
  - ID/mask/filter coupling is brittle; renaming or removing defs can silently break rendering.
  - Some renderers handle `xlink` legacy semantics differently (modern SVG prefers `href`), potential compatibility edge cases.
- **Study notes**:
  - If editing branding, preserve the base silhouette path parity with stable icon and only adjust devel overlay layers when possible.
  - Validate in multiple renderers (librsvg, browser, icon preview tools) after any defs/ID changes.

### [/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/subprojects/extensions-app/data/icons/hicolor/scalable/apps/org.gnome.Extensions.svg](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-shell/subprojects/extensions-app/data/icons/hicolor/scalable/apps/org.gnome.Extensions.svg)
- **Purpose**: Primary scalable app icon asset for GNOME Extensions (`org.gnome.Extensions`), using the same `128x128` vector canvas.
- **Important symbols/configuration**:
  - Minimal `defs`: only one linear gradient (`id="a"`).
  - Two large, near-identical silhouette paths:
    - First with gradient fill (`url(#a)`).
    - Second with flat green fill (`#33d17a`) to create layered shading.
  - No clip-path/mask/filter/reuse groups; simpler than devel icon.
- **Dependencies**:
  - SVG gradient/path support.
  - Icon-theme placement and filename match for app ID (`org.gnome.Extensions.svg`).
- **Integration role**:
  - Canonical production icon shown by shell/app launcher and other UI surfaces resolving the app’s desktop icon.
- **Risks**:
  - Large inline path data is hard to review manually and easy to corrupt.
  - Visual consistency with devel icon can drift if one file is edited independently.
- **Study notes**:
  - Treat this as the source visual baseline; compare against devel icon to isolate which elements are environment markers versus brand core.
  - Prefer vector-tool-driven edits plus diff validation to avoid path syntax mistakes.

