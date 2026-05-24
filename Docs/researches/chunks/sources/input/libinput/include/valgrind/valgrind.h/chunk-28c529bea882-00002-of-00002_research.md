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
