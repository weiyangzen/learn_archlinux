# Research: sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/blue_SVG/blue_contact_list_highlighter_360x76px.svg

Source group: `group-017016-c12697f57c39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `blue_background_360x640px.svg`
- **Purpose:** Portrait blue background plate (360x640) for the benchmark UI.
- **Important symbols/config:** Single `linearGradient` (`SVGID_1_`) applied to a full-size `rect`; `viewBox="0 0 360 640"`.
- **Dependencies:** SVG 1.1 gradient + rect support in the runtime renderer.
- **Integration role:** Likely base layer for portrait scenes in `GraphicsViewBenchmark`.
- **Risks:** Tiny `x/y` offsets (`0.05`) can produce subtle edge artifacts with strict pixel snapping.
- **Study notes:** Good “minimal gradient fill” baseline asset for render-cost comparisons.

## `blue_background_horisontal_640x360px.svg`
- **Purpose:** Landscape variant of the blue background.
- **Important symbols/config:** White base `rect` plus transformed `linearGradient` (`gradientTransform` matrix) on inner `636x356` rect.
- **Dependencies:** Correct gradient transform handling.
- **Integration role:** Landscape mode counterpart to the portrait background.
- **Risks:** Filename typo (`horisontal`) may break lookups if callers assume `horizontal`.
- **Study notes:** Extra white border/base suggests intentional framed look or anti-alias bleed control.

## `blue_contact_default_icon_52x52px.svg`
- **Purpose:** Default contact avatar tile.
- **Important symbols/config:** Rounded-square frame, inner rect, one major gradient-shaded silhouette path.
- **Dependencies:** Path rendering and one `linearGradient`.
- **Integration role:** Fallback contact icon when no user photo exists.
- **Risks:** Complex silhouette path may render differently across rasterizers at small scales.
- **Study notes:** Shares blue palette with other contact assets for theme consistency.

## `blue_contact_list_divider_360x76px.svg`
- **Purpose:** List-row divider overlay.
- **Important symbols/config:** Single semi-transparent white `rect` (`opacity="0.2"`).
- **Dependencies:** Basic alpha compositing.
- **Integration role:** Visual separation between contact rows.
- **Risks:** Very subtle contrast can disappear on bright backgrounds.
- **Study notes:** Extremely cheap to render; useful as low-cost UI primitive.

## `blue_contact_list_highlighter_360x76px.svg`
- **Purpose:** Selected/hovered list-row highlight.
- **Important symbols/config:** Semi-transparent white fill + 1px white border path.
- **Dependencies:** Alpha blending and stroke-like border path.
- **Integration role:** Interaction feedback on contact list items.
- **Risks:** Combined `opacity` + `fill-opacity` may behave slightly differently in strict SVG engines.
- **Study notes:** Border inset (`359x74` effective) avoids clipping at bounds.

## `blue_contact_status_idle_33x33px.svg`
- **Purpose:** “Idle” contact presence badge.
- **Important symbols/config:** Multi-ring circular badge; multiple gradients (`SVGID_1_..5`) and orange center state color.
- **Dependencies:** Gradient-heavy circle/path rendering.
- **Integration role:** Presence indicator attached to contact entries.
- **Risks:** Many layered gradients can add overdraw cost in dense lists.
- **Study notes:** Structure parallels online/offline files; primarily center color differs.

## `blue_contact_status_offline_33x33px.svg`
- **Purpose:** “Offline” contact presence badge.
- **Important symbols/config:** Same layered construction as idle; red center (`#BD0700`) + red highlight tones.
- **Dependencies:** Same as idle icon.
- **Integration role:** Offline state signaling.
- **Risks:** Near-duplicate asset increases maintenance overhead if geometry updates are needed.
- **Study notes:** Good candidate for parameterized recolor pipeline if asset system allowed it.

## `blue_contact_status_online_33x33px.svg`
- **Purpose:** “Online” contact presence badge.
- **Important symbols/config:** Same geometry stack; green center (`#09B300`) + green highlight.
- **Dependencies:** Same gradient/circle capabilities.
- **Integration role:** Online presence indicator.
- **Risks:** Repeated `SVGID_*` names across files are safe standalone, but can collide if SVGs are inlined into one DOM.
- **Study notes:** Trio (idle/offline/online) forms a consistent status icon set.

## `blue_scroll_16x80px.svg`
- **Purpose:** Themed vertical scroll control body.
- **Important symbols/config:** Rounded capsule path, inner blue body, three polygon grip markers with gradients.
- **Dependencies:** Path + polygon + gradient support.
- **Integration role:** Scroll affordance in the benchmark contact view.
- **Risks:** Small geometric details may blur under non-integer scaling.
- **Study notes:** Contains both structural shell and grip decoration in one asset.

## `blue_scrollbar_7x14px.svg`
- **Purpose:** Minimal scrollbar thumb/bar segment.
- **Important symbols/config:** Single solid cyan `rect`.
- **Dependencies:** Basic rect fill.
- **Integration role:** Likely lightweight thumb/indicator sprite.
- **Risks:** No border/contrast can reduce visibility on similar backgrounds.
- **Study notes:** Cheapest possible SVG asset in this set.

## `blue_status_field_left_14x24px.svg`
- **Purpose:** Left cap of a segmented status field.
- **Important symbols/config:** Curved left geometry via paths; layered blue shades (`#29CAF2/#2BD5FF/#80E6FF`).
- **Dependencies:** Path fills only (no gradients).
- **Integration role:** Composes with middle/right pieces into a full status bar/chip.
- **Risks:** Shape continuity depends on exact pixel alignment with neighboring segments.
- **Study notes:** Includes several no-fill helper paths (likely Illustrator artifacts).

## `blue_status_field_middle_14x24px.svg`
- **Purpose:** Middle stretch segment of status field.
- **Important symbols/config:** Three stacked rect bands: top, body, bottom.
- **Dependencies:** Rect fill rendering.
- **Integration role:** Repeatable middle tile between left/right caps.
- **Risks:** Hard edges can show seams if scaled or filtered.
- **Study notes:** Designed for horizontal tiling with stable height (24px).

## `blue_status_field_right_14x24px.svg`
- **Purpose:** Right cap of segmented status field.
- **Important symbols/config:** Mirror-like curved cap geometry with three blue tones.
- **Dependencies:** Path rendering.
- **Integration role:** Terminates the status field assembly started by left+middle.
- **Risks:** Like left cap, seam artifacts if subpixel-positioned.
- **Study notes:** Completes a 3-piece scalable status field system.

## `blue_topbar_356x96px.svg`
- **Purpose:** Decorative top bar/header background for the blue theme.
- **Important symbols/config:** Massive number of gradients (`SVGID_1_` through `SVGID_258`) and many tiny path tiles creating a textured right-side pattern.
- **Dependencies:** Heavy SVG gradient/path support; performant rasterization cache is important.
- **Integration role:** High-visual-impact header asset in benchmark scenes.
- **Risks:** Largest complexity/perf hotspot in this group; expensive first render, large file size, hard to maintain manually.
- **Study notes:** Strong candidate for pre-rasterization in performance-focused tests (unless SVG vector stress is intentional).

## `blue_user_default_icon_68x68px.svg`
- **Purpose:** Larger default user avatar tile.
- **Important symbols/config:** Similar construction to contact default icon, scaled up (68x68) with gradient silhouette.
- **Dependencies:** Path + gradient rendering.
- **Integration role:** Default profile icon for primary user/larger avatar placements.
- **Risks:** Geometry duplication with contact icon means dual maintenance for style changes.
- **Study notes:** Uses same palette and visual language as contact default icon.

## `blue_user_status_idle_38x38px.svg`
- **Purpose:** “Idle” user presence badge (larger than contact version).
- **Important symbols/config:** Multi-ring gradient stack; orange center and highlight.
- **Dependencies:** Gradient/circle/path stack rendering.
- **Integration role:** Presence badge for user-level UI elements.
- **Risks:** Layered gradients may be overkill at small on-screen sizes.
- **Study notes:** Directly parallels contact status icons, just at 38px scale.

## `blue_user_status_offline_38x38px.svg`
- **Purpose:** “Offline” user presence badge.
- **Important symbols/config:** Same geometry pattern as idle/online; red center state and red highlight.
- **Dependencies:** Same as other user status badges.
- **Integration role:** Offline state marker for user profile/status.
- **Risks:** Asset duplication across states encourages drift if one file is edited independently.
- **Study notes:** Color tokenization would simplify consistency if pipeline supported it.

## `blue_user_status_online_38x38px.svg`
- **Purpose:** “Online” user presence badge.
- **Important symbols/config:** Same ring/gradient structure; green center state.
- **Dependencies:** Same SVG feature set as sibling badges.
- **Integration role:** Online state marker in user-focused views.
- **Risks:** Repeated internal IDs (`SVGID_*`) are safe per-file but problematic if SVG content gets merged into one XML scope.
- **Study notes:** Completes user status trio (idle/offline/online) with consistent construction.

