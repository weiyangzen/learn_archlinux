# Research: sources/desktop/gtk/testsuite/gsk/offload/yuv-variants-without-color.offload

Source group: `group-010755-8ebcc6257077`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gsk/offload/background.node`
- **Purpose:** Defines 4 subsurface scenarios to validate when a texture+background can be offloaded.
- **Key config/integration/risk:** Uses `subsurface`, `color` background, `texture: memory (BGRA8p 13x17)`, plus `debug` wrappers; cases intentionally test blockers (`red` background, extra child content) vs allowed deep texture path. Risk is heuristic brittleness around “single texture + simple background” assumptions.

### `sources/desktop/gtk/testsuite/gsk/offload/background.offload`
- **Purpose:** Golden expected offload decisions for `background.node`.
- **Key config/integration/risk:** Case `0` and `3` offload (`3` is `raised` above `0`), `1` and `2` do not; encodes background bounds and z-order chain (`above`). Any compositor/offload rule change will require updating this oracle.

### `sources/desktop/gtk/testsuite/gsk/offload/background2.diff`
- **Purpose:** Expected damage region snapshot between two frames.
- **Key config/integration/risk:** Single rect `0 0 50 50` suggests stable offload area despite scene change; sensitive to damage-tracking policy changes.

### `sources/desktop/gtk/testsuite/gsk/offload/background2.node`
- **Purpose:** Baseline frame: black background + texture inside subsurface.
- **Key config/integration/risk:** Minimal offload-friendly graph (`subsurface -> container(color+texture)`); serves as frame 1 input for incremental/offload persistence test.

### `sources/desktop/gtk/testsuite/gsk/offload/background2.node2`
- **Purpose:** Frame 2 variant adds top-level red overlay outside subsurface.
- **Key config/integration/risk:** Adds debug-wrapped `color` node “on top” to force ordering change; checks offloaded candidate survives scene stacking changes.

### `sources/desktop/gtk/testsuite/gsk/offload/background2.offload`
- **Purpose:** Frame 1 expected offload state.
- **Key config/integration/risk:** `offloaded, raised` with computed background region; baseline for “was offloaded” transition in frame 2.

### `sources/desktop/gtk/testsuite/gsk/offload/background2.offload2`
- **Purpose:** Frame 2 expected offload continuity.
- **Key config/integration/risk:** `was offloaded` confirms reuse/persistence path instead of reclassification; verifies stable candidate tracking across frame updates.

### `sources/desktop/gtk/testsuite/gsk/offload/bad-transform.node`
- **Purpose:** Stress case with large complex scene and mirrored transform on subsurface content.
- **Key config/integration/risk:** Includes `matrix3d(-1,...)`, many nested clips/masks/textures/transforms; designed to ensure invalid/non-safe transform path prevents offload. High risk area for false positives if transform admissibility checks regress.

### `sources/desktop/gtk/testsuite/gsk/offload/bad-transform.offload`
- **Purpose:** Expected decision for `bad-transform.node`.
- **Key config/integration/risk:** `0: not offloaded` is the safety assertion; guards against attempting direct scanout with incompatible transform/composition.

### `sources/desktop/gtk/testsuite/gsk/offload/clipped.node`
- **Purpose:** Validates that clipped subsurface texture is not offloaded when clip is restrictive.
- **Key config/integration/risk:** Outer `clip 10x10` over `texture 20x20`; dependency on clip intersection logic and offload eligibility rules.

### `sources/desktop/gtk/testsuite/gsk/offload/clipped.offload`
- **Purpose:** Golden for clipped case.
- **Key config/integration/risk:** `not offloaded`; protects against offloading when source/dest clipping path may require compositor blending/cropping.

### `sources/desktop/gtk/testsuite/gsk/offload/complex-clip.node`
- **Purpose:** Tests nested `rounded-clip` + `clip` around subsurface texture.
- **Key config/integration/risk:** Complex clip stack plus background color; expected to block offload due to nontrivial clip semantics.

### `sources/desktop/gtk/testsuite/gsk/offload/complex-clip.offload`
- **Purpose:** Oracle for complex clip path.
- **Key config/integration/risk:** `not offloaded`; regression guard for conservative clip handling.

### `sources/desktop/gtk/testsuite/gsk/offload/composite-after.node`
- **Purpose:** Verifies that a `composite` clear operation *after* subsurface prevents offload.
- **Key config/integration/risk:** Sequence-sensitive graph (`subsurface` then `composite operator: clear`); depends on render-order analysis.

### `sources/desktop/gtk/testsuite/gsk/offload/composite-after.offload`
- **Purpose:** Golden for post-composite ordering.
- **Key config/integration/risk:** `not offloaded`; catches incorrect offload when later blend ops invalidate direct presentation.

### `sources/desktop/gtk/testsuite/gsk/offload/composite-before.node`
- **Purpose:** Control case where `composite` clear happens before subsurface.
- **Key config/integration/risk:** Same actors as previous test but reordered; intended to allow offload since later content is unaffected.

### `sources/desktop/gtk/testsuite/gsk/offload/composite-before.offload`
- **Purpose:** Oracle for pre-composite case.
- **Key config/integration/risk:** `offloaded, raised`; confirms ordering logic distinguishes pre/post compositing dependencies.

### `sources/desktop/gtk/testsuite/gsk/offload/copied-no-offload.node`
- **Purpose:** Tests copy/paste interaction that should disable offload.
- **Key config/integration/risk:** `subsurface` texture followed by top-level `copy { paste }`; offload likely unsafe because content participates in copy graph.

### `sources/desktop/gtk/testsuite/gsk/offload/copied-no-offload.offload`
- **Purpose:** Golden for disallowed copy path.
- **Key config/integration/risk:** `not offloaded`; prevents bypassing copy dependency semantics.

### `sources/desktop/gtk/testsuite/gsk/offload/copy-allows-offload.node`
- **Purpose:** Counterexample showing copy graph that still permits offload.
- **Key config/integration/risk:** `copy` wraps container containing both subsurface and `paste`; tests that specific structural placement is accepted.

### `sources/desktop/gtk/testsuite/gsk/offload/copy-allows-offload.offload`
- **Purpose:** Oracle for allowed copy arrangement.
- **Key config/integration/risk:** `offloaded`; guards nuanced copy/paste eligibility rule (not all copy involvement is disqualifying).

### `sources/desktop/gtk/testsuite/gsk/offload/deep.node`
- **Purpose:** Matrix of deep-tree traversal scenarios for finding offloadable texture.
- **Key config/integration/risk:** Uses `debug`, affine `transform`, single vs multi-child containers, `cross-fade`, `clip`, non-texture gradient. Documents accepted wrappers vs blockers.

### `sources/desktop/gtk/testsuite/gsk/offload/deep.offload`
- **Purpose:** Expected outcomes for six deep scenarios.
- **Key config/integration/risk:** Only cases `0` and `4` offload; others rejected for structure/node-type reasons. Critical for “search depth + allowed node kinds” policy.

### `sources/desktop/gtk/testsuite/gsk/offload/default-cs.node`
- **Purpose:** Tests default color-state handling for dmabuf offload.
- **Key config/integration/risk:** Defines `@cicp`, checks premultiplied RGBA (`RA24`) yes, straight alpha no, and NV12 YUV with explicit CICP yes. Depends on color-representation and alpha-mode validation.

### `sources/desktop/gtk/testsuite/gsk/offload/default-cs.offload`
- **Purpose:** Oracle for default color-state cases.
- **Key config/integration/risk:** Offload pattern `yes/no/yes` across 3 nodes; encodes alpha premultiplication and YUV color-state admissibility.

### `sources/desktop/gtk/testsuite/gsk/offload/move.diff`
- **Purpose:** Expected damage rectangles across moved/resized offloaded texture.
- **Key config/integration/risk:** Two rects (`20,20,16,16` and `40,40,20,20`) indicate old/new footprint invalidation; sensitive to damage union strategy.

### `sources/desktop/gtk/testsuite/gsk/offload/move.node`
- **Purpose:** Frame 1 placement of offload candidate over red background.
- **Key config/integration/risk:** Texture at translated `(20,20)` bounds `16x16`; baseline for motion diff/offload persistence.

### `sources/desktop/gtk/testsuite/gsk/offload/move.node2`
- **Purpose:** Frame 2 moved/expanded destination bounds.
- **Key config/integration/risk:** Translation to `(40,40)` and bounds `20x20` from same 16x16 source texture tests scaling/viewport update behavior.

### `sources/desktop/gtk/testsuite/gsk/offload/move.offload`
- **Purpose:** Frame 1 offload oracle.
- **Key config/integration/risk:** Offloaded dest `20 20 16 16`; baseline state before change.

### `sources/desktop/gtk/testsuite/gsk/offload/move.offload2`
- **Purpose:** Frame 2 offload oracle after movement.
- **Key config/integration/risk:** `was offloaded` with new dest `40 40 20 20`; validates reuse + geometry update.

### `sources/desktop/gtk/testsuite/gsk/offload/nested.node`
- **Purpose:** Validates offload through nested transforms/clips in three independent subsurfaces.
- **Key config/integration/risk:** Cases: scaled transform, nested clips (source cropping), clip+translate; exercises source-rect extraction and transformed destination math.

### `sources/desktop/gtk/testsuite/gsk/offload/nested.offload`
- **Purpose:** Oracle for nested scenarios.
- **Key config/integration/risk:** All three offload with distinct `source`/`dest` rects; confirms clip intersection and transform mapping are correctly propagated.

### `sources/desktop/gtk/testsuite/gsk/offload/not-clipped.node`
- **Purpose:** Control where clip does not constrain texture.
- **Key config/integration/risk:** Clip `50x50` around texture `20x20`; intended to remain offloadable despite clip node presence.

### `sources/desktop/gtk/testsuite/gsk/offload/not-clipped.offload`
- **Purpose:** Oracle for permissive clip case.
- **Key config/integration/risk:** `offloaded`; distinguishes harmless outer clip from restrictive clip tests.

### `sources/desktop/gtk/testsuite/gsk/offload/sidebyside.diff`
- **Purpose:** Damage expectation across two-frame side-by-side layout change.
- **Key config/integration/risk:** Rects indicate partial old/new invalidation regions, useful for compositor damage correctness with multiple planes.

### `sources/desktop/gtk/testsuite/gsk/offload/sidebyside.node`
- **Purpose:** Frame 1 with two adjacent subsurface textures (10x10 and 20x20).
- **Key config/integration/risk:** Both memory textures, translated x positions; baseline for z-order and multiple-offload chain.

### `sources/desktop/gtk/testsuite/gsk/offload/sidebyside.node2`
- **Purpose:** Frame 2 changes first texture position and source type to SVG URL.
- **Key config/integration/risk:** Uses `texture: url(data:image/svg+xml...)`; tests non-memory textures and repositioning while keeping dual-offload behavior.

### `sources/desktop/gtk/testsuite/gsk/offload/sidebyside.offload`
- **Purpose:** Oracle for frame 1 side-by-side.
- **Key config/integration/risk:** Both offloaded, second `raised above: 0`; validates multiple candidate ordering.

### `sources/desktop/gtk/testsuite/gsk/offload/sidebyside.offload2`
- **Purpose:** Oracle for frame 2 side-by-side.
- **Key config/integration/risk:** First remains offloaded with updated dest; second still raised. Notably includes slightly different line format (missing `source:` label before coords), so parser robustness matters.

### `sources/desktop/gtk/testsuite/gsk/offload/simple.node`
- **Purpose:** Basic offload eligibility suite: simple translate, scaled transform, and opacity-wrapped case.
- **Key config/integration/risk:** Three subsurfaces under container; first two should be eligible, opacity (`0.5`) should block direct offload.

### `sources/desktop/gtk/testsuite/gsk/offload/simple.offload`
- **Purpose:** Oracle for simple suite.
- **Key config/integration/risk:** First two offloaded, third not; captures opacity as disqualifier despite otherwise simple texture node.

### `sources/desktop/gtk/testsuite/gsk/offload/source.node`
- **Purpose:** Tests clip-to-source-rect derivation with scaling.
- **Key config/integration/risk:** `clip 4..40` over texture bounds `48x48` backed by 24x24 memory, expecting fractional/source mapping to resolved integer source crop.

### `sources/desktop/gtk/testsuite/gsk/offload/source.offload`
- **Purpose:** Oracle for source-rect extraction.
- **Key config/integration/risk:** Offloaded with `source: 2 2 20 20` and `dest: 4 4 40 40`; validates mapping from logical bounds to texture pixel source.

### `sources/desktop/gtk/testsuite/gsk/offload/start_offloading.diff`
- **Purpose:** Damage region when candidate becomes offloaded in frame 2.
- **Key config/integration/risk:** `16 16 16 16` suggests newly active offloaded area; checks transition bookkeeping.

### `sources/desktop/gtk/testsuite/gsk/offload/start_offloading.node`
- **Purpose:** Frame 1 non-offloadable case.
- **Key config/integration/risk:** Includes `rotate(4)` under clip, which should block offload.

### `sources/desktop/gtk/testsuite/gsk/offload/start_offloading.node2`
- **Purpose:** Frame 2 makes transform admissible.
- **Key config/integration/risk:** Replaces rotation with `translate(16,16)`; should transition to offloaded state.

### `sources/desktop/gtk/testsuite/gsk/offload/start_offloading.offload`
- **Purpose:** Frame 1 oracle.
- **Key config/integration/risk:** `not offloaded`; baseline before eligibility change.

### `sources/desktop/gtk/testsuite/gsk/offload/start_offloading.offload2`
- **Purpose:** Frame 2 oracle.
- **Key config/integration/risk:** Offloaded with expected dest rect; validates start-offloading transition logic.

### `sources/desktop/gtk/testsuite/gsk/offload/stop_offloading.diff`
- **Purpose:** Damage region when previously offloaded candidate stops offloading.
- **Key config/integration/risk:** `15 16 17 17` shows conservative invalidation around changed transform.

### `sources/desktop/gtk/testsuite/gsk/offload/stop_offloading.node`
- **Purpose:** Frame 1 offloadable baseline.
- **Key config/integration/risk:** Clip + pure translate transform; should offload.

### `sources/desktop/gtk/testsuite/gsk/offload/stop_offloading.node2`
- **Purpose:** Frame 2 introduces non-admissible transform.
- **Key config/integration/risk:** Adds `rotate(2)` to translate; expected to disable offload.

### `sources/desktop/gtk/testsuite/gsk/offload/stop_offloading.offload`
- **Purpose:** Frame 1 oracle.
- **Key config/integration/risk:** Offloaded baseline geometry.

### `sources/desktop/gtk/testsuite/gsk/offload/stop_offloading.offload2`
- **Purpose:** Frame 2 oracle after regression to composited path.
- **Key config/integration/risk:** `was offloaded, not offloaded`; verifies downgrade transition bookkeeping.

### `sources/desktop/gtk/testsuite/gsk/offload/transforms.node`
- **Purpose:** Explicit transform admissibility matrix.
- **Key config/integration/risk:** Tests rotate above/below subsurface, `translate3d(..., z!=0)`, and simple 2D `translate(1,2)`; only final case should qualify.

### `sources/desktop/gtk/testsuite/gsk/offload/transforms.offload`
- **Purpose:** Oracle for transform matrix.
- **Key config/integration/risk:** First three `not offloaded`, last offloaded; strong guard for allowed-transform whitelist.

### `sources/desktop/gtk/testsuite/gsk/offload/yuv-variants-with-color.node`
- **Purpose:** Large matrix test of NV12 dmabuf offload across many `color-state` definitions (`@cicp` variants + `srgb`).
- **Key config/integration/risk:** 32 subsurface textures arranged in grid; probes which YUV color-state metadata combinations are considered offload-safe when color handling is available.

### `sources/desktop/gtk/testsuite/gsk/offload/yuv-variants-with-color.offload`
- **Purpose:** Oracle for “with-color” matrix.
- **Key config/integration/risk:** Mixed yes/no across 32 entries (many offloaded, specific blocks rejected). This file is the behavioral contract for color-state compatibility logic and ordering chain across many planes.

### `sources/desktop/gtk/testsuite/gsk/offload/yuv-variants-without-color.node`
- **Purpose:** Same 32-case NV12 matrix as previous file, but intended for environment/path without color processing support.
- **Key config/integration/risk:** Identical structure allows direct comparison against “with-color” oracle to isolate dependency on color-capable pipeline.

### `sources/desktop/gtk/testsuite/gsk/offload/yuv-variants-without-color.offload`
- **Purpose:** Oracle for “without-color” matrix.
- **Key config/integration/risk:** Almost all entries `not offloaded`, with only a small middle block offloaded; demonstrates strict fallback behavior when color pipeline support is limited. Key regression risk is accidental broadening/narrowing of accepted formats.

