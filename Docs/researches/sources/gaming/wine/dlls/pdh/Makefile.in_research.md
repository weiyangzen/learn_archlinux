# Research: sources/gaming/wine/dlls/pdh/Makefile.in

Source group: `group-019325-862819620fb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/pdh/Makefile.in`
- **Purpose**: Build definition for Wine’s `pdh.dll` module (Performance Data Helper shim).
- **Important symbols/config**:
  - `MODULE = pdh.dll`
  - `IMPORTLIB = pdh` (exports import lib for linking)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL if available)
  - `SOURCES = pdh_main.c` (single implementation unit in this directory)
- **Dependencies**: Relies on Wine build system conventions (`Makefile.in` variables interpreted by Wine’s build tools), and on `pdh_main.c` for actual implementation.
- **Integration role**: Declares how PDH is packaged into Wine’s DLL ecosystem and how apps can link to PDH APIs.
- **Risks**:
  - `--prefer-native` can shift runtime behavior between Wine-builtin and native PDH, creating environment-dependent compatibility differences.
  - Single-source module means implementation gaps directly impact broad API surface.
- **Study notes**: This file is minimal but strategically important for fallback/override behavior during runtime library resolution.

## `sources/gaming/wine/dlls/pdh/pdh.spec`
- **Purpose**: Export table contract for `pdh.dll`; defines callable PDH entry points and calling conventions.
- **Important symbols/config**:
  - Mix of implemented exports (`@ stdcall ...`) and unimplemented placeholders (`stub`).
  - A/W dual APIs are widely declared (ANSI/Unicode variants).
  - Alias usage present (e.g. `PdhOpenQuery` mapped to `PdhOpenQueryW`).
- **Dependencies**:
  - Must stay synchronized with `pdh_main.c` implementations to avoid broken exports.
  - Depends on Wine loader/spec tooling and Windows-compatible signatures.
- **Integration role**:
  - Primary ABI surface consumed by Windows applications expecting PDH.
  - Enables partial compatibility by exposing many names even when stubbed.
- **Risks**:
  - Very high stub ratio: many APIs exist only nominally and return not-implemented behavior.
  - Signature/calling-convention mismatch risk if `pdh_main.c` diverges from spec declarations.
  - Applications may pass import-time checks but fail at runtime on first functional use.
- **Study notes**:
  - The implemented core appears focused on real-time query/counter basics; logging, browsing, SQL/PLA, localization-heavy and array/bulk functions are largely stubbed.

## `sources/gaming/wine/dlls/pdh/pdh_main.c`
- **Purpose**: Core builtin PDH implementation for Wine, with limited real-time counter support and many API stubs.
- **Important symbols/config**:
  - Global synchronization: `pdh_handle_cs` critical section guards query/counter handle lifecycle.
  - Handle validation via magic tags:
    - `PDH_MAGIC_QUERY` (`'PDH0'`)
    - `PDH_MAGIC_COUNTER` (`'PDH1'`)
  - Core structs:
    - `struct query` (user data, collector thread/events, counter list)
    - `struct counter` (path/type/status/scaling/timestamps/raw values/callback)
    - `struct source` registry describing supported counters
  - Built-in supported counters in `counter_sources[]`:
    - `\\Processor(_Total)\\% Processor Time` (placeholder collection value)
    - `\\System\\System Up Time`
  - Collector callbacks:
    - `collect_processor_time()` currently uses fixed `500000` with `FIXME`.
    - `collect_uptime()` uses `GetTickCount64()`.
- **Dependencies**:
  - Windows/Wine headers: `pdh.h`, `pdhmsg.h`, `winperf.h`, Win32 base/types.
  - Wine runtime helpers: `wine/debug.h`, `wine/list.h`.
  - CRT/math: `malloc/calloc/free`, `pow`, string conversion APIs.
- **Integration role**:
  - Implements essential flow: open query, add counter, collect, retrieve raw/formatted values, close/remove.
  - Provides minimal index/name lookup and path validation/construction.
  - Acts as ABI-compatible scaffold where unsupported calls return `PDH_NOT_IMPLEMENTED`.
- **Risks**:
  - **Functional incompleteness**: large API surface still stubbed (wildcards, object enumeration, log sources, arrays, remote machine support, many VB/PLA/log APIs).
  - **Data accuracy**: CPU counter is synthetic placeholder; may mislead software expecting real metrics.
  - **Path matching limitations**: logic is narrow and source registry tiny; many valid PDH paths will fail with `NO_COUNTER`.
  - **Behavior quirks**: some unsupported paths return success-like statuses in Ex variants when `source` is non-null, which may hide unsupported log-source semantics.
  - **Thread/event lifecycle sensitivity**: collector thread/event handling is guarded but complex; misuse from callers may expose timing-dependent behavior.
- **Study notes**:
  - Best-understood supported scenario is local realtime polling for the two hardcoded counters.
  - `PdhCollectQueryDataEx` thread model signals caller-provided event each interval and supports restart by stopping prior thread.
  - Formatting path uses `scale/defaultscale` and `pow(10,factor)`; verify numeric expectations against native PDH for edge formats (`PDH_FMT_1000`, integer truncation/overflow).

