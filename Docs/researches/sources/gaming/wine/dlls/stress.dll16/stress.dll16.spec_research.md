# Research: sources/gaming/wine/dlls/stress.dll16/stress.dll16.spec

Source group: `group-019493-d150dd047815`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/stress.dll16/Makefile.in`
- **Purpose**: Build definition for the 16-bit Wine `stress` DLL module.
- **Important symbols/configuration**:
  - `MODULE = stress.dll16`: names the produced module.
  - `EXTRADLLFLAGS = -m16`: forces 16-bit build mode.
  - `SOURCES = stress.c`: single compilation unit.
- **Dependencies**: Relies on Wine’s build system conventions for module naming/flags and 16-bit toolchain support.
- **Integration role**: Connects source and spec-driven exports into Wine’s legacy Win16 DLL set.
- **Risks**:
  - 16-bit build path is niche and may receive less CI/runtime coverage.
  - Single-source module means all behavior/stubs are centralized; missing implementation remains globally visible.
- **Study notes**:
  - Pair this with `stress.dll16.spec` to understand exported ABI surface.
  - `-m16` is a key compatibility signal: this is explicitly for Win16-era API behavior.

## `sources/gaming/wine/dlls/stress.dll16/stress.c`
- **Purpose**: Stub implementation of Win16 STRESS APIs (resource/memory/file-handle stress allocation semantics).
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(stress)`: debug/log routing.
  - Exported functions implemented here include:
    - `AllocDiskSpace`, `AllocFileHandles`, `AllocGDIMem`, `AllocMem`, `AllocUserMem`
    - `FreeAllMem`, `FreeAllGDIMem`, `FreeAllUserMem`
    - `GetFreeFileHandles`, `UnAllocDiskSpace`, `UnAllocFileHandles`
  - Return behavior is mostly permissive/success-like:
    - Many return `TRUE`/`1`.
    - `AllocFileHandles` returns `-1` for negative input.
    - `GetFreeFileHandles` hardcodes `256`.
- **Dependencies**:
  - `windef.h`, `wine/windef16.h` for Win16/WinAPI types and calling conventions.
  - `wine/debug.h` for `TRACE`/`FIXME`.
- **Integration role**:
  - Provides callable entry points for legacy apps expecting STRESS DLL functions.
  - Acts as compatibility scaffolding rather than real resource management.
- **Risks**:
  - Stubbed success responses can mask app expectations and produce false-positive behavior.
  - No actual allocation/free tracking; stateful callers may behave differently than on native systems.
  - Logging level inconsistency (`TRACE` vs `FIXME`) may under/over-signal missing functionality.
  - Minor message typo in `UnAllocFileHandles` trace (`GetFreeAllUserMem`) can confuse diagnostics.
- **Study notes**:
  - Treat this as API-shape preservation, not semantic fidelity.
  - Compare with callers to identify which functions need real behavior vs compatibility no-ops.

## `sources/gaming/wine/dlls/stress.dll16/stress.dll16.spec`
- **Purpose**: Win16 export table mapping STRESS ordinal entries to implementation functions/stubs.
- **Important symbols/configuration**:
  - Ordinal-based `pascal` exports for implemented functions:
    - `2,3,6,7,8,10,11,12,13,14,15`.
  - Explicit `stub` entries:
    - `16 GETFREEHEAP32SPACE`
    - `17 ALLOCHEAP32MEM`
    - `18 FREEALLHEAP32MEM`
- **Dependencies**:
  - Depends on exact function names/signatures in `stress.c` for bound ordinals.
  - Uses Wine spec-file mechanism for Win16 ABI export control.
- **Integration role**:
  - Defines the externally visible ABI contract used by legacy binaries (ordinal-sensitive).
  - Separates implemented API surface from unimplemented placeholders.
- **Risks**:
  - Ordinal/signature mismatch would break binary compatibility.
  - Stubbed ordinals 16–18 may fail apps needing 32-bit heap-related stress APIs.
- **Study notes**:
  - This file is the authoritative ABI map; always validate code changes against these ordinals.
  - The “resource modification dll” summary is broad; actual implementation is mostly stub behavior.

