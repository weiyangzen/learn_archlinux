## `sources/desktop/flatpak/common/valgrind-private.h` (chunk `...00002-of-00002`)

### Purpose
This chunk implements low-level Valgrind client-call plumbing and public client-request APIs:
- Architecture-specific inline-asm call trampolines (`CALL_FN_W_*`) for `arm64`, `s390x`, `mips32`, and `mips64`.
- Architecture-independent request codes and convenience macros (`RUNNING_ON_VALGRIND`, allocator/mempool/stack/debug helpers, monitor commands, etc.).
- `VALGRIND_PRINTF` and `VALGRIND_PRINTF_BACKTRACE` wrappers using client requests.

### Important Symbols and Configuration
- `CALL_FN_W_v`, `CALL_FN_W_W`, ..., `CALL_FN_W_12W`: marshal function pointer + args into `_argvec`, move args into ABI-defined regs/stack, invoke `VALGRIND_CALL_NOREDIR_*`, return via `_res`.
- `__CALLER_SAVED_REGS` per architecture: explicit clobber lists for inline asm correctness.
- `VALGRIND_CFI_PROLOGUE` / `VALGRIND_CFI_EPILOGUE` (`s390x`): DWARF CFI-aware frame handling workaround.
- `Vg_ClientRequest` enum: exported ABI request IDs (`0x1001`, `0x1002`, `0x1101`…); comment explicitly warns numeric stability is mandatory.
- `VG_USERREQ_TOOL_BASE`, `VG_IS_TOOL_USERREQ`: tool request ID classification helpers.
- `NVALGRIND`: compile-time no-op path for logging helpers.
- Deprecated vs current printf request IDs: by-value `va_list` deprecated; by-reference variants used.

### Dependencies
- Depends on earlier header definitions not in this chunk:
  - `OrigFn`, `VALGRIND_DO_CLIENT_REQUEST_EXPR/STMT`,
  - `VALGRIND_CALL_NOREDIR_*`,
  - `VALGRIND_ALIGN_STACK`, `VALGRIND_RESTORE_STACK` (where relevant).
- Depends on compiler/ABI behavior:
  - GCC/Intel/MSVC conditionals,
  - exact calling conventions, register assignments, stack layout rules.

### Integration Role
- This is a boundary layer between client code and Valgrind runtime/tool internals.
- Higher-level allocator, stack, and debug annotations compile to stable client requests through these macros.
- Cross-architecture support is encoded by parallel macro families so the same client API works on multiple targets.

### Risks
- ABI fragility: wrong register/stack setup or clobber list can cause silent corruption/crashes.
- Enum value changes would break external ABI compatibility.
- Non-simd client calls are documented as unreliable for libc/global-heavy callees; misuse can crash Valgrind.
- Architecture assumptions are explicit (for example comment says mips macros assume `sizeof(unsigned long)==4`), so porting/misconfiguration risk is high.
- Inline asm + compiler-specific constraints can regress with toolchain changes.

### Study Notes
- Read this in two passes:
  1. Per-arch `CALL_FN_W_*` patterns (how args spill from regs to stack after ABI register limit).
  2. Public request surface (`Vg_ClientRequest` + convenience macros) and which tools/features consume each group.
- For allocator integration, focus on the semantic contract around:
  - `VALGRIND_MALLOCLIKE_BLOCK`,
  - `VALGRIND_FREELIKE_BLOCK`,
  - `VALGRIND_RESIZEINPLACE_BLOCK`,
  - mempool flags `VALGRIND_MEMPOOL_METAPOOL` and `VALGRIND_MEMPOOL_AUTO_FREE`.
- Treat the comments here as normative behavior docs for client annotations, not just implementation notes.
