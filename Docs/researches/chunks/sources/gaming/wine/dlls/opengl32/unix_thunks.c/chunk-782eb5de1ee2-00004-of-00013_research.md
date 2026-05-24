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
