# Research: sources/graphics/mesa/src/gallium/README.portability

Source group: `group-020967-02a8331b0152`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/README.portability`

- **Purpose**: Defines portability rules for Gallium3D code intended to run across many platforms (especially pipe drivers, auxiliary modules, and public headers), even when frontends/winsys are platform-limited.
- **Important symbols/configuration**: Requires `util/compiler.h`; mandates `MALLOC/CALLOC/FREE`; recommends `align_pointer()` from `u_memory.h`; debugging via `p_debug.h`; avoids direct `assert.h`, `abort`, `printf`.
- **Coding model**: Documents C-style inheritance via struct embedding (`base` struct first), function-pointer methods, and cast-wrapper helpers for up/down-casting between base and subclass objects.
- **Dependencies**: Relies on Gallium portability wrappers (`p_*.h`, `u_memory.h`, `p_debug.h`) instead of standard libc APIs for kernel/user portability.
- **Integration role**: Serves as contributor guidance shaping implementation style across drivers and shared Gallium infrastructure.
- **Risks/constraints**: Some guidance appears conservative/legacy (e.g., “Don’t use C99”); violating these rules can break non-POSIX or kernel-mode builds. Example code uses raw `malloc`/`assert` in illustration, which may confuse if read as normative.
- **Study notes**: Treat as policy + historical context; cross-check current enforcement in build/tooling and newer style docs before applying strictly.

## `sources/graphics/mesa/src/gallium/meson.build`

- **Purpose**: Top-level Gallium Meson orchestration file; conditionally includes winsys/drivers/frontends/targets and wires fallback dependencies when features are disabled.
- **Important symbols/configuration**:  
  - `sym_config` exports optional entry symbols (`radeon_drm_winsys_create`, `amdgpu_winsys_create`, `nouveau_drm_screen_create`, `fd_drm_screen_create_renderonly`, `ac_init_shared_llvm_once`, `va_driver_init`).  
  - Core feature toggles: `with_gallium_*`, `with_platform_windows`, `with_platform_haiku`, `with_dri`, `with_any_llvmpipe`, `with_glx`, `with_opengl`, `with_swrast_vk`, `with_teflon`.  
  - Aggregation logic for `driver_swrast` combines `driver_softpipe` and `driver_llvmpipe` based on enabled options.
- **Dependencies**: Uses Meson primitives (`subdir`, `declare_dependency`, `include_directories`) and expects each selected component directory to define exported dependency objects (e.g., `driver_*`, winsys deps).
- **Integration role**: Central switchboard connecting Gallium backend drivers, platform winsys layers, and API frontends/targets into the final Mesa build matrix.
- **Risks/constraints**: High combinatorial complexity of feature flags; missing `else` dependency stubs would break downstream references; platform-conditional paths (notably Windows/non-Windows splits) are common regression points.
- **Study notes**: Read alongside parent Mesa Meson options to map where each `with_*` is defined; trace one driver end-to-end (winsys -> driver -> frontend/target) to understand dependency flow.

