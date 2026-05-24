# Research: sources/graphics/mesa/src/mesa/glapi/es2api/libgles2_public.c

Source group: `group-021596-3cd67034bd6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/mesa/glapi/es2api/gles2-symbols.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/mesa/glapi/es2api/gles2-symbols.txt)
- **Purpose:** Canonical ABI symbol allowlist used by `symbols_check` to verify exported `GLESv2` entrypoints match expected OpenGL ES 2.0/3.x API surface.
- **Important symbols/configuration:** Flat list of `gl*` public functions, spanning core ES2 (`glBindBuffer`, `glDrawElements`) plus newer ES3.x-style entrypoints (`glDispatchCompute`, program pipeline, debug, transform feedback, DSA-like `glProgramUniform*`).
- **Dependencies:** Consumed by Meson `es2-ABI-check` test in [`meson.build`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/mesa/glapi/es2api/meson.build).
- **Integration role:** Acts as ABI contract guardrail so build/test fails if symbol exports drift unintentionally.
- **Risks:** Manual list drift vs generated/actual exports; omissions break downstream apps expecting symbols, extras may indicate accidental ABI expansion.
- **Study notes:** Compare against generated dispatch headers and platform export defs (`gles2.def`) when investigating ABI mismatches.

## [sources/graphics/mesa/src/mesa/glapi/es2api/gles2.def.in](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/mesa/glapi/es2api/gles2.def.in)
- **Purpose:** Windows module-definition template listing exported GLES symbols with stdcall decoration (`@N` byte-count suffix) for 32-bit GCC ABI compatibility.
- **Important symbols/configuration:** One line per GL function, e.g. `glBindBuffer@8`, `glTexImage2D@36`; suffix encodes argument stack size and therefore calling-convention ABI.
- **Dependencies:** Transformed into `gles2.def` via Meson `custom_target` and injected into shared library build via `vs_module_defs`.
- **Integration role:** Controls precise exported symbol names on Windows, aligning loader-visible ABI with GL ES entrypoints.
- **Risks:** Incorrect `@N` suffix or missing entry can cause link/load failures that are platform/arch-specific; keeping this in sync with API list is high-friction and error-prone.
- **Study notes:** Treat as ABI-critical data file; changes should be cross-checked with function signatures and symbol-check outputs.

## [sources/graphics/mesa/src/mesa/glapi/es2api/libgles2_public.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/mesa/glapi/es2api/libgles2_public.c)
- **Purpose:** Defines public GLES2 entrypoint stubs for the `GLESv2` shared library, selecting arch-specific TLS assembly stubs when available, otherwise C stubs.
- **Important symbols/configuration:** Includes `glapi/glapi_priv.h`; conditional on `_GLAPI_ENTRY_ARCH_TLS_H`; macro switches `MAPI_TMP_STUB_ASM_GCC_NO_HIDDEN` vs `MAPI_TMP_DEFINES` + `MAPI_TMP_PUBLIC_ENTRIES_NO_HIDDEN`; final inclusion of generated `es2_glapi_mapi_tmp.h`.
- **Dependencies:** Requires generated header from dispatch generator and private GLAPI infrastructure.
- **Integration role:** Thin compilation unit wiring generated dispatch machinery into exported public API.
- **Risks:** Mis-set macro path can alter symbol visibility/stub type; generated header mismatch can break build or runtime dispatch behavior.
- **Study notes:** This file is mostly build-time glue; most behavior lives in generated header and shared GLAPI internals.

## [sources/graphics/mesa/src/mesa/glapi/es2api/meson.build](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/mesa/glapi/es2api/meson.build)
- **Purpose:** Build script for Mesa `GLESv2` library, including code generation, Windows export-def generation, shared library linkage, pkg-config metadata, and optional ABI symbol checks.
- **Important symbols/configuration:**  
  - `custom_target('es2_glapi_mapi_tmp.h')` runs `gen_gldispatch_mapi.py glesv2 gl.xml`.  
  - Windows-specific `_es2_c_args += ['-D_GDI32_']`.  
  - `custom_target('gles2.def')` from `gles2.def.in`.  
  - `shared_library('GLESv2...')` with hidden visibility, `vs_module_defs`, `soversion/version/darwin_versions`, links against `shared_glapi_lib`.  
  - `pkg.generate(... filebase: 'glesv2' ...)`.  
  - Optional `test('es2-ABI-check', ... gles2-symbols.txt ...)`.
- **Dependencies:** Python generator, GL XML registry, GLAPI shared lib, threading/libdrm/libm/libdl/mesautil dependencies, optional symbol checker tool.
- **Integration role:** Central orchestration point turning registry + templates + glue C into installable GLESv2 runtime and ABI validation.
- **Risks:** Generator input/version changes can silently alter entrypoints; platform conditionals may diverge behavior across Windows vs non-Windows; hidden visibility plus export-def coupling is sensitive.
- **Study notes:** For ABI/debug issues, start here to trace generation pipeline and check whether `with_symbols_check` is enabled in the current build configuration.

