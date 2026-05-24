# Research: sources/gaming/gamescope/looks/cb_trit_g22.cube

Source group: `group-017859-ed5f125c9443`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamescope/looks/cb_prot_pq.cube`
- **Purpose:** 3D color transform LUT for a color-vision profile variant, likely protan-related (`cb_prot`) in a PQ/HDR-oriented domain (`pq` from filename).
- **Important symbols/config:** `LUT_3D_SIZE 17` implies a 17×17×17 grid (4913 RGB triplets expected after header), values normalized to `[0,1]` with frequent floor values like `0.0000007`.
- **Dependencies:** Requires a `.cube`-compatible 3D LUT loader and interpolation path in Gamescope’s “looks” pipeline; assumes correct axis ordering by the consumer.
- **Integration role:** Acts as a runtime color remap table (likely accessibility/correction look) applied after/within tone/color management stages.
- **Risks:**
  - Strong channel suppression/clamping patterns (many near-zero entries in one channel and many `1.0` plateaus) can cause hue clipping, banding, or highlight tint shifts if interpolation/ordering is wrong.
  - Nonzero black floor can slightly lift blacks.
  - If applied in the wrong transfer domain (PQ vs linear/sRGB), output can be severely incorrect.
- **Study notes:** Verify entry count and axis order against parser docs, then A/B test on ramps, skin tones, and saturated primaries in HDR PQ workflow.

## `sources/gaming/gamescope/looks/cb_trit_g22.cube`
- **Purpose:** 3D color transform LUT for a tritan-related profile (`cb_trit`) with gamma-2.2-oriented source domain (`g22` from filename).
- **Important symbols/config:** `LUT_3D_SIZE 11` implies an 11×11×11 grid (1331 RGB triplets expected), normalized float entries with many hard zeros/plateaus in some regions.
- **Dependencies:** Same `.cube` LUT parsing/interpolation dependency; correct transfer-domain usage is critical (gamma 2.2 assumption from name).
- **Integration role:** Lower-resolution accessibility/correction look used in Gamescope’s color pipeline for SDR/gamma-style content.
- **Risks:**
  - Coarser grid (`11`) increases interpolation error risk versus `17`, especially on smooth gradients.
  - Extended zeroed regions and abrupt transitions can introduce contouring or hue discontinuities.
  - Misapplication in non-gamma-2.2 space will distort luminance/chroma balance.
- **Study notes:** Validate parser axis convention and count, then test with grayscale ramps and blue/yellow discriminability scenes (tritan-sensitive content) to inspect artifacts.

