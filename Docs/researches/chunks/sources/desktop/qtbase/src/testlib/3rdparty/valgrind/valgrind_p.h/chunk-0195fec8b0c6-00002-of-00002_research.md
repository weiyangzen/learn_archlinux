## `sources/desktop/qtbase/src/testlib/3rdparty/valgrind/valgrind_p.h` (chunk `00002/00002`)

### Purpose
This chunk provides the low-level Valgrind client-call machinery for additional Linux architectures and the public client-request API surface. It bridges C macros to architecture-specific inline assembly so client code can issue Valgrind requests and call “no-redir” helper paths safely.

### Important symbols / configuration
- `CALL_FN_W_*` macro families for:
  - `arm64` (tail of section), `s390x`, `mips32`, `nanomips`, `mips64`, `riscv64`.
  - Variants encode return type/arity (`W_v`, `W_W`, … `W_12W`), load args from `_argvec`, place extras on stack per ABI, and return in ABI return register.
- Per-arch ABI helpers:
  - `__CALLER_SAVED_REGS` clobber lists.
  - Stack alignment helpers like `VALGRIND_ALIGN_STACK` / `VALGRIND_RESTORE_STACK`.
  - CFI/frame-pointer helpers on `s390x` (`VALGRIND_CFI_PROLOGUE/EPILOGUE`, `__FRAME_POINTER`).
- Public request classification:
  - `VG_USERREQ_TOOL_BASE`, `VG_IS_TOOL_USERREQ`.
- ABI-stable exported enum:
  - `Vg_ClientRequest` with fixed numeric IDs (`VG_USERREQ__RUNNING_ON_VALGRIND`, `...__MALLOCLIKE_BLOCK`, mempool/stack/debug/monitor/CLO-change requests, etc.).
- Public convenience macros/wrappers:
  - Runtime query: `RUNNING_ON_VALGRIND`.
  - Translation control: `VALGRIND_DISCARD_TRANSLATIONS`.
  - Logging: `VALGRIND_PRINTF`, `VALGRIND_PRINTF_BACKTRACE`.
  - Host calls: `VALGRIND_NON_SIMD_CALL{0..3}`.
  - Allocator/mempool annotations: `VALGRIND_MALLOCLIKE_BLOCK`, `...FREELIKE_BLOCK`, `...RESIZEINPLACE_BLOCK`, mempool create/alloc/free/change.
  - Stack registration/change, monitor command, dynamic option change.
- `NVALGRIND` path compiles logging helpers to no-op returns.
- Ends by `#undef`-ing `PLAT_*` selectors and closing header guard.

### Dependencies
- Requires GCC/compatible inline asm behavior; special handling for MSVC/Mingw integer widths in vararg request wrappers.
- Depends on earlier-defined internal primitives/macros not shown in this chunk (e.g., `VALGRIND_DO_CLIENT_REQUEST_EXPR/STMT`, `VALGRIND_CALL_NOREDIR_*`, `VALGRIND_BRANCH_AND_LINK_TO_NOREDIR_*`, `OrigFn`).
- ABI assumptions are explicit (`sizeof(unsigned long)==4` on mips32/nanomips, 64-bit widths on mips64/riscv64).

### Integration role
- Core compatibility layer that lets higher-level client macros work uniformly across many CPU ABIs.
- Exposes stable request IDs and allocator/stack annotations used by tools like Memcheck/Helgrind/DRD/Massif.
- Serves both end-user client code and Valgrind tools; comments explicitly mark ABI contract boundaries.

### Risks / pitfalls
- Very high fragility to compiler/ABI drift: wrong clobber list, register allocation, or stack alignment can corrupt calls.
- `Vg_ClientRequest` numeric values are ABI and must not be changed/reordered.
- `VALGRIND_NON_SIMD_CALL*` is documented as unreliable for functions entangled with libc/dynamic linking.
- Misusing allocator annotations can cause false positives/false negatives (especially custom allocators, recycled blocks, metapool overlap semantics).
- Varargs request usage must respect by-ref variants; deprecated by-value variants are retained for compatibility.

### Study notes
- Compare arity transitions (`8W`→`9W+`) to see exactly when each arch spills to stack.
- Track return-register conventions per arch (`x0`, `r2`, `$2`, `a0`) and target-call register (`x8`, `r1`, `$25/$t9`, `t0`).
- `s390x` CFI/frame-pointer workaround is a notable debug-unwind preservation pattern.
- This chunk is effectively the “public API + multi-arch backend” half of the header; earlier chunk likely defines remaining platform blocks and foundational request macros.
