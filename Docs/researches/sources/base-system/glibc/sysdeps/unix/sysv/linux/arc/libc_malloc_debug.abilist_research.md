# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/libc_malloc_debug.abilist

Source group: `group-003075-1ff7b6bad7bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/Implies`
- **Purpose:** Extends ARC Linux sysdeps with `arc/nptl`.
- **Important symbols/config:** Single implied sysdeps path.
- **Dependencies/integration:** Pulls ARC NPTL threading overrides into sysdeps resolution.
- **Risks:** Wrong imply target would silently select incorrect threading code.
- **Study notes:** Trace sysdeps selection order to see where ARC NPTL wins over generic Linux/NPTL code.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/Makefile`
- **Purpose:** Adds ARC-specific build products per subdir.
- **Important symbols/config:** `ucontext_i.sym` header generation (`stdlib`), `sigrestorer` (`signal`), `sys/cachectl.h` + `cacheflush` (`misc`).
- **Dependencies/integration:** Hooks architecture assembly/C helpers into glibc’s per-subdir build.
- **Risks:** Subdir-conditional wiring is easy to miss during refactors.
- **Study notes:** Cross-check with `syscalls.list`, `Versions`, and `sigrestorer.S` for end-to-end symbol flow.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/Versions`
- **Purpose:** Symbol version script entries specific to ARC Linux.
- **Important symbols/config:** `GLIBC_2.32` exports `_flush_cache`, `cacheflush`; `GLIBC_PRIVATE` exposes `__default_rt_sa_restorer`.
- **Dependencies/integration:** Aligns with `cacheflush` wrapper and ARC sigaction/restorer plumbing.
- **Risks:** Version-script drift breaks ABI compatibility.
- **Study notes:** Verify entries against `libc.abilist` and `libc_sigaction.c`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/arch-syscall.h`
- **Purpose:** Auto-generated ARC syscall-number map.
- **Important symbols/config:** Dense `#define __NR_*` table, including time64 variants and modern syscalls (`clone3`, `openat2`, `mseal`, etc.).
- **Dependencies/integration:** Used by syscall wrappers/macros in `sysdep.h` and assembly stubs.
- **Risks:** Kernel/userspace mismatch causes hard runtime failures.
- **Study notes:** Treat as generated artifact; audit generator and kernel header source, not manual edits here.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/c++-types.data`
- **Purpose:** ABI type-signature map for C++/libstdc++ ABI checks.
- **Important symbols/config:** Fundamental and pthread-related typedef encodings (`pthread_t`, `time_t`, `size_t`, etc.).
- **Dependencies/integration:** Consumed by ABI test tooling to validate type layout/signature stability.
- **Risks:** Architecture type-width regressions surface as ABI breaks.
- **Study notes:** Compare with ARC `bits/types` definitions when auditing ABI changes.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/clone.S`
- **Purpose:** ARC implementation of `clone` wrapper.
- **Important symbols/config:** Validates `fn`/`child_stack`, reorders args for Linux `CONFIG_CLONE_BACKWARDS`, child path calls `fn(arg)` then `exit`.
- **Dependencies/integration:** Uses `__NR_clone`, `__NR_exit`, `ARC_TRAP_INSN`, and `__syscall_error`.
- **Risks:** ABI register/order mistakes are catastrophic; stack alignment assumptions are strict.
- **Study notes:** Compare with generic Linux clone wrappers and ARC kernel clone calling convention docs.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/clone3.S`
- **Purpose:** ARC wrapper for `clone3`.
- **Important symbols/config:** Userland ABI adds `func`/`arg`; kernel syscall takes only `(cl_args,size)`; child trampoline mirrors `clone.S`.
- **Dependencies/integration:** Uses `__NR_clone3`, `__NR_exit`, shared syscall error path.
- **Risks:** Null pointer checks and child/parent return semantics must stay exact.
- **Study notes:** Confirm behavior with glibc’s higher-level thread/process creators using clone3 path.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/configure`
- **Purpose:** Generated configure fragment for ARC sysdeps.
- **Important symbols/config:** `arch_minimum_kernel=5.1.0`.
- **Dependencies/integration:** Feeds configure-time kernel-feature assumptions.
- **Risks:** Generated file should not be edited directly.
- **Study notes:** Authoritative source is `configure.ac`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/configure.ac`
- **Purpose:** Autoconf source fragment for ARC.
- **Important symbols/config:** Sets minimum kernel to 5.1.0.
- **Dependencies/integration:** Drives generated `configure` and kernel feature gating.
- **Risks:** Raising/lowering this changes supported runtime matrix.
- **Study notes:** Check consistency with `kernel-features.h` comments and time64 strategy.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/fixup-asm-unistd.h`
- **Purpose:** Normalizes ARC syscall defines from kernel headers for glibc expectations.
- **Important symbols/config:** Undefines legacy 32-bit time syscalls and removes `fstat64/fstatat64` in favor of `statx`-based path.
- **Dependencies/integration:** Cooperates with time64 remaps in `sysdep.h`.
- **Risks:** Missing undef can re-enable wrong syscall paths.
- **Study notes:** Read alongside `sysdep.h` and generated syscall list.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/getcontext.S`
- **Purpose:** Saves current user context (`getcontext`) on ARC.
- **Important symbols/config:** Stores callee-saved regs + key state; captures signal mask via `rt_sigprocmask`; sets saved `r0` return slot to 0.
- **Dependencies/integration:** Uses offsets/macros from `ucontext_i.h`/`ucontext-macros.h`.
- **Risks:** Offset mismatch breaks context restore correctness.
- **Study notes:** Pair with `setcontext.S`/`swapcontext.S` for register symmetry.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/kernel-features.h`
- **Purpose:** ARC kernel capability assumptions.
- **Important symbols/config:** Forces `__ASSUME_CLONE_BACKWARDS`, undefines default clone assumption.
- **Dependencies/integration:** Influences generic sysdeps code paths selected at compile time.
- **Risks:** Wrong assumption leads to subtly wrong clone argument order.
- **Study notes:** Keep aligned with ARC kernel ABI reality and `clone.S`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/ld.abilist`
- **Purpose:** ABI baseline for dynamic loader symbols on ARC.
- **Important symbols/config:** Versioned entries such as `__tls_get_addr`, `_r_debug`, rseq metadata symbols.
- **Dependencies/integration:** Used by ABI tests/release checks.
- **Risks:** Unintended symbol changes break compatibility guarantees.
- **Study notes:** Compare with other arches to spot ARC-specific deltas.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/libBrokenLocale.abilist`
- **Purpose:** ABI baseline for `libBrokenLocale`.
- **Important symbols/config:** Exposes `__ctype_get_mb_cur_max` at `GLIBC_2.32`.
- **Dependencies/integration:** ABI compliance artifact.
- **Risks:** Tiny surface area means any change is obvious but breaking.
- **Study notes:** Mostly stable placeholder-style library ABI.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/libanl.abilist`
- **Purpose:** ABI baseline for `libanl`.
- **Important symbols/config:** `__libanl_version_placeholder`.
- **Dependencies/integration:** Keeps versioned symbol contract for archival/compat reasons.
- **Risks:** Placeholder symbol removal can still break link-time compatibility.
- **Study notes:** Minimal ARC-specific behavior here.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/libc.abilist`
- **Purpose:** Full ARC libc ABI symbol/version contract.
- **Important symbols/config:** Massive symbol table from `GLIBC_2.32` baseline through newer versions (up to `GLIBC_2.43` entries shown), includes ARC-specific `_flush_cache`/`cacheflush`.
- **Dependencies/integration:** Primary ABI gate for libc exports; checked by ABI tooling and release CI.
- **Risks:** Any accidental export, removal, or version bump is an ABI regression.
- **Study notes:** For research, focus on ARC-specific and newly-added version blocks rather than the full inherited symbol mass.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/libc_malloc_debug.abilist`
- **Purpose:** ABI list for malloc-debug companion library.
- **Important symbols/config:** Legacy hooks (`__malloc_hook`, etc.), alloc APIs, and newer sized-free symbols (`GLIBC_2.43`).
- **Dependencies/integration:** Validates debug allocator ABI surface.
- **Risks:** Hook deprecation trends make compatibility maintenance delicate.
- **Study notes:** Track interaction with libc malloc symbol evolution.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/libc_sigaction.c`
- **Purpose:** ARC-specific sigaction restorer setup.
- **Important symbols/config:** Defines `SA_RESTORER`, injects `__default_rt_sa_restorer` via `SET_SA_RESTORER`.
- **Dependencies/integration:** Includes generic Linux `libc_sigaction.c` template; depends on `sigrestorer.S`.
- **Risks:** Incorrect restorer setup breaks signal return path.
- **Study notes:** Validate ABI alignment with kernel `rt_sigreturn` expectations.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/libdl.abilist`
- **Purpose:** ABI list for `libdl`.
- **Important symbols/config:** `__libdl_version_placeholder`.
- **Dependencies/integration:** Compatibility marker for merged libdl behavior.
- **Risks:** Placeholder handling across glibc versions can be non-obvious.
- **Study notes:** Mostly ABI bookkeeping.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/libm.abilist`
- **Purpose:** ARC libm ABI contract.
- **Important symbols/config:** Very large set of math symbols and version blocks (`GLIBC_2.32` onward, including newer C23/TS-style additions).
- **Dependencies/integration:** ABI compliance for libm exports and symbol versions.
- **Risks:** Versioning mistakes or missing aliases can break scientific/application workloads.
- **Study notes:** Prioritize review of recent version blocks and ARC-unique entries; baseline bulk is inherited.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/libpthread.abilist`
- **Purpose:** ABI list for standalone `libpthread` compatibility.
- **Important symbols/config:** `__libpthread_version_placeholder`.
- **Dependencies/integration:** Supports post-libpthread-merge compatibility model.
- **Risks:** Placeholder/version handling errors impact legacy linkers/binaries.
- **Study notes:** Cross-check with libc `GLIBC_2.34` pthread symbol migration.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/libresolv.abilist`
- **Purpose:** ABI contract for resolver library.
- **Important symbols/config:** Resolver/parser symbols (`__res_*`, `ns_*`, base64 helpers, DNS presentation helpers).
- **Dependencies/integration:** Used by ABI checks for `libresolv`.
- **Risks:** Resolver ABI is old and broadly depended upon; symbol drift is risky.
- **Study notes:** Useful reference when auditing resolver symbol moves into libc.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/librt.abilist`
- **Purpose:** ABI list for `librt` compatibility.
- **Important symbols/config:** `__librt_version_placeholder`.
- **Dependencies/integration:** Supports compatibility after librt symbol consolidation.
- **Risks:** Placeholder removal can break old binaries expecting librt SONAME behavior.
- **Study notes:** Mostly migration-era ABI scaffolding.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/libthread_db.abilist`
- **Purpose:** ABI surface for thread debugging library.
- **Important symbols/config:** `td_*` APIs for thread agent/debugger interaction.
- **Dependencies/integration:** Consumed by debuggers (`gdb`) and tooling for pthread inspection.
- **Risks:** ABI breaks impair debugging ecosystem rather than app runtime directly.
- **Study notes:** Correlate with NPTL internals and thread descriptor layout assumptions.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/libutil.abilist`
- **Purpose:** ABI list for `libutil`.
- **Important symbols/config:** `__libutil_version_placeholder`.
- **Dependencies/integration:** Compatibility placeholder after library merges.
- **Risks:** Low churn but high compatibility sensitivity.
- **Study notes:** Minimal ARC-specific logic.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/localplt.data`
- **Purpose:** Local-PLT exception/expectation list for ARC.
- **Important symbols/config:** Mentions `malloc`/`calloc`/`realloc`/`free`; conditional `memcpy ?` note for `-Os`.
- **Dependencies/integration:** Used by PLT-check tooling in glibc build/tests.
- **Risks:** Stale allowlist can hide or falsely flag regressions.
- **Study notes:** Investigate corresponding check script semantics when interpreting `?` entries.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/makecontext.c`
- **Purpose:** Builds a new user context for `makecontext`.
- **Important symbols/config:** Initializes stack/frame, sets `__blink` to `__startcontext`, stores `func` in `r14` and `uc_link` in `r15`, splits args between registers and stack.
- **Dependencies/integration:** Works with `setcontext.S`’s `__startcontext` trampoline and ucontext layout.
- **Risks:** Argument/register ordering and stack alignment are fragile ABI points.
- **Study notes:** Validate register slot mapping against ARC calling convention docs and `setcontext.S` restore order.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/mmap_internal.h`
- **Purpose:** ARC mmap-internal override.
- **Important symbols/config:** `MMAP2_PAGE_UNIT -1ULL` to force runtime page-shift determination.
- **Dependencies/integration:** Included before generic `mmap_internal.h` path.
- **Risks:** Wrong page-unit handling corrupts mmap offsets.
- **Study notes:** Review interaction with `mmap2` syscall wrapper and large-page kernels.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/setcontext.S`
- **Purpose:** Restores a saved context and resumes execution.
- **Important symbols/config:** Restores signal mask via `rt_sigprocmask`, then arg/scratch + callee-saved regs; includes `__startcontext` helper for contexts created by `makecontext`.
- **Dependencies/integration:** Tight coupling with `getcontext.S`, `swapcontext.S`, `makecontext.c`, and `ucontext_i.sym`.
- **Risks:** Any register-offset mismatch causes undefined control flow.
- **Study notes:** Ensure save/restore register sets are symmetric across all ucontext files.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/shlib-versions`
- **Purpose:** ARC shared-library baseline versioning metadata.
- **Important symbols/config:** `DEFAULT GLIBC_2.32`, dynamic linker name `ld-linux-arc.so.2`.
- **Dependencies/integration:** Influences SONAME/version defaults and loader naming.
- **Risks:** Changes impact runtime linker path compatibility.
- **Study notes:** Cross-check with packaging/toolchain expectations for ARC rootfs.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/sigcontextinfo.h`
- **Purpose:** ARC helper to extract PC from signal/ucontext.
- **Important symbols/config:** `sigcontext_get_pc()` returns `ctx->uc_mcontext.__ret`.
- **Dependencies/integration:** Used by signal/unwind/backtrace-related generic code needing PC extraction.
- **Risks:** Wrong field selection breaks unwinding/diagnostics.
- **Study notes:** Verify ARC kernel sigframe semantics for `__ret` meaning.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/sigrestorer.S`
- **Purpose:** Default ARC signal restorer stub.
- **Important symbols/config:** `__default_rt_sa_restorer` performs `__NR_rt_sigreturn` trap.
- **Dependencies/integration:** Referenced by `libc_sigaction.c` (`SA_RESTORER`) and exported as `GLIBC_PRIVATE`.
- **Risks:** Any instruction-sequence mismatch can crash on signal return.
- **Study notes:** Keep in sync with kernel expected restorer ABI/prologue constraints.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/single-thread.h`
- **Purpose:** Selects single-thread detection strategy.
- **Important symbols/config:** `#define SINGLE_THREAD_BY_GLOBAL`.
- **Dependencies/integration:** Pulls next-level generic `single-thread.h` with ARC-specific mode.
- **Risks:** Incorrect mode can hurt cancellation/locking fast-path correctness.
- **Study notes:** Map to use of `__libc_single_threaded` symbol in ABI lists.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/swapcontext.S`
- **Purpose:** Saves current context and switches to another (`swapcontext`).
- **Important symbols/config:** Saves old mcontext/sigmask, installs new sigmask, restores target registers and branches to target `blink`.
- **Dependencies/integration:** Uses shared ucontext offsets/macros and syscall path.
- **Risks:** Dual-context handling magnifies chances of offset/signal-mask bugs.
- **Study notes:** Compare save/restore fields against `getcontext`+`setcontext` union behavior.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/syscall.S`
- **Purpose:** Indirect variadic `syscall()` entry for ARC.
- **Important symbols/config:** Moves syscall number to `r8`, shifts args into `r0..r5`, traps, errno path on `r0 < 0`.
- **Dependencies/integration:** Core fallback path for raw syscalls from libc.
- **Risks:** Supports only register-passed arg count as implemented; ordering errors are fatal.
- **Study notes:** Confirm error-range check conventions (`-4096`) across ARC stubs.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/syscall_cancel.S`
- **Purpose:** Architecture-specific cancellable syscall wrapper.
- **Important symbols/config:** Exposes `__syscall_cancel_arch_{start,end}` markers; checks `TCB_CANCELED_BITMASK`; calls `__syscall_do_cancel` if canceled.
- **Dependencies/integration:** Used by pthread cancellation-aware wrappers and unwind/cancel machinery.
- **Risks:** Marker boundaries and cancellation check must remain exact for async-cancel safety.
- **Study notes:** Review with NPTL cancellation design and assembly unwind info expectations.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/syscalls.list`
- **Purpose:** Declarative syscall-wrapper generation input.
- **Important symbols/config:** Defines `cacheflush` wrapper mapping: strong `_flush_cache`, weak `cacheflush`.
- **Dependencies/integration:** Feeds glibc syscall generation for ARC misc routines.
- **Risks:** Signature/alias mismatch propagates into ABI and version scripts.
- **Study notes:** Keep aligned with `Versions` and `Makefile` additions.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/sysdep.c`
- **Purpose:** Central errno-setting helper for syscall stubs.
- **Important symbols/config:** `__syscall_error(err_no)` sets `errno = -err_no` and returns `-1`; hidden in libc.
- **Dependencies/integration:** Called from many assembly stubs via `SYSCALL_ERROR_HANDLER`.
- **Risks:** Single choke-point makes correctness critical; sign handling must not change.
- **Study notes:** Good anchor for tracing syscall error ABI on ARC.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/sysdep.h`
- **Purpose:** ARC Linux syscall ABI macro layer (C + asm).
- **Important symbols/config:** Time64 syscall remaps, pseudo-stub macros (`PSEUDO*`), error handler glue, `ARC_TRAP_INSN`, inline `INTERNAL_SYSCALL*` register-load macros, `HAVE_CLONE3_WRAPPER`.
- **Dependencies/integration:** Fundamental dependency for nearly all ARC syscall wrappers and many generic sysdeps.
- **Risks:** Macro regressions can mass-break syscall behavior, errno semantics, or ABI calling conventions.
- **Study notes:** This is the key architecture contract file; audit alongside generated syscall numbers and kernel ABI docs.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/ucontext-macros.h`
- **Purpose:** Lightweight include hub for ARC ucontext assembly helpers.
- **Important symbols/config:** Includes `sysdep.h` and generated `ucontext_i.h`.
- **Dependencies/integration:** Shared by `getcontext.S`, `setcontext.S`, `swapcontext.S`.
- **Risks:** Generated header dependency means build-order issues can break assembly.
- **Study notes:** Validate that `ucontext_i.h` generation is wired in `Makefile`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/ucontext_i.sym`
- **Purpose:** Symbol/offset specification for generating `ucontext_i.h`.
- **Important symbols/config:** Exposes `SIG_BLOCK`, `SIG_SETMASK`, `_NSIG8`, and `offsetof(ucontext_t, ...)` constants used in assembly.
- **Dependencies/integration:** Processed by glibc build’s `gen-as-const` pipeline.
- **Risks:** Layout changes in `ucontext_t` require regenerated constants; stale values are dangerous.
- **Study notes:** Core bridge between C struct layouts and hand-written assembly.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/vfork.S`
- **Purpose:** ARC `vfork` implementation via `clone`.
- **Important symbols/config:** Uses `CLONE_VM|CLONE_VFORK|SIGCHLD`, passes current `sp` as child stack, syscall through `__NR_clone`.
- **Dependencies/integration:** Relies on clone-backwards kernel ABI and shared `__syscall_error`.
- **Risks:** `vfork` semantics are sensitive; any flag/order mismatch can deadlock or corrupt parent state.
- **Study notes:** Compare behavior with generic Linux `vfork` wrappers and ARC `clone.S` conventions.

