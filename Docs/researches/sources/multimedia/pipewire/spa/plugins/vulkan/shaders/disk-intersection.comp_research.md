# Research: sources/multimedia/pipewire/spa/plugins/vulkan/shaders/disk-intersection.comp

Source group: `group-025605-55329910f64e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/vulkan/shaders/disk-intersection.comp`
- **Purpose**: Shadertoy-style scene shader that ray-intersects many oriented disks and accumulates stylized color bands.
- **Important symbols/config**:
  - `SC` scale factor (`3.0`) used to spread scene geometry.
  - `intersectCoordSys(...)` computes ray hit in disk-local planar coordinates (`t,s,r`-like tuple).
  - `hash3(float)` pseudo-random disk placement per index.
  - `shade(vec4 res)` procedural ring/stripe coloring animated by `iTime`.
  - `render(ro, rd)` loops `i=0..63`, tests disk hit (`dot(tmp.yz,tmp.yz)<1.0 && tmp.x>0.0`), accumulates color.
  - `mainImage(...)` camera orbit + ray setup; `mainVR(...)` VR entrypoint variant.
- **Dependencies**:
  - Expects Shadertoy globals (`iTime`, `iResolution`) and host-provided `main()` wrapper.
  - Uses GLSL math intrinsics (`cross`, `dot`, `atan`, `smoothstep`, etc.).
- **Integration role**: Included by `main.comp` as the active `mainImage` implementation.
- **Risks**:
  - Heavy per-pixel loop (64 intersections) can be expensive.
  - Disk orientation uses `cross(u, up)`; if nearly parallel to up vector, normalization can become unstable.
- **Study notes**:
  - Good example of local-coordinate intersection via linear-system formulation.
  - Contains an alternate “faster/ugly” intersection path in `#if 0` block for comparison.

### `sources/multimedia/pipewire/spa/plugins/vulkan/shaders/filter-color.comp`
- **Purpose**: Fragment-style image filter demo that splits screen into four vertical effect regions.
- **Important symbols/config**:
  - Samples `iChannel0` at normalized coords `p = fragCoord / iResolution`.
  - Regions by `p.x`: desaturate, invert, chromatic aberration, channel swap.
  - Draws white separator lines using `mod(...)` checks.
- **Dependencies**:
  - Requires host globals `iResolution` and sampler `iChannel0`.
  - Meant to be included into a compute wrapper, not standalone.
- **Integration role**: Included by `filter.comp` as active `mainImage`.
- **Risks**:
  - Desaturate path `vec4((r+g+b)/3.)` overwrites alpha with grayscale value.
  - Fixed aberration offset (`0.01`) is resolution-dependent and may look inconsistent across sizes.
- **Study notes**:
  - Clear minimal example of Shadertoy-style filter logic ported into Vulkan compute flow.

### `sources/multimedia/pipewire/spa/plugins/vulkan/shaders/filter.comp`
- **Purpose**: Vulkan compute shader wrapper that provides Shadertoy-like uniforms and dispatches included filter code.
- **Important symbols/config**:
  - `#version 450`, `GL_ARB_separate_shader_objects`.
  - Workgroup: `32x32`.
  - Bindings:
    - `set=0,binding=0`: `image2D resultImage` (`rgba32f`).
    - `set=0,binding=1`: `sampler2D iChannel0`.
  - Push constants: `time`, `frame`, `width`, `height`.
  - Converts `gl_GlobalInvocationID` to `coord`, calls `mainImage(outColor, coord)`, writes via `imageStore`.
  - Includes `filter-color.comp` (others commented out).
- **Dependencies**:
  - Requires descriptor set layout and push-constant layout matching host pipeline.
- **Integration role**: Primary compute entrypoint for filter pipeline; bridges runtime state to effect code.
- **Risks**:
  - Y-flip expression `iResolution.y - gl_GlobalInvocationID.y` can produce edge off-by-one behavior at top row.
  - `rgba32f` output may be overkill bandwidth-wise depending on pipeline needs.
- **Study notes**:
  - Demonstrates reusable “host wrapper + interchangeable include” shader architecture.

### `sources/multimedia/pipewire/spa/plugins/vulkan/shaders/filter.spv`
- **Purpose**: Compiled SPIR-V binary corresponding to `filter.comp` + included filter implementation.
- **Important symbols/config (visible in embedded names)**:
  - Entry `main`, helper `mainImage`.
  - Resources `resultImage`, `iChannel0`, push-constant block `Constants`.
  - Workgroup metadata and separate-shader-object extension strings present.
- **Dependencies**:
  - Must match Vulkan pipeline layout used by host (bindings/push constants/workgroup assumptions).
- **Integration role**: Runtime-consumable artifact for execution without GLSL compilation at load time.
- **Risks**:
  - Hard to review manually; source of truth should remain GLSL files.
  - Possible source/binary drift if rebuild process is inconsistent.
- **Study notes**:
  - Use SPIR-V disassembly tools for precise validation (`spirv-dis`, reflection tools) when auditing.

### `sources/multimedia/pipewire/spa/plugins/vulkan/shaders/main.comp`
- **Purpose**: General compute wrapper for procedural scene shaders; currently activates `disk-intersection.comp`.
- **Important symbols/config**:
  - Same core structure as `filter.comp`: GLSL 450, `32x32` local size, push constants (`time/frame/width/height`), Shadertoy globals, `mainImage` dispatch.
  - Output only: `binding=0` `image2D resultImage` (`rgba32f`).
  - Includes `disk-intersection.comp`; many alternative scene includes commented out.
- **Dependencies**:
  - Requires pipeline push constants and storage image binding.
  - Included shader must provide `mainImage(...)`.
- **Integration role**: Host-facing entrypoint for procedural demo/effect rendering path.
- **Risks**:
  - Same coordinate flip/off-by-one concern as `filter.comp`.
  - Large workgroup size may reduce occupancy on some GPUs depending on register/shared usage.
- **Study notes**:
  - Serves as template for swapping procedural scenes by include toggles.

### `sources/multimedia/pipewire/spa/plugins/vulkan/shaders/main.spv`
- **Purpose**: Compiled SPIR-V for `main.comp` with `disk-intersection` code inlined.
- **Important symbols/config (from name table)**:
  - Contains scene functions: `intersectCoordSys`, `hash3`, `shade`, `render`, `mainImage`, plus compute `main`.
  - Includes push constants (`Constants`) and `resultImage` resource metadata.
- **Dependencies**:
  - Vulkan runtime expects exact descriptor/push-constant compatibility with source wrapper.
- **Integration role**: Deployment/runtime binary counterpart of procedural scene GLSL.
- **Risks**:
  - Binary opacity makes debugging and code review difficult without disassembly.
  - Potential mismatch risk if GLSL changed but SPIR-V artifact not regenerated.
- **Study notes**:
  - Symbol presence confirms inclusion of full disk-intersection pipeline logic in compiled module.

