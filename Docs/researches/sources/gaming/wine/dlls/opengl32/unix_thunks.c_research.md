# Research: sources/gaming/wine/dlls/opengl32/unix_thunks.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/opengl32/unix_thunks.c`
Chunk count: 13

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00001-of-00013_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00002-of-00013_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00003-of-00013_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00004-of-00013_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00005-of-00013_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00006-of-00013_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00007-of-00013_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00008-of-00013_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00009-of-00013_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00010-of-00013_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00011-of-00013_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00012-of-00013_research.md` |
| 13 | 3145728-3249319 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unix_thunks.c/chunk-782eb5de1ee2-00013-of-00013_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-782eb5de1ee2-00001-of-00013`

## CHUNK Notes: `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk-782eb5de1ee2-00001-of-00013)

### Purpose
This chunk is the front portion of an **auto-generated Wine OpenGL thunk layer** (`DO NOT EDIT`), mapping Windows-side OpenGL/WGL calls into Unix-side driver function pointers.  
Each thunk unpacks a `*_params` struct, checks function availability, invokes the target (directly or via `wrap_*` helpers), and returns `NTSTATUS`.

### Important Symbols / Configuration
- `WINE_DEFAULT_DEBUG_CHANNEL(opengl)`: routes logs to Wine’s `opengl` debug channel.
- `static GLboolean const_false; static GLboolean const_true = 1;`: reused for state-cache writes.
- Core dispatch pattern:
  - `const struct opengl_funcs *funcs = params->teb->glTable;`
  - `if (!funcs->p_...) return STATUS_NOT_IMPLEMENTED;`
  - call `funcs->p_...(...)` or wrapper
  - optional `set_context_attribute(...)`
- WGL/DC/context routing:
  - `get_context_funcs(...)`, `get_dc_funcs(...)`
  - `wrap_wgl*` helpers for context-sensitive calls.
- State/FBO helpers seen in this chunk:
  - `set_context_attribute(...)`
  - `resolve_default_fbo(...)`
  - `get_default_fbo(...)`
  - `set_current_fbo(...)`
- Build hint:
  - `#pragma makedep unix` inside `#if 0` indicates generated dependency metadata for Unix build path.

### Dependencies
- Wine/Windows headers: `ntstatus.h`, `windef.h`, `winbase.h`, `wingdi.h`.
- Internal OpenGL bridge headers: `unixlib.h`, `unix_private.h`.
- Relies heavily on externally defined:
  - `struct opengl_funcs` with many `p_gl*`/`p_wgl*` function pointers
  - `*_params` structs for every entrypoint
  - wrapper/state helper functions listed above.

### Integration Role
- Sits between Wine user-mode OpenGL entrypoints and Unix GL implementation.
- Provides per-entrypoint capability gating (`STATUS_NOT_IMPLEMENTED`) instead of crashing on missing extensions.
- Normalizes special behavior for selected APIs via wrappers (e.g., clear/read/draw/viewport/error/string/FBO-related paths).
- Updates Wine-side context attribute cache for some stateful APIs (e.g., `glEnable`, `glDisable`, `glDepthFunc`, `glShadeModel`, `glViewport`).

### Risks / Observations
- **Generated-volume risk:** enormous repetitive surface area; behavior bugs can be systemic if generator logic is wrong.
- **State cache coverage is uneven:** many calls use `set_context_attribute(..., -1 /* unsupported */...)`, so cache tracking is partial and easy to misinterpret.
- **Default FBO remapping complexity:** APIs like `glBindFramebuffer*` and named-FBO calls remap `0` via `get_default_fbo`; subtle correctness issues can appear if target-specific mapping is wrong.
- **Extension availability path:** missing function pointers return `STATUS_NOT_IMPLEMENTED`; callers must correctly handle this status.
- **Chunk is partial:** this slice ends mid-function (`ext_glCopyConvolutionFilter2DEXT`), so full-table wiring and dispatcher registration are not visible here.

### Study Notes
- Read this file as a **template-generated pattern**, not hand-authored logic.
- Track three families for faster understanding:
  - `wgl_*`: context/DC management
  - `gl_*`: core OpenGL 1.x style entrypoints
  - `ext_*`: extension-heavy surface
- For behavior debugging, prioritize wrapper-backed calls (`wrap_gl*`, `wrap_wgl*`) and FBO helpers over plain pass-through thunks.

### Chunk 2: `chunk-782eb5de1ee2-00002-of-00013`

## `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `782eb5de1ee2-00002-of-00013`)

### Purpose
This chunk is a large thunk-dispatch block for OpenGL extension/core entrypoints. Each `ext_gl*` function bridges a Wine-side call into a Unix OpenGL driver function pointer table (`params->teb->glTable`) and returns `NTSTATUS`.

### Important symbols / patterns
- `struct <glFunc>_params *params = args;`
- `const struct opengl_funcs *funcs = params->teb->glTable;`
- Capability gate: `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`
- Direct dispatch: `funcs->p_glXxx(...)`
- Success path: `return STATUS_SUCCESS;`
- Common post-call marker for stateful commands:  
  `set_context_attribute(params->teb, -1 /* unsupported */, NULL, 0);`
- Context/FBO helpers used in sensitive calls:
  - `resolve_default_fbo(...)`
  - `push_default_fbo(...)` / `pop_default_fbo(...)`
  - `get_default_fbo(...)` for named FBO APIs when framebuffer `0` is passed
- Wrapper helpers for special semantics:
  - `wrap_glDebugMessageCallback*`
  - `wrap_glDrawBuffers`
  - `wrap_glFramebuffer*`
  - `wrap_glFenceSync`, `wrap_glCreateSyncFromCLeventARB`
  - `wrap_glGetInteger64v`
  - `get_unix_sync(...)` for sync object translation

### Dependencies
- `opengl_funcs` function-pointer table population (else many calls return `STATUS_NOT_IMPLEMENTED`).
- Per-entrypoint `*_params` structs (likely generated/shared with thunk declarations).
- Wine context/thread state via `teb`.
- NT status constants (`STATUS_SUCCESS`, `STATUS_NOT_IMPLEMENTED`).
- GL object translation/default-FBO emulation helpers in surrounding file(s).

### Integration role
This code is the mechanical compatibility layer between Windows-facing OpenGL calls and Unix GL driver entrypoints. It also centralizes Wine-specific behavior for:
- default framebuffer virtualization,
- callback/sync handle wrapping,
- extension variant normalization (`ARB`/`EXT`/vendor suffix variants).

### Risks
- Boilerplate volume makes signature mismatches easy to introduce (wrong param order/type can compile but misbehave).
- Inconsistent state bookkeeping risk: many mutators call `set_context_attribute`, most `glGet*` paths do not (likely intentional, but easy to regress).
- Default FBO handling is subtle; missing `push/pop` or wrong `resolve_default_fbo` usage can break framebuffer semantics.
- Wrapper paths (`sync`, debug callback) are lifetime/thread-sensitive.
- Behavior under missing extensions depends on `STATUS_NOT_IMPLEMENTED`; app compatibility may vary.

### Study notes
- This chunk transitions from mostly mutating APIs (`Copy*`, `Create*`, `Delete*`, `Draw*`, `Framebuffer*`) to query-heavy `glGet*` APIs.
- Query wrappers usually skip `set_context_attribute`, which suggests a deliberate “no context state mutation” policy.
- The excerpt starts and ends mid-file (partial view), so surrounding registration/dispatch tables should be reviewed to confirm mapping completeness and codegen consistency.

### Chunk 3: `chunk-782eb5de1ee2-00003-of-00013`

## `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (CHUNK `chunk-782eb5de1ee2-00003-of-00013`)

**Purpose**
- This chunk is a dense dispatch layer of `ext_gl*` thunk functions that forward Wine-side OpenGL calls into Unix OpenGL driver entrypoints via a per-thread function table.
- Each thunk unwraps a typed `*_params` struct, checks function availability, executes the backend call, and returns `NTSTATUS` (`STATUS_SUCCESS` / `STATUS_NOT_IMPLEMENTED`).

**Important symbols / patterns**
- `params->teb->glTable` and `const struct opengl_funcs *funcs`: core dynamic dispatch mechanism.
- Repeated guard pattern: `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`.
- Return-value marshalling pattern: functions with GL return values write into `params->ret`.
- State-tracking hook: many mutating calls invoke `set_context_attribute(params->teb, -1 /* unsupported */, NULL, 0)`.
- Special wrappers/helpers used in this chunk:
  - `wrap_glGetUnsignedBytevEXT`
  - `wrap_glImportSyncEXT`
  - `wrap_glNamedFramebufferDrawBuffer`, `wrap_glNamedFramebufferDrawBuffers`, `wrap_glNamedFramebufferReadBuffer`
  - `get_default_fbo(...)` for DSA-style framebuffer calls when `framebuffer == 0`
  - `get_unix_sync(...)` in `ext_glIsSync`

**Dependencies**
- Depends on the `opengl_funcs` table layout matching every `p_gl*` symbol used.
- Depends on marshalling structs (`struct glX_params`) being ABI-correct for argument order/types/pointer sizes.
- Uses OpenGL constants/types (e.g., `GL_DRAW_FRAMEBUFFER`) and Wine NT status conventions.
- Relies on helper translation layers for sync objects, default FBO mapping, and special entrypoint behavior.

**Integration role**
- Sits between Wine’s Windows-facing `opengl32` API surface and Unix GL implementation, enabling runtime capability checks and extension fan-out (ARB/EXT/NV/OES/APPLE/ATI/etc. variants).
- Encodes compatibility behavior: unsupported extension entrypoints fail gracefully with `STATUS_NOT_IMPLEMENTED` rather than hard crash.

**Risks**
- High maintenance risk from extreme repetition: easy to introduce argument-order or struct-field mismatches.
- Runtime behavior variance: many extension paths can silently be unavailable depending on driver-provided function table population.
- State coherence risk: broad use of `set_context_attribute(...unsupported...)` may be coarse-grained for fine state invalidation/debugging.
- Interop edge risk in wrappers (`ImportSync`, default FBO substitution, sync handle conversion) where semantic mismatches can surface only under specific drivers/apps.
- This chunk ends mid-function (`ext_glPassTexCoordATI`), so local reasoning is partial.

**Study notes**
- Read this file as generated/mechanical thunk glue organized alphabetically by GL symbol family.
- For debugging, trace in this order: params struct definition -> thunk body -> `opengl_funcs` population site -> helper wrapper implementation.
- Prioritize spot checks on wrappers that transform handles/object IDs (`Sync`, `Framebuffer`, memory/semaphore import) and any function with nontrivial argument rewriting.

### Chunk 4: `chunk-782eb5de1ee2-00004-of-00013`

## CHUNK: `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (bytes 786432–1048576)

### Purpose
This chunk is a large extension-dispatch thunk block: each `ext_gl*` function bridges a Wine-side call to a Unix OpenGL backend function pointer stored in `params->teb->glTable`.

### Important symbols / patterns
- Repeated wrapper shape:
  - `struct <name>_params *params = args;`
  - `const struct opengl_funcs *funcs = params->teb->glTable;`
  - `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`
  - call `funcs->p_glXxx(...)`
  - `set_context_attribute(params->teb, -1 /* unsupported */, NULL, 0);`
  - `return STATUS_SUCCESS;`
- Return-value wrappers write into `params->ret` (e.g., query/test-style APIs).
- Heavy coverage of core + extension aliases:
  - Core/ARB/EXT/NV/AMD/ATI/SGIX/SGIS/OES/SUN/IBM/APPLE/INTEL/GREMEDY variants.
  - Big families in this chunk: `glProgramUniform*`, `glProgramUniformMatrix*`, `glTex*`, `glSecondaryColor*`, `glStencil*`, `glShadingRate*`, etc.

### Dependencies
- `struct opengl_funcs` function-pointer table (`p_gl...` members).
- Per-call parameter structs (`glXxx_params`) must match backend ABI exactly.
- `TEB`-linked context (`params->teb`) and `set_context_attribute(...)`.
- NTSTATUS contract (`STATUS_SUCCESS`, `STATUS_NOT_IMPLEMENTED`).

### Integration role
This is a mid/low-level dispatch layer between higher-level OpenGL32 entrypoints and the platform OpenGL driver bindings. It centralizes runtime capability checks and uniform return semantics for many extension entrypoints.

### Risks
- ABI drift risk: any mismatch between `glXxx_params` layout and actual GL signature can corrupt calls.
- Minimal validation: pointers/counts/lengths are forwarded directly; safety depends on caller correctness.
- Capability behavior depends entirely on `glTable` population; missing pointers silently degrade to `STATUS_NOT_IMPLEMENTED`.
- Large repetitive surface increases maintenance burden and can hide copy/paste or generation errors.

### Study notes
- Verify where `struct opengl_funcs` is populated and how extension availability is detected.
- Trace how `STATUS_NOT_IMPLEMENTED` maps back to Windows-facing GL behavior.
- Inspect `set_context_attribute(..., -1 /* unsupported */...)` semantics; it appears intentionally no-op/placeholder here.
- Check whether this section is generated (likely) and identify the generator to audit changes safely.

### Chunk 5: `chunk-782eb5de1ee2-00005-of-00013`

## CHUNK Notes: `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk-782eb5de1ee2-00005-of-00013)

- **Purpose**: This chunk is a large, repetitive thunk layer that forwards Win32-side OpenGL/WGL extension calls into Unix-side driver function pointers, one function per API entrypoint.
- **Core pattern**: Each `ext_*` function casts `args` to a `*_params` struct, gets `const struct opengl_funcs *funcs` (usually from `params->teb->glTable`), checks `funcs->p_*`, calls it, then returns `STATUS_SUCCESS` or `STATUS_NOT_IMPLEMENTED`.
- **State/config signaling**: Most GL thunks call `set_context_attribute(params->teb, -1 /* unsupported */, NULL, 0)` after dispatch. This looks like a generic “context touched” bookkeeping path with an unsupported attribute marker.
- **Important symbols**:
  - Dispatch/storage: `struct opengl_funcs`, `params->teb->glTable`, `p_gl*`, `p_wgl*`
  - Return contract: `NTSTATUS`, `STATUS_SUCCESS`, `STATUS_NOT_IMPLEMENTED`
  - Helpers: `set_context_attribute`, `get_unix_sync`, `get_dc_funcs`, `get_pbuffer_funcs`, `wrap_wglCreateContextAttribsARB`, `wrap_wglCreatePbufferARB`
  - Output-by-params pattern: several APIs write return values into `params->ret` (e.g., `glUnmapBuffer`, `glVideoCaptureNV`, many `wgl*` calls).
- **API coverage visible in this chunk**:
  - Texture storage/subimage/view/commitment paths (`glTextureStorage*`, `glTextureSubImage*`, sparse/memory variants).
  - Shader uniform and matrix uniform families (`glUniform*`, `glUniformMatrix*`, including ARB/NV/EXT variants).
  - Massive vertex attribute/vertex array surface (`glVertexAttrib*`, `glVertexArray*`, packed/integer/64-bit variants).
  - Legacy/vendor extension coverage (ATI/NV/ARB/OES/APPLE/INTEL/MESA) plus VDPAU/video capture/semaphore/wait sync interop.
  - WGL bridging begins at the end (`wglAllocateMemoryNV`, `wglChoosePixelFormatARB`, pbuffer/context APIs).
- **Dependencies**:
  - Depends on prior initialization of `glTable` and per-object function lookups (`get_dc_funcs`, `get_pbuffer_funcs`).
  - Depends on correctly generated `*_params` structs and matching function pointer signatures across hundreds of entries.
  - Sync path depends on `get_unix_sync(params->sync)` handle translation correctness.
- **Integration role**: This is a central ABI bridge between Wine’s exported OpenGL/WGL entrypoints and the host GL implementation; it provides capability-gated dispatch while normalizing transport/status handling.
- **Risks / quality concerns**:
  - High copy/paste or codegen mismatch risk due to extreme volume and signature diversity.
  - `STATUS_SUCCESS` indicates thunk dispatch success, not GL semantic success; caller logic must still rely on GL error/state checks.
  - Raw pointer forwarding (`params->pointer`, arrays, strings) makes correctness sensitive to marshalling/lifetime guarantees outside this file.
  - Potential signature anomalies are visible in this chunk (example pattern: some fixed-point vertex calls appear to pass fewer coordinates than expected), worth targeted verification against GL specs and generated prototypes.
- **Study notes (next checks)**:
  - Verify generator templates that produce `ext_*` wrappers and `*_params` structs.
  - Cross-check suspicious wrappers against the `opengl_funcs` declarations and official signatures.
  - Inspect where `set_context_attribute(..., -1, ...)` is consumed to confirm its real effect.
  - Continue from next chunk where `ext_wglGetPbufferDCARB` is cut off to validate WGL-specific dispatch differences.

### Chunk 6: `chunk-782eb5de1ee2-00006-of-00013`

### `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `782eb5de1ee2-00006-of-00013`)

**Purpose in this chunk**
- Defines Unix-side thunk handlers for WGL extension calls (pbuffer, swap interval, renderer query, pixel format attrs).
- Declares the large `__wine_unix_call_funcs[]` dispatch table that maps Unix call indices to thunk functions (`wgl_*`, core `gl_*`, and many `ext_gl*`/`ext_wgl*` entries).
- Starts the `_WIN64` WOW64 bridge section: 32-bit caller argument structs (`PTR32`) are converted and forwarded to 64-bit OpenGL/WGL implementations.

**Important symbols and patterns**
- `ext_wgl*` handlers:
  - Resolve backend via `get_dc_funcs()`, `get_pbuffer_funcs()`, or `teb->glTable`.
  - Return `STATUS_NOT_IMPLEMENTED` when function pointer is absent.
- `__wine_unix_call_funcs[]`:
  - Massive ordered function table; includes classic GL entry points plus extension-heavy coverage.
  - Ends with WGL extension thunks.
- `C_ASSERT(ARRAYSIZE(__wine_unix_call_funcs) == funcs_count)`:
  - Enforces table length consistency with expected function count.
- WOW64 thunks (`wow64_gl_*`, `wow64_wgl_*`):
  - Marshal `PTR32` fields using `ULongToPtr`.
  - Resolve 64-bit `TEB` via `get_teb64(params->teb)`.
  - Call through `teb->glTable` / helper wrappers (`wrap_gl*`, `wrap_wgl*`).
  - Track selected GL state via `set_context_attribute(...)`.
  - Some queries use special paths (`wrap_glGet*`, `return_wow64_string`, explicit pointer writeback in `wow64_gl_glGetPointerv`).

**Dependencies and integration role**
- Depends on:
  - `struct opengl_funcs` function-pointer vtable.
  - TEB/context helpers (`get_teb64`, `get_context_funcs`, `get_dc_funcs`, `get_pbuffer_funcs`).
  - Wrapper helpers (`wrap_glClear`, `wrap_glDrawPixels`, `wrap_glGetError`, etc.) and state-cache helpers (`set_context_attribute`, `resolve_default_fbo`).
  - NT status contract (`STATUS_SUCCESS`, `STATUS_NOT_IMPLEMENTED`).
- Integration role:
  - Core ABI boundary between Wine PE-side opengl32 calls and Unix OpenGL driver calls.
  - WOW64 section is critical for 32-bit apps on 64-bit Wine processes.

**Risks / maintenance concerns**
- Dispatch-table ordering is fragile: even with count assertion, wrong ordering can break call-ID to function mapping.
- High copy-paste density in WOW64 wrappers increases risk of subtle marshal bugs (wrong field type, wrong pointer arg, missed wrapper).
- State tracking is selective; many calls mark `-1 /* unsupported */`, so cache completeness depends on wrapper/query logic elsewhere.
- Pointer-width transitions (`PTR32` ⇄ native pointer) are correctness-critical for out params and client memory pointers.

**Study notes**
- Verify where `funcs_count` and call IDs are generated/defined to understand ABI stability guarantees.
- Audit helper wrappers (`wrap_gl*`) to see where behavior is virtualized (default FBO handling, string lifetime, error/state interception).
- For debugging misbehavior, prioritize:
  - dispatch index alignment,
  - WOW64 pointer marshaling paths,
  - and calls using custom wrappers vs direct `funcs->p_*` forwarding.

### Chunk 7: `chunk-782eb5de1ee2-00007-of-00013`

## `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `782eb5de1ee2-00007-of-00013`)

### Purpose
This chunk is a large WOW64 thunk layer for OpenGL/WGL extension entrypoints: it marshals 32-bit guest arguments (`PTR32`) into host pointers/types, dispatches to Unix-side GL function pointers, and returns `NTSTATUS` to Wine’s syscall boundary.

### Important symbols and patterns
- `wow64_ext_gl*` functions: one thunk per GL API/extension symbol.
- `get_teb64(params->teb)` and `teb->glTable`:
  - Per-thread access to `struct opengl_funcs` dispatch table.
- Capability gate:
  - `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`
- Pointer/size marshalling:
  - `ULongToPtr(...)` for pointer args.
  - Casts to `GLintptr` / `GLsizeiptr` for offset/size-style params.
  - `copy_wow64_ptr32s(...)` + `free(...)` for pointer arrays.
- Context/state bookkeeping:
  - Very frequent `set_context_attribute(teb, -1 /* unsupported */, NULL, 0)`.
  - FBO helpers for zero/default IDs: `get_default_fbo`, `set_current_fbo`, `resolve_default_fbo`.
- Internal resource synchronization/wrappers:
  - `pthread_mutex_lock(&wgl_lock)` around buffer invalidation paths.
  - `invalidate_buffer_target(...)`, `free_buffer(...)`.
  - Wrapper helpers: `wow64_glBufferStorage`, `wow64_glDeleteBuffers`, `wrap_glDrawBuffers`, `wrap_glDebugMessageCallback`, `wrap_glCreateSyncFromCLeventARB`, `get_unix_sync`.

### Dependencies
- Wine WOW64 and NT layers (`NTSTATUS`, `TEB`, pointer conversion helpers).
- OpenGL ABI/types and a large extension function-pointer table (`struct opengl_funcs`).
- Internal Wine OpenGL state/cache helpers (FBO tracking, buffer tracking, sync wrapping).
- POSIX threading for lock-based coordination (`wgl_lock`).

### Integration role
This code is the mechanical bridge between 32-bit Windows OpenGL callers and 64-bit Unix GL drivers in Wine. It preserves API surface breadth (core + many vendor extensions) while injecting Wine-specific state tracking where needed (FBO remapping, buffer cache invalidation, callback/sync wrapping).

### Risks / caveats in this chunk
- Very high repetition: easy to introduce copy/paste mismatches in symbol-to-function routing.
- Several array-copy call sites do not visibly check allocation failure before dispatch.
- Mixed state-tracking behavior: many thunks call `set_context_attribute`, but some return-value-only helpers omit it; correctness depends on external assumptions.
- Pointer-width/offset conversions rely on correct `PTR32` semantics; subtle overflow/truncation bugs are possible at boundaries.
- Explicit stubs remain (`glColorPointerListIBM`, `glColorPointervINTEL`): known feature gaps.

### Study notes
- Treat this file as generated-pattern code with selective handwritten exceptions.
- For debugging behavior, focus on exceptional paths first:
  - default FBO translation,
  - buffer invalidation+lock sections,
  - callback/sync wrappers,
  - `copy_wow64_ptr32s` users.
- Next chunk likely continues the same thunk stream; track whether dispatch table registration or syscall mapping appears later.

### Chunk 8: `chunk-782eb5de1ee2-00008-of-00013`

## CHUNK Notes: `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (bytes 1835008–2097152)

### Purpose
This chunk is a large WOW64 thunk layer segment: it marshals 32-bit Windows-side OpenGL extension calls into 64-bit Unix OpenGL function pointers (`teb->glTable`) and returns `NTSTATUS` results.

### Important symbols / patterns
- Core call path pattern:
  - `TEB *teb = get_teb64(params->teb);`
  - `const struct opengl_funcs *funcs = teb->glTable;`
  - `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`
  - call `funcs->p_glXxx(...)` with pointer/size conversions
- ABI conversion helpers:
  - `PTR32` for 32-bit guest pointers
  - `ULongToPtr`, `UlongToHandle`, `PtrToUlong`
  - casts to `GLintptr`/`GLsizeiptr` for offset/size APIs
- Context/state helpers used selectively:
  - `set_context_attribute(...)` after many mutating calls
  - `push_default_fbo` / `pop_default_fbo`, `get_default_fbo` for FBO-0 translation
  - wrapper helpers: `wrap_glFenceSync`, `wow64_glFlushMappedBufferRange`, `wow64_glGetBufferPointerv`, `wrap_glGetFramebufferParameteriv`, `return_wow64_string`, `get_unix_sync`
- Visible unimplemented stubs (`FIXME ... stub!`):
  - e.g. `glEdgeFlagPointerListIBM`, `glFogCoordPointerListIBM`, `glGetPointerIndexedvEXT`, `glGetPointeri_vEXT`, `glGetTexParameterPointervAPPLE`

### Dependencies
- Wine internals: `TEB`, NTSTATUS codes, WOW64 conversion macros/helpers.
- OpenGL dispatch table: `struct opengl_funcs` with per-extension function pointers.
- Correct GL extension availability in backend driver/runtime.
- Internal default-FBO and sync-handle translation helpers.

### Integration role
This is infrastructure glue between:
- 32-bit Windows app ABI (guest pointers/types)
- Wine’s 64-bit Unix OpenGL backend dispatch
It ensures extension-heavy APIs (draw/FBO/generation/query/getters/debug/perf APIs) are callable under WOW64 without direct app awareness.

### Risks / fragility
- Pointer-width/offset conversion mistakes (`PTR32` -> pointer -> `GLintptr`) can corrupt memory or query results.
- Inconsistent side-effect bookkeeping (`set_context_attribute` present for many writes, usually absent on getters) can cause subtle state-tracking drift if misapplied.
- Stubbed functions return `STATUS_NOT_IMPLEMENTED`, which may break apps using older/vendor-specific extensions.
- FBO 0 remapping logic is correctness-critical; wrong translation affects framebuffer attachment/query behavior.
- Output marshaling writes directly to guest-provided pointers; invalid guest buffers can fault if not guarded elsewhere.

### Study notes
- Treat this as mostly generated/templated thunk code; review by pattern families, not function-by-function first.
- Separate auditing into:
  1. pure pass-through getters,
  2. mutators with context/FBO wrappers,
  3. special wrappers (sync, pointer-returning, string-returning).
- High-value verification targets: functions using custom wrappers and those with `framebuffer==0` translation, plus all `FIXME` stubs.

### Chunk 9: `chunk-782eb5de1ee2-00009-of-00013`

## `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `00009/00013`)

### Purpose
This chunk is a large WOW64 thunk layer for OpenGL extension/core entry points. Each `wow64_ext_gl*` function unmarshals 32-bit guest arguments, resolves the 64-bit thread GL dispatch table (`teb->glTable`), conditionally calls the native GL proc, and returns `NTSTATUS`.

### Important symbols and patterns
- `get_teb64(params->teb)`: resolves 64-bit `TEB` from 32-bit caller context.
- `const struct opengl_funcs *funcs = teb->glTable`: per-thread OpenGL function table.
- Guard pattern: `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`
- Pointer translation: `ULongToPtr`, `PtrToUlong`, `UlongToHandle`; pervasive for `PTR32` fields.
- Return-value marshalling via struct fields like `params->ret`.
- State-touch hinting after mutating calls: `set_context_attribute(teb, -1 /* unsupported */, NULL, 0)`.
- Helper wrappers used for nontrivial bridging:
  - `copy_wow64_ptr32s(...)` + `free(...)` for pointer-array arguments (`glMultiDraw*`, `glGetUniformIndices`, etc.).
  - `wow64_glMapBuffer`, `wow64_glMapBufferRange`, `wow64_glMapNamedBuffer*` for mapped-pointer handling.
  - `wrap_glImportSyncEXT`, `wrap_glGetUnsignedBytevEXT`.
  - `get_default_fbo(...)` when named framebuffer APIs receive `framebuffer == 0`.
  - `get_unix_sync(...)` for `glIsSync`.

### Dependencies
- Wine WOW64/NT glue (`NTSTATUS`, `TEB`, pointer conversion helpers).
- OpenGL dispatcher struct `opengl_funcs` with many extension slots.
- C runtime `free`.
- Internal GL-context bookkeeping (`set_context_attribute`, default FBO handling, sync wrappers).

### Integration role
This section is the compatibility bridge between 32-bit Windows OpenGL callers and Unix-host 64-bit GL implementations. It is largely mechanical but critical: it preserves ABI correctness and ensures extension coverage without exposing host pointer/layout details.

### Risks and gaps
- Multiple explicit stubs (`FIXME ... stub!` then `STATUS_NOT_IMPLEMENTED`), e.g. `glGetUniformOffsetEXT`, `glGetVariantPointervEXT`, `glGetVertexArrayPointer*`, `glMapObjectBufferATI`, `glMapTexture2DINTEL`, etc.
- Pointer-width and signedness conversions (`PTR32` ↔ `GLintptr`/`GLsizeiptr`) are high-risk for subtle truncation/aliasing bugs.
- Heavy copy-paste surface: easy to introduce wrong field mapping (e.g., typo-like names such as `srxY`) or miss `free`.
- Chunk is partial (starts/ends mid-function), so full control-flow registration/dispatch table population is not visible here.

### Study notes
- Treat this as generated-pattern code: verify by pattern diffing neighboring chunks, not by reading every function in isolation.
- Prioritize auditing:
  1. Stubbed functions and their call frequency.
  2. All functions returning pointers/handles (`Map*`, `Get*Pointer*`, sync import/export).
  3. Multi-draw APIs that convert arrays of pointers/counts.

### Chunk 10: `chunk-782eb5de1ee2-00010-of-00013`

### `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `chunk-782eb5de1ee2-00010-of-00013`)

**Purpose**
- This chunk is a large WOW64 thunk layer: each `wow64_ext_gl*` function unpacks 32-bit arguments, resolves a 64-bit TEB (`get_teb64`), dispatches into `teb->glTable` (`struct opengl_funcs`), and returns NTSTATUS codes.
- It bridges many OpenGL core/extension entry points (ARB/EXT/NV/ATI/OES/SGIX/SUN/AMD/APPLE/MESA) from 32-bit caller ABI to host-side OpenGL calls.

**Important symbols / behavior**
- Common dispatch pattern:
  - `if (!funcs->p_glX) return STATUS_NOT_IMPLEMENTED;`
  - call `funcs->p_glX(...)` with `ULongToPtr` for pointer args
  - `set_context_attribute( teb, -1 /* unsupported */, NULL, 0 );`
  - `return STATUS_SUCCESS;`
- Return-value thunks write back to argument struct (`params->ret = ...`) for APIs returning scalars/enums/bools.
- Buffer-sensitive calls (`glNamedBuffer*`) additionally use:
  - `pthread_mutex_lock(&wgl_lock)`
  - `invalidate_buffer_name(...)`
  - optional `free_buffer(...)`
  - helper `wow64_glNamedBufferStorage(...)`
- Some framebuffer-related calls normalize default FBO behavior:
  - `if (!framebuffer) framebuffer = get_default_fbo(teb, GL_DRAW_FRAMEBUFFER);`
  - or wrappers like `wrap_glNamedFramebufferDrawBuffer(s)` / `wrap_glNamedFramebufferReadBuffer`.
- Explicit stubs exist in this chunk (`FIXME ... stub!` + `STATUS_NOT_IMPLEMENTED`), e.g.:
  - `wow64_ext_glNormalPointerListIBM`
  - `wow64_ext_glNormalPointervINTEL`
  - `wow64_ext_glReplacementCodePointerSUN`

**Dependencies**
- WOW64/NT layer: `NTSTATUS`, `STATUS_SUCCESS`, `STATUS_NOT_IMPLEMENTED`, `TEB`, `get_teb64`.
- OpenGL dispatch table: `struct opengl_funcs` function pointers.
- Pointer conversion helpers/types: `PTR32`, `ULongToPtr`, `GLsizeiptr`, `GLintptr`.
- State/cache helpers: `set_context_attribute`, `get_default_fbo`, `invalidate_buffer_name`, `free_buffer`, `wow64_glNamedBufferStorage`, wrapper helpers for framebuffer ops.
- Concurrency primitive: `pthread_mutex` via `wgl_lock`.

**Integration role**
- This is plumbing code between Wine’s 32-bit Windows-facing GL entrypoints and Unix-side GL implementation.
- It likely feeds a generated or semi-generated export/thunk table, ensuring extension-heavy compatibility without writing per-call manual marshalling elsewhere.

**Risks**
- Stubbed functions can break apps relying on niche extensions (IBM/INTEL/SUN paths shown here).
- Large repetitive surface area risks signature drift (wrong type/order on any single thunk is hard to spot).
- 32-bit pointer/size marshalling (`PTR32` + casts to `GLsizeiptr/GLintptr`) is inherently bounded; incorrect assumptions can cause truncation/overflow issues.
- Locking is selective (mostly buffer invalidation paths), so correctness depends on external thread-safety guarantees.
- Frequent `set_context_attribute(... unsupported ...)` suggests limited context metadata tracking; subtle state-sync bugs may hide behind this.

**Study notes**
- Read this chunk as functional bands rather than linearly:
  - multicast/multi-GPU NV
  - named buffer/framebuffer/renderbuffer APIs
  - program parameters/uniforms/matrix uniforms (very large family)
  - path rendering NV
  - fixed-point OES and legacy compatibility calls
  - SUN replacement-code vertex families
  - sampler/scissor/sample-mask/state controls
- Many APIs appear in variant triplets (`core`, `ARB`, `EXT`, `NV`) with nearly identical marshalling; good targets for generator validation tests.

### Chunk 11: `chunk-782eb5de1ee2-00011-of-00013`

## CHUNK Notes: `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (`chunk-782eb5de1ee2-00011-of-00013`)

**Purpose**
- This chunk is a large WOW64 thunk layer segment for OpenGL entrypoints (`wow64_ext_gl*`).
- It bridges 32-bit caller argument layouts to 64-bit Wine/OpenGL dispatch calls via `teb->glTable` function pointers.

**Important symbols / patterns**
- `get_teb64(params->teb)`: resolves 64-bit `TEB` from 32-bit handle.
- `const struct opengl_funcs *funcs = teb->glTable;`: per-thread GL dispatch table.
- Guard pattern: `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`.
- Pointer widening: `ULongToPtr(params->ptr32_field)` for array/string/blob arguments.
- Post-call hook: `set_context_attribute(teb, -1 /* unsupported */, NULL, 0)` appears on nearly every path.
- Status contract: `STATUS_SUCCESS` on call completion, `STATUS_NOT_IMPLEMENTED` if function pointer missing.
- Special marshalling helpers:
  - `copy_wow64_ptr32s(...)` + `free(...)` for `char**` style inputs (`glShaderSource*`, `glTransformFeedbackVaryings*`).
  - `wow64_glUnmapBuffer` / `wow64_glUnmapNamedBuffer` wrappers for unmap semantics.
- Explicit stubs in this chunk:
  - `wow64_ext_glSecondaryColorPointerListIBM`
  - `wow64_ext_glTexCoordPointerListIBM`
  - `wow64_ext_glTexCoordPointervINTEL`
  - These log `FIXME` and return `STATUS_NOT_IMPLEMENTED`.

**Dependencies**
- Wine internals: `TEB`, WOW64 helpers, NTSTATUS values, debug macros (`FIXME`).
- OpenGL type system and ABI: `GL*` scalar/vector types, extension-specific typedefs (`GLhandleARB`, `GLvdpauSurfaceNV`, etc.).
- `opengl_funcs` table must be populated by upstream context/loader code.

**Integration role**
- Sits between 32-bit Windows app calls and Unix-side OpenGL driver calls in Wine.
- Preserves wide API coverage by mapping core + EXT/ARB/NV/OES/ATI/AMD/INTEL variants.
- Writes back out-params/returns into the caller’s argument block (`params->ret`, output arrays), enabling syscall-style thunk return behavior.

**Risks / maintenance concerns**
- Highly repetitive handwritten/generated wrappers: easy to introduce signature drift, wrong field type/order, or wrong pointer conversion.
- `PTR32` to pointer/intptr casts (`GLintptr`/`GLsizeiptr`) depend on correct ABI assumptions; mistakes can corrupt offsets/sizes.
- No visible validation on counts/lengths before pointer-array copying in this chunk; malformed inputs could stress memory/error paths.
- Stubbed functions create feature gaps for specific legacy/vendor paths.
- Uniform post-call `set_context_attribute(... unsupported ...)` suggests context tracking limitations that may hide capability/state nuances.

**Study notes**
- This segment heavily covers:
  - `glSecondaryColor*` families.
  - Shader/program uniform APIs (`glUniform*`, matrix uniforms, 64-bit uniform variants).
  - Texture/image/storage/subimage APIs including sparse/memory-backed variants.
  - Transform feedback, vertex array direct-state-access calls.
  - Vendor interop/sync APIs (VDPAU/NV semaphore/path/video hooks).
- Chunk begins and ends mid-stream (truncated at `wow64_ext_glVe...`), so surrounding registration/dispatch tables are outside this view.

### Chunk 12: `chunk-782eb5de1ee2-00012-of-00013`

### `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `chunk-782eb5de1ee2-00012-of-00013`)

**Purpose**
- This slice is a large WOW64 thunk layer for OpenGL/WGL extension calls: it marshals 32-bit caller arguments (`PTR32`) into 64-bit Unix-side calls and forwards them through `teb->glTable` function pointers.
- It covers many `glVertex*`, `glVertexAttrib*`, `glWindowPos*`, sync/semaphore/video-capture calls, and WGL pbuffer/context/pixelformat helpers.
- It also shows the beginning of the `__wine_unix_call_wow64_funcs[]` dispatch table, which maps call IDs to thunk functions.

**Important symbols / configuration patterns**
- Core bridge pattern:
  - `TEB *teb = get_teb64(params->teb);`
  - `const struct opengl_funcs *funcs = teb->glTable;`
  - `if (!funcs->p_...) return STATUS_NOT_IMPLEMENTED;`
  - invoke `funcs->p_...(...)`
  - often `set_context_attribute(teb, -1 /* unsupported */, NULL, 0);`
  - `return STATUS_SUCCESS;`
- Pointer conversion helpers:
  - `ULongToPtr(params->ptr32_field)` for pointer args.
  - `(GLintptr)ULongToPtr(params->offset)` for pointer-sized offsets.
  - `copy_wow64_ptr32s()` + `free()` for 32-bit arrays that need width adaptation.
  - `get_unix_sync()` for sync handle translation.
  - `return_wow64_string()` for returning string pointers safely.
- WGL resource routing helpers:
  - `get_dc_funcs()`, `get_pbuffer_funcs()` choose function table by `HDC`/pbuffer handle.
  - wrapper helpers (`wrap_wglCreateContextAttribsARB`, `wrap_wglCreatePbufferARB`, `wrap_wglMakeContextCurrentARB`) handle special object/context lifecycle.

**Dependencies**
- Wine WOW64 ABI/thunk machinery (`NTSTATUS`, `STATUS_*`, `TEB`, handle/pointer conversion helpers).
- `struct opengl_funcs` vtable with many extension entry points.
- GL/WGL extension ecosystems across vendors (`ARB`, `EXT`, `NV`, `ATI`, `APPLE`, `MESA`, `WINE`).

**Integration role**
- This is a compatibility-critical boundary between 32-bit Windows OpenGL callers and 64-bit Unix driver calls in Wine.
- The dispatch array is effectively an ABI contract: index/order must match the caller-side syscall ID mapping.

**Risks / edge cases**
- Several explicit stubs remain unimplemented in this slice (`glVertexPointerListIBM`, `glVertexPointervINTEL`, `wglAllocateMemoryNV`) and always return `STATUS_NOT_IMPLEMENTED`.
- Minimal validation of incoming pointer/count combinations; most calls trust guest-provided pointers after widening.
- `copy_wow64_ptr32s()` result handling is thin (no explicit failure branch in shown code).
- Heavy manual repetition across hundreds of wrappers increases prototype/order mismatch risk in both thunk function and dispatch table.
- `set_context_attribute(... -1 /* unsupported */)` suggests limited/placeholder state tracking for many extension calls.

**Study notes**
- Treat this region as mostly template-generated glue; focus review on non-template exceptions:
  - wrappers that write back outputs (`params->ret`, string return helpers),
  - wrappers with resource lookup (`get_dc_funcs/get_pbuffer_funcs`),
  - wrappers with conversions/allocations (`copy_wow64_ptr32s`, sync translation).
- For deeper auditing, verify:
  - dispatch table index alignment with the caller side,
  - pointer-width safety for offset/array arguments,
  - behavior parity for the few stubbed extensions.

### Chunk 13: `chunk-782eb5de1ee2-00013-of-00013`

## `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `chunk-782eb5de1ee2-00013-of-00013`)

### Purpose
- This tail chunk contains two major pieces:
1. The end of a very large WOW64 thunk-function array (`__wine_unix_call_wow64_funcs`) covering many `wow64_ext_gl*` / `wow64_ext_wgl*` entrypoints.
2. A comprehensive **null OpenGL/WGL backend**: `null_*` function implementations plus a `null_opengl_funcs` vtable wiring those stubs into `struct opengl_funcs`.

### Important symbols / configuration
- `__wine_unix_call_wow64_funcs` + `C_ASSERT(ARRAYSIZE(__wine_unix_call_wow64_funcs) == funcs_count);`
  - Compile-time guard that thunk table size matches expected dispatch count.
- `null_wgl*` and `null_gl*` functions
  - Uniform behavior: `WARN("unsupported\n")`; most return failure/zero/no-op.
  - Notable explicit error path: `null_wglGetPixelFormat()` calls `RtlSetLastWin32Error(ERROR_INVALID_PIXEL_FORMAT)`.
  - `null_glGetError()` returns `GL_INVALID_OPERATION`.
- `struct opengl_funcs null_opengl_funcs`
  - Central fallback vtable assigning nearly all legacy fixed-function GL pointers and selected WGL pointers to null handlers.

### Dependencies
- OpenGL/WGL scalar and handle types (`GL*`, `HDC`, `HGLRC`, etc.).
- Wine diagnostics and Win32 error plumbing: `WARN`, `RtlSetLastWin32Error`, `ERROR_INVALID_PIXEL_FORMAT`.
- Compile-time utilities/macros: `C_ASSERT`, `ARRAYSIZE`, and `funcs_count`.
- External definition of `struct opengl_funcs` and dispatch consumers elsewhere in `opengl32`.

### Integration role
- Acts as a **safe fallback dispatch layer** when a real GL implementation/path is unavailable or intentionally disabled.
- The WOW64 thunk list suggests this file is also a binding surface between 32-bit guest calls and 64-bit Unix-side implementations; the assert protects ABI/table drift.

### Risks
- Many APIs degrade to no-op/failure; applications may misbehave in subtle ways if fallback is engaged unexpectedly.
- Some getters return null/zero (`null_glGetString`, etc.); callers that assume non-null may crash or mis-detect capabilities.
- High-volume `WARN("unsupported")` logging can create noisy diagnostics/perf overhead if hot paths hit stubs.
- Only the thunk array length is compile-time checked here; semantic mismatches in ordering or signature compatibility are not validated in this chunk.

### Study notes
- Next high-value trace points:
1. Where `null_opengl_funcs` is selected/installed.
2. Where non-null backend tables are built and swapped in.
3. How dispatch lookup maps to `__wine_unix_call_wow64_funcs` indices and `funcs_count`.
- Compare behavior of real `glGetError/glGetString` paths versus these stubs to understand app-visible failure modes.
