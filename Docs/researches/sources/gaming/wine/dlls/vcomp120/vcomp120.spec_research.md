# Research: sources/gaming/wine/dlls/vcomp120/vcomp120.spec

Source group: `group-019585-668c95740cf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/vcomp120/Makefile.in`
- **Purpose:** Build definition for `vcomp120.dll` in Wine.
- **Important configuration:**  
  - `MODULE = vcomp120.dll` sets the produced DLL name.  
  - `PARENTSRC = ../vcomp` indicates shared source/layout with the common `vcomp` implementation tree.  
  - `SOURCES = fork.c main.c` limits local compilation units to fork/entry/runtime core glue.
- **Dependencies:** Relies on Wine build system conventions plus code inherited/resolved through `../vcomp`.
- **Integration role:** Connects the `vcomp120` flavor (MSVC versioned OpenMP runtime DLL) to shared implementation with minimal per-version wrapper files.
- **Risks:** Version-specific behavior may be hidden in parent source; if ABI expectations differ for `vcomp120`, thin source list increases chance of subtle mismatch.
- **Study notes:** Inspect corresponding files under `../vcomp` to see where most runtime behavior actually lives.

### `sources/gaming/wine/dlls/vcomp120/vcomp120.spec`
- **Purpose:** Export map/ABI contract for `vcomp120.dll` (OpenMP/MSVC runtime entrypoints).
- **Important symbols/configuration:**  
  - Large export surface for `_vcomp_*` runtime internals and `omp_*` public APIs.  
  - Explicit calling conventions (`cdecl`, `varargs`) and typed params (`long`, `int64`, `float`, `double`, `ptr`).  
  - Aliases present (e.g., `_vcomp_reduction_u*` mapped to `_vcomp_reduction_i*`, nested lock destroy/init aliasing).  
  - Several functions marked `stub` (`_vcomp_copyprivate_*`, ordered/master-barrier/dynamic i8 variants), signaling declared-but-not-implemented behavior.
- **Dependencies:** Implementations must exist in linked C sources/parent runtime; loader/import resolution depends on this exact symbol list.
- **Integration role:** Primary compatibility layer for Windows apps linked against `vcomp120`; this file defines what imports succeed and how calls are marshaled.
- **Risks:**  
  - `stub` exports can cause runtime feature gaps for workloads using those OpenMP paths.  
  - ABI fragility: wrong signature or calling convention here can cause crashes/corruption.  
  - Integer-width-sensitive exports (`long` vs `int64`) are potential cross-arch hazard areas.
- **Study notes:**  
  - Cross-check each `stub` against actual app requirements and implementation status in `fork.c/main.c` + parent `vcomp`.  
  - Compare this spec with other Wine `vcomp*` versions to identify intentional drift vs missing backports.

