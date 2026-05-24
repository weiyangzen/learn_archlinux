# Research: sources/graphics/mesa/docs/spirv/index.rst

Source group: `group-020633-2ee061109f65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/docs/spirv/index.rst`

### Purpose
Documents Mesa’s SPIR-V debugging workflow for Vulkan shaders: how to capture incoming SPIR-V binaries and how to replace them at runtime for debugging/testing.

### Important symbols / configuration
- `spirv_to_nir`: named as Mesa’s translation path from SPIR-V to internal NIR.
- `MESA_SPIRV_DUMP_PATH`: directory target for shader capture output.
- `MESA_SPIRV_READ_PATH`: directory source for runtime shader replacement.
- `MESA_SPIRV_LOG_LEVEL=info`: enables replacement log messages to `stderr`.
- `MESA_SHADER_CACHE_DISABLE=1`: typically required so capture/replacement logic actually triggers.
- Filename convention: `<BLAKE3-hash>.<stage-ext>` (e.g., `.vert`, `.frag`).

### Dependencies
- Runtime context: Vulkan app (example uses `vkcube`) running on Mesa.
- External tooling for edit/rebuild loop:
- `spirv-cross` (from Vulkan SDK or package manager) for SPIR-V -> GLSL conversion.
- `glslang` for GLSL -> SPIR-V recompilation.

### Integration role
- Serves as operational documentation for shader-level debugging without app source changes.
- Connects Mesa runtime env-var controls with an iterative workflow: capture -> inspect/edit -> rebuild -> inject.
- Defines deterministic shader identity via BLAKE3 naming, enabling exact replacement matching.

### Risks / caveats
- Shader cache can bypass both dump and replacement if not disabled.
- Replacement requires exact hash+stage filename match; any mismatch silently prevents intended override.
- Recompiled shaders may need extra compiler flags (example notes `--auto-map-locations`).
- Logging is opt-in via `MESA_SPIRV_LOG_LEVEL`; without it, replacement behavior is less observable.
- Minor doc typo risk: comment says `spriv-cross` once, while command uses `spirv-cross`.

### Study notes
- Key mental model: Mesa interception is file-based and hash-addressed, not app-name or path based.
- Fastest reproducible loop is the two provided one-liners (`DUMP_PATH` then `READ_PATH` with cache disabled).
- For troubleshooting, first verify cache disable + filename hash/stage correctness + `LOG_LEVEL=info` output.

