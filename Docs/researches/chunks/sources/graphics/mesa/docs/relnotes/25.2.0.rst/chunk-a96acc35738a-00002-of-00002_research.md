## Chunk Notes: `sources/graphics/mesa/docs/relnotes/25.2.0.rst` (partial)

### Purpose
This chunk is part of Mesa 25.2.0 release notes, specifically a contributor-by-contributor commit summary. It documents recent fixes/features across multiple drivers and subsystems (Vulkan, OpenGL, OpenCL/rusticl, docs, tooling).

### Important symbols / configuration surfaced in this chunk
- `LIBDRM_H`: explicit include guard handling mentioned in a fix.
- `free_zombie_glx_drawable`: call-site guard aligned with function definition conditions.
- `NIR_PASS_V` → `NIR_PASS`: broad API/macro migration across Intel-related code paths (`iris`, `intel`, `i915`, `anv`).
- `HOST_IMAGE_TRANSFER_BIT`: RADV capability flag conditioned on `host_image_copy`.
- OpenCL docs/features structure updates, including optional feature sections and SPIR-V version indication for rusticl.

### Dependencies and subsystem touchpoints
- **libdrm** header/include behavior.
- **GLX** drawable lifecycle handling.
- **Freedreno** (`tu`, `ir3`) shader assembly/disassembly/testing and buffer-copy behavior.
- **AMD** (`vpelib`, `radv`, hw_ip queue info).
- **Intel** Vulkan/classic driver code using NIR pass macros.
- **WSI/Wayland** surface checks.
- **Lima** XML register/format descriptions.
- **gfxstream** Vulkan behavior (memory handle support and sRGB clear conversion).

### Integration role
As release notes, this file integrates project-wide changes into a human-readable upgrade/change log. This chunk helps downstream developers/users identify:
- behavior changes (feature flags, format handling, color conversion),
- compatibility implications (removed support paths, conditional capability advertising),
- internal refactors that may affect out-of-tree patches (`NIR_PASS_V` removal).

### Risks / attention points
- **Behavioral compatibility risk**: removing/support-gating features (`MEMORY_HANDLE_OPAQUE_FD`, `HOST_IMAGE_TRANSFER_BIT`) may impact tests or integrations expecting previous behavior.
- **Driver-specific regressions**: numerous low-level driver changes across AMD/Intel/Freedreno/Lima could have hardware-specific fallout.
- **Doc-code drift risk**: OpenCL/rusticl feature doc reshuffling must stay aligned with actual implementation.
- **Partial-chunk limitation**: chunk begins mid-line (“ard double include...”), so exact preceding item context is missing.

### Study notes
- Treat this as a map of “what changed where,” then trace high-impact items in code:
  1. NIR macro migration (`NIR_PASS_V` removal).
  2. RADV host image transfer gating logic.
  3. gfxstream format/color and memory-handle behavior changes.
  4. OpenCL/rusticl feature documentation updates for conformance expectations.
