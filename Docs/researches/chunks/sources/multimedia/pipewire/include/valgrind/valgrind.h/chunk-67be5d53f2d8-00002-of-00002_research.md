## `sources/multimedia/pipewire/include/valgrind/valgrind.h` (chunk `67be5d53f2d8-00002-of-00002`)

### Purpose
This chunk contains:
- Architecture-specific inline-assembly call shims (`CALL_FN_*`) for `arm64`, `s390x`, `mips32`, and `mips64`.
- The public Valgrind client-request ABI (`Vg_ClientRequest` enum values and helper macros).
- High-level user macros for runtime introspection, allocator/mempool annotations, stack tracking, debug mapping, monitor commands, and error-report control.

### Important symbols / configuration
- `CALL_FN_W_*` macro family: marshals up to 12 word args into registers/stack per ABI, performs a hidden non-redirected call, and captures return value.
- `__CALLER_SAVED_REGS`: per-arch clobber list for inline asm correctness.
- `VALGRIND_CFI_PROLOGUE` / `VALGRIND_CFI_EPILOGUE` (s390x): frame/CFI handling for unwind correctness with GCC DWARF CFI.
- `MIPS64_LONG2REG_CAST`: normalizes word-to-register casting on mips64.
- `VG_USERREQ_TOOL_BASE` and `VG_IS_TOOL_USERREQ`: request namespace helpers for tools.
- `Vg_ClientRequest` enum: ABI-stable numeric request codes (explicit warning not to renumber/delete).
- Core public macros:
  - Runtime/tooling: `RUNNING_ON_VALGRIND`, `VALGRIND_DISCARD_TRANSLATIONS`, `VALGRIND_MONITOR_COMMAND`, `VALGRIND_COUNT_ERRORS`.
  - Client calls: `VALGRIND_NON_SIMD_CALL0..3`.
  - Logging: `VALGRIND_PRINTF`, `VALGRIND_PRINTF_BACKTRACE` (via `*_VALIST_BY_REF` requests).
  - Allocator annotations: `VALGRIND_MALLOCLIKE_BLOCK`, `VALGRIND_RESIZEINPLACE_BLOCK`, `VALGRIND_FREELIKE_BLOCK`.
  - Mempools: `VALGRIND_CREATE_MEMPOOL[_EXT]`, `VALGRIND_MEMPOOL_ALLOC/FREE/TRIM/CHANGE`, `VALGRIND_MOVE_MEMPOOL`, `VALGRIND_MEMPOOL_EXISTS`.
  - Stack/debug: `VALGRIND_STACK_REGISTER/DEREGISTER/CHANGE`, `VALGRIND_MAP_IP_TO_SRCLOC`, `VALGRIND_LOAD_PDB_DEBUGINFO`.
  - Error gating: `VALGRIND_DISABLE_ERROR_REPORTING`, `VALGRIND_ENABLE_ERROR_REPORTING`.

### Dependencies
- Heavy dependence on preprocessor platform selectors (`PLAT_*`) and compiler feature checks (`__GNUC__`, `__GCC_HAVE_DWARF2_CFI_ASM`, `_MSC_VER`, `__MINGW64__`).
- Depends on macros/types defined elsewhere in the header (not shown in this chunk), especially:
  - `OrigFn`
  - `VALGRIND_DO_CLIENT_REQUEST_EXPR` / `VALGRIND_DO_CLIENT_REQUEST_STMT`
  - `VALGRIND_CALL_NOREDIR_*`, stack alignment/restore helpers.
- Requires correct target ABI/register conventions and inline assembly support.

### Integration role
- This is the core bridge between instrumented client code and Valgrind runtime/tool internals.
- PipeWire (or any project vendoring this header) uses these macros to expose optional Valgrind-aware behavior without hard runtime linkage to Valgrind.
- When `NVALGRIND` is defined, some helpers collapse to no-op behavior (e.g., printf wrappers return 0), preserving build/run portability.

### Risks
- Inline asm fragility: wrong clobbers/stack adjustments can cause silent corruption on specific compilers/optimizations.
- ABI risk: request enum values are externally consumed; accidental renumbering is a compatibility break.
- `VALGRIND_NON_SIMD_CALL*` is explicitly unreliable for complex callees (libc/global-state interactions can crash).
- Deprecated printf request variants are documented as unsafe due to `va_list` size assumptions.
- Mempool/meta-pool flags misuse (`AUTO_FREE` without `METAPOOL`) is explicitly invalid.

### Study notes
- Treat `Vg_ClientRequest` numeric values as immutable ABI.
- Prefer by-ref vararg requests (`*_VALIST_BY_REF`) and avoid deprecated variants.
- For custom allocators, correctness depends on disciplined pairing/order of MALLOCLIKE/FREELIKE/RESIZE and occasional explicit memory-state annotations.
- Architecture blocks are mostly pattern-generated; review deltas by ABI rule: register arg count, spill area size, and restore sequence.
