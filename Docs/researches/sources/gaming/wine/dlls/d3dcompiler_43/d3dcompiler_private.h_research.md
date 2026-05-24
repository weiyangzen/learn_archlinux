# Research: sources/gaming/wine/dlls/d3dcompiler_43/d3dcompiler_private.h

Source group: `group-018633-77f1d6d487d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3dcompiler_43/compiler.c`
- **Purpose:** Implements core `d3dcompiler_43` entrypoints for preprocessing, assembling, compiling, disassembling, and file-based compilation (`D3DAssemble`, `D3DCompile*`, `D3DPreprocess`, `D3DDisassemble`, `D3DCompileFromFile`).
- **Important symbols/config:** `hresult_from_vkd3d_result()` maps VKD3D status to HRESULT; `wpp_mutex` serializes `D3DAssemble` because the asm path is not thread-safe; `d3dcompiler_include_from_file_*` provides `D3D_COMPILE_STANDARD_FILE_INCLUDE` behavior; `D3DXERR_INVALIDDATA` used for asm failures.
- **Dependencies:** Wine/Win32 APIs (`CreateFile*`, `ReadFile`, `CRITICAL_SECTION`, `ID3DBlob`), internal assembler (`SlAssembleShader`, `shader_write_bytecode`), VKD3D glue (`vkd3d_D3DPreprocess`, `vkd3d_D3DCompile2VKD3D`, `vkd3d_shader_compile`).
- **Integration role:** Bridges public D3DCompiler API to two backends: legacy text assembler for `D3DAssemble`, and VKD3D-based preprocess/compile/disassemble for modern bytecode flows.
- **Risks/limitations:** Many flags/comments are accepted but ignored with `FIXME`; include path resolution is simplistic (backslash/current dir concatenation); multiple APIs return broad `E_FAIL` on parse/read issues; `D3DLoadModule` is stubbed (`E_NOTIMPL`).
- **Study notes:** Follow call chains `D3DCompile -> D3DCompile2 -> vkd3d_D3DCompile2VKD3D` and `D3DAssemble -> preprocess_shader -> assemble_shader`; verify blob ownership/release paths when integrating new diagnostics.

## `sources/gaming/wine/dlls/d3dcompiler_43/d3dcompiler_43.spec`
- **Purpose:** Declares exported DLL entrypoints and calling conventions for `d3dcompiler_43`.
- **Important symbols/config:** Exports include `D3DCompile`, `D3DDisassemble`, `D3DPreprocess`, `D3DReflect`, blob/signature helpers; `D3DAssemble` marked `-private`; several entries are `@ stub` (`D3DCompressShaders`, `D3DDecompressShaders`, etc.).
- **Dependencies:** Wine build/export system (`.spec`) and function implementations in this DLL.
- **Integration role:** Defines ABI surface visible to consumers and which functions are currently callable vs stubbed.
- **Risks/limitations:** Exported-but-stubbed APIs may satisfy load-time symbol resolution yet fail at runtime.
- **Study notes:** Keep this file aligned with implemented functions to avoid ABI drift and confusing runtime behavior.

## `sources/gaming/wine/dlls/d3dcompiler_43/d3dcompiler_private.h`
- **Purpose:** Central private header for internal shader assembler/writer/reflection infrastructure and shared constants.
- **Important symbols/config:** Defines IR structures (`bwriter_shader`, `instruction`, `shader_reg`), parser backend callbacks (`asmparser_backend`), parse/message status types, opcode/register enums, swizzle/writemask macros, DXBC tag macros, and internal function prototypes (`SlAssembleShader`, `shader_write_bytecode`, parser creators).
- **Dependencies:** Wine internals (`debug`, `list`, `rbtree`), Windows COM/base headers, public `d3dcompiler.h`, local `utils.h`, VKD3D shader headers.
- **Integration role:** Internal contract tying lexer/parser, bytecode writer, reflection parser, and debug utilities together.
- **Risks/limitations:** Large shared surface means enum/layout changes can silently break multiple translation units; extensive legacy opcode coverage increases maintenance burden.
- **Study notes:** Use this as the map for cross-file symbol ownership; especially useful for tracing opcode naming/IR encoding and parser backend responsibilities.

## `sources/gaming/wine/dlls/d3dcompiler_43/linker.c`
- **Purpose:** Provides COM objects for D3D11 dynamic shader linking APIs (`ID3D11FunctionLinkingGraph`, `ID3D11Linker`).
- **Important symbols/config:** Fully implemented `QueryInterface`/`AddRef`/`Release` and creators (`D3DCreateFunctionLinkingGraph`, `D3DCreateLinker`); operational methods (`Link`, `UseLibrary`, graph wiring/signature methods) are stubs returning `E_NOTIMPL`.
- **Dependencies:** COM conventions, Wine debug/logging, `d3dcompiler_private.h`.
- **Integration role:** API-surface placeholder enabling object creation and lifetime behavior while functional linking is unimplemented.
- **Risks/limitations:** Caller code that expects actual linking graph behavior will fail at use time; only minimal argument validation exists in create functions.
- **Study notes:** Good insertion point for future feature work; vtable wiring and object lifetime scaffolding are already in place.

## `sources/gaming/wine/dlls/d3dcompiler_43/reflection.c`
- **Purpose:** Implements shader reflection object model (D3D10/11 and optionally D3D12 interface compatibility) by parsing DXBC sections.
- **Important symbols/config:** Core object `d3dcompiler_shader_reflection`; null sentinel objects for invalid calls; parsers for `RDEF`, signatures (`ISGN`/`OSGN`/`OSG5`/`PCSG`), `STAT`, and `SHDR/SHEX`; type cache via red-black tree keyed by type offset; compile-time branching on `D3D_COMPILER_VERSION`.
- **Dependencies:** VKD3D DXBC parser/free APIs, Wine rb-tree helpers, D3D shader reflection structs/interfaces, utility readers (`read_u32`, `skip_u32_unknown`).
- **Integration role:** Supplies `D3DReflect` / `D3D10ReflectShader` functionality used by tooling/runtime for binding metadata, signatures, constant buffers, and instruction stats.
- **Risks/limitations:** Partial stubs remain in reflection vtables (feature level, interfaces, some instruction counters); parser accepts known chunk layouts and reports `FIXME`/fails for unknown sizes/tags; correctness depends on careful bounds/offset trust from DXBC sections.
- **Study notes:** Start from `d3dcompiler_shader_reflection_init()` dispatch by section tag; then inspect `d3dcompiler_parse_rdef()` and type-resolution path (`get_reflection_type`) to understand metadata graph construction.

## `sources/gaming/wine/dlls/d3dcompiler_43/utils.c`
- **Purpose:** Debug/format helpers for enums/registers/opcodes plus shared parser utilities.
- **Important symbols/config:** `debug_d3dcompiler_*` stringifiers; register/swizzle/writemask formatters (`debug_print_dstreg`, `debug_print_srcreg`); `skip_u32_unknown()` logging helper; `compilation_message()` dynamic message buffer growth (`MESSAGEBUFFER_INITIAL_SIZE` from private header).
- **Dependencies:** Internal enums/IR from `d3dcompiler_private.h`, Wine debug formatting (`wine_dbg_sprintf`), C stdio/alloc APIs.
- **Integration role:** Used across assembler and reflection paths for diagnostics, traces, and parser error/warn text accumulation.
- **Risks/limitations:** `compilation_message()` retries `vsnprintf()` in a loop with the same `va_list`, which is a portability/correctness hazard on platforms where `va_list` cannot be reused without `va_copy`; unknown enum values often degrade to `"unknown"`/`FIXME`.
- **Study notes:** This file is mostly observability infrastructure; changes here affect developer-facing logs and troubleshooting quality more than shader semantics.

## `sources/gaming/wine/dlls/d3dcompiler_43/utils.h`
- **Purpose:** Small shared utility header for binary parsing helpers.
- **Important symbols/config:** `read_u32(const char **ptr)` reads and advances pointer; declaration for `skip_u32_unknown()`.
- **Dependencies:** `<stdint.h>` and implicit `memcpy` availability via including C units.
- **Integration role:** Fundamental primitive used by DXBC/STAT/RDEF/SHDR parsers across the module.
- **Risks/limitations:** No built-in bounds checking in `read_u32`; safety relies on callers validating section sizes before reads.
- **Study notes:** Treat this as low-level parsing glue; when auditing parser safety, track every `read_u32` path back to prior size checks.

