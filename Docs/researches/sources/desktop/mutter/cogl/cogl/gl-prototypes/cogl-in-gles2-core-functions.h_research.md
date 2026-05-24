# Research: sources/desktop/mutter/cogl/cogl/gl-prototypes/cogl-in-gles2-core-functions.h

Source group: `group-011556-20ef7fe1825d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/cogl/cogl/gl-prototypes/cogl-all-functions.h`

**Purpose**
- Master aggregation list for Cogl GL entry points and extension groups.
- Uses X-macro style (`COGL_EXT_BEGIN`, `COGL_EXT_FUNCTION`, `COGL_EXT_END`) so the same file can generate different artifacts (prototypes, dispatch tables, feature flags) depending on macro definitions at include site.

**Important symbols / configuration**
- Includes the core subgroup headers, then declares extra groups directly (`only_in_big_gl`, `map_vbos`, `offscreen_blit`, `ARB_sampler_objects`, `vertex_array_object`, `sync`, `robustness`, etc.).
- Feature metadata fields encode:
- minimum desktop GL core version (`min_gl_major/min_gl_minor`)
- GLES availability flags (`COGL_EXT_IN_GLES*`)
- suffix probing rules (`"ARB\0OES\0"`, `"ARB:\0"` where `:` means alternate function-name suffix behavior)
- extension-name candidates (`"framebuffer_blit\0"`, `"map_buffer_range\0"`, etc.).
- `#ifdef GL_ARB_sync` gates `sync` declarations on header availability.

**Dependencies**
- Depends on macro contracts and flags being defined before inclusion.
- Pulls in:
- `cogl-core-functions.h`
- `cogl-in-gles2-core-functions.h`
- `cogl-in-gles-core-functions.h`
- `cogl-glsl-functions.h`
- Depends on GL typedefs/enums/types (`GLsync`, `GLeglImageOES`, `GLintptr`, etc.) from platform GL headers.

**Integration role**
- Central declaration source controlling capability detection and function-pointer loading consistency across GL/GLES backends.
- Encodes cross-API portability decisions in one place.

**Risks**
- Mismatch between extension string rules and real driver naming can silently disable functionality.
- Compile-time `GL_ARB_sync` guard can hide runtime-capable features if headers are old.
- Zero-separated strings are fragile; formatting mistakes can break probing logic non-obviously.

**Study notes**
- Trace where macros are defined before including this file to understand generated outputs.
- Verify how suffix rules with `:` are parsed in loader code.
- Check runtime extension/version resolution path for precedence: core version vs extension name vs suffix variants.

---

## `sources/desktop/mutter/cogl/cogl/gl-prototypes/cogl-core-functions.h`

**Purpose**
- Declares baseline GL API calls treated as always available in Cogl’s “core” feature group.

**Important symbols / configuration**
- Single `COGL_EXT_BEGIN(core, 0, 0, COGL_EXT_IN_GLES2, "\0", "\0")` block.
- Covers fundamental rendering/state/texture/buffer calls (`glBindBuffer`, `glBufferData`, `glDraw*`, `glTexImage2D`, `glReadPixels`, `glViewport`, etc.).

**Dependencies**
- Relies on same macro protocol and GL typedef environment.
- No direct include dependencies inside this file; intended to be included by higher-level lists.

**Integration role**
- Forms the mandatory dispatch surface used by almost all rendering paths.
- Acts as the baseline capability set before optional extension groups are considered.

**Risks**
- “Assume always available” can be brittle on unusual contexts/loaders if function resolution is incomplete.
- Contains APIs with subtle desktop/GLES behavior differences; call sites must still handle semantic differences.

**Study notes**
- Compare this list against actual minimum context requirements in Cogl backend init.
- Audit whether any functions here are ever null-checked in loader code (possible assumption mismatch).

---

## `sources/desktop/mutter/cogl/cogl/gl-prototypes/cogl-gles2-functions.h`

**Purpose**
- GLES2-focused aggregate include file that composes core, GLES-shared, GLES2-core, and GLSL function groups.

**Important symbols / configuration**
- No direct `COGL_EXT_BEGIN` blocks; purely composition.
- Includes:
- `cogl/cogl-core-functions.h`
- `cogl/cogl-in-gles-core-functions.h`
- `cogl/cogl-in-gles2-core-functions.h`
- `cogl/cogl-glsl-functions.h`

**Dependencies**
- Depends on those four headers and the same macro-definition pattern.
- Notably uses include paths without `gl-prototypes/` prefix, so include-directory setup matters.

**Integration role**
- Provides a curated function universe for GLES2 build/loader generation paths.
- Reduces duplication by reusing shared lists.

**Risks**
- Include path divergence vs other files (which use `cogl/gl-prototypes/...`) can cause portability/build issues if include dirs differ.
- If one subgroup changes availability semantics, this aggregate silently inherits behavior.

**Study notes**
- Confirm where this header is used versus `cogl-all-functions.h`; likely different generation targets.
- Validate include-path consistency across build system and generated sources.

---

## `sources/desktop/mutter/cogl/cogl/gl-prototypes/cogl-glsl-functions.h`

**Purpose**
- Declares shader-related function groups spanning GL2/GLES2 core and ARB extension fallbacks.

**Important symbols / configuration**
- `shaders_glsl_2_only`: program/shader object lifecycle and info queries.
- `shader_objects_or_gl2`: compile/link/uniform upload APIs, tied to GL2 core or `ARB_shader_objects`.
- `vertex_shaders`: attribute specification APIs, tied to GL2 core or `ARB_vertex_shader`.
- All groups marked with min GL 2.0 and `COGL_EXT_IN_GLES2`.

**Dependencies**
- Macro protocol and GL shader-related types (`GLuint`, `GLchar`, etc.).
- Runtime extension/version detection logic for ARB fallback groups.

**Integration role**
- Defines the programmable-pipeline surface Cogl needs for modern rendering paths.
- Bridges desktop extension-era APIs and GLES2/core profiles.

**Risks**
- ABI/signature mismatches are high-impact here (uniform/attrib calls are hot-path and correctness-critical).
- Extension fallback logic can be wrong on drivers exposing partial shader support.

**Study notes**
- Inspect call sites for assumptions about shader compiler/linker error handling.
- Check whether Cogl normalizes ARB vs core symbol naming consistently in loader-generated code.

---

## `sources/desktop/mutter/cogl/cogl/gl-prototypes/cogl-in-gles-core-functions.h`

**Purpose**
- Declares functions that are core in GLES variants but not core in desktop GL, with desktop extension fallback.

**Important symbols / configuration**
- Single group `only_in_both_gles` with `glDepthRangef`.
- Desktop mapping uses GL 4.1 core minimum or `ARB_ES2_compatibility`.

**Dependencies**
- Macro protocol and extension probing logic (`ARB_ES2_compatibility`).
- GL type definitions for `GLfloat`.

**Integration role**
- Encodes API-bridging for depth-range precision function naming differences between GL and GLES.

**Risks**
- Depth range API confusion (`glDepthRange` double vs `glDepthRangef` float) may cause subtle precision/compatibility issues if wrong path bound.
- Desktop fallback depends on relatively newer GL/extension support.

**Study notes**
- Verify where Cogl chooses `glDepthRangef` vs `glDepthRange` at runtime.
- Check if both symbols can coexist and whether dispatch selection is deterministic.

---

## `sources/desktop/mutter/cogl/cogl/gl-prototypes/cogl-in-gles2-core-functions.h`

**Purpose**
- Declares GLES2-core functionality that may require extensions or newer core versions on desktop GL/GLES1.

**Important symbols / configuration**
- `offscreen` group (FBO/renderbuffer/mipmap APIs) with suffix rules `"ARB:\0EXT\0OES\0"` and extension `"framebuffer_object"`.
- `blending` group adds `glBlendColor`.
- Optional blending groups:
- `blend_func_separate` (`EXT_blend_func_separate` fallback)
- `blend_equation_separate` (`EXT_blend_equation_separate` fallback)

**Dependencies**
- Macro protocol, GL types, and extension detection.
- Depends heavily on correct suffix mapping for FBO functions (comment notes ARB naming irregularity).

**Integration role**
- Supplies offscreen rendering and advanced blending primitives needed by compositing and texture workflows.
- Critical for framebuffer-based rendering paths in Cogl/Mutter.

**Risks**
- FBO extension naming irregularities are a known compatibility trap; loader bugs here break offscreen rendering.
- Optional blend APIs require fallback behavior if unavailable; missing guards can cause runtime failures.
- `glGenerateMipmap` availability varies on older stacks.

**Study notes**
- Audit runtime feature checks before any FBO/blend-separate calls.
- Validate test coverage for ARB/EXT/OES FBO variants and mixed GL/GLES driver environments.

