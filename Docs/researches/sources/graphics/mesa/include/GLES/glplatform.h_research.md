# Research: sources/graphics/mesa/include/GLES/glplatform.h

Source group: `group-020643-599d90c3eeeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/mesa/include/GLES/egl.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/include/GLES/egl.h)
- Purpose: Legacy compatibility shim so old GLES 1.0 apps that include only `egl.h` still get both EGL and GLES 1 declarations.
- Important symbols/config: Include guard `__legacy_egl_h_`; hard includes of `<EGL/egl.h>` and `<GLES/gl.h>`.
- Dependencies: Requires EGL headers and GLES core header in include path.
- Integration role: Acts as a bridge header for historical app behavior; not a feature-definition header itself.
- Risks: Can pull in more API surface than expected; potential include-order/macro conflicts if projects assume strict separation of EGL vs GL headers.
- Study notes: Treat as a compatibility entrypoint; modern code should usually include EGL and GL headers explicitly.

### [sources/graphics/mesa/include/GLES/gl.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/include/GLES/gl.h)
- Purpose: Generated GLES 1.x core API header (types, enums, function prototypes) for fixed-function OpenGL ES.
- Important symbols/config:  
- `GL_VERSION_ES_CM_1_0` block defines core scalar types (`GLfixed`, `GLclampx`, etc.), constants, and core functions (`gl*`).  
- Includes `GL_VERSION_ES_CL_1_0/1_1` and `GL_VERSION_ES_CM_1_1` macros.  
- Generated metadata says date `20250203`.  
- Explicitly includes only four OES extensions here: `GL_OES_read_format`, `GL_OES_compressed_paletted_texture`, `GL_OES_point_size_array`, `GL_OES_point_sprite`.
- Dependencies: `<GLES/glplatform.h>` and transitively `<KHR/khrplatform.h>` for ABI/type definitions (`GL_API`, `GL_APIENTRY`, Khronos integer types).
- Integration role: Primary compile-time contract for GLES1 consumers in Mesa tree; downstream loaders/implementations must match this ABI and symbol set.
- Risks:  
- Header exposure does not guarantee runtime extension support.  
- Fixed-point and fixed-function APIs are legacy; portability issues on modern stacks that focus on GLES2+.  
- ABI break risk if `KHRONOS_APICALL`/`KHRONOS_APIENTRY` are misconfigured in platform headers.
- Study notes: Separate “core always declared” vs “extension gated by macros”; verify runtime capability via extension strings/context before use.

### [sources/graphics/mesa/include/GLES/glext.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/include/GLES/glext.h)
- Purpose: Generated GLES1 extension header: extension tokens, function-pointer typedefs (`PFN*PROC`), and optional prototypes.
- Important symbols/config:  
- Defines `GL_APIENTRYP` if missing.  
- Generated metadata indicates GLES1 extension set, with the four OES blocks removed because they are already in `gl.h`.  
- `#ifdef GL_GLEXT_PROTOTYPES` controls direct prototype declarations; otherwise consumers use function pointers.
- Dependencies: Relies on core GLES types/macros from `gl.h`/`glplatform.h`/`khrplatform.h`.
- Integration role: Declares optional/vendor APIs (OES/EXT/IMG/APPLE/QCOM/NV/AMD) used by loaders and driver-facing app code.
- Risks:  
- Compile-time declarations can exceed runtime availability; must query extension support and resolve symbols safely.  
- Defining `GL_GLEXT_PROTOTYPES` can cause link/runtime mismatch on platforms requiring dynamic resolution.  
- Large vendor surface increases portability fragmentation.
- Study notes: Group extensions by capability domain (FBO, textures/compression, sync, robustness, tiling/vendor controls) for easier audit and runtime gating strategy.

### [sources/graphics/mesa/include/GLES/glplatform.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/include/GLES/glplatform.h)
- Purpose: Platform abstraction layer for GLES1 calling-convention/export macros.
- Important symbols/config: Defines `GL_API` as `KHRONOS_APICALL` and `GL_APIENTRY` as `KHRONOS_APIENTRY` if not already set.
- Dependencies: Direct include of `<KHR/khrplatform.h>`.
- Integration role: Central ABI glue used by `gl.h`/`glext.h` so declarations match platform compiler/loader conventions.
- Risks: Incorrect `khrplatform.h` customization can break calling convention, symbol visibility, or binary compatibility.
- Study notes: When debugging unresolved symbols or call crashes, check this header and `khrplatform.h` first.

