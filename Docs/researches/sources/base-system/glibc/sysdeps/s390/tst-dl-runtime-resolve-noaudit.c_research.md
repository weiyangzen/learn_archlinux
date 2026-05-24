# Research: sources/base-system/glibc/sysdeps/s390/tst-dl-runtime-resolve-noaudit.c

Source group: `group-003003-1ec688dc35ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/s390/setjmp.S`
- **Purpose:** s390x assembly implementation of `setjmp`/`_setjmp`/`__setjmp`/`__sigsetjmp`, saving GPR/FPR context and delegating signal-mask handling to `__sigjmp_save`.
- **Important symbols/config:** `ENTRY(setjmp|_setjmp|__setjmp|__sigsetjmp)`, `PTR_MANGLE`, `LIBC_PROBE(setjmp,...)`, `NEED_COMPAT_SYMBOLS`, GLIBC symbol-version aliases (`GLIBC_2_0`, `GLIBC_2_19`).
- **Dependencies/integration:** uses `bits/setjmp.h`, `pointer_guard.h`, `shlib-compat.h`; special rtld path skips mask save; PIC path calls `__sigjmp_save@PLT`.
- **Risks/study notes:** ABI offsets in `jmp_buf` are hard-coupled; pointer mangling must match longjmp side; compatibility aliases are easy to break during refactors.

### `sources/base-system/glibc/sysdeps/s390/sotruss-lib.c`
- **Purpose:** s390-specific PLT audit hooks for `sotruss` (`la_s390_64_gnu_pltenter/pltexit`).
- **Important symbols/config:** `HAVE_ARCH_PLTENTER`, `HAVE_ARCH_PLTEXIT`; returns `sym->st_value` from `pltenter`.
- **Dependencies/integration:** includes generic `elf/sotruss-lib.c`, calls shared helpers `print_enter/print_exit`, reads args/retval from `La_s390_64_regs/retval`.
- **Risks/study notes:** assumes stable register mapping (`lr_r2...`); trace output correctness depends on ABI struct layout.

### `sources/base-system/glibc/sysdeps/s390/stackguard-macros.h`
- **Purpose:** fetch stack canary/pointer guard from thread control block on s390x.
- **Important symbols/config:** `STACK_CHK_GUARD`, `POINTER_CHK_GUARD`, inline asm `ear/sllg/lg`; pointer guard aliases stack guard.
- **Dependencies/integration:** depends on `tcbhead_t` offset and TLS layout.
- **Risks/study notes:** highly architecture/TLS-layout sensitive; wrong offsets silently weaken SSP/pointer protection.

### `sources/base-system/glibc/sysdeps/s390/stackinfo.h`
- **Purpose:** stack behavior metadata for s390.
- **Important symbols/config:** `_STACK_GROWS_DOWN=1`, `DEFAULT_STACK_PROT_PERMS=(PROT_READ|PROT_WRITE|PROT_EXEC)`.
- **Dependencies/integration:** consumed by generic stack setup code; PT_GNU_STACK can override exec.
- **Risks/study notes:** executable-by-default stack is security-sensitive if PT_GNU_STACK metadata is missing.

### `sources/base-system/glibc/sysdeps/s390/start.S`
- **Purpose:** process entry `_start` for s390x ELF; prepares ABI state and calls `__libc_start_main`.
- **Important symbols/config:** register/stack contract (`r14` rtld_fini, `r15` argc/argv/envp), PIC/SHARED split, optional `__wrap_main`.
- **Dependencies/integration:** integrates with crt objects (`crt1.o`, `Scrt1.o`, `rcrt1.o`), PIE/static-pie behavior, CFI unwind annotations.
- **Risks/study notes:** stack alignment/frame sizing must stay ABI-correct; incorrect `main` resolution paths can break PIE/static-pie startup.

### `sources/base-system/glibc/sysdeps/s390/stpcpy-c.c`
- **Purpose:** C fallback wiring for `stpcpy` on s390.
- **Important symbols/config:** `HAVE_STPCPY_C`, `HAVE_STPCPY_IFUNC`, `STPCPY=STPCPY_C`, hidden alias overrides.
- **Dependencies/integration:** includes generic `string/stpcpy.c`; used as IFUNC candidate/default.
- **Risks/study notes:** hidden symbol macro overrides are subtle and easy to mis-version.

### `sources/base-system/glibc/sysdeps/s390/stpcpy-vx.S`
- **Purpose:** z13 vector-optimized `stpcpy`.
- **Important symbols/config:** `ENTRY(STPCPY_Z13)`, vector search/store (`vfenezb[s]`, `vstl`), loop unrolled by 64B.
- **Dependencies/integration:** selected by IFUNC when `HWCAP_S390_VX`; aliases exported based on build flags.
- **Risks/study notes:** boundary/page-safe loading logic (`vlbb/lcbb`) is correctness-critical.

### `sources/base-system/glibc/sysdeps/s390/stpcpy.c`
- **Purpose:** IFUNC resolver for `stpcpy`.
- **Important symbols/config:** `s390_libc_ifunc_expr(... hwcap & HWCAP_S390_VX ? STPCPY_Z13 : STPCPY_DEFAULT)`.
- **Dependencies/integration:** uses `ifunc-resolve.h`, redirect symbols, weak alias `stpcpy`.
- **Risks/study notes:** resolver must align with compiled variants and hidden symbol expectations.

### `sources/base-system/glibc/sysdeps/s390/stpncpy-c.c`
- **Purpose:** C fallback wiring for `stpncpy`.
- **Important symbols/config:** `STPNCPY=STPNCPY_C`, optional hidden `__GI___stpncpy`.
- **Dependencies/integration:** includes `string/stpncpy.c`; part of IFUNC candidate set.
- **Risks/study notes:** symbol visibility/version glue is easy to regress.

### `sources/base-system/glibc/sysdeps/s390/stpncpy-vx.S`
- **Purpose:** z13 vector `stpncpy` with bounded copy and zero-padding semantics.
- **Important symbols/config:** handles `n==0`, returns end pointer or `dest+n`, explicit zero-fill loops (`mvc`/`exrl`).
- **Dependencies/integration:** IFUNC candidate `STPNCPY_Z13`.
- **Risks/study notes:** correctness depends on precise boundary math (`remaining`, zero index, fill count).

### `sources/base-system/glibc/sysdeps/s390/stpncpy.c`
- **Purpose:** IFUNC resolver for `stpncpy`.
- **Important symbols/config:** chooses `STPNCPY_Z13` on VX else default.
- **Dependencies/integration:** redirect/alias plumbing for `stpncpy`.
- **Risks/study notes:** same resolver/variant consistency concerns as other string IFUNCs.

### `sources/base-system/glibc/sysdeps/s390/strcat-c.c`
- **Purpose:** C fallback wiring for `strcat`.
- **Important symbols/config:** `STRCAT=STRCAT_C`, hidden builtin def override in shared libc.
- **Dependencies/integration:** includes `string/strcat.c`.
- **Risks/study notes:** hidden aliasing must match IFUNC symbol model.

### `sources/base-system/glibc/sysdeps/s390/strcat-vx.S`
- **Purpose:** z13 vector `strcat`; vectorized `strlen(dst)` then `strcpy(src)` into tail.
- **Important symbols/config:** dual-phase logic (`.Llen_*`, `.Lcpy_*`), preserves original `dest` in `r0`.
- **Dependencies/integration:** IFUNC candidate `STRCAT_Z13`.
- **Risks/study notes:** relies on exact termination handling and alignment transitions.

### `sources/base-system/glibc/sysdeps/s390/strcat.c`
- **Purpose:** IFUNC resolver for `strcat`.
- **Important symbols/config:** selects VX variant on `HWCAP_S390_VX`.
- **Dependencies/integration:** redirect through `<string.h>` + `ifunc-resolve.h`.
- **Risks/study notes:** straightforward, but tied to variant macro consistency.

### `sources/base-system/glibc/sysdeps/s390/strchr-c.c`
- **Purpose:** C fallback wiring for `strchr`.
- **Important symbols/config:** `STRCHR=STRCHR_C`, shared hidden version `__GI_strchr`.
- **Dependencies/integration:** includes `string/strchr.c`.
- **Risks/study notes:** aliasing of `index` handled elsewhere; keep symbol parity.

### `sources/base-system/glibc/sysdeps/s390/strchr-vx.S`
- **Purpose:** z13 vector `strchr`, searching for `c` or `\0`.
- **Important symbols/config:** replicates `c` with `vrepb`; uses `vfeezbs`; returns NULL if zero reached first and `c!=0`.
- **Dependencies/integration:** IFUNC candidate `STRCHR_Z13`; optional `index` alias.
- **Risks/study notes:** condition-code branches encode API semantics; truncation of `int c` to byte is explicit.

### `sources/base-system/glibc/sysdeps/s390/strchr.c`
- **Purpose:** IFUNC resolver for `strchr`.
- **Important symbols/config:** chooses VX on `HWCAP_S390_VX`; weak alias `index`.
- **Dependencies/integration:** inline suppression `__NO_STRING_INLINES`.
- **Risks/study notes:** needs consistency with assembly-side `index` alias behavior.

### `sources/base-system/glibc/sysdeps/s390/strchrnul-c.c`
- **Purpose:** C fallback wiring for `strchrnul`.
- **Important symbols/config:** `STRCHRNUL=STRCHRNUL_C`, hidden `__GI___strchrnul`.
- **Dependencies/integration:** includes `string/strchrnul.c`.
- **Risks/study notes:** symbol names include internal `__strchrnul`, easy to miswire.

### `sources/base-system/glibc/sysdeps/s390/strchrnul-vx.S`
- **Purpose:** z13 vector `strchrnul` (return first `c` or terminating `\0`).
- **Important symbols/config:** same scan core as `strchr`, but always returns pointer (not NULL).
- **Dependencies/integration:** IFUNC candidate `STRCHRNUL_Z13`.
- **Risks/study notes:** return semantics differ subtly from `strchr`; alias/export logic must preserve that.

### `sources/base-system/glibc/sysdeps/s390/strchrnul.c`
- **Purpose:** IFUNC resolver for `__strchrnul`/`strchrnul`.
- **Important symbols/config:** selects VX on `HWCAP_S390_VX`, weak alias to public name.
- **Dependencies/integration:** redirects internal symbol.
- **Risks/study notes:** internal/public dual-name plumbing is the main maintenance point.

### `sources/base-system/glibc/sysdeps/s390/strcmp-vx.S`
- **Purpose:** z13 vector `strcmp`.
- **Important symbols/config:** block-boundary-safe `vlbb/lcbb`, compare via `vfenezbs`, returns -1/0/1 by condition code.
- **Dependencies/integration:** IFUNC candidate `STRCMP_Z13`.
- **Risks/study notes:** packed branch logic for partial loads and min-loaded-byte comparisons is dense and fragile.

### `sources/base-system/glibc/sysdeps/s390/strcmp-z900.S`
- **Purpose:** legacy z900 `strcmp` using `clst`.
- **Important symbols/config:** loop on overflow (`jo`), return mapping to -1/0/1.
- **Dependencies/integration:** default/fallback variant when IFUNC or VX unavailable.
- **Risks/study notes:** relies on `clst` condition semantics; keep parity with vector variant.

### `sources/base-system/glibc/sysdeps/s390/strcmp.c`
- **Purpose:** IFUNC resolver for `strcmp`.
- **Important symbols/config:** chooses `STRCMP_Z13` on VX else default (`STRCMP_Z900` path via macros).
- **Dependencies/integration:** uses redirect + inline suppression.
- **Risks/study notes:** must compile with whichever backend variants are enabled.

### `sources/base-system/glibc/sysdeps/s390/strcpy-vx.S`
- **Purpose:** z13 vector `strcpy`.
- **Important symbols/config:** `vlbb/lcbb` page-safe preload, unrolled 64B copy, copy-through-null with `vstl`.
- **Dependencies/integration:** IFUNC candidate `STRCPY_Z13`.
- **Risks/study notes:** writes include the terminating null; off-by-one mistakes here are catastrophic.

### `sources/base-system/glibc/sysdeps/s390/strcpy-z900.S`
- **Purpose:** z900 `strcpy` using `mvst`.
- **Important symbols/config:** loops on `jo`; preserves return pointer.
- **Dependencies/integration:** fallback/default implementation.
- **Risks/study notes:** simpler than VX, but still instruction-semantic dependent.

### `sources/base-system/glibc/sysdeps/s390/strcpy.c`
- **Purpose:** IFUNC resolver for `strcpy`.
- **Important symbols/config:** `HWCAP_S390_VX` selects `STRCPY_Z13`, else default.
- **Dependencies/integration:** redirect glue.
- **Risks/study notes:** standard resolver consistency risk.

### `sources/base-system/glibc/sysdeps/s390/strcspn-c.c`
- **Purpose:** C fallback wiring for `strcspn`.
- **Important symbols/config:** `STRCSPN=STRCSPN_C`, hidden alias override.
- **Dependencies/integration:** includes `string/strcspn.c`.
- **Risks/study notes:** none beyond usual symbol glue.

### `sources/base-system/glibc/sysdeps/s390/strcspn-vx.S`
- **Purpose:** z13 vector `strcspn` with fast-path (reject fits 1 vector) and slow-path (multi-vector reject).
- **Important symbols/config:** fast uses `vfaezbs`; slow builds global match masks (`vfaeb`, `vo`, `vfeeb`) and handles accept-part zero-padding trick.
- **Dependencies/integration:** IFUNC candidate `STRCSPN_Z13`.
- **Risks/study notes:** most complex state machine here; correctness depends on nuanced mask/zero-index bookkeeping.

### `sources/base-system/glibc/sysdeps/s390/strcspn.c`
- **Purpose:** IFUNC resolver for `strcspn`.
- **Important symbols/config:** picks VX variant on vector hwcap.
- **Dependencies/integration:** redirect + no-inline guard.
- **Risks/study notes:** backend availability and resolver expression must stay synchronized.

### `sources/base-system/glibc/sysdeps/s390/strlen-c.c`
- **Purpose:** C fallback wiring for `strlen`.
- **Important symbols/config:** `STRLEN=STRLEN_C`, shared hidden `__GI_strlen`.
- **Dependencies/integration:** includes `string/strlen.c`.
- **Risks/study notes:** low risk wrapper.

### `sources/base-system/glibc/sysdeps/s390/strlen-vx.S`
- **Purpose:** z13 vector `strlen`.
- **Important symbols/config:** early boundary probe then aligned 64B unrolled loop using `vfenezb[s]`.
- **Dependencies/integration:** IFUNC candidate `STRLEN_Z13`.
- **Risks/study notes:** fast exit logic uses condition-code-sensitive idioms (`locgrl`, `blr`).

### `sources/base-system/glibc/sysdeps/s390/strlen.c`
- **Purpose:** IFUNC resolver for `strlen`.
- **Important symbols/config:** selects `STRLEN_Z13` on VX.
- **Dependencies/integration:** redirect resolver.
- **Risks/study notes:** standard resolver risk.

### `sources/base-system/glibc/sysdeps/s390/strncat-c.c`
- **Purpose:** C fallback wiring for `strncat`.
- **Important symbols/config:** `STRNCAT=STRNCAT_C`, `STRNCAT_PRIMARY` macro for generic source behavior.
- **Dependencies/integration:** includes `string/strncat.c`.
- **Risks/study notes:** `STRNCAT_PRIMARY` interaction with aliases is easy to miss.

### `sources/base-system/glibc/sysdeps/s390/strncat-vx.S`
- **Purpose:** z13 vector `strncat`: vector `strlen(dest)` plus bounded copy from `src`, always null-terminating.
- **Important symbols/config:** handles `n==0`; has bounded-copy remainder paths and explicit terminator store beyond copied bytes when needed.
- **Dependencies/integration:** IFUNC candidate `STRNCAT_Z13`, defines `__strncat` alias when no C variant.
- **Risks/study notes:** bounded semantics + terminator placement are subtle; verify edge cases (`n`, early src null, page boundaries).

### `sources/base-system/glibc/sysdeps/s390/strncat.c`
- **Purpose:** IFUNC resolver for `__strncat`/`strncat`.
- **Important symbols/config:** VX selection by hwcap.
- **Dependencies/integration:** no redirect macro here; resolver declared directly on `__strncat`.
- **Risks/study notes:** internal symbol target differs from many peers; keep that deliberate.

### `sources/base-system/glibc/sysdeps/s390/strncmp-c.c`
- **Purpose:** C fallback wiring for `strncmp`.
- **Important symbols/config:** `STRNCMP=STRNCMP_C`, hidden alias override.
- **Dependencies/integration:** includes `string/strncmp.c`.
- **Risks/study notes:** standard wrapper.

### `sources/base-system/glibc/sysdeps/s390/strncmp-vx.S`
- **Purpose:** z13 vector `strncmp` with `n` bound.
- **Important symbols/config:** tracks `current_len`, special `.Llastcmp` to ignore mismatches beyond `n`.
- **Dependencies/integration:** IFUNC candidate `STRNCMP_Z13`.
- **Risks/study notes:** boundary math (`current_len - n`, first ignored index) is easy to regress.

### `sources/base-system/glibc/sysdeps/s390/strncmp.c`
- **Purpose:** IFUNC resolver for `strncmp`.
- **Important symbols/config:** selects `STRNCMP_Z13` on VX.
- **Dependencies/integration:** redirect/no-inline pattern.
- **Risks/study notes:** routine resolver concerns.

### `sources/base-system/glibc/sysdeps/s390/strncpy-vx.S`
- **Purpose:** z13 vector `strncpy` with required zero-padding.
- **Important symbols/config:** bounded copy loops + explicit bulk zero fill using `mvc`/`exrl`.
- **Dependencies/integration:** IFUNC candidate `STRNCPY_Z13`.
- **Risks/study notes:** zero-fill count math is complex; critical for standards compliance and memory safety.

### `sources/base-system/glibc/sysdeps/s390/strncpy-z900.S`
- **Purpose:** z900 `strncpy` implementation with manual unrolled byte probing and trailing zero fill via `mvcle`.
- **Important symbols/config:** saves original dst, handles 8-byte chunks and tail bytes, then zero-pads remainder.
- **Dependencies/integration:** fallback/default variant.
- **Risks/study notes:** older hand-tuned logic is branch-heavy and hard to audit; high regression risk if modified.

### `sources/base-system/glibc/sysdeps/s390/strncpy.c`
- **Purpose:** IFUNC resolver for `strncpy`.
- **Important symbols/config:** chooses `STRNCPY_Z13` if VX else default (`STRNCPY_Z900`).
- **Dependencies/integration:** redirect/no-inline wiring.
- **Risks/study notes:** same resolver consistency requirements.

### `sources/base-system/glibc/sysdeps/s390/strnlen-c.c`
- **Purpose:** C fallback wiring for `strnlen`/`__strnlen`.
- **Important symbols/config:** `STRNLEN=STRNLEN_C`, exports hidden versions for both `strnlen` and `__strnlen`.
- **Dependencies/integration:** includes `string/strnlen.c`.
- **Risks/study notes:** dual-symbol visibility handling can be tricky.

### `sources/base-system/glibc/sysdeps/s390/strnlen-vx.S`
- **Purpose:** z13 vector `strnlen` (min of first `\0` and `maxlen`).
- **Important symbols/config:** early `maxlen==0` exit; bounded loops with final clamp `min(current_len,maxlen)`.
- **Dependencies/integration:** IFUNC candidate `STRNLEN_Z13`; aliases to `__strnlen`/`strnlen`.
- **Risks/study notes:** capped-length logic and loop transitions (`.Lloop64` vs `.Llt64`) need careful proofing.

### `sources/base-system/glibc/sysdeps/s390/strnlen.c`
- **Purpose:** IFUNC resolver for internal `__strnlen` and public `strnlen`.
- **Important symbols/config:** redirects both names, resolves by VX hwcap, weak-aliases to `strnlen`.
- **Dependencies/integration:** follows internal-first symbol strategy.
- **Risks/study notes:** ensure both entry points remain consistent.

### `sources/base-system/glibc/sysdeps/s390/strpbrk-c.c`
- **Purpose:** C fallback wiring for `strpbrk`.
- **Important symbols/config:** `STRPBRK=STRPBRK_C`, hidden alias override.
- **Dependencies/integration:** includes `string/strpbrk.c`.
- **Risks/study notes:** standard wrapper.

### `sources/base-system/glibc/sysdeps/s390/strpbrk-vx.S`
- **Purpose:** z13 vector `strpbrk` with fast single-vector accept set and slow multi-vector accept scan.
- **Important symbols/config:** fast `vfaezbs`; slow path builds/consumes global match masks; handles empty accept early.
- **Dependencies/integration:** IFUNC candidate `STRPBRK_Z13`.
- **Risks/study notes:** complex control flow mirrors `strcspn/strspn`; high maintenance complexity.

### `sources/base-system/glibc/sysdeps/s390/strpbrk.c`
- **Purpose:** IFUNC resolver for `strpbrk`.
- **Important symbols/config:** VX selection on `HWCAP_S390_VX`.
- **Dependencies/integration:** redirect/no-inline pattern.
- **Risks/study notes:** routine resolver coupling.

### `sources/base-system/glibc/sysdeps/s390/strrchr-c.c`
- **Purpose:** C fallback wiring for `strrchr`.
- **Important symbols/config:** `STRRCHR=STRRCHR_C`; weak alias suppression plus hidden aliasing.
- **Dependencies/integration:** includes `string/strrchr.c`.
- **Risks/study notes:** alias suppression indicates delicate symbol handling.

### `sources/base-system/glibc/sysdeps/s390/strrchr-vx.S`
- **Purpose:** z13 vector `strrchr` tracking last match while scanning to string end.
- **Important symbols/config:** keeps latest candidate vector/offset (`v19`, `r1`), reverses bytes with `vperm` to find last occurrence.
- **Dependencies/integration:** IFUNC candidate `STRRCHR_Z13`, optional `rindex` alias.
- **Risks/study notes:** reverse-search postprocessing is nontrivial; zero/c==0 semantics must be preserved exactly.

### `sources/base-system/glibc/sysdeps/s390/strrchr.c`
- **Purpose:** IFUNC resolver for `strrchr`.
- **Important symbols/config:** selects VX variant, weak alias `rindex`.
- **Dependencies/integration:** redirect with `<string.h>`.
- **Risks/study notes:** keep alias behavior aligned with assembly variant.

### `sources/base-system/glibc/sysdeps/s390/strspn-c.c`
- **Purpose:** C fallback wiring for `strspn`.
- **Important symbols/config:** `STRSPN=STRSPN_C`, hidden alias override.
- **Dependencies/integration:** includes `string/strspn.c`.
- **Risks/study notes:** standard wrapper.

### `sources/base-system/glibc/sysdeps/s390/strspn-vx.S`
- **Purpose:** z13 vector `strspn` with fast one-vector accept and slow multi-vector accept logic.
- **Important symbols/config:** fast path uses `vfaezbs` mismatch search; slow path maintains global masks and terminates on first non-accept/zero.
- **Dependencies/integration:** IFUNC candidate `STRSPN_Z13`.
- **Risks/study notes:** algorithmic complexity similar to `strcspn/strpbrk`; boundary/mask corner cases merit targeted tests.

### `sources/base-system/glibc/sysdeps/s390/strspn.c`
- **Purpose:** IFUNC resolver for `strspn`.
- **Important symbols/config:** selects VX backend via hwcap.
- **Dependencies/integration:** redirect/no-inline pattern.
- **Risks/study notes:** normal resolver coupling risk.

### `sources/base-system/glibc/sysdeps/s390/strstr-arch13.S`
- **Purpose:** arch13-optimized vector `strstr` using `vstrs`, tuned for short needles.
- **Important symbols/config:** needle length handling, fallback to `STRSTR_Z13` when needle length >9, partial-match skip heuristic (`min-skip-partial-match-index`).
- **Dependencies/integration:** IFUNC candidate gated by `HWCAP_S390_VXRS_EXT2`; depends on z13 variant existence.
- **Risks/study notes:** partial-match heuristic trades correctness assumptions for speed; boundary handling around page edges is intricate.

### `sources/base-system/glibc/sysdeps/s390/strstr-c.c`
- **Purpose:** C fallback wiring for `strstr`.
- **Important symbols/config:** `STRSTR=STRSTR_C`, hidden alias override.
- **Dependencies/integration:** includes `string/strstr.c`.
- **Risks/study notes:** standard wrapper.

### `sources/base-system/glibc/sysdeps/s390/strstr-vx.c`
- **Purpose:** z13 vector-assisted `strstr` built from generic C algorithm but bound to vectorized helpers.
- **Important symbols/config:** `STRSTR=STRSTR_Z13`; under `USE_MULTIARCH`, remaps `strchr/strlen/__strnlen/memcmp` to vectorized/arch-specific implementations.
- **Dependencies/integration:** includes `string/strstr.c`; acts as C-level vector backend.
- **Risks/study notes:** behavior depends on helper substitutions; mixed backend assumptions should be validated together.

### `sources/base-system/glibc/sysdeps/s390/strstr.c`
- **Purpose:** IFUNC resolver for `strstr` across C, z13, and arch13.
- **Important symbols/config:** priority: `STRSTR_ARCH13` if `HWCAP_S390_VXRS_EXT2`, else `STRSTR_Z13` if `HWCAP_S390_VX`, else default.
- **Dependencies/integration:** central dispatch for substring search backends.
- **Risks/study notes:** multi-level hwcap gating must match built objects and CPU feature detection.

### `sources/base-system/glibc/sysdeps/s390/sub_n.S`
- **Purpose:** GNU MP low-level limb subtraction `__mpn_sub_n` for s390x.
- **Important symbols/config:** subtract loops with carry propagation across limbs; returns final borrow in `r2`.
- **Dependencies/integration:** used by big-integer arithmetic in libc’s integrated GMP routines.
- **Risks/study notes:** carry/borrow branching is correctness-critical; small instruction changes can break arithmetic invariants.

### `sources/base-system/glibc/sysdeps/s390/sysdep.h`
- **Purpose:** core assembler macro layer for s390x libc assembly sources.
- **Important symbols/config:** `ENTRY/END`, `CALL_MCOUNT`, syscall `PSEUDO`, `JUMPTARGET`, PIC syscall GOT setup.
- **Dependencies/integration:** foundational include for most `.S` files in this tree.
- **Risks/study notes:** changes ripple across all assembly; profiling/PIC interactions especially sensitive.

### `sources/base-system/glibc/sysdeps/s390/tst-audit.h`
- **Purpose:** architecture mapping macros for PLT audit tests.
- **Important symbols/config:** maps generic test names to s390-specific audit hooks/types (`la_s390_64_gnu_*`).
- **Dependencies/integration:** included by generic audit test harnesses.
- **Risks/study notes:** low complexity, but must match audit ABI structs/field names.

### `sources/base-system/glibc/sysdeps/s390/tst-dl-runtime-mod.S`
- **Purpose:** tiny test DSO function `r0x2` that doubles register `r0`.
- **Important symbols/config:** `agr %r0,%r0`; minimal ABI-preserving function.
- **Dependencies/integration:** called via PLT by lazy-binding test.
- **Risks/study notes:** intentionally minimal to detect resolver/profile clobbering of `r0`.

### `sources/base-system/glibc/sysdeps/s390/tst-dl-runtime-profile-audit.c`
- **Purpose:** test variant composition unit (profiling + audit) by including shared body.
- **Important symbols/config:** only `#include "tst-dl-runtime.c"`.
- **Dependencies/integration:** build-system flags select profiling/audit mode.
- **Risks/study notes:** behavior defined externally by test harness configuration.

### `sources/base-system/glibc/sysdeps/s390/tst-dl-runtime-profile-noaudit.c`
- **Purpose:** profiling-only lazy-binding test variant.
- **Important symbols/config:** includes common `tst-dl-runtime.c`.
- **Dependencies/integration:** relies on build options for no-audit mode.
- **Risks/study notes:** same as above.

### `sources/base-system/glibc/sysdeps/s390/tst-dl-runtime-resolve-audit.c`
- **Purpose:** resolve-path + audit test variant.
- **Important symbols/config:** includes common runtime test.
- **Dependencies/integration:** controlled by test framework flags.
- **Risks/study notes:** wrapper file only.

### `sources/base-system/glibc/sysdeps/s390/tst-dl-runtime-resolve-noaudit.c`
- **Purpose:** baseline lazy-binding resolve test variant.
- **Important symbols/config:** includes common runtime test.
- **Dependencies/integration:** harness decides exact loader mode.
- **Risks/study notes:** wrapper file only.

### `sources/base-system/glibc/sysdeps/s390/tst-dl-runtime.c`
- **Purpose:** verifies lazy binding/profiling/auditing do not clobber `r0` across PLT calls.
- **Important symbols/config:** inline asm trampoline loads arg into `r0`, calls `r0x2@plt`, returns `r0`; checks against `magic_value*2` in lazy and non-lazy runs.
- **Dependencies/integration:** test driver framework (`support/test-driver.c`), companion DSO symbol `r0x2`.
- **Risks/study notes:** explicitly exercises loader internals (`_dl_runtime_resolve/_profile`) register preservation contract.

### `sources/base-system/glibc/sysdeps/s390/tst-glibc-hwcaps.c`
- **Purpose:** tests glibc-hwcaps subdir selection against detected s390 architecture level.
- **Important symbols/config:** `compute_level()` maps `AT_PLATFORM` + `AT_HWCAP` to `arch10..arch15`, uses marker DSOs (`marker2..marker6`) with `MIN(level-9,n)` assertions.
- **Dependencies/integration:** depends on auxv and glibc-hwcaps runtime loader behavior.
- **Risks/study notes:** deliberately contains policy assumptions for unknown future platforms; logs warning and assumes latest known.

### `sources/base-system/glibc/sysdeps/s390/unwind-arch.h`
- **Purpose:** configures dynamic unwinder linkage capabilities for s390.
- **Important symbols/config:** enables `UNWIND_LINK_GETIP` and `UNWIND_LINK_FRAME_STATE_FOR`; disables frame adjustment hook.
- **Dependencies/integration:** consumed by generic unwind-link code for libgcc unwinder loading.
- **Risks/study notes:** small but ABI-significant; wrong flags can break stack unwinding behavior.

### `sources/base-system/glibc/sysdeps/s390/utf16-utf32-z9.c`
- **Purpose:** UTF-16BE ↔ UTF-32BE/internal gconv module with multiple backends (C, VX, VX+CU instructions).
- **Important symbols/config:** direction enum/data (`to_utf16`/`from_utf16`, BOM emit), `gconv_init/end`, generated loop functions via `<iconv/loop.c>`, backend feature macros (`HAVE_FROM_VX_CU`, etc.).
- **Dependencies/integration:** iconv skeleton/loop framework, s390 vector and convert instructions (`cu24`, `cu42`), multiarch build modes.
- **Risks/study notes:** dense inline asm plus error-state mapping (`__GCONV_*`) is high risk; surrogate handling and incomplete-input detection are key audit points.

### `sources/base-system/glibc/sysdeps/s390/utf8-utf16-z9.c`
- **Purpose:** UTF-8 ↔ UTF-16BE gconv module for s390, with C, convert-instruction, and vector-assisted backends.
- **Important symbols/config:** direction enum (`to_utf8`/`from_utf8`), optional BOM emission, `HARDWARE_CONVERT` macro (`cu12`/`cu21`), multiple generated loops (`FROM_LOOP_*`, `TO_LOOP_*`).
- **Dependencies/integration:** iconv framework (`loop.c`/`skeleton.c`), z9/z13 instruction support macros, multiarch dispatch scaffolding.
- **Risks/study notes:** UTF validity checks (overlongs, surrogate rules, incomplete sequences) are correctness/security-sensitive; backend parity testing is essential.

