# Research: sources/gaming/wine/dlls/lzexpand.dll16/lzexpand.dll16.spec

Source group: `group-018988-188eeeff59ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/lzexpand.dll16/Makefile.in`
- **Purpose**: Build script for the 16-bit `lzexpand` compatibility DLL in Wine.
- **Important configuration**
  - `MODULE = lzexpand.dll16`
  - `IMPORTS = lz32` (links against 32-bit LZ implementation)
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,lz32.dll` (forces 16-bit build and ties this module to `lz32.dll` as main backend module)
  - Single source file: `lzexpand.c`.
- **Dependencies**: Wine build system + `lz32` module.
- **Integration role**: Declares this DLL as a thin Win16-facing layer over `lz32`.
- **Risks**
  - Tight coupling to `lz32.dll` via `--main-module`; backend changes can break this wrapper.
  - No local fallback logic if imported `lz32` behavior changes.
- **Study notes**
  - Confirm how `--main-module,lz32.dll` affects thunking/runtime symbol resolution in this tree.

---

### `sources/gaming/wine/dlls/lzexpand.dll16/lzexpand.c`
- **Purpose**: Win16 API wrapper/shim for LZ expansion functions, forwarding to Wine’s LZ32/Win32 implementations while translating handles.
- **Important symbols/logic**
  - `MAX_LZSTATES 16`
  - `IS_LZ_HANDLE(h)`: treats `0x400..0x40f` as internal LZ state handles.
  - Exported wrappers: `LZStart16`, `LZInit16`, `GetExpandedName16`, `LZRead16`, `LZSeek16`, `LZCopy16`, `LZOpenFile16`, `LZClose16`, `CopyLZFile16`, `LZDone16`.
  - Core pattern: if handle is an LZ state handle, call `LZ*`; otherwise convert DOS/Win32 file handles and use `_lread`/`_llseek` or `LZCopy`.
- **Dependencies**
  - Headers: `windef.h`, `winbase.h`, `lzexpand.h`, `wine/winbase16.h`, `wine/debug.h`.
  - External APIs: `LZInit/LZRead/LZSeek/LZCopy/LZOpenFileA/LZClose/GetExpandedNameA`, handle converters `DosFileHandleToWin32Handle`, `Win32HandleToDosFileHandle`, `DisposeLZ32Handle`, plus `_lread`, `_llseek`.
- **Integration role**
  - Compatibility bridge between Win16 callers and Wine’s Win32 LZ/file infrastructure.
  - Preserves legacy behavior for both compressed and normal files through mixed-path dispatch.
- **Risks**
  - Hardcoded LZ handle range may drift from backend allocation policy.
  - Multiple casts between `HFILE16`, `HFILE`, `INT/INT16` can hide truncation/sign issues.
  - `LZCopy16` returns `0` when `LZInit16` fails (`<=0`), potentially collapsing distinct error codes.
  - Correctness depends on consistent ownership/lifetime across `LZClose` vs `DisposeLZ32Handle`.
- **Study notes**
  - Verify intended error propagation semantics against native Win16.
  - Cross-check where `0x400` LZ handle base is defined/guaranteed in Wine `lz32`.

---

### `sources/gaming/wine/dlls/lzexpand.dll16/lzexpand.dll16.spec`
- **Purpose**: Win16 export table/ABI contract for `lzexpand.dll16`.
- **Important symbols/configuration**
  - Ordinal-based exports `1..10`, mapped to `*16` implementations.
  - `pascal` calling convention throughout.
  - `-ret16` used on functions expected to return 16-bit values/handles.
  - Stubbed/not exported here: `#11 WEP`, `#12 ___EXPORTEDSTUB`.
- **Dependencies**: Must match function signatures in `lzexpand.c` and historical Win16 ABI expectations.
- **Integration role**: Defines binary interface consumed by legacy Win16 software.
- **Risks**
  - Any ordinal/signature/calling-convention mismatch is a hard compatibility break.
  - `-ret16` correctness is critical for handle/error return behavior.
- **Study notes**
  - Validate ordinals and prototypes against historical `LZEXPAND` docs/import libs used by old installers/apps.

