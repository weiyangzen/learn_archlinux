# Research: sources/gaming/gamescope/src/shaders/shaderfilter.h

Source group: `group-017877-9e64e01e6fab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamescope/src/shaders/ffx_fsr1.h`

- **Purpose:** Vendor shader header (AMD FSR1) providing spatial upscaling (`EASU`), sharpening (`RCAS`), and optional post tools (`LFGA`, `SRTM`, `TEPD`) for GPU pipelines.
- **Important symbols/configuration:**
  - Compile-time feature gates: `FSR_EASU_*`, `FSR_RCAS_*`, `A_GPU`, `A_HALF`, `FSR_RCAS_DENOISE`, `FSR_RCAS_PASSTHROUGH_ALPHA`.
  - Constant builders: `FsrEasuCon`, `FsrEasuConOffset`, `FsrRcasCon`.
  - Core entry points: `FsrEasuF/H`, `FsrRcasF/H/Hx2`; utility entry points: `FsrLfga*`, `FsrSrtm*`, `FsrTepd*`.
  - Hard cap for sharpening lobe: `FSR_RCAS_LIMIT`.
- **Dependencies:**
  - Relies on abstraction/types/macros from `ffx_a.h` (`AF*`, `AH*`, `AU*`, `ARcp*`, `APrx*`, etc.).
  - Requires host shader to implement sampling callbacks (`FsrEasuR/G/B*`, `FsrRcasLoad*`, `FsrRcasInput*`).
  - Assumes normalized color ranges and specific pipeline ordering (EASU then RCAS).
- **Integration role:** This is an include-only algorithm module; gamescope shaders select precision/path via defines and provide callbacks + constants. It is likely shared across backends (GLSL/HLSL variants).
- **Risks:**
  - Misconfigured constants (viewport/input/output mismatch) causes sampling offsets, ringing, or blur.
  - Wrong callback gather semantics can silently break EASU quality.
  - RCAS over-sharpening/noise amplification if denoise and film-grain ordering are wrong.
  - FP16 paths trade precision for speed; banding/instability risk on edge cases.
- **Study notes:** Focus first on `FsrEasuCon` coordinate math and 12-tap neighborhood layout, then `FsrRcasCon` + lobe limiter equations. The optional tools are independent and can be studied last.

---

## `sources/gaming/gamescope/src/shaders/heatmap.h`

- **Purpose:** Debug visualization shader helpers converting HDR luminance to false-color heatmaps (MS WCG style, Lilium style, and a “hard boundary” variant).
- **Important symbols/configuration:**
  - MS WCG stops: `STOP0_NITS ... STOP8_NITS` and matching `STOP*_COLOR`.
  - Lilium thresholds/scaling: `LILIUM_STOP*`, `LILIUM_SCALE_GREYSCALE`, helpers `hdr_heatmap_lilium_fade_in/out`.
  - Mode selectors in `hdr_heatmap`: `compositedebug_Heatmap_Hard`, `compositedebug_Heatmap_MSWCG`, default Lilium.
  - Colorspace branch: `colorspace_is_2020`, matrix use (`rec2020_to_xyz` vs `rec709_to_xyz`), luminance from `xyz.y`.
- **Dependencies:**
  - External uniforms/functions/constants: `checkDebugFlag`, `colorspace_pq`, `rec2020_to_xyz`, `rec709_to_xyz`, debug flag enums.
  - Assumes `inputColor` arrives in scRGB-like linear scale and multiplies by `80.0` to convert to nits.
- **Integration role:** Debug-only color remapping stage in compositor shaders to inspect HDR brightness distribution and clipping zones.
- **Risks:**
  - `hdr_heatmap_impl_ms_wcg` uses `sign(a)-sign(b)` segment masks; this can yield `2.0` in active ranges, potentially doubling contribution unless later clamped.
  - `hdr_heatmap_hard` uses `fit` without explicit clamp in upper segment; large `Y` may extrapolate mix factors and produce out-of-range colors.
  - Accuracy depends on correct upstream colorspace tagging; wrong `colorspace` path misreads luminance.
- **Study notes:** Verify expected output range and whether downstream clamps/saturates debug color. If not, consider clamping segment weights or lerp factors.

---

## `sources/gaming/gamescope/src/shaders/shaderfilter.h`

- **Purpose:** Tiny helper for decoding per-layer shader filter mode from a packed bitfield uniform.
- **Important symbols/configuration:**
  - `shader_filter_max_bits = 4` defines nibble width per layer.
  - `get_layer_shaderfilter(layerIdx)` extracts `4` bits from `u_shaderFilter` at offset `layerIdx * 4`.
- **Dependencies:**
  - External uniform `u_shaderFilter`.
  - GLSL `bitfieldExtract`.
- **Integration role:** Centralized bit packing contract between CPU-side layer configuration and shader-side per-layer filter selection.
- **Risks:**
  - Hardcoded 4-bit schema limits to 16 filter IDs.
  - No bounds checks on `layerIdx`; invalid indices can read unintended bits.
  - CPU and shader packing must stay exactly aligned.
- **Study notes:** Track where `u_shaderFilter` is written on CPU side to confirm layer ordering and enum mapping for filter IDs.

