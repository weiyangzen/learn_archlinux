# Research: sources/gaming/wine/dlls/msacm32.drv/msacm32.drv.spec

Source group: `group-019046-0d2615693540`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msacm32.drv/Makefile.in`
- **Purpose**: Build definition for Wine’s `msacm32.drv` wave-mapper driver module.
- **Key configuration**:
  - `MODULE = msacm32.drv`
  - `IMPORTS = msacm32 winmm user32`
  - `SOURCES = msacm32.drv.spec wavemap.c`
- **Dependencies**: Links against Wine’s ACM layer (`msacm32`), multimedia APIs (`winmm`), and `user32` (used by driver config UI path).
- **Integration role**: Registers a small driver DLL that is mostly implemented in `wavemap.c`, with exports controlled by the `.spec`.
- **Risks / notes**: Minimal file; behavior risk is in implementation, not build wiring.

## `sources/gaming/wine/dlls/msacm32.drv/msacm32.drv.spec`
- **Purpose**: Export table for driver entrypoints.
- **Important symbols**:
  - `DriverProc -> WAVEMAP_DriverProc`
  - `widMessage -> WAVEMAP_widMessage`
  - `wodMessage -> WAVEMAP_wodMessage`
- **Configuration detail**: All are marked `-private`, indicating internal Wine-facing driver exports rather than general public API surface.
- **Integration role**: Connects WinMM/MSACM message dispatch to the C implementations in `wavemap.c`.
- **Risks / notes**: Export signatures are low-level (`long`-style params), so ABI correctness depends on exact handler prototypes in C.

## `sources/gaming/wine/dlls/msacm32.drv/wavemap.c`
- **Purpose**: Implements Wine’s wave mapper for output (`wod*`) and input (`wid*`), including fallback format conversion through ACM when direct device format open fails.
- **Important symbols/configuration**:
  - `WAVEMAPDATA`: per-open state (outer/inner wave handles, optional `HACMSTREAM`, callback metadata, speed/sample-rate conversion data).
  - `WAVEMAP_IsData`: lightweight pointer/self check before callback use.
  - `wodOpen`/`widOpen`: probe devices, try direct open first, then format fallback matrix via `TRY(...)` macro and `acmStreamOpen`.
  - `wodPrepare`/`widPrepare` + `wodWrite`/`widAddBuffer`: allocate `ACMSTREAMHEADER` + shadow `WAVEHDR`, convert buffers, and forward to inner device.
  - `wodGetPosition`/`widGetPosition`: translate inner-device position back to requested outer format, with upsampling alignment adjustment.
  - `WAVEMAP_wodMessage` / `WAVEMAP_widMessage`: message routers for `WODM_*` / `WIDM_*`.
  - `WAVEMAP_DriverProc`: classic driver lifecycle entrypoint (`DRV_OPEN`, `DRV_CLOSE`, etc.).
- **Dependencies**:
  - WinMM wave APIs: `waveOut*`, `waveIn*`.
  - ACM APIs: `acmStreamOpen/Convert/PrepareHeader/UnprepareHeader/Size/Close`.
  - Driver callback path: `DriverCallback`, `DefDriverProc`.
  - Win32 base APIs: heap allocation, misc Win headers; `MessageBoxA` for `DRV_CONFIGURE`.
- **Integration role**:
  - Exposes a single mapper device (`GETNUMDEVS -> 1`) that selects/bridges to real hardware device(s).
  - Performs runtime transcoding when application format and device format differ.
  - Normalizes callback behavior to app-facing outer handles/headers.
- **Risks**:
  - Uses `IsBadReadPtr`-style validation and raw pointer arithmetic (`reserved`, header adjacency), which is fragile.
  - Several `FIXME`/stubbed paths (`*_MAPPER_STATUS` flags, reconfigure).
  - Conversion is synchronous; TODO explicitly notes async conversion and buffering edge cases are unresolved.
  - Position conversion is approximate for certain resampling cases.
  - Global `oss` sentinel in driver open/close path is simplistic and not obviously thread-safe.
- **Study notes**:
  - Read output and input halves side-by-side; they are near-mirror implementations with swapped ACM direction.
  - Focus on lifecycle ordering: `Open -> Prepare -> Write/AddBuffer -> Callback -> Unprepare -> Close`.
  - The fallback format search order encodes mapper policy (preserve sample rate/channels first, then broader resampling).

