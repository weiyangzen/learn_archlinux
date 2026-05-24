# Research: sources/desktop/mutter/cogl/cogl/deprecated/cogl-program-private.h

Source group: `group-011550-66065c25d750`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/cogl/cogl/deprecated/cogl-program-private.h`
- **Purpose:** Internal data model for deprecated `CoglProgram` and program-uniform bookkeeping used by the GL backend.
- **Important symbols/configuration:**
  - `struct _CoglProgram`: `attached_shaders` (`GSList`), `custom_uniforms` (`GArray` of `CoglProgramUniform`), `age` mutation counter.
  - `struct _CoglProgramUniform`: uniform `name`, typed `CoglBoxedValue`, cached GL `location`, flags `location_valid` and `dirty`.
  - Internal APIs: `_cogl_program_flush_uniforms`, `_cogl_program_has_fragment_shader`, `_cogl_program_has_vertex_shader`.
- **Dependencies:** GLib object/types (`GObject`, `GSList`, `GArray`), OpenGL types (`GLint`, `GLuint`), boxed uniform value API.
- **Integration role:** Bridge between high-level deprecated program API and per-GL-program uniform upload/caching.
- **Risks:** Location cache validity depends on correct `gl_program_changed` signaling; stale locations would misdirect uniform updates.
- **Study notes:** `age` indicates shader list changes; useful to track invalidation triggers in pipeline/program-cache code.

### `sources/desktop/mutter/cogl/cogl/deprecated/cogl-program.c`
- **Purpose:** Implements deprecated `CoglProgram` lifecycle, shader attachment, logical uniform-location mapping, and uniform flush to GL.
- **Important symbols/configuration:**
  - `cogl_program_new()` initializes uniform array and `age`.
  - `cogl_program_attach_shader()` prepends shader ref and increments `age`.
  - `cogl_program_get_uniform_location()` maps uniform names to stable integer indices (not raw GL locations).
  - `cogl_program_set_uniform_*()` mutates `CoglBoxedValue` and marks uniform dirty.
  - `_cogl_program_flush_uniforms()` resolves `glGetUniformLocation` lazily and uploads via `_cogl_boxed_value_set_uniform`.
  - `cogl_program_link()` intentionally no-op.
- **Dependencies:** `cogl-context-private`, GL driver abstraction (`CoglDriver`, `GE/GE_RET` macros), deprecated shader internals, boxed-value helpers.
- **Integration role:** Acts as a deferred/unified uniform store so GLSL pipeline backend can relink programs and still reapply uniform state consistently.
- **Risks:**
  - `cogl_program_modify_uniform()` can return `NULL` on invalid input; callers immediately dereference result (relies on `g_return_*` behavior and valid caller usage).
  - Uniform lookup is linear by name; many uniforms could make set/get slower.
  - No dedup on attached shaders; repeated attaches possible.
- **Study notes:** This file confirms program object is mostly metadata/state; actual GL program assembly is elsewhere in pipeline backend.

### `sources/desktop/mutter/cogl/cogl/deprecated/cogl-program.h`
- **Purpose:** Public type declaration for deprecated `CoglProgram`.
- **Important symbols/configuration:** `COGL_TYPE_PROGRAM`, `G_DECLARE_FINAL_TYPE(CoglProgram, ...)`.
- **Dependencies:** GObject type system and Cogl export macros (through included umbrella headers).
- **Integration role:** Provides ABI-visible program type used by deprecated shader/program API in `cogl-shader.h`.
- **Risks:** Minimal by itself; deprecation means long-term migration pressure.
- **Study notes:** No behavior here; implementation details live in private header/source.

### `sources/desktop/mutter/cogl/cogl/deprecated/cogl-shader-private.h`
- **Purpose:** Internal struct for deprecated `CoglShader`.
- **Important symbols/configuration:**
  - `gl_handle` (compiled GL shader object id).
  - `compilation_pipeline` (pipeline/context association used for GL operations).
  - `type` (`CoglShaderType`), `source` shader text.
- **Dependencies:** Public deprecated shader API header, `CoglPipeline`.
- **Integration role:** Carries enough state for compilation/deletion and shader-type checks from program code.
- **Risks:** Raw pointers/handles require strict lifecycle discipline across context/pipeline teardown.
- **Study notes:** `compilation_pipeline` implies shader object is context-bound indirectly through a pipeline.

### `sources/desktop/mutter/cogl/cogl/deprecated/cogl-shader.c`
- **Purpose:** Implements deprecated `CoglShader` creation, source assignment, type query, and GL shader deletion on dispose.
- **Important symbols/configuration:**
  - `cogl_shader_new()` only accepts vertex/fragment types.
  - `cogl_shader_source()` duplicates source into `self->source`.
  - `cogl_shader_dispose()` deletes GL shader via driver if `gl_handle != 0`.
- **Dependencies:** Context private API, GL driver abstraction, shader boilerplate include, GLib/GObject.
- **Integration role:** Front-end object for deprecated shader API consumed by deprecated program and backend compile/link paths.
- **Risks:**
  - `self->source` is overwritten with `g_strdup` but not freed here; repeated calls appear to leak unless freed elsewhere.
  - `source`/`compilation_pipeline` are not released in this file’s dispose path (possible ownership handled elsewhere, but not visible here).
  - Dispose assumes `compilation_pipeline->context` is valid if `gl_handle` exists.
- **Study notes:** Comment says handle should be released separately, but code still deletes if present; worth checking broader lifecycle contract to resolve that tension.

### `sources/desktop/mutter/cogl/cogl/deprecated/cogl-shader.h`
- **Purpose:** Public deprecated API for shaders and programs, with extensive GLSL builtin-compatibility documentation.
- **Important symbols/configuration:**
  - Type declaration: `COGL_TYPE_SHADER`, `G_DECLARE_FINAL_TYPE`.
  - Deprecated APIs (`COGL_DEPRECATED_FOR(cogl_snippet_)`): shader create/source/type-get, program create/attach/link/uniform set/get.
  - Documentation defines Cogl GLSL alias variables (matrices, attributes, varyings, outputs) for GL vs GLES portability.
- **Dependencies:** Cogl core types/macros, deprecated `CoglProgram` type, GObject.
- **Integration role:** Legacy user-facing programmable-pipeline surface; migration path points to `CoglSnippet`.
- **Risks:** API is explicitly legacy and planned for removal historically; maintainers should avoid new usage and migrate callers.
- **Study notes:** The header is the key reference for expected shader variable names in legacy GLSL code; useful when auditing old effects/shaders.

