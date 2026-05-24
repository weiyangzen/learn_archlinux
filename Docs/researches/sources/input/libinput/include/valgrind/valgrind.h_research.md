# Research: sources/input/libinput/include/valgrind/valgrind.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/input/libinput/include/valgrind/valgrind.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/input/libinput/include/valgrind/valgrind.h/chunk-28c529bea882-00001-of-00002_research.md` |
| 2 | 262144-422999 | `Docs/researches/chunks/sources/input/libinput/include/valgrind/valgrind.h/chunk-28c529bea882-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-28c529bea882-00001-of-00002`

### `sources/input/libinput/include/valgrind/valgrind.h` (chunk `00001-of-00002`)

- **Purpose**: Public Valgrind client header for embedding Valgrind-aware control points in normal binaries. It lets code issue “client requests,” fetch original function context for wrappers, and call wrapped functions through non-redirected call paths while still running outside Valgrind.
- **License/Version signals**: This file alone is BSD-style licensed (explicitly called out), while the rest of Valgrind is GPLv2. Exposes `__VALGRIND_MAJOR__=3` and `__VALGRIND_MINOR__=18` for conditional compilation.
- **Core configuration path**: Large platform-detection matrix (`PLAT_*`) keyed on compiler/OS/arch predefined macros. If target is unsupported, it forcibly defines `NVALGRIND` so client request macros compile to no-ops/default-return behavior.
- **Important symbols/macros**:
  - `VALGRIND_DO_CLIENT_REQUEST`, `_STMT`, `_EXPR`: central request interface.
  - `VALGRIND_GET_NR_CONTEXT` / `VALGRIND_GET_ORIG_FN`: capture original call target metadata.
  - `OrigFn`: per-arch structure holding at least `nraddr`; PPC64 variants also carry `r2` (TOC pointer).
  - `VALGRIND_CALL_NOREDIR_*` and `VALGRIND_BRANCH_AND_LINK_TO_NOREDIR_*`: arch-specific no-redirection call markers.
  - Wrapper call families: `CALL_FN_W_*` and `CALL_FN_v_*` for multiple arities (shown up to 12 args in this chunk).
- **Architecture/compiler coverage in this chunk**: x86, amd64, ppc32, ppc64be/le, arm, arm64, s390x, mips32/64, nanomips; mixed GCC inline asm and MSVC x86 support; explicit unsupported paths (e.g., some Win64 non-GNU cases).
- **Dependencies**: Minimal C include (`<stdarg.h>`), heavy dependence on compiler inline asm support, ABI calling conventions, register/clobber rules, and predefined target macros.
- **Integration role**: Acts as a portability/ABI bridge between instrumented client code (or wrapper shims) and Valgrind runtime semantics. In a repo like `libinput`, this is likely vendored compatibility infrastructure rather than project logic.
- **Key risks**:
  - Fragile inline assembly: small ABI/compiler changes can break correctness.
  - High maintenance burden across many architectures/ABIs.
  - Unwinding/stack-safety complexity (notably amd64 redzone + CFI handling via `__builtin_dwarf_cfa`).
  - Silent behavior shifts under `NVALGRIND` (requests become defaults/no-ops), which can mask instrumentation assumptions.
- **Study notes**:
  - Read this header as ABI glue, not business logic.
  - Focus first on request macros + `OrigFn` + call wrapper families; per-arch blocks mostly repeat the same intent.
  - This chunk is **partial** (ends mid-`arm64` `CALL_FN_W_6W`), so remaining wrapper variants and trailing definitions are in chunk 2.

### Chunk 2: `chunk-28c529bea882-00002-of-00002`

### `valgrind.h` (chunk-28c529bea882-00002-of-00002)

**Purpose**
- Defines the low-level client-call bridge and public client-request API for Valgrind in a cross-architecture way.
- This chunk is the “backend-heavy” half: per-arch `CALL_FN_*` inline-asm trampolines plus architecture-independent request codes/macros used by applications/tools.

**Important symbols and configuration**
- Per-arch call trampolines:
  - `CALL_FN_W_v`, `CALL_FN_W_W`, … `CALL_FN_W_12W` for `PLAT_arm64_linux`, `PLAT_s390x_linux`, `PLAT_mips32_linux`, `PLAT_nanomips_linux`, `PLAT_mips64_linux`.
  - `__CALLER_SAVED_REGS`, `VALGRIND_CALL_NOREDIR_*`, `VALGRIND_ALIGN_STACK`, `VALGRIND_RESTORE_STACK`, CFI helpers (`VALGRIND_CFI_PROLOGUE/EPILOGUE`).
- ABI assumptions encoded in comments/macros:
  - mips32/nanomips assume `sizeof(unsigned long) == 4`.
  - mips64 uses 64-bit register payloads and `MIPS64_LONG2REG_CAST`.
- Public request ABI:
  - `Vg_ClientRequest` enum (`VG_USERREQ__*`) with explicit ABI warning not to renumber.
  - High-level request wrappers: `RUNNING_ON_VALGRIND`, `VALGRIND_DISCARD_TRANSLATIONS`, `VALGRIND_NON_SIMD_CALL{0..3}`, allocator/mempool/stack/debug-monitor macros, error-report toggles.
- Logging helpers:
  - `VALGRIND_PRINTF`, `VALGRIND_PRINTF_BACKTRACE` and valist-by-reference request variants.

**Dependencies**
- Compiler features: GCC-style inline asm, clobber constraints, optional DWARF CFI support.
- Architecture ABI/register conventions and stack layout rules.
- Earlier header definitions (from chunk 1) for base request machinery (`VALGRIND_DO_CLIENT_REQUEST_*`, `OrigFn`, no-redirect call stubs).

**Integration role**
- Acts as the stable client-facing shim between instrumented program code and Valgrind core/tool internals.
- Enables:
  - Controlled “escape” calls from simulated CPU context.
  - Tool-visible allocator annotations (critical for Memcheck/Helgrind/DRD/Massif correctness).
  - Runtime control and diagnostics from inside client code.

**Risks / gotchas**
- Extremely ABI-sensitive: wrong register/stack handling or clobber list causes silent corruption/crashes.
- Non-simd client calls are explicitly fragile with libc/global-state interaction.
- Enum values are part of exported ABI; accidental changes break compatibility.
- Arch-specific assumptions (word size, calling convention) can break on unusual toolchains/ABIs.
- Deprecated printf request forms still documented; using old variants may be unsafe with `va_list` representation differences.

**Study notes**
- Read these macros as “manual function call ABI emulation”: load args from `_argvec`, place extras on stack, branch via no-redir stub, capture return register.
- Cross-compare 8+ argument variants to see how each architecture spills to stack.
- For allocator integration, focus on `VALGRIND_MALLOCLIKE_BLOCK`, `VALGRIND_FREELIKE_BLOCK`, `VALGRIND_RESIZEINPLACE_BLOCK`, and mempool flags (`VALGRIND_MEMPOOL_METAPOOL`, `VALGRIND_MEMPOOL_AUTO_FREE`).
- Treat this file as public ABI surface, not ordinary internal header code.
