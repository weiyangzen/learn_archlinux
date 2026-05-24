# Research: sources/gaming/wine/dlls/wevtapi/wevtapi.spec

Source group: `group-019623-fb9abfe09f37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wevtapi/Makefile.in`
- **Purpose**: Build definition for Wine’s `wevtapi.dll` (Windows Event Log API shim).
- **Important configuration**
  - `MODULE = wevtapi.dll`
  - `IMPORTLIB = wevtapi` (import library name used by linkers)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL when available)
  - `SOURCES = main.c` (single implementation unit)
- **Dependencies**: Wine build system (`Wb` flags, module/spec pipeline), `main.c`, `wevtapi.spec`.
- **Integration role**: Registers this DLL in Wine’s build and controls native-vs-builtin behavior for runtime resolution.
- **Risks**
  - `--prefer-native` can mask builtin behavior during testing (native DLL may be loaded instead).
  - Single-source DLL means all API surface quality depends on `main.c` stubs.
- **Study notes**: Verify how `prefer-native` affects test reproducibility for apps that probe event-log APIs.

### `sources/gaming/wine/dlls/wevtapi/main.c`
- **Purpose**: Minimal/baseline implementation of `wevtapi` entry points; mostly stubs with debug traces.
- **Important symbols/behavior**
  - `WINE_DEFAULT_DEBUG_CHANNEL(wevtapi)` for logging via `FIXME`.
  - `log_pathW = L"C:\\windows\\temp\\evt.log"` hardcoded path used by config getter.
  - `EvtGetChannelConfigProperty(...)`: partially implemented for `EvtChannelLoggingConfigLogFilePath`; fills `EVT_VARIANT` + inline string, sets `ERROR_INSUFFICIENT_BUFFER` when needed.
  - `EvtOpenChannelConfig(...)` returns fake non-NULL handle `(EVT_HANDLE)0xdeadbeef`.
  - Several APIs return success despite being unimplemented (`EvtSetChannelConfigProperty`, `EvtSaveChannelConfig`, `EvtClose`).
  - Several APIs fail with `ERROR_CALL_NOT_IMPLEMENTED` (`EvtNext`, `EvtExportLog`, `EvtCreateBookmark`, `EvtCreateRenderContext`, `EvtRender`).
- **Dependencies**
  - Headers: `windef.h`, `winbase.h`, `winevt.h`, `wine/debug.h`.
  - Win32 error model (`SetLastError`), Wine debug helpers (`debugstr_w`).
- **Integration role**: Provides ABI-compatible entry points so software can load/call `wevtapi` under Wine, even when functionality is missing.
- **Risks**
  - **Semantic mismatch**: no-op success returns can mislead callers into assuming state changes occurred.
  - **Handle validity risk**: sentinel `0xdeadbeef` may pass superficial checks and fail later in undefined ways.
  - **Coverage gap**: core event query/render/subscribe paths are effectively non-functional.
  - **Behavior inconsistency**: mixed “stub success” vs “explicit not implemented” complicates caller fallback logic.
- **Study notes**
  - Prioritize correctness of return/error contracts before feature depth.
  - Compare with native Windows expectations for `Evt*` APIs most commonly used by real apps (query/render/subscribe/config).

### `sources/gaming/wine/dlls/wevtapi/wevtapi.spec`
- **Purpose**: Export specification defining DLL ABI (exported names, calling conventions, implemented vs stubbed).
- **Important symbols/configuration**
  - `@ stdcall ...` entries map to implemented C functions (e.g., `EvtClose`, `EvtOpenSession`, `EvtRender`).
  - `@ stub ...` entries declare exports present but not implemented (many APIs, including metadata/publisher paths).
- **Dependencies**: Wine spec loader/linker pipeline; corresponding C implementations in `main.c` for non-stub exports.
- **Integration role**: Guarantees symbol availability and call signatures expected by Windows binaries linking against `wevtapi`.
- **Risks**
  - Large stub surface means broad functional incompleteness despite ABI presence.
  - Signature drift risk: if spec and C prototypes diverge, runtime issues can occur.
- **Study notes**
  - Use this file as authoritative API inventory for implementation planning.
  - Cross-check each `stdcall` export against actual behavior in `main.c` to identify highest-value gaps.

