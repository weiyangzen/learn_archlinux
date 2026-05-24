# Research: sources/gaming/wine/dlls/avrt/Makefile.in

Source group: `group-018494-024b2443e63f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/avrt/Makefile.in`
- **Purpose**: Build definition for Wine’s `avrt.dll` module and its import library (`avrt`).
- **Important configuration**:
  - `MODULE = avrt.dll`
  - `IMPORTLIB = avrt`
  - `IMPORTS = user32`
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (biases loader behavior toward native DLL when available)
  - `SOURCES = main.c` (single implementation unit)
- **Dependencies**: Build-time dependency on Wine build system conventions; runtime import declared for `user32`.
- **Integration role**: Registers this DLL in Wine’s DLL tree and controls link/import behavior so Windows apps resolving `avrt` APIs can bind.
- **Risks/notes**:
  - `--prefer-native` can change behavior across environments depending on native DLL presence.
  - Only one source file indicates minimal/shim-level implementation scope.

### `sources/gaming/wine/dlls/avrt/avrt.spec`
- **Purpose**: Export table/signature contract for `avrt.dll` APIs (stdcall declarations + stubs).
- **Important symbols**:
  - Implemented exports mapped to C functions: `AvQuerySystemResponsiveness`, `AvRevertMmThreadCharacteristics`, `AvSetMm(Max)ThreadCharacteristics(A/W)`, `AvSetMmThreadPriority`.
  - Explicit stub-only exports: `AvRtCreateThreadOrderingGroup*`, `AvRtDelete/Join/Leave/WaitOnThreadOrderingGroup`.
- **Dependencies**: Tied directly to Wine loader/export machinery and must match function prototypes in code/headers.
- **Integration role**: Defines what Windows binaries can import and which APIs are currently functional vs placeholder.
- **Risks/notes**:
  - Stubbed thread-ordering-group APIs are likely compatibility gaps for apps expecting MMCSS ordering groups.
  - ABI/signature mismatch risk if spec and C prototypes diverge.

### `sources/gaming/wine/dlls/avrt/main.c`
- **Purpose**: Partial implementation of AVRT/MMCSS-facing API surface, mostly stub behavior plus ANSI/Unicode wrappers.
- **Important symbols/behavior**:
  - `strdupAW`: helper converting `char*` to `WCHAR*` via `MultiByteToWideChar(CP_ACP, ...)`.
  - `AvSetMmThreadCharacteristicsA/W`:
    - `A` wrapper allocates/converts then calls `W`.
    - `W` is stub-like; validates `name` and `index`, sets Win32 errors on invalid params, returns fake handle `0x12345678`.
  - `AvSetMmMaxThreadCharacteristicsA/W`:
    - `A` wrapper converts two strings and calls `W`.
    - `W` rejects `!task1 || task2` with `ERROR_INVALID_TASK_NAME`, requires `index`, returns fake handle.
  - `AvQuerySystemResponsiveness`: logs stub and returns `FALSE`.
  - `AvRevertMmThreadCharacteristics`: logs stub and returns `TRUE`.
  - `AvSetMmThreadPriority`: logs stub and returns `TRUE`.
  - Uses `WINE_DEFAULT_DEBUG_CHANNEL(avrt)` + `FIXME` traces for visibility.
- **Dependencies**:
  - Windows/Wine headers: `windef.h`, `winbase.h`, `winnls.h`, `avrt.h`, `wine/debug.h`.
  - CRT allocation (`malloc/free`) and Win32 error reporting (`SetLastError`).
- **Integration role**:
  - Provides enough surface for apps that only check call success or need symbols resolved.
  - Acts as compatibility shim rather than real scheduler/MMCSS integration.
- **Risks**:
  - Fake handle constant may break callers that expect real kernel/object semantics.
  - Many APIs are semantic no-ops; apps relying on true responsiveness/prioritization behavior may misbehave or underperform.
  - `AvSetMmMaxThreadCharacteristicsW` condition `if (!task1 || task2)` enforces `task2 == NULL`; if native API allows non-null `task2`, behavior diverges.
- **Study notes**:
  - Good candidate for staged improvement: replace fake-handle model with tracked state object and stricter validation parity.
  - Validate current behavior against native Windows AVRT docs/tests before changing return/error semantics.

