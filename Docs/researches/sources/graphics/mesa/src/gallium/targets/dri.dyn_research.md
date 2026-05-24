# Research: sources/graphics/mesa/src/gallium/targets/dri.dyn

Source group: `group-021219-73bf6052c034`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/targets/dri.dyn`

**Purpose**
- This file is a symbol export list for a Gallium DRI target shared object.
- It limits which symbols are visible from the built dynamic library, acting as a minimal ABI surface.

**Important symbols / configuration**
- `nouveau_drm_screen_create`  
  - Entry point for Nouveau (NVIDIA open-source) DRM screen creation.
- `radeon_drm_winsys_create`  
  - Radeon winsys creation function (legacy/classic Radeon Gallium path).
- `amdgpu_winsys_create`  
  - AMDGPU winsys creation function (modern AMD Gallium path).
- `ac_init_shared_llvm_once`  
  - One-time initialization hook for shared LLVM-related AMD compiler/common code.
- Braced list structure suggests a linker export control file (exact mechanism depends on Mesa build system/linker flags).

**Dependencies**
- Depends on those symbols being defined in linked Gallium/driver objects.
- Ties to DRM-based drivers/winsys layers (`nouveau`, `radeon`, `amdgpu`) and AMD compiler/common LLVM init path.

**Integration role**
- Sits at target packaging/link stage: controls runtime-visible entry points used by DRI loader or peer components.
- Helps keep internal symbols hidden, reducing accidental ABI exposure and symbol collisions.

**Risks**
- Missing symbol here can cause runtime loader/link failures even if code builds.
- Exporting stale/unused symbols can preserve unintended ABI commitments.
- Driver refactors that rename/remove these functions require synchronized updates to this file.

**Study notes**
- Cross-check with build scripts for this target to confirm exact linker usage (`--version-script`/export map equivalent).
- Trace call sites from DRI/Gallium loader side to verify each symbol is still required.
- When updating driver entrypoints, treat this file as ABI gatekeeping and regression-test dynamic loading paths.

