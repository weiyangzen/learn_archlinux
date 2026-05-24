# Research: sources/gaming/wine/dlls/opengl32/winegl.xml

Source group: `group-019321-6748aabe9554`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/opengl32/winegl.xml`

### Purpose
Defines Wine-specific OpenGL/WGL registry metadata that is **outside the official Khronos extension registry**, used to generate/align Wine’s OpenGL entrypoints, typedefs, enums, and extension groupings for `opengl32`.

### Important symbols and configuration
- **Win32-oriented type overrides** in `<types>`:
  - Pointer-sized: `GLintptr`, `GLsizeiptr`, `...ARB` mapped to `INT_PTR`.
  - 64-bit ints: `GLint64`, `GLuint64`, `...EXT` mapped to `INT64`/`UINT64`.
  - Callback placeholders: `GLDEBUGPROC`, `GLDEBUGPROCAMD`, `GLDEBUGPROCARB`, `GLDEBUGPROCKHR`, `GLVULKANPROCNV` as `void *`.
- **Custom GL commands**:
  - Legacy/non-core families: `GL_KTX_buffer_region`, `GL_SGIS_multitexture`, partial `GL_ATI_vertex_array_object`.
  - Notable symbol: `glDebugEntry` attached to `GL_VERSION_1_0` feature block.
- **Custom WGL commands**:
  - `wglSetPixelFormatWINE` (passthrough behavior),
  - `wglQuery*Renderer*WINE` query APIs.
  - `wglDescribePixelFormat` signature override notes `ppfd` should be non-const (correcting mismatch with `wgl.xml`).
- **WINE renderer enums** (`0x8183`–`0x818D`):
  - Vendor/device/version/acceleration/video memory/profile capability keys used by `WGL_WINE_query_renderer`.
- **Feature/extension wiring**:
  - `<feature api="gl" ...>` and `<feature api="wgl" ...>` expose required base commands.
  - `<extensions>` maps commands/enums to named extension contracts.

### Dependencies
- Schema-compatible with Khronos-style `gl.xml/wgl.xml` registry format.
- Uses Windows and OpenGL C types (`HDC`, `BOOL`, `PIXELFORMATDESCRIPTOR`, `GLenum`, `GLchar`, etc.), implying dependency on Wine/Win32 and GL headers/tooling.
- Intended to be consumed by Wine OpenGL codegen/build scripts that ingest registry XML.

### Integration role
Acts as a **supplemental registry layer** for Wine:
- Patches ABI/type/signature details for Windows compatibility.
- Declares non-standard or Wine-defined extension surfaces so dispatch/prototype generation remains centralized and consistent.
- Exposes Wine-only WGL capabilities (`pixel_format_passthrough`, `query_renderer`) to higher layers.

### Risks
- **ABI drift risk**: wrong typedef width/callback typing can break 32/64-bit interop.
- **Signature mismatch risk**: divergence from other registry files (explicitly noted for `wglDescribePixelFormat`) may cause generated prototype conflicts.
- **Legacy extension maintenance risk**: many SGIS-era entrypoints are easy to regress if generation or dispatch tables change.
- **Opaque callback typing** (`void *`) reduces type safety and may hide calling-convention bugs.

### Study notes
- Cross-check generated headers/stubs from this XML against runtime dispatch tables in `opengl32`.
- Verify where `WGL_WINE_query_renderer` enums are consumed and whether attribute coverage matches runtime backend data.
- Confirm whether `glDebugEntry` is a true callable path or compatibility stub in Wine’s GL stack.
- Audit 32/64-bit builds for all `INT_PTR`-backed GL pointer-sized typedefs.

