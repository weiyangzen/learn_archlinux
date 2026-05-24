# Research: sources/gaming/wine/dlls/msvcrt40/msvcrt40.spec

Source group: `group-019186-a2713f0827dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcrt40/Makefile.in`

- **Purpose**: Declares the Wine module output as `msvcrt40.dll`.
- **Important configuration**: Single build variable:
  - `MODULE = msvcrt40.dll`
- **Dependencies / integration**: This file is the build-system anchor that tells Wine’s DLL build machinery which binary name to produce; symbol behavior is defined in `msvcrt40.spec`.
- **Risks**:
  - Minimal local risk, but renaming `MODULE` would break loader expectations for apps that explicitly import `msvcrt40.dll`.
- **Study notes**:
  - Treat as identity/config glue; the real compatibility logic is entirely in the `.spec` export map.

## `sources/gaming/wine/dlls/msvcrt40/msvcrt40.spec`

- **Purpose**: Massive export definition for `msvcrt40.dll`, mostly acting as a compatibility forwarding layer to `msvcrt` and `msvcirt` implementations rather than implementing logic here.
- **Important symbols/configuration**:
  - **Architecture-specific ABI mapping**: many exports repeated for `-arch=arm`, `-arch=i386`, `-arch=win64`, with calling conventions (`cdecl`, `thiscall`, `stdcall`) and mangled C++ names.
  - **Forwarded C++ runtime / iostream symbols**: constructors, destructors, operators, RTTI/vtables for `ios`, `istream`, `ostream`, `streambuf`, `filebuf`, `strstream*`, exceptions (`exception`, `bad_cast`, `bad_typeid`, etc.), mostly forwarded to `msvcirt`/`msvcrt`.
  - **Forwarded C runtime surface**: very broad CRT API (`malloc/free`, stdio, file/process/thread APIs, locale/ctype, math, wide-char variants), mostly forwarded to `msvcrt`.
  - **Data exports (`extern`)**: runtime globals and class metadata symbols (e.g., `cout/cin/cerr`, `ios` state fields, vtables).
  - **Partial/stubbed items**: explicit `stub` entries for some i386-only internals (e.g., `??_EIostream_init...`, `??_GIostream_init...`).
  - **Tracing control**: selective `-norelay` on low-level EH/FP helpers to reduce relay/debug overhead.
- **Dependencies**:
  - Hard dependency on Wine `msvcrt` and `msvcirt` modules providing the forwarded targets.
  - Depends on exact decorated-name and ABI compatibility across architectures.
- **Integration role**:
  - Functions as a **shim ABI contract** for old binaries that import `msvcrt40.dll`, while reusing newer/common runtime implementations.
  - Central compatibility layer between legacy VC++ runtime expectations and Wine’s consolidated CRT/C++ runtime DLLs.
- **Risks**:
  - **ABI fragility**: wrong calling convention, mangled name, or parameter signature can cause crashes/corruption.
  - **Cross-arch drift**: uneven symbol coverage between i386/arm/win64 can cause architecture-specific regressions.
  - **Stub exposure**: unimplemented stubbed exports may fail at runtime for edge-case apps.
  - **Data symbol correctness**: exported globals/vtables are high-risk; mismatch breaks C++ object model behavior.
- **Study notes**:
  - Best read as an **export-forward map**, not source logic.
  - For debugging failures, group symbols by family first: iostream classes, exception/RTTI, low-level EH helpers, then plain C runtime.
  - Prioritize checking i386 `thiscall`/decorated-name entries when triaging old game/runtime issues.

