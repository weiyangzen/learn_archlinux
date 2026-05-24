# Research: sources/desktop/glib/glib/valgrind.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/glib/glib/valgrind.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/glib/glib/valgrind.h/chunk-281a960c15d4-00001-of-00002_research.md` |
| 2 | 262144-391931 | `Docs/researches/chunks/sources/desktop/glib/glib/valgrind.h/chunk-281a960c15d4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-281a960c15d4-00001-of-00002`

## `sources/desktop/glib/glib/valgrind.h` (chunk `chunk-281a960c15d4-00001-of-00002`)

### Purpose
This header is Valgrind’s client-interface shim: it lets normal program code issue Valgrind requests and perform wrapper/no-redirection calls, while still running correctly outside Valgrind.  
It is explicitly designed as a standalone include with very low non-Valgrind runtime overhead, and supports compiling everything out via `NVALGRIND`.

### Important symbols and configuration
- Version gates:
  - `__VALGRIND_MAJOR__ = 3`
  - `__VALGRIND_MINOR__ = 15`
- Platform selection macros:
  - `PLAT_*` for many OS/arch targets (x86/amd64/ppc/arm/arm64/s390x/mips on Linux plus Darwin/Solaris/Windows variants).
  - If target is unsupported, it force-defines `NVALGRIND`.
- Core request API:
  - `VALGRIND_DO_CLIENT_REQUEST_EXPR`
  - `VALGRIND_DO_CLIENT_REQUEST`
  - `VALGRIND_DO_CLIENT_REQUEST_STMT`
- Wrapping/replacement naming macros:
  - `I_WRAP_SONAME_FNNAME_ZU/ZZ`
  - `I_REPLACE_SONAME_FNNAME_ZU/ZZ`
- Original-function capture and no-redirection:
  - `OrigFn` (arch-specific layout; PPC64 includes `r2` TOC pointer)
  - `VALGRIND_GET_NR_CONTEXT`, `VALGRIND_GET_ORIG_FN`
  - `VALGRIND_CALL_NOREDIR_*` / `VALGRIND_BRANCH_AND_LINK_TO_NOREDIR_*`
- Wrapper call families by arity and return kind:
  - `CALL_FN_W_*` and `CALL_FN_v_*` up to high arities (shown through many 0..12-arg variants in this chunk).

### Dependencies
- Headers: `<stdarg.h>`, `<stdint.h>`.
- Toolchain assumptions:
  - Heavy inline assembly (`__asm__` / MSVC inline asm in Win32 block).
  - ABI-specific register conventions and stack alignment rules.
  - GCC-specific unwind support path (`__builtin_dwarf_cfa`, `.cfi_*`) on amd64.
- Runtime dependency is optional: works without Valgrind by returning defaults or executing normal calls.

### Integration role
- Acts as a portability/ABI bridge between client code (including wrapped library code) and Valgrind’s JIT-recognized “magic instruction” sequences.
- Provides two integration paths:
  - Lightweight client requests (query/control Valgrind behavior).
  - Function wrapping/replacement machinery that can call originals without redirection loops.

### Risks and maintenance concerns
- Very high fragility:
  - Register clobber lists, stack alignment, redzone handling, and unwinding must exactly match each ABI/compiler.
- Compiler portability risk:
  - Some branches are compiler-restricted (`#error Unsupported compiler`).
- Silent behavior change risk:
  - Misdetected platform or `NVALGRIND` forces request macros to no-op/default behavior.
- Debuggability risk:
  - Macro-heavy inline asm is difficult to inspect and easy to break with minor edits.
- This chunk is truncated mid-section (arm64 `CALL_FN_*` series), so full file behavior is not yet visible.

### Study notes
- Read this file in layers:
  1. Platform detection and `NVALGRIND` fallback.
  2. Client request macros (`VALGRIND_DO_CLIENT_REQUEST_*`).
  3. `OrigFn` + no-redirection primitives per architecture.
  4. `CALL_FN_*` ABI call marshalling patterns.
- For verification, compare one architecture end-to-end (e.g., amd64 Linux) to confirm:
  - argument placement,
  - stack alignment/redzone handling,
  - unwind annotations,
  - preserved/restored callee state.

### Chunk 2: `chunk-281a960c15d4-00002-of-00002`

### `sources/desktop/glib/glib/valgrind.h` (CHUNK `chunk-281a960c15d4-00002-of-00002`)

**Purpose**
- This chunk defines Valgrind client-call plumbing for multiple Linux architectures (`arm64` tail, `s390x`, `mips32`, `mips64`) and the public client-request API layer.
- It bridges C call sites to Valgrind’s “no-redirection” trampolines via inline asm and standardized `CALL_FN_W_*` macros (0–12 word args).
- It also exposes architecture-independent request codes/macros used by applications and allocators to communicate with Valgrind tools.

**Important symbols / configuration**
- Architecture-specific call macros:
  - `CALL_FN_W_v`, `CALL_FN_W_W`, …, `CALL_FN_W_12W`
  - `__CALLER_SAVED_REGS` per architecture
  - `VALGRIND_CALL_NOREDIR_*` trampoline targets (`X8`, `R1`, `T9`)
- s390x-specific unwind/frame helpers:
  - `__FRAME_POINTER`, `VALGRIND_CFI_PROLOGUE`, `VALGRIND_CFI_EPILOGUE`
- mips64 casting helper:
  - `MIPS64_LONG2REG_CAST`
- Public request encoding:
  - `VG_USERREQ_TOOL_BASE`, `VG_IS_TOOL_USERREQ`
  - `enum Vg_ClientRequest` with fixed numeric ABI values (`0x1001`, `0x1301`, etc.)
- Public client macros/functions:
  - Runtime/status: `RUNNING_ON_VALGRIND`, `VALGRIND_COUNT_ERRORS`
  - Translation control: `VALGRIND_DISCARD_TRANSLATIONS`
  - Client real-CPU calls: `VALGRIND_NON_SIMD_CALL0..3`
  - Logging: `VALGRIND_PRINTF`, `VALGRIND_PRINTF_BACKTRACE`
  - Allocator/mempool annotations: `VALGRIND_MALLOCLIKE_BLOCK`, `VALGRIND_FREELIKE_BLOCK`, `VALGRIND_RESIZEINPLACE_BLOCK`, `VALGRIND_CREATE_MEMPOOL[_EXT]`, `VALGRIND_MEMPOOL_*`
  - Stack/debug/monitor: `VALGRIND_STACK_*`, `VALGRIND_MAP_IP_TO_SRCLOC`, `VALGRIND_MONITOR_COMMAND`
- Build-time behavior:
  - `NVALGRIND` makes printf helpers no-op
  - Compiler gates for GNU/MSVC/MinGW paths
  - End-of-header `#undef` cleanup for `PLAT_*` macros

**Dependencies**
- Relies on earlier header definitions not in this chunk:
  - `OrigFn`
  - `VALGRIND_DO_CLIENT_REQUEST_EXPR/STMT`
  - `VALGRIND_ALIGN_STACK`, `VALGRIND_RESTORE_STACK`
  - `VALGRIND_BRANCH_AND_LINK_TO_NOREDIR_X8`, `VALGRIND_CALL_NOREDIR_R1/T9`
- Requires architecture ABI conventions and inline asm support from compiler/toolchain.

**Integration role**
- Core interoperability layer between instrumented client code and Valgrind runtime.
- Critical for:
  - Correct forwarding of wrapped function calls across ABIs.
  - Tool-visible heap/stack metadata for Memcheck/Helgrind/DRD/Massif accuracy.
  - In-process diagnostics and monitor command control.

**Risks / sharp edges**
- **ABI lock-in:** `Vg_ClientRequest` numeric values are explicitly ABI-stable; changing breaks compatibility.
- **Inline asm fragility:** wrong clobbers/stack adjustments/register moves can cause silent corruption.
- **Architecture assumptions:** comments note assumptions like `sizeof(unsigned long)==4` (mips32), `sizeof(long long)==8` (mips64).
- **Non-simd client call caveats:** documented as unreliable with libc/dynamic-linking interactions.
- **Allocator annotation misuse:** incorrect pairing/order of `MALLOCLIKE/FREELIKE/RESIZE` can produce false reports or Valgrind errors.
- **Deprecated vararg request forms:** older printf request styles are noted as unsafe due to `va_list` size assumptions.

**Study notes**
- Treat `CALL_FN_W_*` as ABI templates: first slots map target address + argument registers + spill area.
- For s390x, note explicit CFI handling to preserve unwind correctness.
- For mips32/mips64, focus on when args shift from registers to stack and how stack space is staged.
- For practical usage, most consumers should use high-level macros (`VALGRIND_MALLOCLIKE_BLOCK`, mempool/stack helpers) rather than raw request expressions.
