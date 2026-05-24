# Research: sources/desktop/kwin/src/plugins/colorblindnesscorrection/shaders/colorblindnesscorrection.frag

Source group: `group-011292-1e98432f4ea5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/colorblindnesscorrection/shaders/README`

- **Purpose**: Documents that the shader set performs color-vision-deficiency correction with adjustable intensity for protanopia, deuteranopia, and tritanopia.
- **Important config/symbols**: The correction approach is attributed to the Daltonize algorithm source (`daltonize.org`), and licensing is explicitly **CC0**.
- **Dependencies**: Conceptual dependency on Daltonize math/model; no code-level dependencies in this file.
- **Integration role**: Serves as provenance/licensing/context for shader behavior used by the KWin colorblindness correction plugin.
- **Risks**:
  - External algorithm link may become unavailable.
  - README is high-level only; no explicit parameter ranges or expected visual tradeoffs.
- **Study notes**: Treat this as intent + licensing authority; verify actual behavior from `.frag` files and plugin-side uniform setup.

---

### `sources/desktop/kwin/src/plugins/colorblindnesscorrection/shaders/colorblindnesscorrection.frag`

- **Purpose**: Main correction fragment shader: samples source color, applies color management + saturation stage, simulates deficiency-space transform, computes correction, and outputs adjusted color with configurable intensity.
- **Important symbols/configuration**:
  - **Uniforms**: `sampler`, `modulation`, `intensity`, `defectMatrix`.
  - **Constants**: `srgbToLMS` (RGB→LMS transform), `errorMat` (error projection/compensation matrix).
  - **Pipeline core**:
    1. `texture2D` sample
    2. `sourceEncodingToNitsInDestinationColorspace`
    3. `adjustSaturation`
    4. LMS conversion + `defectMatrix` application
    5. Error/correction computation scaled by `intensity`
    6. Apply `modulation`
    7. `nitsToDestinationEncoding` output
- **Dependencies**:
  - `#include "saturation.glsl"`
  - `#include "colormanagement.glsl"`
  - Host/plugin code must provide correct `defectMatrix` per deficiency type and tuned `intensity`.
- **Integration role**: Core visual effect shader for the plugin; relies on compositor color pipeline conventions (nits/encoding conversion and modulation stage).
- **Risks**:
  - Correction quality is highly sensitive to `defectMatrix` correctness and parameter tuning.
  - Uses both `out vec4 fragColor;` and `gl_FragColor`; declared output is unused, which can be fragile depending on GLSL profile/compiler settings.
  - Assumes specific color-space path (sRGB/LMS + nits conversion); mismatched upstream color management may skew results.
- **Study notes**:
  - Verify how each deficiency matrix is defined on the C++ side.
  - Confirm expected `intensity` range and clamping policy.
  - Check shader compile mode/profile handling for `gl_FragColor` compatibility.

---

### `sources/desktop/kwin/src/plugins/colorblindnesscorrection/shaders/monochrome.frag`

- **Purpose**: Minimal pass-through shader variant that performs color-management conversion and saturation adjustment, then outputs result (no daltonization correction math here).
- **Important symbols/configuration**:
  - **Uniforms**: `sampler`.
  - Includes and calls:
    - `sourceEncodingToNitsInDestinationColorspace`
    - `adjustSaturation`
    - `nitsToDestinationEncoding`
- **Dependencies**:
  - `#include "colormanagement.glsl"`
  - `#include "saturation.glsl"`
- **Integration role**: Utility/simple effect path in the same plugin shader set, likely used when only monochrome/saturation behavior is needed.
- **Risks**:
  - Same `fragColor` declared-but-unused + `gl_FragColor` output compatibility concern.
  - Final appearance depends entirely on shared saturation/color-management helpers and their runtime parameters.
- **Study notes**:
  - Compare with correction shader to isolate what is shared infrastructure vs. daltonization-specific logic.
  - Validate whether saturation parameters come from global effect settings or plugin-local controls.

