# Research: sources/gaming/wine/dlls/vcomp90/vcomp90.spec

Source group: `group-019587-1487ecb3fa3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/vcomp90/Makefile.in`

**Purpose**
- Declares the Wine module name for this directory: `vcomp90.dll`.

**Important symbols / configuration**
- `MODULE = vcomp90.dll` is the only build directive shown.
- This identifies the produced PE DLL and ties the directory to the `vcomp90` runtime target.

**Dependencies**
- Implicitly depends on Wine’s build system conventions and companion files (not shown here), especially the `.spec` export definition.

**Integration role**
- Acts as the minimal build identity hook so Wine can compile/package this OpenMP runtime compatibility DLL variant.

**Risks**
- No explicit source list/config here; behavior is entirely driven by defaults/other files, so mismatches can be non-obvious if companion files drift.

**Study notes**
- For deeper behavior, inspect sibling implementation files and parent Wine make fragments that determine object lists and linkage for this module.

---

### `sources/gaming/wine/dlls/vcomp90/vcomp90.spec`

**Purpose**
- Defines the exported ABI surface of `vcomp90.dll` (Microsoft OpenMP runtime compatibility layer) and maps exports to Wine implementations under `vcomp.*`, with some unimplemented `stub`s.

**Important symbols / configuration**
- Large family of `_vcomp_*` runtime helpers:
  - Atomic ops by type/width: add/sub/mul/div/bitwise/shift for `i1/i2/i4/i8`, `ui*`, and float/double variants.
  - Loop scheduling APIs: `_vcomp_for_dynamic_*`, `_vcomp_for_static_*`, `_vcomp_for_static_simple_*`.
  - Parallel region/control: `_vcomp_fork`, `_vcomp_barrier`, `_vcomp_flush`, master/single/sections helpers.
  - Reductions: `_vcomp_reduction_*` for signed/unsigned/integer/float types.
  - Critical section helpers: `_vcomp_enter_critsect`, `_vcomp_leave_critsect`.
- Standard `omp_*` API exports (`omp_set_num_threads`, locks, timing, thread queries, etc.) are also exposed.
- Calling conventions are explicit (`cdecl`, `varargs`, `stub`), which is critical for ABI compatibility.
- 64-bit-sensitive signatures appear via `int64` and `_i8` suffixed variants.

**Dependencies**
- Direct implementation dependency on symbols in `vcomp` (e.g., `vcomp._vcomp_atomic_add_i4`, `vcomp.omp_get_wtime`).
- ABI dependency on expected MSVC OpenMP/vcomp90 export names and signatures used by Windows binaries.

**Integration role**
- This is the contract layer between Windows applications and Wine’s OpenMP runtime implementation.
- Ensures loader-visible symbol names and prototypes match what binaries linked against `vcomp90.dll` expect.

**Risks**
- Multiple `stub` exports (`_vcomp_copyprivate_*`, ordered/master barrier variants, some dynamic i8 helpers) indicate partial functionality and potential runtime failures or semantic gaps in apps using those paths.
- Signature/calling-convention mismatches would cause hard runtime breakage; this file is high ABI sensitivity.
- Rich type matrix (i1/i2/i4/i8/r4/r8/u*) increases maintenance risk for inconsistent behavior across variants.

**Study notes**
- Prioritize tracing stubbed entries to see current fallback behavior and whether apps hit them.
- Verify parity between this spec and the actual `vcomp` implementation table, especially `_i8` and `varargs` paths.
- If debugging app issues, start from the exact exported symbol used and confirm implemented vs stubbed status first.

