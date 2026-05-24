# Research: sources/base-system/glibc/sysdeps/csky/abiv2/dl-trampoline.S

Source group: `group-002677-5baac1409640`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/csky/abiv2/__longjmp.S`
- **Purpose:** C-SKY ABIV2 `__longjmp` restore path; reloads saved context from `jmp_buf` and transfers control to saved `lr`.
- **Important symbols/config:** `ENTRY(__longjmp)`, `CHECK_SP`, `PTR_MANGLE`/`PTR_DEMANGLE`, register layout offsets `0..68` (sp/lr/callee-saved regs).
- **Dependencies:** `sysdep.h` for ABI/macros, `pointer_guard.h` for pointer mangling hardening.
- **Integration role:** Paired with `setjmp.S` (`__sigsetjmp`) and glibc signal-jump machinery; core non-local control-flow primitive.
- **Risks:** Strict coupling to `jmp_buf` layout; any mismatch with saver side breaks unwinding. Security depends on correct mangling key use.
- **Study notes:** Verify saved-register set against C-SKY ABIV2 callee-saved ABI and confirm `CHECK_SP` policy in this port.

### `sources/base-system/glibc/sysdeps/csky/abiv2/csky-mcount.S`
- **Purpose:** Profiling hook `_mcount` entry stub with special prologue/epilogue handling.
- **Important symbols/config:** `_mcount`, `__mcount_internal`; `#ifdef __PIC__` GOT/PLT call sequence; `#undef PROF` prevents recursive instrumentation.
- **Dependencies:** `sysdep.h`; runtime profiling backend `__mcount_internal`.
- **Integration role:** Inserted by compiler instrumentation (`-pg`-style) to record call arcs.
- **Risks:** Assumes non-core/coproc regs are untouched by `__mcount_internal`; stack alignment is intentionally unusual and ABI-sensitive.
- **Study notes:** Check caller/callee-save rules and whether newer C-SKY extensions require extra register preservation.

### `sources/base-system/glibc/sysdeps/csky/abiv2/dl-trampoline.S`
- **Purpose:** Dynamic linker PLT resolver trampoline `_dl_runtime_resolve`.
- **Important symbols/config:** `_dl_runtime_resolve`, `_dl_fixup`; saves `a0-a3`/`lr`, computes relocation offset, jumps to resolved target.
- **Dependencies:** `sysdep.h`; glibc dynamic loader internals (`_dl_fixup`, GOT/GB conventions).
- **Integration role:** First-call lazy binding path for unresolved PLT entries.
- **Risks:** Extremely ABI/linker-layout dependent (GB offsets, PLT stub contract); subtle breakage if toolchain PLT format changes.
- **Study notes:** Cross-check with generated C-SKY PLT entry sequence and `_dl_fixup` expected arguments.

### `sources/base-system/glibc/sysdeps/csky/abiv2/memcmp.S`
- **Purpose:** Optimized `memcmp` with 16-byte unrolled word compares and byte-tail fallback.
- **Important symbols/config:** `ENTRY(memcmp)`, `weak_alias(memcmp, bcmp)`, `strong_alias(memcmp, __memcmpeq)`, hidden defs; uses `PRE_BNEZAD/BNEZAD`, `xtrb*`.
- **Dependencies:** `sysdep.h` macros and C-SKY byte-extract/test instructions.
- **Integration role:** Arch-tuned libc hot-path for binary compares.
- **Risks:** Alignment/flow logic is fragile; notable suspicious pattern `movi r0,0` then `andi r13,r0,3` (likely always zero), worth auditing for correctness/perf intent.
- **Study notes:** Validate against generic semantics (sign of return, first differing byte) and run overlap/unaligned test vectors.

### `sources/base-system/glibc/sysdeps/csky/abiv2/memcpy.S`
- **Purpose:** Optimized `memcpy` and in-file `memmove` implementation for C-SKY ABIV2.
- **Important symbols/config:** ISA-specialized fast paths via `__CSKY_VDSPV2__`, `__csky_fpuv2__ && __CK810__`, `__CK860__`; fallback scalar path; exported `memcpy` and `memmove`.
- **Dependencies:** `sysdep.h`; optional vector/FPU instruction availability at compile time.
- **Integration role:** Primary libc bulk-copy primitives; `memmove` chooses forward/backward copy based on overlap.
- **Risks:** Multiple ISA branches increase maintenance/testing burden; backward-copy correctness depends on overlap check and pointer math.
- **Study notes:** Benchmark per-CPU variants and verify no illegal instruction risk for misconfigured build flags.

### `sources/base-system/glibc/sysdeps/csky/abiv2/memmove.S`
- **Purpose:** Placeholder noting `memmove` is implemented in `memcpy.S`.
- **Important symbols/config:** Comment-only file.
- **Dependencies:** Indirectly depends on `memcpy.S` providing `ENTRY(memmove)`.
- **Integration role:** Keeps sysdeps file presence while consolidating implementation.
- **Risks:** Easy to miss during code search/review because logic lives elsewhere.
- **Study notes:** Track symbol ownership in build system to avoid duplicate/omitted implementations.

### `sources/base-system/glibc/sysdeps/csky/abiv2/memset.S`
- **Purpose:** Optimized `memset` with alignment fix-up, word-pattern expansion, 16-byte unroll, byte tail.
- **Important symbols/config:** `zextb` + shifts/or build repeated-byte word; loops using `PRE_BNEZAD/BNEZAD`; hidden builtin def.
- **Dependencies:** `sysdep.h` and C-SKY arithmetic/branch macros.
- **Integration role:** Core libc memory fill primitive used broadly by runtime/compiler-generated code.
- **Risks:** Alignment/path splitting is delicate; comments mention hardware unaligned support but code still aligns first, so behavior/perf assumptions should be validated.
- **Study notes:** Confirm correctness for small lengths and unaligned starts; compare against memset test-suite stress cases.

### `sources/base-system/glibc/sysdeps/csky/abiv2/setjmp.S`
- **Purpose:** Implements `setjmp`, `_setjmp`, and `__sigsetjmp` context save side.
- **Important symbols/config:** `setjmp`/`_setjmp` differ by signal-mask flag in `a1`; `PTR_MANGLE` guarded save of `sp`/`lr`; tail call to `__sigjmp_save` (PIC/non-PIC variants).
- **Dependencies:** `sysdep.h`, `pointer_guard.h`, runtime `__sigjmp_save`.
- **Integration role:** Producer for `jmp_buf` consumed by `__longjmp`; participates in signal-mask-preserving jumps.
- **Risks:** Must stay layout-synchronized with `__longjmp`; PIC GOT/PLT sequence correctness is critical early in process state.
- **Study notes:** Audit saved register set and offset map against `__longjmp.S` as a pair.

### `sources/base-system/glibc/sysdeps/csky/abiv2/start.S`
- **Purpose:** ELF process entry `_start`; prepares args and calls `__libc_start_main`.
- **Important symbols/config:** Handles SHARED vs non-SHARED startup; sets `lr=0`; passes `main`, `argc`, `argv`, `rtld_fini`, stack_end; defines `__data_start`.
- **Dependencies:** `sysdep.h`, libc entrypoints (`__libc_start_main`, `abort`), GOT/PLT in shared mode.
- **Integration role:** First user-space instruction path for C-SKY glibc-linked executables.
- **Risks:** ABI contract mistakes here are fatal and early; stack layout assumptions must match kernel ELF ABI.
- **Study notes:** Compare argument setup with glibc generic startup ABI docs and C-SKY psABI.

### `sources/base-system/glibc/sysdeps/csky/abiv2/strcmp.S`
- **Purpose:** Optimized `strcmp` using aligned word comparisons plus byte-wise resolution on mismatch/terminator.
- **Important symbols/config:** Alignment gate via pointer xor; `tstnbz` null-byte detection; `xtrb*` byte extraction for lexicographic diff.
- **Dependencies:** `sysdep.h` and C-SKY-specific bit/byte ops.
- **Integration role:** Hot-path string compare primitive for libc/string-heavy workloads.
- **Risks:** Branch-dense control flow with many local labels is error-prone; mixed returns (`jmp lr` vs `jmp r15`) should be ABI-verified.
- **Study notes:** Validate signedness/ordering behavior matches C standard `strcmp` across non-ASCII byte values.

### `sources/base-system/glibc/sysdeps/csky/abiv2/strcpy.S`
- **Purpose:** Optimized `strcpy` with aligned word-copy fast path and byte-tail null handling.
- **Important symbols/config:** `tstnbz` scans words for zero byte; fallback for unaligned source; returns original dest via preserved `a3`.
- **Dependencies:** `sysdep.h`; C-SKY load/store and byte-extract instructions.
- **Integration role:** libc null-terminated copy primitive.
- **Risks:** No bounds checking by design (`strcpy` contract); correctness depends on precise zero-byte detection and tail stores.
- **Study notes:** Compare with `stpcpy`/`strncpy` implementations to understand shared optimization motifs.

### `sources/base-system/glibc/sysdeps/csky/abiv2/strlen.S`
- **Purpose:** Optimized `strlen` with alignment prologue, 32-byte unrolled word scanning, byte-tail finish.
- **Important symbols/config:** `tstnbz` to detect any zero byte per word; `xtrb*` to locate first zero in terminal word.
- **Dependencies:** `sysdep.h`; C-SKY branch/decrement helper macros.
- **Integration role:** Fundamental libc primitive, heavily reused by higher-level string routines.
- **Risks:** Unrolled loop arithmetic (`r0` increments by chunks) must stay consistent to avoid off-by-one errors.
- **Study notes:** Stress-test around page boundaries and unaligned starts to catch latent fault/perf regressions.

