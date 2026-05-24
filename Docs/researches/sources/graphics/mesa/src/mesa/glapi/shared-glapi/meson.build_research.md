# Research: sources/graphics/mesa/src/mesa/glapi/shared-glapi/meson.build

Source group: `group-021603-f0a2218233ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/glapi/shared-glapi/core.c`

**Purpose**
Implements Mesa’s shared GLAPI dispatch front-end: maps GL function names to dispatch slots/entrypoints, manages per-thread current context/dispatch table, and initializes no-op fallback behavior.

**Important symbols/configuration**
- `struct mapi_stub { size_t name_offset; int slot; }`: compact name→slot mapping into generated string pool.
- Generated data/hooks via `shared_glapi_mapi_tmp.h`:
  - `public_stubs`, `public_string_pool`, `table_noop_array`, `public_entries` (C fallback), arch stub constants.
- TLS globals:
  - `_mesa_glapi_tls_Dispatch` initialized to no-op table.
  - `_mesa_glapi_tls_Context` for opaque current context pointer.
- Key APIs:
  - `_mesa_glapi_get_dispatch_table_size()`
  - `_mesa_glapi_get_proc_offset()`
  - `_mesa_glapi_get_proc_address()`
  - `_glapi_new_nop_table()`
  - `_mesa_glapi_set_context()/get_context()`
  - `_mesa_glapi_set_dispatch()/get_dispatch()`
- Arch-specific entrypoint handling under `_GLAPI_ENTRY_ARCH_TLS_H`:
  - x86: runtime patch/generate jump stubs (`entry_generate_or_patch`, `entry_patch_public`).
  - x86_64/ppc64le: prebuilt asm entry regions, no runtime patch loop.
  - fallback: pure C `public_entries[]`.

**Dependencies**
- Internal headers: `glapi/glapi_priv.h`, generated `shared_glapi_mapi_tmp.h`.
- C runtime/threading primitives: `bsearch`, `strcmp`, `malloc`, `memcpy`, `once_flag/call_once`.
- External symbol `_mesa_noop_entrypoint` (from `mesa/main/context.c`).

**Integration role**
Sits between GL symbol lookup and actual per-context dispatch table calls. It provides stable entrypoints and thread-local routing so GL calls land in the correct driver/context implementation.

**Risks**
- Arch stub correctness is fragile (hardcoded instruction templates, slot patch offsets, entry size assumptions).
- Runtime code patching on x86 can be sensitive to memory protections/toolchain flags (`GLX_X86_READONLY_TEXT` path split).
- Name lookup depends on generated sorted stub tables; generation mismatch would break `bsearch`.
- TLS initialization/fallback behavior is critical; wrong dispatch pointer means no-op calls or crashes.

**Study notes**
- Read generated `shared_glapi_mapi_tmp.h` alongside this file; most runtime behavior/data shape comes from codegen.
- Track how `_gloffset_COUNT` and `public_stubs` are produced from API XML to understand slot stability guarantees.


## `sources/graphics/mesa/src/mesa/glapi/shared-glapi/meson.build`

**Purpose**
Build definition for shared GLAPI static library and its generated header used by `core.c`.

**Important symbols/configuration**
- `custom_target('shared_glapi_mapi_tmp.h', ...)`:
  - Inputs: `mapi_abi.py`, GL/EGL XML API spec, `libgl-symbols.txt`.
  - Command runs python generator with `--printer shared-glapi`.
  - `capture : true` emits generated header content.
- `static_library('glapi', ['core.c', shared_glapi_mapi_tmp_h], ...)`:
  - Defines `-DMAPI_MODE_SHARED_GLAPI`.
  - Hidden symbol visibility.
  - Thread + Mesa util deps.
  - `install : false` indicates internal build artifact.

**Dependencies**
- Build-time: Python generator tooling and XML/spec files.
- Link/compile: `dep_thread`, `idep_mesautil`, include dirs `inc_mesa/inc_src/inc_include`.

**Integration role**
Provides the generated ABI glue (`shared_glapi_mapi_tmp.h`) and compiles `core.c` into `libglapi`, which other Mesa components consume for GL dispatch infrastructure.

**Risks**
- Generator input drift (XML/spec/symbol list mismatch) can silently alter slot/name mappings.
- Build flag changes (`MAPI_MODE_SHARED_GLAPI`, visibility, LTO quirks) can affect ABI/symbol resolution behavior.
- As static/internal lib, integration failures may only surface downstream at final link/runtime.

**Study notes**
- For behavior changes, diff regenerated `shared_glapi_mapi_tmp.h` first.
- Validate that symbol list and API XML revisions are coordinated to avoid dispatch offset regressions.

