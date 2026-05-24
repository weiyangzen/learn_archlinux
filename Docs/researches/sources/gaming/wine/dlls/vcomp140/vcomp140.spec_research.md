# Research: sources/gaming/wine/dlls/vcomp140/vcomp140.spec

Source group: `group-019586-c6bc866d96a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/vcomp140/Makefile.in`
- **Purpose**: Declares build metadata for `vcomp140.dll` in Wine.
- **Key symbols/config**:
  - `MODULE = vcomp140.dll`
  - `PARENTSRC = ../vcomp` (reuses/shared source context from the base `vcomp` tree)
  - `SOURCES = fork.c main.c` (very small module surface here)
- **Dependencies**:
  - Wine build system (`Makefile.in` conventions).
  - Local sources `fork.c`, `main.c`.
  - Parent source directory `../vcomp`.
- **Integration role**:
  - Connects this DLL variant (`vcomp140`) into Wine’s DLL build pipeline, likely as a versioned OpenMP runtime façade.
- **Risks**:
  - Thin source list suggests heavy reliance on shared code; ABI/export drift can happen if parent/shared code changes.
  - Build/link issues if `PARENTSRC` assumptions break.
- **Study notes**:
  - Next files to inspect: `fork.c`, `main.c`, and shared code under `../vcomp` to map where each export is implemented.

### `sources/gaming/wine/dlls/vcomp140/vcomp140.spec`
- **Purpose**: Defines the PE export surface for `vcomp140.dll` (MSVC OpenMP runtime compatibility layer).
- **Important symbols/configuration**:
  - Large export set covering:
    - `_vcomp_atomic_*` ops for integer/float types.
    - OpenMP runtime control (`_vcomp_fork`, barriers, reductions, loop init/next, sections, master/single, critsect).
    - Public `omp_*` API (`omp_set_num_threads`, locks, timing, thread queries, etc.).
  - Mixed calling conventions/signatures: `cdecl`, `varargs`, `int64`, pointer args.
  - Explicit stubs (e.g. `_vcomp_copyprivate_*`, `_vcomp_ordered_*`, `_vcomp_master_barrier`).
  - Export aliases (e.g. `_vcomp_reduction_u*` mapped to `_vcomp_reduction_i*`; nested lock init/destroy aliases).
- **Dependencies**:
  - Implementations must exist in this DLL or linked/shared runtime code (likely from `../vcomp` and local C files).
  - Wine spec tooling generates the final export table from this file.
- **Integration role**:
  - ABI contract for Windows binaries expecting `vcomp140.dll`; critical for game/app OpenMP runtime startup and synchronization behavior.
- **Risks**:
  - Stubbed exports can cause runtime feature gaps or subtle parallel correctness issues.
  - `varargs` and width-sensitive signatures (`long` vs `int64`) are ABI-fragile across architectures.
  - Unsigned reduction aliases to signed implementations may diverge in edge-case arithmetic semantics.
- **Study notes**:
  - Verify each non-stub export has a concrete implementation path.
  - Prioritize validation of synchronization primitives and loop scheduling entrypoints, since they are high-impact for correctness.

