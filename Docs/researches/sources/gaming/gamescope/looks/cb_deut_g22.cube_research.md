# Research: sources/gaming/gamescope/looks/cb_deut_g22.cube

Source group: `group-017858-b229866a9eb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamescope/looks/cb_deut_g22.cube`

- **Purpose**: 3D LUT data file for a deuteranopia-oriented look profile (inferred from `cb_deut_*`) targeting a **gamma-2.2 style pipeline** (inferred from `g22`).
- **Key configuration/symbols**:
  - `LUT_3D_SIZE 11` → 11×11×11 grid (expected **1331** RGB entries).
  - Entries are normalized RGB triplets in `[0,1]`.
- **Data characteristics**:
  - Many low-channel regions are heavily compressed/clamped (frequent `0.0000000`), with strong non-linear remapping.
  - High-end values often saturate at `1.0`, indicating aggressive highlight/gamut boundary handling.
- **Dependencies**:
  - Requires a `.cube` parser/loader in Gamescope’s color pipeline.
  - Correct results depend on using it in the intended transfer function context (`g22`), not PQ.
- **Integration role**:
  - Acts as a selectable “look” asset under `looks/`; likely paired with other color-blind profiles and transfer-function variants.
- **Risks**:
  - Lower LUT resolution (11) can introduce interpolation/banding artifacts versus higher-resolution LUTs.
  - Misapplying this LUT in PQ/HDR paths can distort luminance and hue strongly.
- **Study notes**:
  - Validate entry count and parse ordering assumptions in loader.
  - A/B against `cb_deut_pq.cube` to isolate transfer-function effects from deficiency-model effects.

---

## `sources/gaming/gamescope/looks/cb_deut_pq.cube`

- **Purpose**: Deuteranopia-oriented 3D LUT for a **PQ-encoded** pipeline (from `pq` filename).
- **Key configuration/symbols**:
  - `LUT_3D_SIZE 17` → 17×17×17 grid (expected **4913** RGB entries).
  - Normalized float triplets; tiny floor values (`0.0000007`) appear frequently, likely to avoid exact zeros in PQ shaping.
- **Data characteristics**:
  - Much denser than `g22` variant; better fidelity for non-linear HDR/PQ mapping.
  - Contains many near-identity/saturated regions at the high end (`1.0000000`), plus non-linear channel warping in mid/low ranges.
- **Dependencies**:
  - Needs Gamescope path that interprets LUT in the same EOTF/OETF domain as authored (PQ).
  - Dependent on trilinear interpolation quality due to high dynamic-range remap sensitivity.
- **Integration role**:
  - HDR/PQ companion to the `g22` deuter profile; likely selected by pipeline/output mode.
- **Risks**:
  - If loaded in SDR/gamma domain, color and brightness become invalid.
  - Large static asset: prone to silent corruption/truncation; parser should enforce full entry count.
- **Study notes**:
  - Confirm loader’s domain expectations (scene-linear vs display-referred PQ stage).
  - Compare perceptual smoothness vs `g22` to justify memory/perf trade-off of 17^3 LUT.

---

## `sources/gaming/gamescope/looks/cb_prot_g22.cube`

- **Purpose**: Protanopia-oriented 3D LUT (from `cb_prot_*`) for gamma-2.2 workflows (`g22`).
- **Key configuration/symbols**:
  - `LUT_3D_SIZE 11` → expected **1331** samples.
  - Normalized RGB outputs with substantial non-linear remapping and frequent endpoint clamping.
- **Data characteristics**:
  - Similar structural pattern to `cb_deut_g22` (same LUT size/domain) but different channel remap behavior, especially in red/green-sensitive regions (as expected for protan vs deutan compensation/simulation).
- **Dependencies**:
  - Same `.cube` runtime loader/interpolator path as other look assets.
  - Must be applied in gamma-2.2 path, not PQ.
- **Integration role**:
  - Completes color-vision-deficiency profile set for SDR-like pipelines; likely user-selectable mode.
- **Risks**:
  - 11^3 resolution may limit smoothness in gradients.
  - Wrong profile selection (`prot` vs `deut`) can reduce usability for target users.
- **Study notes**:
  - Cross-diff with `cb_deut_g22.cube` to understand deficiency-specific shifts.
  - Add validation scripts: header check, exact sample count, min/max range, monotonic sanity checks on grayscale path.

