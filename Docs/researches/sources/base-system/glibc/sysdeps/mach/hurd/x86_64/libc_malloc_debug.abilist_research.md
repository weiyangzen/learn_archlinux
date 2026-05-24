# Research: sources/base-system/glibc/sysdeps/mach/hurd/x86_64/libc_malloc_debug.abilist

Source group: `group-002804-46493feafdd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/Implies`
- **Purpose:** Declares sysdeps inheritance order for Hurd x86_64.
- **Key config:** Pulls `mach/hurd/x86` first, then `mach/hurd/x86_64/htl`.
- **Dependencies/integration:** Drives which generic vs arch/threading implementations get selected by glibc build logic.
- **Risks/study notes:** Ordering mistakes can silently select wrong low-level ABI code; verify resolution path when debugging unexpected symbol behavior.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/Makefile`
- **Purpose:** x86_64/Hurd subdir-specific build/test knobs.
- **Key config:** Marks `conform` SA_NOCLDWAIT case xfail (`x86_64-gnu`), adds `tst-sig-redzone` in `hurd` subdir, adds `__start_context` routine in `stdlib`.
- **Dependencies/integration:** Hooks test coverage and object inclusion into glibc multi-subdir build.
- **Risks/study notes:** Missing this wiring can omit critical context-switch helper or redzone regression test.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/Versions`
- **Purpose:** Version-script fragment for arch-specific exports.
- **Key config:** Exposes `ioperm` at `GLIBC_2.38` in `libc`.
- **Dependencies/integration:** Participates in symbol versioning/ABI contract.
- **Risks/study notes:** Wrong version node breaks compatibility for binaries expecting exact symbol versions.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/____longjmp_chk.S`
- **Purpose:** Fortified `longjmp` with stack-frame validity checks for Hurd/x86_64.
- **Key symbols/config:** `ENTRY(____longjmp_chk)`, `CALL_FAIL` -> `__fortify_fail`, altstack checks via `SIGSTATE_OFFSET` and `SS_ONSTACK`, optional pointer demangling and shadow-stack offset handling.
- **Dependencies/integration:** Uses `jmpbuf-offsets`, TLS-init flag, Hurd sigstate layout, and unwinder CFI metadata; provides hardened jump path used by fortified APIs.
- **Risks/study notes:** Complex altstack/main-stack validation and TLS-not-yet-init fast paths are easy to regress; unwind metadata correctness is critical for debuggers/exceptions.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/__longjmp.S`
- **Purpose:** Non-fortified `__longjmp` restore-and-jump implementation.
- **Key symbols/config:** Restores callee-saved regs, PC/SP/BP from jmpbuf; updates sigaltstack `SS_ONSTACK` flag when jumping out of altstack.
- **Dependencies/integration:** Shares ABI contracts with setjmp/jmpbuf layout, Hurd sigstate in TLS, and pointer-guard demangling.
- **Risks/study notes:** No upward-stack safety check (unlike `_chk` variant); correctness depends on trusted env and exact offsets.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/__start_context.S`
- **Purpose:** Trampoline executed when a `makecontext` target function returns.
- **Key symbols/config:** `__start_context` loads `uc_link`, calls `__setcontext`, else calls `exit`, ends with `hlt` fallback.
- **Dependencies/integration:** Coupled with `makecontext` stack layout (`rbx` holds continuation pointer).
- **Risks/study notes:** Stack alignment and uc_link placement must match `makecontext.c`; mismatch causes hard-to-debug control-flow failures.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/c++-types.data`
- **Purpose:** ABI type mapping metadata for C++ tests/ABI checks.
- **Key symbols/config:** Maps typedefs (`size_t`, `pthread_*`, `off_t`, etc.) to encoded fundamental/struct forms.
- **Dependencies/integration:** Consumed by glibc ABI/type conformance tooling.
- **Risks/study notes:** Any divergence from actual headers/ABI causes false ABI pass/fail signals.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/dl-tls-initialized.c`
- **Purpose:** Defines TLS initialization flag storage for non-shared or rtld builds.
- **Key symbols/config:** `unsigned short __libc_tls_initialized;`
- **Dependencies/integration:** Read by low-level asm (e.g., longjmp paths) before TLS-dependent accesses.
- **Risks/study notes:** Early-init races or wrong linkage scope can break startup/signal paths before TLS is ready.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/getcontext.S`
- **Purpose:** Saves full user context into `ucontext_t`.
- **Key symbols/config:** `__getcontext`; saves GPRs, RIP/RSP, FP env (`fnstenv/fldenv`, `mxcsr`), and signal mask via `__sigprocmask(SIG_BLOCK,NULL,...)`.
- **Dependencies/integration:** Uses generated offsets from `ucontext_i.h`; pairs with `setcontext/swapcontext`.
- **Risks/study notes:** FP and signal-mask semantics must match POSIX expectations; offset drift is high-risk.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/intr-msg.h`
- **Purpose:** x86_64 machine-dependent machinery for interruptible Mach RPC messaging and trap inspection.
- **Key symbols/config:** `INTR_MSG_TRAP`, `SYSCALL_EXAMINE`, `MSG_EXAMINE`; inline asm labels used by signal thread to skip/intercept syscall windows.
- **Dependencies/integration:** Tied to Hurd signal/cancel protocol, Mach syscall ABI (`syscall`, arg registers), and fault-catching helpers.
- **Risks/study notes:** Extremely timing-sensitive; label/register contract changes can break cancellation, EINTR behavior, or async signal safety.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/ld.abilist`
- **Purpose:** Dynamic linker (`ld.so`) exported ABI list for this target.
- **Key symbols/config:** `GLIBC_2.38` entries like startup/syscall helpers, `_r_debug`, `_hurd_intr_rpc_mach_msg`, `__tls_get_addr`.
- **Dependencies/integration:** Used by ABI check tooling to lock exported interface.
- **Risks/study notes:** Missing/extra symbols are ABI regressions for debuggers/loaders/runtime.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/libBrokenLocale.abilist`
- **Purpose:** ABI surface for `libBrokenLocale`.
- **Key symbols/config:** Only `__ctype_get_mb_cur_max` at `GLIBC_2.38`.
- **Dependencies/integration:** Minimal compatibility shim library.
- **Risks/study notes:** Small file but still ABI-significant; accidental symbol drift is easy to detect.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/libanl.abilist`
- **Purpose:** ABI list for async name lookup library.
- **Key symbols/config:** Placeholder symbol `__libanl_version_placeholder`.
- **Dependencies/integration:** Keeps version node/library presence stable.
- **Risks/study notes:** Placeholder-only libs can mask missing functional exports if not cross-checked with expected feature set.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/libc.abilist`
- **Purpose:** Master ABI contract for `libc.so` on Hurd x86_64.
- **Key symbols/config:** Huge export set across `GLIBC_2.38`–`GLIBC_2.44` plus `HURD_CTHREADS_0.3`; includes Hurd-specific ports/signals and standard POSIX/C APIs.
- **Dependencies/integration:** Primary guardrail for compatibility across releases/toolchains.
- **Risks/study notes:** Any symbol/version/type-size mismatch is a hard ABI break; review diffs carefully, especially new version-node promotions.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/libc_malloc_debug.abilist`
- **Purpose:** ABI contract for malloc debug hooks library.
- **Key symbols/config:** Legacy hooks (`__malloc_hook`, etc.), allocator APIs, and newer `free_sized`/`free_aligned_sized`.
- **Dependencies/integration:** Supports diagnostics/profiling/debug tooling compatibility.
- **Risks/study notes:** Hook symbols are legacy-sensitive; accidental removal impacts existing debug workflows.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/libdl.abilist`
- **Purpose:** ABI list placeholder for `libdl`.
- **Key symbols/config:** Empty content in provided file.
- **Dependencies/integration:** Likely indicates no target-specific overrides here (exports come from generic lists).
- **Risks/study notes:** Empty file can be intentional; confirm with build system expectations to avoid false missing-symbol assumptions.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/libm.abilist`
- **Purpose:** ABI contract for scalar math library.
- **Key symbols/config:** Very large set of float/complex/TS18661 variants and version growth (`GLIBC_2.38` onward).
- **Dependencies/integration:** Ensures mathematical API/version stability for compiled applications.
- **Risks/study notes:** Namespace/version churn is high; verify additions don’t unintentionally alter legacy symbol bindings.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/libmvec.abilist`
- **Purpose:** ABI list for vectorized math entry points.
- **Key symbols/config:** `_ZGV*` vector ABI symbols for double/float widths and ISA variants.
- **Dependencies/integration:** Used by compilers/runtime dispatch for vector math calls.
- **Risks/study notes:** Mangled symbol naming scheme is strict; any typo or missing variant can break vectorized codegen expectations.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/libpthread.abilist`
- **Purpose:** ABI list placeholder for `libpthread`.
- **Key symbols/config:** Empty in provided file.
- **Dependencies/integration:** Likely consolidated into libc/other mechanisms for this target.
- **Risks/study notes:** Validate against build artifacts to ensure expected pthread symbol ownership.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/libresolv.abilist`
- **Purpose:** ABI contract for resolver internals/exports.
- **Key symbols/config:** DNS packet parsing/printing helpers (`ns_*`, `__p_*`, base64, inet net helpers).
- **Dependencies/integration:** Required for resolver tooling and compatibility with historic libresolv consumers.
- **Risks/study notes:** Internal-looking symbols are still ABI; removals can break legacy binaries.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/librt.abilist`
- **Purpose:** ABI list for `librt`.
- **Key symbols/config:** Placeholder `__librt_version_placeholder`.
- **Dependencies/integration:** Preserves library/version identity even if functionality is elsewhere.
- **Risks/study notes:** Placeholder pattern should be validated with linker scripts to avoid duplicate/absent APIs.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/localplt.data`
- **Purpose:** Defines allowed/required PLT relocations for localplt checker.
- **Key symbols/config:** Whitelists malloc-family PLT use, ld.so early syscalls, and a few hard-to-avoid cases (`longjmp`, `_IO_funlockfile`, etc.).
- **Dependencies/integration:** Consumed by `check-localplt.awk` to enforce relocation hygiene.
- **Risks/study notes:** Overly broad allowances hide regressions; overly strict allowances cause noisy failures.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/longjmp-ts.c`
- **Purpose:** Builds a Mach thread state equivalent to `longjmp(env,val)`.
- **Key symbols/config:** `_hurd_longjmp_thread_state`; maps jmpbuf slots to `i386_thread_state` registers; `rax = val ?: 1`.
- **Dependencies/integration:** Bridge between Hurd signal/thread machinery and libc jmpbuf ABI.
- **Risks/study notes:** Assumes jmpbuf contents layout and encoding state; missing demangling context could be problematic if used with guarded pointers.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/makecontext.c`
- **Purpose:** Constructs executable user context and initial stack for `makecontext`.
- **Key symbols/config:** `__makecontext`; sets RIP/RSP/RBX, trampoline `__start_context`, first six args in registers, rest on stack.
- **Dependencies/integration:** Works with `setcontext/swapcontext/__start_context` and `ucontext_t` register definitions.
- **Risks/study notes:** Vararg typing and stack layout are ABI-sensitive; comment notes current integer/greg_t-oriented behavior and UB boundaries.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/setcontext.S`
- **Purpose:** Installs a saved context and resumes execution.
- **Key symbols/config:** `__setcontext`; applies signal mask, restores FP env + GPRs + stack, pushes saved RIP then `ret`, returns error path if `__sigprocmask` fails.
- **Dependencies/integration:** Counterpart to `getcontext` and backend for `__start_context`.
- **Risks/study notes:** CFI split/restart and stack pivoting are delicate; any offset/register mismatch causes control-transfer corruption.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/shlib-versions`
- **Purpose:** Declares default symbol version baseline and dynamic loader soname.
- **Key symbols/config:** `DEFAULT GLIBC_2.38`, `ld=ld-x86-64.so.1`.
- **Dependencies/integration:** Governs default version tagging and loader naming for produced shared libs.
- **Risks/study notes:** Baseline bumps or loader-name changes are ecosystem-wide compatibility events.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/sigreturn.c`
- **Purpose:** Restores user state after signal handler completion on Hurd/x86_64.
- **Key symbols/config:** `__sigreturn`, `__sigreturn2`, asm trampolines; restores masks/intr_port/FPU/xstate, handles pending signals, rewires reply ports safely, reconstructs register frame and returns with `retq $128`.
- **Dependencies/integration:** Deeply tied to Hurd sigstate locking, MiG reply-port semantics, Mach thread state/FPU formats, TLS `THREAD_GETMEM/SETMEM`.
- **Risks/study notes:** Very high-risk area: async reentry, port lifetime, stack redzone, and ordered register copy are all correctness-critical.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/static-start.S`
- **Purpose:** Static binary entry path for Hurd/x86_64.
- **Key symbols/config:** `_start` patches GOT for `memcpy/strlen` SSE2 impls, calls `_hurd_stack_setup`, then tail-jumps into generic `start.S` flow (`_start1`).
- **Dependencies/integration:** Bridges Hurd-specific early setup with x86_64 generic crt startup.
- **Risks/study notes:** Early-start code has no safety net; wrong GOT/init ordering can crash before libc initialization.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/swapcontext.S`
- **Purpose:** Saves current context and activates another (`swapcontext`).
- **Key symbols/config:** `__swapcontext`; saves GPR/FP env/sigmask to old context, sets new mask, restores target context regs and returns into saved RIP.
- **Dependencies/integration:** Combines `getcontext`-style save and `setcontext`-style restore; uses `ucontext_i` offsets and `__sigprocmask`.
- **Risks/study notes:** Intended for synchronous switching only; misuse in async paths may lose non-preserved machine state.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/tls.h`
- **Purpose:** Defines Hurd/x86_64 TLS/TCB layout and access helpers.
- **Key symbols/config:** `tcbhead_t` with NPTL-compatible leading layout, `%fs` access macros (`THREAD_SELF/GETMEM/SETMEM`), TLS init/fork helpers, guard setters, gsco​pe flags, static asserts for critical offsets.
- **Dependencies/integration:** Core contract between rtld/libc/pthread/signal code and Mach thread state (`fs_base` via `thread_(get|set)_state`).
- **Risks/study notes:** Layout/offset stability is crucial; changing fields above compatibility boundary breaks compiler/libgcc/runtime assumptions.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/tlsdesc.sym`
- **Purpose:** Generates TLS descriptor-related offsets for asm from C structs/macros.
- **Key symbols/config:** `DTV_OFFSET`, `TLSDESC_*`, `TI_*` offsets; explicitly overrides generic x86_64 variant for Hurd pthread/TLS layout.
- **Dependencies/integration:** Feeds generated constants into dynamic TLS resolver/descriptor asm paths.
- **Risks/study notes:** Stale offsets after struct changes can produce silent TLS memory corruption.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/tst-sig-redzone.c`
- **Purpose:** Regression test ensuring signal delivery does not clobber x86_64 redzone.
- **Key symbols/config:** Installs SIGUSR1 handler, helper thread triggers signal, inline asm `check_redzone` fills/checks `-128(%rsp)` pattern around signal interruption.
- **Dependencies/integration:** Built in Hurd tests via Makefile; uses glibc support test harness and pthread helpers.
- **Risks/study notes:** Racy tests are possible if signaling/synchronization assumptions change; currently uses atomics for start/loop flags.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/ucontext_i.sym`
- **Purpose:** Symbol-offset definition source for generated `ucontext_i.h`.
- **Key symbols/config:** Emits `SIG_BLOCK/SIG_SETMASK`, `_NSIG8`, and offsets `oR*`, `oFPREGS`, `oSIGMASK`, `oMXCSR`, `oSSP`.
- **Dependencies/integration:** Consumed by asm implementations of get/set/swapcontext.
- **Risks/study notes:** Any mismatch with kernel/user `ucontext_t` definitions is catastrophic for context restore.

### `sources/base-system/glibc/sysdeps/mach/hurd/x86_64/vm_param.h`
- **Purpose:** Arch VM parameter override.
- **Key symbols/config:** `BRK_START 0x200000000000`.
- **Dependencies/integration:** Influences initial heap (`brk`) placement strategy for this target.
- **Risks/study notes:** Address choice must remain compatible with loader/mmap layout to avoid collisions.

