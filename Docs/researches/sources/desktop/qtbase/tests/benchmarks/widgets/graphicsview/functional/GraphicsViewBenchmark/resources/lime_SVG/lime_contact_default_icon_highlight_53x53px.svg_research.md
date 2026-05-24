# Research: sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_contact_default_icon_highlight_53x53px.svg

Source group: `group-017018-0af4a63e76a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_background_360x640px.svg`
- Purpose: portrait (360x640) lime-themed full-screen background art.
- Important symbols/configuration: `viewBox="0 0 360 640"`, gradients `SVGID_1_..SVGID_3_`, multiple semi-transparent (`opacity="0.5"`) organic side paths, matrix-based gradient transforms.
- Dependencies/integration role: standard SVG 1.1 gradients/paths; consumed as a benchmark UI background resource in the GraphicsView functional test theme set.
- Risks: path complexity + layered transparency may affect paint cost; gradient transform portability can vary slightly across renderers.
- Study notes: compare with horizontal variant for orientation strategy and reusable palette/stops.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_background_horisontal_640x360px.svg`
- Purpose: landscape (640x360) counterpart of the lime background.
- Important symbols/configuration: `viewBox="0 0 640 360"`, white base rect + large gradient polygon, mirrored translucent wave-like paths, gradients `SVGID_1_..SVGID_3_`.
- Dependencies/integration role: SVG gradients, paths, transforms; used when benchmark scene is in horizontal layout.
- Risks: heavy overlays may inflate rasterization time in benchmark runs; misspelling “horisontal” is an asset naming consistency hazard.
- Study notes: useful for checking orientation-specific asset swaps without changing visual language.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_contact_default_icon_53x53px.svg`
- Purpose: default contact avatar tile/icon (normal state).
- Important symbols/configuration: 53x53 rounded-square panel with two green gradients (`SVGID_1_`, `SVGID_2_`) and a foreground silhouette path.
- Dependencies/integration role: pure SVG paths/gradients; likely used as fallback avatar in contact list items.
- Risks: fine silhouette geometry can blur at non-integer scaling; duplicated gradient IDs are safe per-file but collide if SVGs are inlined into one DOM.
- Study notes: compare with highlight variant to isolate state-change styling delta.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_contact_default_icon_highlight_53x53px.svg`
- Purpose: highlighted/selected state of the default contact icon.
- Important symbols/configuration: same structure as default icon, but top gradient (`SVGID_1_`) transitions to white for stronger highlight.
- Dependencies/integration role: drop-in state asset replacement for selected/focused contact rows.
- Risks: maintaining two near-identical files can cause drift; small coordinate differences can produce subtle flicker on state toggle.
- Study notes: candidate for programmatic tinting/state effects instead of duplicate geometry if maintainability becomes a concern.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_contact_list_divider_360x76px.svg`
- Purpose: simple divider/overlay strip behind or between contact rows.
- Important symbols/configuration: single `rect` (360x76) with `opacity="0.2"` white fill.
- Dependencies/integration role: minimal SVG primitive; acts as reusable list-separator visual element.
- Risks: blend result depends fully on underlying background color/texture.
- Study notes: very cheap render path; good control sample versus more complex themed assets.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_contact_list_highlighter_357x80px.svg`
- Purpose: row highlight background for selected/active contact entry.
- Important symbols/configuration: horizontal linear gradient (`#46F200` to `#94FF69`) filling a `357x80` rect.
- Dependencies/integration role: SVG gradient fill; likely paired with row selection interactions.
- Risks: width `357` (not full 360) implies intentional inset; incorrect anchoring can leave edge gaps.
- Study notes: useful for validating pixel-alignment and clipping behavior in list delegates.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_contact_status_idle_27x47.svg`
- Purpose: contact-side status badge for “idle”.
- Important symbols/configuration: semicircular right-side capsule silhouette, layered metallic ring gradients, orange/yellow inner status core.
- Dependencies/integration role: multi-layer SVG with several gradients (`SVGID_1_..SVGID_7_`); intended as state-specific indicator icon.
- Risks: many small layered paths can alias when downscaled; color semantics must stay consistent with other status assets.
- Study notes: geometry is shared pattern with online/offline variants; only core color block differs.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_contact_status_offline_27x47.svg`
- Purpose: contact-side status badge for “offline”.
- Important symbols/configuration: same badge/ring geometry as idle, but center uses red tones (`#BD0700`, `#F25757`).
- Dependencies/integration role: state asset switched by presence/status logic in UI.
- Risks: near-duplicate files increase maintenance burden; accidental mismatch in shared gradients can make states visually inconsistent.
- Study notes: good reference for verifying that only semantic color channels change across status states.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_contact_status_online_27x47.svg`
- Purpose: contact-side status badge for “online”.
- Important symbols/configuration: same shell as idle/offline, center uses green tones (`#09AA00`/`#4DCC46` family).
- Dependencies/integration role: state-specific visual used in contact presence UI.
- Risks: if state mapping is color-only, accessibility for color-vision deficiencies may be limited.
- Study notes: trio (online/offline/idle) is a clean dataset for measuring resource swap overhead in benchmarks.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_scroll_5x80px.svg`
- Purpose: vertical scrollbar track/background strip.
- Important symbols/configuration: narrow `5x80` rect with vertical gradient (`SVGID_1_`).
- Dependencies/integration role: simple themed scroll track asset for list/viewport UI.
- Risks: very thin width magnifies subpixel rendering artifacts on scaling.
- Study notes: compare with thumb asset to reconstruct full scrollbar composition.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_scrollbar_5x14px.svg`
- Purpose: scrollbar thumb/handle block.
- Important symbols/configuration: single solid rect (`5x14`, `#41E600`).
- Dependencies/integration role: paired with `lime_scroll_5x80px.svg` to form complete themed scrollbar.
- Risks: no gradient/shadow means low depth cue; may be hard to see on similarly bright backgrounds.
- Study notes: rendering cost is negligible, useful as baseline primitive in paint benchmarks.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_status_field_left_14x24px.svg`
- Purpose: left cap of a segmented status field/pill control.
- Important symbols/configuration: curved left geometry, multiple helper paths, primary vertical green gradient (`SVGID_1_`) with top/bottom tone accents.
- Dependencies/integration role: intended to tile with middle/right pieces to build variable-width status bars.
- Risks: seam artifacts can appear at joins if adjacent slices are misaligned by 1px.
- Study notes: explicit construction hints at 3-slice scalable UI pattern.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_status_field_middle_10x24px.svg`
- Purpose: stretchable center segment of the status field.
- Important symbols/configuration: `10x24` rect-based slice; central gradient fill plus fixed top (`#38BF00`) and bottom (`#8BF261`) bands.
- Dependencies/integration role: repeated or stretched between left/right caps for dynamic width.
- Risks: vertical band colors must match cap edges exactly to avoid visible seams.
- Study notes: this is the key tileable piece for length variation with minimal geometry cost.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_status_field_right_14x24px.svg`
- Purpose: right cap of the segmented status field.
- Important symbols/configuration: mirrored curved geometry with gradient (`SVGID_1_`) and highlight/shadow strips.
- Dependencies/integration role: completes left+middle+right composite status field component.
- Risks: cap curvature depends on exact target height (`24`); scaling non-uniformly can distort shape.
- Study notes: inspect alongside left cap to verify mirrored tonal balance and edge continuity.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_topbar_356x96px.svg`
- Purpose: portrait-width themed top bar.
- Important symbols/configuration: layered green gradient polygons (`SVGID_1_`, `SVGID_2_`), dark bottom strip, translucent white diagonal sheen polygons.
- Dependencies/integration role: header/background asset for top UI region in portrait layout.
- Risks: diagonal shine polygons may clip unexpectedly if container height differs from 96px.
- Study notes: composed from simple polygons, good for benchmarking gradient + alpha compositing.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_topbar_horisontal_636x96px.svg`
- Purpose: landscape-width top bar variant.
- Important symbols/configuration: same layered topbar construction as portrait, resized to `636x96`.
- Dependencies/integration role: orientation-specific header asset for horizontal scenes.
- Risks: duplicated logic across two files can diverge over time; “horisontal” naming inconsistency may affect automated lookups if strict conventions are expected.
- Study notes: good case for comparing fixed-height, variable-width theming assets.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_user_default_icon_84x68px.svg`
- Purpose: larger default user/profile card icon (likely current user panel).
- Important symbols/configuration: rounded rectangular panel with green gradients, left-side extension logic in path (accommodating circular status area), central silhouette-like shape.
- Dependencies/integration role: fallback user avatar asset used in profile/header contexts.
- Risks: mixed rectangular + circular contour can expose aliasing on non-native scaling.
- Study notes: structurally similar to contact default icon but with larger, composite layout.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_user_status_idle_24x24px.svg`
- Purpose: circular user status icon for “idle”.
- Important symbols/configuration: concentric ring gradients (`SVGID_1_..SVGID_4_`), orange core (`#FF901F`), highlight/shadow sub-layer.
- Dependencies/integration role: state indicator likely overlaid near user avatar.
- Risks: many concentric gradients can produce minor banding depending on renderer precision.
- Study notes: shared geometry pattern with online/offline variants enables state swap benchmarking.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_user_status_offline_24x24px.svg`
- Purpose: circular user status icon for “offline”.
- Important symbols/configuration: same ring structure as idle, red center palette (`#BD0700`, `#E35D58`, `#F25757`).
- Dependencies/integration role: selected by user presence status logic.
- Risks: file-level duplication across states increases update overhead if base ring styling changes.
- Study notes: good candidate for templating (shared base + color token) in future asset pipelines.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/resources/lime_SVG/lime_user_status_online_24x24px.svg`
- Purpose: circular user status icon for “online”.
- Important symbols/configuration: identical structure to other user status icons; green center palette (`#09B300`, `#09AA00`, `#4DCC46`).
- Dependencies/integration role: presence indicator for active/online state.
- Risks: color-only state signaling may need supplemental shape/text for accessibility in product UI (outside benchmark scope).
- Study notes: completes 3-state user presence set; useful for validating consistent geometry and only color-delta changes.

