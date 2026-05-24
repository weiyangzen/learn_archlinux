# Research: sources/graphics/mesa/src/mesa/glapi/es1api/gles1-symbols.txt

Source group: `group-021595-ff18365fd99e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/glapi/es1api/gles1-symbols.txt`

**Purpose**
- Canonical ABI symbol allowlist for Mesa’s `GLESv1_CM` public entrypoints.
- Used as the expected exported symbol set for OpenGL ES 1.1 + extension-pack functions.

**Important symbols/configuration**
- Plain symbol names only (no calling-convention suffixes), e.g. `glActiveTexture`, `glPointSizePointerOES`, `glViewport`.
- Includes fixed-point ES 1.x variants (`*x`, `*xv`) and float variants (`*f`, `*fv`), reflecting ES 1.1 API surface.
- Comments tie scope to ES 1.1 extension pack spec.

**Dependencies**
- Consumed by symbol/ABI validation logic (wired in `meson.build` test).
- Must stay aligned with generated stubs/dispatch and Windows `.def` list.

**Integration role**
- Acts as CI/build-time contract to prevent accidental symbol addition/removal from `libGLESv1_CM`.

**Risks**
- Drift from actual exports causes ABI-check failures or, worse, missed ABI regressions if list is stale.
- Extension symbol presence here implies compatibility expectation; removing can break consumers.

**Study notes**
- Compare periodically against generated dispatch (`gen_gldispatch_mapi.py` output) and platform export files.
- `glPointSizePointerOES` is a useful canary for extension coverage consistency.

---

## `sources/graphics/mesa/src/mesa/glapi/es1api/gles1.def.in`

**Purpose**
- Template export definition list for Windows stdcall naming in 32-bit builds.

**Important symbols/configuration**
- Each entry has stdcall byte-count suffix, e.g. `glClear@4`, `glTexImage2D@36`, `glFinish@0`.
- Header comment documents why suffixes exist (stdcall ABI on 32-bit GCC/Windows).

**Dependencies**
- Transformed by Meson custom target into `gles1.def`.
- Consistency depends on correct parameter-size accounting per function signature.

**Integration role**
- Drives linker/export table for `GLESv1_CM` on Windows via `vs_module_defs`.
- Ensures legacy Windows consumers resolve decorated names correctly.

**Risks**
- Any wrong `@N` value can break runtime symbol resolution on 32-bit Windows.
- Must be kept synchronized with API signature changes and symbol list evolution.

**Study notes**
- High-value verification path: cross-check `@N` counts with official prototypes when touching API files.
- Compare function set against `gles1-symbols.txt` to catch missing/extra exports.

---

## `sources/graphics/mesa/src/mesa/glapi/es1api/libgles1_public.c`

**Purpose**
- Minimal compilation unit that instantiates public GLES1 entrypoints (assembly TLS path or C fallback).

**Important symbols/configuration**
- Includes `glapi/glapi_priv.h`.
- Conditional on `_GLAPI_ENTRY_ARCH_TLS_H`:
  - If defined: include arch TLS header and set `MAPI_TMP_STUB_ASM_GCC_NO_HIDDEN`.
  - Else: set `MAPI_TMP_DEFINES` and `MAPI_TMP_PUBLIC_ENTRIES_NO_HIDDEN` for C stubs.
- Includes generated `es1_glapi_mapi_tmp.h`, which expands macros into actual entrypoint code.

**Dependencies**
- Build-generated header `es1_glapi_mapi_tmp.h`.
- GLAPI internal macro framework and optional arch TLS implementation headers.

**Integration role**
- Bridge between generated dispatch template and final exported `libGLESv1_CM` symbols.

**Risks**
- Macro-path mismatch can silently alter visibility/stub behavior across architectures.
- Heavy macro indirection raises maintenance/debug cost when entrypoint behavior diverges.

**Study notes**
- To trace an entrypoint, inspect generated header plus macro definitions in GLAPI internals.
- Architecture-specific behavior depends on whether TLS entry path is enabled at compile time.

---

## `sources/graphics/mesa/src/mesa/glapi/es1api/meson.build`

**Purpose**
- Build orchestration for Mesa’s `libGLESv1_CM` shared library, packaging, and optional ABI test.

**Important symbols/configuration**
- `custom_target('es1_glapi_mapi_tmp.h', ...)` runs `gen_gldispatch_mapi.py glesv1 gl.xml`.
- Windows-specific `_es1_c_args += ['-D_GDI32_']` when `with_platform_windows`.
- `custom_target('gles1.def', input: gles1.def.in, command: gen_vs_module_defs_normal_command)`.
- `shared_library('GLESv1_CM' + suffix, ...)`:
  - sources: `libgles1_public.c` + generated header
  - `vs_module_defs : gles1_def`
  - `gnu_symbol_visibility : 'hidden'`
  - links with `shared_glapi_lib`
  - dependencies include thread, drm, math, dl, mesautilc11
  - ABI versions: `soversion` non-Windows `1`, `version '1.1.0'`, `darwin_versions '3.0.0'`.
- `pkg.generate(...)` emits `glesv1_cm.pc`.
- Optional `es1-ABI-check` test compares built lib exports to `gles1-symbols.txt`.

**Dependencies**
- Python generator + OpenGL registry XML.
- Meson variables from broader Mesa build (`shared_glapi_lib`, `glapi_xml_py_deps`, toolchain args, dep_*).

**Integration role**
- Central glue connecting API generation, platform-specific exports, shared library creation, pkg-config metadata, and ABI guardrails.

**Risks**
- Generator input/schema drift (`gl.xml`, script changes) can change entrypoint set unexpectedly.
- Hidden visibility + explicit exports means misconfiguration can drop required symbols.
- Platform-conditional naming/version fields may create packaging differences across OSes.

**Study notes**
- ABI-check gate is key: keep enabled in CI to catch symbol regressions early.
- When debugging missing symbol issues, inspect generated `es1_glapi_mapi_tmp.h`, `gles1.def`, and final exported symbol table together.

