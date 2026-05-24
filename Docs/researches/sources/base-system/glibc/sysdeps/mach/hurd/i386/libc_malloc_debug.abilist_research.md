# Research: sources/base-system/glibc/sysdeps/mach/hurd/i386/libc_malloc_debug.abilist

Source group: `group-002796-26d323773c00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/Implies`
- **Purpose/role:** Declares sysdeps layering for Hurd i386; this directory inherits from `mach/hurd/x86` and `mach/hurd/i386/htl`.
- **Dependencies/config:** Build system uses this to compose architecture + threading (HTL) overrides.
- **Risks/study notes:** Wrong ordering or missing parent sysdep can silently pick incorrect fallback implementations.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/Makefile`
- **Purpose/role:** i386/Hurd subdir-specific build rules.
- **Important config:** In `csu` + shared builds, forces `divdi3` into `sysdep_routines`/`shared-only-routines` with `-Din_divdi3_c`; in `conform`, marks known type-conformance failures for `i386-gnu` (bugs 23081–23086) as expected-fail.
- **Risks/study notes:** ABI/runtime failures possible if `divdi3` linkage conditions drift; conformance xfails can mask regressions if not revisited.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/Versions`
- **Purpose/role:** Version-script fragment for `libc` symbols specific to this target.
- **Important symbols:** EH helpers in `GLIBC_2.0`, `ioperm` in `GLIBC_2.2.6`, `posix_fadvise64`/`posix_fallocate64` in `GLIBC_2.3.3`.
- **Risks/study notes:** Symbol version edits are ABI-sensitive; moving/removing entries breaks old binaries.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/____longjmp_chk.S`
- **Purpose/role:** Fortified checked longjmp (`____longjmp_chk`) with stack-frame safety checks.
- **Important symbols/config:** Uses `JB_*` offsets, pointer demangling, Hurd sigstate + altstack flags (`SS_ONSTACK`), and calls `__fortify_fail` with fixed diagnostic string.
- **Dependencies/integration:** Depends on TLS via `%gs`, `signal-defines.h` offsets, unwind CFI directives, and `pointer_guard`.
- **Risks/study notes:** Security-critical control transfer path; subtle TLS-init and altstack edge handling, PIC fail path comment indicates historical uncertainty.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/__longjmp.S`
- **Purpose/role:** Core non-fortify `__longjmp` restore/jump routine for Hurd i386.
- **Important symbols/config:** Restores callee-saved regs from jmp_buf (`JB_*`), demangles saved SP/PC if enabled, updates `SS_ONSTACK` when jumping out of altstack.
- **Dependencies/integration:** Uses Hurd sigstate in TLS (`%gs`), CFI metadata for unwinding.
- **Risks/study notes:** No uninitialized-frame guard (unlike `_chk`); correctness depends on precise jmp_buf layout and signal stack bookkeeping.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/c++-types.data`
- **Purpose/role:** Type encoding map used by glibc conformance/type-check tooling.
- **Important config:** Encodes ABI-level primitive/type widths and pthread type spellings for i386/Hurd.
- **Risks/study notes:** Any mismatch with real headers/ABI causes false conformance results or hidden ABI skew.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/dl-tls-initialized.c`
- **Purpose/role:** Provides static-only TLS-init marker storage (`__init1_desc`) for i386/Hurd.
- **Dependencies/integration:** Consumed by TLS init detection logic in `tls.h` when `!SHARED`.
- **Risks/study notes:** Tiny file but critical in early startup/TLS-not-yet-initialized detection.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/getcontext.S`
- **Purpose/role:** Implements `__getcontext`/`getcontext` state capture.
- **Important symbols/config:** Saves GPRs, EIP/ESP, FS segment, FPU env (`fnstenv`/`fldenv`), and signal mask via `__sigprocmask(SIG_BLOCK, NULL, ...)`.
- **Dependencies/integration:** Uses generated offsets from `ucontext_i.h`.
- **Risks/study notes:** `getcontext` family is fragile/deprecated in many ecosystems; signal-mask syscall failure behavior should be tracked.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/intr-msg.h`
- **Purpose/role:** Machine-dependent interruptible Mach RPC messaging macros for i386.
- **Important symbols/config:** `INTR_MSG_TRAP`, `SYSCALL_EXAMINE`, `MSG_EXAMINE`; explicit assembler labels used by signal/cancel machinery; trap call uses `lcall $7,$0`.
- **Dependencies/integration:** Tight coupling with `_hurdsig_*`, cancel flag memory, Mach message argument layout.
- **Risks/study notes:** Macro+asm heavy and control-flow sensitive; breakpoint/patching errors can break cancellation safety or corrupt stack protocol.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/ld.abilist`
- **Purpose/role:** ABI allowlist for dynamic linker (`ld.so`) exported symbols on this target.
- **Important content:** Core loader/runtime hooks (`__tls_get_addr`, `_hurd_intr_rpc_mach_msg`, `_r_debug`, syscall veneers, placeholders).
- **Integration role:** Used by ABI checks to enforce stable exported interface per version tag.
- **Risks/study notes:** Even minor symbol drift can break tooling/debuggers/old binaries.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/libBrokenLocale.abilist`
- **Purpose/role:** ABI list for `libBrokenLocale`.
- **Important content:** Only `__ctype_get_mb_cur_max` at `GLIBC_2.2.6`.
- **Risks/study notes:** Minimal surface; removals still ABI-breaking.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/libanl.abilist`
- **Purpose/role:** ABI list for `libanl`.
- **Important content:** Version placeholder symbol only.
- **Risks/study notes:** Placeholder-style libs depend on consistent symbol-version bookkeeping more than implementation content.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/libc.abilist`
- **Purpose/role:** Massive authoritative ABI surface for `libc.so` on Hurd i386.
- **Important content:** Thousands of functions/data symbols across `GLIBC_2.2.6` through newer versions, plus Hurd-specific and cthreads-compat symbol sets.
- **Integration role:** Primary compatibility contract checked in CI/release for symbol/version stability.
- **Risks/study notes:** Highest ABI risk file in this group; review by diffing symbol additions/removals/version moves, especially pthread/Hurd transitions.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/libc_malloc_debug.abilist`
- **Purpose/role:** ABI contract for malloc debug library flavor.
- **Important content:** Hook variables (`__malloc_hook`, etc.), diagnostics (`mcheck`, `mtrace`), allocation APIs, newer sized-free exports.
- **Risks/study notes:** Hook symbols are legacy-sensitive; removal impacts old debugging workflows.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/libdl.abilist`
- **Purpose/role:** ABI list for `libdl`.
- **Important content:** Version placeholder symbol across several versions.
- **Risks/study notes:** Looks intentionally minimal due to `libdl` consolidation patterns; placeholder continuity still matters.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/libm.abilist`
- **Purpose/role:** ABI allowlist for `libm.so` with extensive historical and TS 18661/C23-era math symbols.
- **Important content:** Classic libm APIs, finite/check variants, f128/f32x/f64x families, newer special functions (`powr`, `rootn`, `rsqrt`, etc.) and many version bumps.
- **Integration role:** Guards numerical API compatibility across compiler/libm expectations.
- **Risks/study notes:** Very high churn potential; versioned aliasing and multi-format float families are common regression points.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/libnsl.abilist`
- **Purpose/role:** ABI list for NIS/YP (`libnsl`) symbols.
- **Important content:** NIS client ops, YP RPC helpers, many XDR marshalling functions.
- **Risks/study notes:** Mostly legacy interfaces; stability required for old network service stacks.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/libpthread.abilist`
- **Purpose/role:** `libpthread` ABI list file exists but is empty.
- **Integration role:** Likely reflects pthread symbol provisioning elsewhere (e.g., libc merge model/target-specific policy).
- **Risks/study notes:** Empty list is itself meaningful; accidental population/removal should be treated as ABI-policy change.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/libresolv.abilist`
- **Purpose/role:** ABI contract for resolver library exports.
- **Important content:** DNS parsing/resolver internals (`ns_*`, `res_*`, formatting/parsing helpers), with `GLIBC_2.2.6+`.
- **Risks/study notes:** Resolver symbol sets are dependency-heavy for DNS tooling; version/tag mismatches cause link/runtime breakage.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/librt.abilist`
- **Purpose/role:** ABI list for `librt`.
- **Important content:** Version placeholder symbols for multiple ABI versions.
- **Risks/study notes:** Indicates interface migration/merging while preserving soname compatibility contracts.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/libutil.abilist`
- **Purpose/role:** ABI list for `libutil`.
- **Important content:** Single placeholder symbol.
- **Risks/study notes:** Same placeholder compatibility concern as `libdl`/`librt`/`libanl`.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/localplt.data`
- **Purpose/role:** Whitelist/expectations for required PLT relocations and discouraged calls.
- **Important config:** Allows malloc-family/matherr PLT use; lists rtld internal-call overrides; marks difficult-to-remove PLT users (`siglongjmp`, `longjmp`, `__libc_lseek64`, `_IO_funlockfile`).
- **Dependencies/integration:** Consumed by `scripts/check-localplt.awk`.
- **Risks/study notes:** Security/perf hardening gate; whitelist growth can hide unintended dynamic-call regressions.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/longjmp-ts.c`
- **Purpose/role:** Builds an i386 Mach thread state equivalent to `longjmp(env,val)`.
- **Important symbols:** `_hurd_longjmp_thread_state`, `JB_*` offsets, writes `eip/uesp/eax` and callee-saved regs.
- **Integration role:** Used by Hurd signal/thread machinery to resume contexts through Mach state injection.
- **Risks/study notes:** Must match jmp_buf and kernel thread-state layouts exactly.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/makecontext.S`
- **Purpose/role:** Implements `__makecontext`/`makecontext`.
- **Important symbols/config:** Builds user context stack with args, `uc_link`, synthetic return to `L(exitcode)`; on function return does `__setcontext` or `exit`.
- **Dependencies/integration:** Relies on `ucontext_i.h` offsets, PIC/non-PIC paths, hidden calls.
- **Risks/study notes:** Stack alignment and argument count in `%ebx` are delicate ABI details.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/setcontext.S`
- **Purpose/role:** Implements `__setcontext`/`setcontext` to install full saved context.
- **Important symbols/config:** Restores signal mask (`SIG_SETMASK`), FPU env, FS, GPRs/stack/EIP, returns into target context.
- **Dependencies/integration:** Uses `ucontext_i.h` and `__sigprocmask`.
- **Risks/study notes:** Any offset mismatch or partial restore bug yields hard-to-debug control-flow corruption.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/sigcontextinfo.h`
- **Purpose/role:** Tiny helper to extract PC from `ucontext_t`.
- **Important symbol:** `sigcontext_get_pc` returns `gregs[REG_EIP]`.
- **Risks/study notes:** Architecture register index assumptions must track `ucontext` ABI.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/sigreturn.c`
- **Purpose/role:** Core Hurd i386 signal-return path restoring interrupted thread state.
- **Important symbols/config:** `__sigreturn`, `__sigreturn2`, trampoline asm blocks, reply-port handoff, sigstate lock/unlock, altstack flag handling, optional xstate/FPU restore, register-pop return sequence.
- **Dependencies/integration:** Deeply coupled to Hurd sigstate, Mach ports/RPC (`__msg_sig_post`, `__mach_port_mod_refs`), TLS `THREAD_GETMEM/SETMEM`, cpuid/xsave logic.
- **Risks/study notes:** Highly security- and correctness-sensitive; combines async signal semantics, port lifecycle, stack switching, and CPU-state restore.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/static-start.S`
- **Purpose/role:** Static binary entrypoint for Hurd i386.
- **Important flow:** `_start` calls `_hurd_stack_setup`, clears `%edx`, then jumps into shared i386 start logic (`start.S` via `_start1` aliasing).
- **Integration role:** Bridges Hurd-specific initial stack shaping with generic glibc crt startup.
- **Risks/study notes:** Early-start code has no safety net; stack convention mistakes fail before libc init.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/swapcontext.S`
- **Purpose/role:** Implements `__swapcontext`/`swapcontext` (save current + activate another).
- **Important symbols/config:** Saves GPR/FS/FPU env, atomically swaps signal mask via `__sigprocmask`, restores destination context and returns there.
- **Dependencies/integration:** Shares `ucontext_i.h` contracts with `getcontext/setcontext`.
- **Risks/study notes:** Dual-context bookkeeping and mask swap ordering are key race/correctness points.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/tls.h`
- **Purpose/role:** Central Hurd/i386 TLS and TCB definition + manipulation layer.
- **Important symbols/config:** `tcbhead_t` layout (Linux-compatible offsets for guards/split-stack), `%gs`-based access macros, TLS init (`_hurd_tls_init`), fork/new-thread TLS propagation helpers, gscope synchronization flags.
- **Dependencies/integration:** Mach i386 GDT/LDT RPCs, Hurd reply-port and sigstate fields, rtld/TLS descriptors, low-level locking/wake paths.
- **Risks/study notes:** One of the highest-impact headers; field offsets and selector setup are ABI- and runtime-critical, especially pre-TLS bootstrap and mixed old/new kernel behavior.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/tlsdesc.sym`
- **Purpose/role:** Symbol-offset generation for TLS descriptor assembly use, overriding generic i386 values for Hurd threading layout.
- **Important symbols:** `DTV_OFFSET`, `TLSDESC_*` offsets from `tcbhead_t`/`struct tlsdesc*`.
- **Integration role:** Feeds generated constants into TLS descriptor runtime/asm.
- **Risks/study notes:** Offset drift breaks dynamic TLS access at runtime.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/ucontext_i.sym`
- **Purpose/role:** Generates numeric offsets/constants for ucontext assembly files.
- **Important symbols:** `oEIP/oESP/oEAX...`, `oSIGMASK`, `oFPREGS`, plus `SIG_BLOCK/SIG_SETMASK`.
- **Integration role:** Shared contract for `getcontext`, `setcontext`, `swapcontext`, `makecontext`.
- **Risks/study notes:** Regeneration mismatch or struct layout changes can silently break all context-switch assembly.

### `sources/base-system/glibc/sysdeps/mach/hurd/i386/vm_param.h`
- **Purpose/role:** Defines i386/Hurd VM parameter `BRK_START`.
- **Important config:** `#define BRK_START 0x20000000` (chosen after usual binary/library mappings).
- **Integration role:** Influences initial heap break placement.
- **Risks/study notes:** Fixed-address policy can interact with mapping layout/randomization and fragmentation behavior.

