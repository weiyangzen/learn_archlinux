# Research: sources/gaming/wine/dlls/wintab.dll16/wintab.dll16.spec

Source group: `group-019799-49aeff7b9983`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wintab.dll16/Makefile.in`
- **Purpose**: Build definition for Wine’s 16-bit `wintab.dll16` shim module.
- **Important configuration**
  - `MODULE = wintab.dll16`: names the produced 16-bit DLL.
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,wintab32.dll`: forces 16-bit build and ties this module to `wintab32.dll` as the main companion module.
  - `SOURCES = wintab.c`: single-source implementation.
- **Dependencies**: Wine build system (`Makefile.in` conventions, Wine build wrapper flags) and a corresponding `wintab32.dll` integration target.
- **Integration role**: Packaging/ABI glue layer so Win16 Wintab exports are present in Wine, likely for legacy app compatibility.
- **Risks**
  - Hard dependency expectation on `wintab32.dll` behavior/layout.
  - Single-source stub module means minimal runtime functionality despite successful linkage.
- **Study notes**: Confirm how `--main-module` affects dispatch/forwarding in Wine’s 16/32-bit bridge for this DLL pair.

### `sources/gaming/wine/dlls/wintab.dll16/wintab.c`
- **Purpose**: Win16 Wintab API surface implementation in Wine; currently almost entirely stubbed.
- **Important symbols/configuration**
  - `WINE_DEFAULT_DEBUG_CHANNEL(wintab)` enables categorized logging.
  - `DECLARE_HANDLE16` macro defines Win16 handle typedef families for `HMGR16`, `HCTX16`, `HWTHOOK16`.
  - `LOGCONTEXT16` reproduces Win16 tablet context structure (fields for packet masks, coordinate transforms, sensitivity, system mode).
  - Callback typedefs: `WTENUMPROC16`, `WTCONFIGPROC16`, `WTHOOKPROC16`.
  - Exported entrypoints (`WTInfo16`, `WTOpen16`, `WTMgr*16`, etc.) log `FIXME` and mostly return failure/zero; a few return non-failure placeholders (`WTClose16`/`WTQueuePacketsEx16` return `TRUE`).
- **Dependencies**
  - Wine/Windows headers: `windef.h`, `winbase.h`, `wintab.h`, `wine/windef16.h`, `wine/debug.h`.
  - ABI contract defined externally in `.spec`.
- **Integration role**: Provides callable Win16 exports with correct signatures/ordinal mapping so legacy apps can load the DLL without missing symbols, even though behavior is largely unimplemented.
- **Risks**
  - Functional gap: tablet features effectively unavailable.
  - Potential app-logic misinterpretation due to inconsistent stub return values (`TRUE` in unimplemented paths).
  - ABI sensitivity: Win16 types/calling conventions make structure packing and pointer-width correctness critical.
- **Study notes**
  - Prioritize which APIs should be minimally functional first (`WTInfo`, `WTOpen`, packet retrieval path).
  - Compare return semantics against WinTab spec to avoid false-success behavior in stubs.

### `sources/gaming/wine/dlls/wintab.dll16/wintab.dll16.spec`
- **Purpose**: Export table and calling-convention map for Win16 `wintab.dll16`.
- **Important symbols/configuration**
  - Ordinal-based exports (20–206) mapped to `*16` C implementations.
  - Uses `pascal` calling convention and mostly `-ret16` annotations (16-bit return handling).
  - Signatures encode Win16 ABI types (`word`, `s_word`, `ptr`, `str`, `long`) and identify obsolete-but-exported APIs (e.g., `WTQueuePackets`, `WTMgrPacketHook*`).
- **Dependencies**
  - Must stay synchronized with `wintab.c` function names/signatures.
  - Consumes Wine spec-file tooling for thunk/export generation.
- **Integration role**: Authoritative ABI contract for loader/linker compatibility with Win16 apps expecting Wintab ordinals.
- **Risks**
  - Any ordinal/signature drift from historical WinTab ABI can break app loading or cause stack corruption.
  - Mismatch between spec signature and C prototype would be high-impact in 16-bit calling contexts.
- **Study notes**
  - Verify prototype parity between `.spec` and C for all entries.
  - Cross-check obsolete entry behavior expectations, since they are still exported for compatibility.

