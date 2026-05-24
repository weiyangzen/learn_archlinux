# Research: sources/gaming/wine/dlls/dwmapi/dwmapi_main.c

Source group: `group-018799-1caa82d7a0bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dwmapi/Makefile.in`
- **Purpose**: Build definition for Wine’s `dwmapi.dll` module.
- **Important configuration**:
  - `MODULE = dwmapi.dll`
  - `IMPORTLIB = dwmapi` (import library name)
  - `IMPORTS = user32` (explicit runtime dependency)
  - Version metadata set to Windows Vista-era values (`6,0,6000,16386`).
  - Single compilation unit: `dwmapi_main.c`.
- **Dependencies**: Minimal at build level; runtime import explicitly depends on `user32`.
- **Integration role**: Registers this DLL in Wine’s build/export system and ties all behavior to one source file.
- **Risks**: Single-source module means functionality breadth depends entirely on `dwmapi_main.c`; no compile-time guardrails visible here for partially implemented APIs.
- **Study notes**: This file is stable scaffolding; behavioral analysis should focus on `dwmapi.spec` and `dwmapi_main.c`.

## `sources/gaming/wine/dlls/dwmapi/dwmapi.spec`
- **Purpose**: Export table/ABI contract for `dwmapi.dll` (named exports plus ordinal-based/internal-like `Dwmp*` entries).
- **Important symbols/configuration**:
  - Large number of exports are `stub`, including many `Dwmp*` ordinals and placeholder `@` ordinals.
  - Public `Dwm*` API surface is mixed: some `stdcall` implemented, some explicitly `stub`.
  - `-noname` on several ordinals indicates ordinal-only export behavior.
  - Commented private COM-like exports (`DllCanUnloadNow`, `DllGetClassObject`) are intentionally not active.
- **Dependencies**: Must align with function implementations/signatures in `dwmapi_main.c`; ABI compatibility depends on exact ordinal and calling convention mapping.
- **Integration role**: Defines what Windows apps/loaders can resolve from Wine’s DWM API layer.
- **Risks**:
  - Stub-heavy surface can satisfy symbol resolution but fail at runtime behavior.
  - Ordinal/`-noname` mismatches are high-impact compatibility risks for software using undocumented/private entries.
- **Study notes**: Prioritize cross-checking implemented vs stubbed exports and app usage frequency to guide incremental implementation.

## `sources/gaming/wine/dlls/dwmapi/dwmapi_main.c`
- **Purpose**: Core implementation of Wine’s `dwmapi` behavior; mostly compatibility stubs with limited functional emulation.
- **Important symbols/behavior**:
  - `DwmIsCompositionEnabled`: returns `FALSE` unless OS version check (`RtlGetVersion`) indicates `>= 6.3`; returns `E_INVALIDARG` on null output.
  - `DwmGetWindowAttribute`: only meaningful implementation is `DWMWA_EXTENDED_FRAME_BOUNDS`; validates args/window state, uses DPI awareness context switch, returns `E_NOTIMPL` for other attributes.
  - Timing helpers:
    - `get_display_frequency()` via `EnumDisplaySettingsExW`, fallback `60`.
    - `DwmGetCompositionTimingInfo()` populates refresh/compose rates and QPC-derived timing fields.
    - `DwmFlush()` waits roughly to next refresh boundary using `NtQueryPerformanceCounter` + `NtDelayExecution`.
  - Many APIs are stubs with mixed return semantics (`S_OK`, `E_NOTIMPL`, `DWM_E_COMPOSITIONDISABLED`, `E_HANDLE`).
  - Logging uses `FIXME`/`TRACE`, often one-time via static guards.
- **Dependencies**:
  - Win32: `user32`, `gdi32`-style APIs (`IsWindow`, `GetWindowRect`, `EnumDisplaySettingsExW`, etc.).
  - NTDLL/native: `RtlGetVersion`, `NtQueryPerformanceCounter`, `NtDelayExecution`.
  - Wine infra: `wine/debug.h`, debug channel `dwmapi`.
- **Integration role**: Acts as a pragmatic shim so DWM-dependent apps can load and continue, even when full composition features are absent.
- **Risks**:
  - Returning success for unimplemented operations may mask missing behavior and cause subtle UI/rendering bugs.
  - Composition-enabled heuristic tied to reported OS version, not actual compositor capability/state.
  - Sparse attribute support (`DwmGetWindowAttribute`) can break apps expecting broader DWMWA coverage.
- **Study notes**:
  - Highest-value implementation gaps appear around thumbnail APIs, blur/composition controls, and richer attribute handling.
  - Return-code consistency review is worthwhile (`S_OK` stubs vs `E_NOTIMPL`) because app behavior often branches on HRESULTs.

