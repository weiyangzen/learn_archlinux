# Research: sources/gaming/wine/dlls/msacm.dll16/msacm.dll16.spec

Source group: `group-019044-28d8c4f0c227`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msacm.dll16/Makefile.in`
- **Purpose**: Build definition for Wine’s Win16 `msacm.dll16` shim module.
- **Important configuration**
  - `MODULE = msacm.dll16`
  - `IMPORTS = msacm32` links this 16-bit DLL against 32-bit ACM implementation.
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,msacm32.dll` forces 16-bit build mode and declares `msacm32.dll` as the main backing module.
  - Single source file: `msacm.c`.
- **Dependencies**: Wine build system + `msacm32` runtime availability.
- **Integration role**: Thin compatibility layer in the Wine multimedia stack, exposing legacy Win16 exports while delegating (or stubbing) behavior.
- **Risks**: Hard dependency on `msacm32`; minimal local implementation means runtime behavior is mostly limited by stubs in `msacm.c`.
- **Study notes**: The `--main-module` flag is key to understanding cross-module binding behavior for 16/32 bridging in Wine.

---

### `sources/gaming/wine/dlls/msacm.dll16/msacm.c`
- **Purpose**: Implements Win16 ACM API entry points for `msacm.dll16`; mostly stubbed.
- **Important symbols/behavior**
  - `WINE_DEFAULT_DEBUG_CHANNEL(msacm)` enables categorized Wine debug logging.
  - `DllEntryPoint16(...)` always returns `TRUE` (no init logic).
  - `acmGetVersion16()` directly forwards to `acmGetVersion()` (real functionality).
  - `acmMetrics16(...)` is **semi-stub**: forwards only when `hao == 0`; otherwise sets `ERROR_CALL_NOT_IMPLEMENTED` and returns `MMSYSERR_ERROR`.
  - Nearly all other `acm*16` functions log `FIXME`, set last error to `ERROR_CALL_NOT_IMPLEMENTED`, and return failure/zero.
- **Dependencies**
  - Win32/Wine headers: `windef.h`, `winbase.h`, `mmsystem.h`, `mmreg.h`, `msacm.h`, `msacmdrv.h`.
  - Local Win16 type bridge: `wineacm16.h`.
  - Underlying `msacm32` implementation for the few forwarded calls.
- **Integration role**: ABI surface provider for old 16-bit callers; currently acts mostly as a placeholder preserving export presence and call signatures.
- **Risks**
  - Functional gaps are large: most ACM driver/format/filter/stream operations are non-functional.
  - Apps expecting real Win16 ACM behavior may fail despite successful symbol resolution.
  - Error semantics may differ from native due to blanket `ERROR_CALL_NOT_IMPLEMENTED`.
- **Study notes**
  - Good candidate for phased implementation: start with handle-mapping and structure thunking for driver/stream APIs.
  - `FIXME` logs can be used to prioritize real-world call paths under test workloads.

---

### `sources/gaming/wine/dlls/msacm.dll16/msacm.dll16.spec`
- **Purpose**: Export table/ABI contract for Win16 `msacm.dll16` (ordinal-based and named exports).
- **Important symbols/configuration**
  - Maps ordinals (e.g., `7 acmGetVersion`, `8 acmMetrics`, etc.) to `*16` C implementations.
  - Uses `pascal` calling convention and `-ret16` for many `MMRESULT16` style returns.
  - Several entries remain pure `stub` exports (`WEP`, `DRIVERPROC`, ordinals 150/175/176/200/201/202/203).
- **Dependencies**: Must remain aligned with function signatures in `msacm.c` and declarations in `wineacm16.h`.
- **Integration role**: Primary compatibility contract for loader/linker and legacy binaries expecting exact ordinals/signatures.
- **Risks**
  - Any mismatch between `.spec` signatures and C prototypes can cause calling convention/stack corruption.
  - Stubbed ordinals may satisfy loading but break runtime behavior.
- **Study notes**: This file is the quickest map of implemented vs unimplemented API surface; compare directly against `FIXME` functions in `msacm.c`.

---

### `sources/gaming/wine/dlls/msacm.dll16/wineacm16.h`
- **Purpose**: Win16 ACM type/prototype bridge header used by the 16-bit shim implementation.
- **Important symbols**
  - Win16 callback typedefs: `ACMDRIVERENUMCB16`, `ACMFILTERENUMCB16`, `ACMFORMATENUMCB16`, etc.
  - Win16 structure variants: `ACMDRIVERDETAILS16`, `ACMFORMATCHOOSE16`, `ACMFILTERCHOOSE16`, `ACMFORMATDETAILS16`, `ACMFILTERDETAILS16`, `ACMFORMATTAGDETAILS16`, `ACMFILTERTAGDETAILS16`.
  - `ACMSTREAMHEADER16` aliased to `ACMSTREAMHEADER` (not a distinct packed struct here).
  - Prototypes for all exported `acm*16` functions.
- **Dependencies**
  - `wine/windef16.h`, `wine/mmsystem16.h` for 16-bit handle/types.
  - Constants/macros from ACM headers (e.g., `ACMDRIVERDETAILS_*_CHARS`).
- **Integration role**: Central ABI/thunking definition layer between Win16 callers and Wine’s internal/Win32 ACM logic.
- **Risks**
  - Struct layout correctness is critical; any size/alignment mismatch can corrupt interop.
  - Callback type differences (`UINT` vs `UINT16` in hook procs) are subtle and easy to mishandle.
- **Study notes**
  - Validate `cbStruct` expectations and string buffer lengths when adding real implementations.
  - Cross-check each prototype with `.spec` and runtime thunk code before extending functionality.

