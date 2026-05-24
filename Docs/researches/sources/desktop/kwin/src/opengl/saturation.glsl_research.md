# Research: sources/desktop/kwin/src/opengl/saturation.glsl

Source group: `group-011284-f5974e873f62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/opengl/icc_shader.cpp`
- **Purpose:** Implements GPU-side ICC color conversion setup by mapping `IccProfile` data into shader uniforms and LUT textures for the `icc.frag` pipeline.
- **Important symbols/config:**
  - `lutSize = 1 << 12` (4096 samples) for 1D LUT discretization.
  - `IccShader::create()` loads `:/opengl/icc.frag` via `ShaderManager` with `ShaderTrait::MapTexture`.
  - `setProfile(...)` builds/caches transform state (`m_toXYZD50`, `m_B`, `m_matrix2`, `m_M`, `m_C`, `m_A`) keyed by profile/input/intent.
  - Three profile handling paths:
    1. **BToA tag path** (if tag exists and no MHC2 matrix): decodes ICC op chain into optional B/M/A 1D LUTs, `matrix2`, and C 3D LUT.
    2. **MHC2 path:** uses `wireColor.fromXYZ() * mhc2Matrix * input.toXYZ()`, plus A LUT from wire transfer + optional `vcgt`.
    3. **Fallback path:** linearized matrix conversion + inverse transfer LUT (+ optional `vcgt`).
- **Dependencies:** `IccProfile`, `ColorDescription`, `ColorTransformation`, `ColorLUT3D`, `GlLookUpTable`, `GlLookUpTable3D`, `GLShader`, OpenGL texture binding APIs.
- **Integration role:** Called from render path through `setUniforms(...)`, which binds uniforms and LUT textures on texture units `1..4`, resets to unit `0`, and provides transfer/luminance params for fragment shader evaluation.
- **Risks / edge points:**
  - `setProfile` failure is intentionally ignored in `setUniforms` (comment says transient GPU reset), so one frame may run with stale/default state.
  - ICC op-chain parsing is strict; any unsupported extra op logs critical and aborts representation.
  - In the `m_M` absent branch, `msampler` is set to `1` while `M` uses texture unit `2` when present; likely benign with `msize=0`, but worth validating against shader logic.
- **Study notes:** This file is the core bridge between high-level color management objects and concrete GL shader resources; understanding `icc.frag` is the next step to verify uniform semantics and “size==0 means bypass” behavior.

### `sources/desktop/kwin/src/opengl/icc_shader.h`
- **Purpose:** Declares `IccShader`, a stateful wrapper around `GLShader` for ICC transform uniforms/LUT resources.
- **Important symbols/config:**
  - Public API: `create()`, `shader()`, `setUniforms(...)`.
  - Private cache updater: `setProfile(...)`.
  - Cached state fields: current profile/input/intent plus transform pieces (`m_toXYZD50`, `m_B`, `m_matrix2`, `m_M`, `m_C`, `m_A`).
  - `Locations` struct stores uniform locations for source sampler, matrices, LUT sizes, and sampler indices.
- **Dependencies:** `core/colorspace.h`, Qt math types (`QMatrix4x4`), forward-declared GL/LUT/profile classes.
- **Integration role:** Provides a reusable per-shader object that avoids rebuilding LUT/matrix data unless profile-relevant inputs change.
- **Risks:** `m_inputColor` defaults to `ColorDescription::sRGB`; correctness depends on callers always passing the actual input description before draw.
- **Study notes:** Header confirms design intent: split expensive profile conversion (`setProfile`) from per-draw uniform emission (`setUniforms`).

### `sources/desktop/kwin/src/opengl/saturation.glsl`
- **Purpose:** Utility GLSL function to apply saturation control while preserving alpha.
- **Important symbols/config:**
  - Uniforms: `saturation` (blend factor), `primaryBrightness` (RGB weights for luminance proxy).
  - `adjustSaturation(vec4 color)` computes `Y = dot(color.rgb, primaryBrightness)` and returns `mix(vec3(Y), color.rgb, saturation)`.
- **Dependencies:** Assumes host shader sets both uniforms consistently with the active color primaries.
- **Integration role:** Likely included/shared by compositor shaders that need user/scene saturation adjustment.
- **Risks:** No clamp on `saturation`; out-of-range values intentionally or accidentally can overshoot/desaturate beyond [0,1]. Visual correctness depends on `primaryBrightness` matching source color space.
- **Study notes:** This is luminance-preserving interpolation, not perceptually uniform saturation in a nonlinear color appearance model.

### `sources/desktop/kwin/src/opengl/sdf.glsl`
- **Purpose:** GLSL signed-distance helpers for procedural shape composition.
- **Important symbols/config:**
  - `sdfRoundedBox(...)`: distance to a rounded rectangle with per-corner radii packed in `vec4 radius`.
  - `sdfSubtract(f1, f2)`: CSG subtraction via `max(f1, -f2)`.
- **Dependencies:** Pure math helpers; no uniforms/internal state.
- **Integration role:** Reusable include for fragment shaders drawing antialiased rounded geometry/masks.
- **Risks:** Assumes radius/extents are coherent; invalid radius/extents combinations may produce unexpected distance fields.
- **Study notes:** Corner selection logic is quadrant-based (`p` sign checks), so radius order/orientation must match the caller’s coordinate convention.

