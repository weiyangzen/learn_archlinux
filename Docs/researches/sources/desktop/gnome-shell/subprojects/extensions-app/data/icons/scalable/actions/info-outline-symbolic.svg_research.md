# Research: sources/desktop/gnome-shell/subprojects/extensions-app/data/icons/scalable/actions/info-outline-symbolic.svg

Source group: `group-010327-4d2eabb659d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/subprojects/extensions-app/data/icons/scalable/actions/info-outline-symbolic.svg`
- **Purpose**: 16x16 symbolic “info” action icon (outlined circle + `i`) for the Extensions app UI.
- **Important symbols/config**: Single `<path>` in a `viewBox="0 0 16 16"` SVG; hardcoded `fill="#222222"`.
- **Dependencies**: No code-level dependencies; consumed by GTK/GNOME icon-loading/theme pipeline as a static asset.
- **Integration role**: Likely mapped to info/help/about actions in extension rows or detail views.
- **Risks**: Hardcoded dark fill may reduce theme adaptability; path is dense/hand-encoded, so small edits are error-prone.
- **Study notes**: Preserve 16x16 geometry and stroke silhouette clarity at 1x scale; prefer editing in vector tool then re-optimize path.

### `sources/desktop/gnome-shell/subprojects/extensions-app/data/icons/scalable/actions/remove-symbolic.svg`
- **Purpose**: 16x16 symbolic “remove/delete” action icon (trash can form).
- **Important symbols/config**: `<g fill="#2e3436">` containing 5 paths (top bar, lid/neck, body, two inner vertical lines).
- **Dependencies**: Static SVG asset; loaded by icon name through GNOME/GTK UI resources.
- **Integration role**: Represents uninstall/remove/destructive extension operations.
- **Risks**: Color is fixed instead of theme-inherited; semantics depend on calling UI to provide confirmation/guardrails (icon alone is destructive-affordance only).
- **Study notes**: Keep verticals and bin edges pixel-aligned for crisp rendering at 16px; avoid adding thin details that blur in symbolic size.

### `sources/desktop/gnome-shell/subprojects/extensions-app/data/icons/scalable/actions/settings-symbolic.svg`
- **Purpose**: 16x16 symbolic “settings” icon (gear with center cutout).
- **Important symbols/config**: Main gear is one filled `<path>` (`#222222`); file also contains `filter`, `mask`, `clipPath`, and extra masked `<g>` blocks with off-canvas transforms.
- **Dependencies**: Runtime dependency is only SVG rendering; no direct code deps.
- **Integration role**: Used for per-extension preferences/configuration entry points.
- **Risks**: Extra defs/masked groups appear export residue and increase file complexity/size; fixed fill can conflict with dynamic theming expectations.
- **Study notes**: Candidate for cleanup/minification to keep only effective visible geometry if build/tooling allows; verify no resource checksum expectations before rewriting.

### `sources/desktop/gnome-shell/subprojects/extensions-app/data/icons/scalable/actions/website-symbolic.svg`
- **Purpose**: 16x16 symbolic “website/link” icon (globe).
- **Important symbols/config**: Main globe shape is a single complex `<path>` (`#222222`); includes same auxiliary `filter`/`mask`/`clipPath` blocks and off-canvas masked groups as above.
- **Dependencies**: Static asset consumed by GNOME icon/resource system.
- **Integration role**: Visual cue for “open website/homepage” actions for extensions.
- **Risks**: Hardcoded color may not track theme tinting; surplus defs/groups add maintenance noise and can mislead readers about active geometry.
- **Study notes**: Keep ring/meridian contrast readable at 16px; if simplifying, compare raster output before/after to ensure silhouette and internal grid remain legible.

