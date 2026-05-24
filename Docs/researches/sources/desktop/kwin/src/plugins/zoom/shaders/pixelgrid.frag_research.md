# Research: sources/desktop/kwin/src/plugins/zoom/shaders/pixelgrid.frag

Source group: `group-011433-71a578b5d14b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/zoom/shaders/pixelgrid.frag`

**Purpose**
Implements a pixel-grid zoom effect: samples each source pixel at its center, then darkens near pixel borders to make block boundaries visible at high zoom.

**Important symbols / configuration**
- `uniform sampler2D sampler`: source texture.
- `uniform int textureWidth`, `textureHeight`: explicit texture size used to compute texel coordinates.
- `texcoord0`: incoming UV.
- `smoothstep(0.4, 0.5, max(...))`: controls edge darkening transition thickness.
- `sourceEncodingToNitsInDestinationColorspace()` and `nitsToDestinationEncoding()`: color-management conversion in/out of working space.

**Dependencies**
- `#include "colormanagement.glsl"` for transfer/color-space helpers.
- GLSL 1.40 pipeline (`in`/`out` usage).

**Integration role**
A lightweight post-sample shader for KWin zoom plugin, likely selected when user wants visible pixel structure rather than smoothing/upscaling.

**Risks**
- Hardcoded thresholds (`0.4`, `0.5`) may look too thick/thin depending on zoom and display density.
- Assumes accurate `textureWidth/textureHeight`; mismatch causes sampling artifacts.
- Always blends toward black grid lines (`vec4(0,0,0,1)`), which may be visually harsh in some themes/content.

**Study notes**
Core idea is texel-center quantization + distance-to-center mask; very small shader, good baseline for understanding zoom shader coordinate math before reading upscaler logic.

---

## `sources/desktop/kwin/src/plugins/zoom/shaders/upscaler.frag`

**Purpose**
Implements an xBRZ-style pixel-art upscaler for extreme desktop zoom, preserving diagonal edges and corners better than nearest-neighbor while staying in a color-managed workflow.

**Important symbols / configuration**
- Constants:
  - `BLEND_NONE`, `BLEND_NORMAL`, `BLEND_DOMINANT`: per-corner blend decisions.
  - `STEEPNESS_THRESHOLD` (`2.2`): shallow vs steep diagonal classification.
  - `INTENSITY_WEIGHT` (`1.0`), `COLOR_SIMULARITY_TOLERANCE` (`0.2254`), `DOMINANT_DIRECTION_THRESHOLD` (`3.6`): edge/pattern sensitivity.
- `zoomLevel`: used as `scale` in `scaledFillRatio`, affecting anti-aliased fill boundary behavior.
- `colorDistance()` uses `sourceReferenceLuminance` (from color-management include), working in destination color space nits.
- Neighborhood sampling:
  - Always samples 3x3 core around `C2`.
  - Conditionally samples outer ring (`A*`, `B0/B4`, `C0/C4`, `D0/D4`, `E*`) for gradient tests.
- `blendTypes` (`ivec4`) stores top-left/top-right/bottom-left/bottom-right corner decisions.
- `scaledFillRatio()` computes smooth half-plane coverage for diagonal region fills.

**Dependencies**
- `colormanagement.glsl` for:
  - `sourceEncodingToNitsInDestinationColorspace`
  - `nitsToDestinationEncoding`
  - `sourceReferenceLuminance`
- GLSL 1.40 features and vector comparisons.

**Integration role**
High-quality zoom path in KWin zoom plugin when scaling is large and edge preservation matters (text/icons/pixel edges), complementing simpler modes like pixelgrid/nearest.

**Risks**
- Performance cost: many texture fetches and branch-heavy logic per fragment.
- Precision/robustness risk from exact `vec3` equality checks (`==`, `!=`) after floating-point color conversion; behavior may vary by GPU/driver and subtle color transforms.
- Tuning constants are fixed; content-dependent artifacts (over/under smoothing) are possible.
- Typo-like naming (`COLOR_SIMULARITY_TOLERANCE`, `upwardwardIsDominant`) is harmless but reduces maintainability/readability.

**Study notes**
Read flow in this order: `sampleLinear` -> initial 3x3 sampling -> four corner gradient classifiers -> four blend application blocks. The algorithm is symmetric by quadrant; understanding one corner deeply makes the others straightforward mirrors.

