# Research: sources/base-system/glibc/csu/sem_t-align.sym

Source group: `group-002268-f0930b85dc37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/csu/Makefile`
- Purpose: Builds and installs csu startup objects (`crt1` family, `crti/crtn`, profiling/static-PIE variants) that bridge kernel entry to libc/program init.
- Important symbols/configuration: `routines`, `extra-objs`, `install-lib`, `omit-deps`, `crtstuff`; feature gates `build-shared`, `enable-static-pie`, `multidir`; stack protector controls via `elide-stack-protector`, `extra-no-ssp`, `ssp-safe.os`.
- Dependencies: Pulls global build logic from `../Makeconfig` and `../Rules`; generates `abi-tag.h` from top-level `abi-tags`; uses linker/CC toolchain for relocatable links.
- Integration role: Produces startfiles consumed by linker defaults; ensures ABI note and init/fini scaffolding are present in produced executables and multilib layouts.
- Risks: Startup objects are highly order-sensitive; mis-set flags (SSP, PIE/shared toggles) can break early startup or security properties; `abi-tag.h` generation hard-fails if config does not match.
- Study notes: Track which object variants map to dynamic/static/static-PIE/profiling links; understand why `static-reloc` is linked even as a dummy for flag propagation.

## `sources/base-system/glibc/csu/Versions`
- Purpose: Declares symbol versioning for csu-exported libc entry/helper symbols.
- Important symbols/configuration: `__libc_init_first`, `__libc_start_main` in `GLIBC_2.0`; `gnu_get_libc_release/version` in `GLIBC_2.1`; re-versioned `__libc_start_main` in `GLIBC_2.34`; private `errno` in `GLIBC_PRIVATE`.
- Dependencies: Consumed by glibc version-script machinery.
- Integration role: Preserves ABI compatibility across old/new binaries and encodes newer startup contract dependency.
- Risks: Wrong version mapping can cause runtime symbol resolution failures or unintended compatibility breaks.
- Study notes: Correlate with `libc-start.c` alias/compat macros for `__libc_start_main`.

## `sources/base-system/glibc/csu/abi-note.c`
- Purpose: Emits ELF `.note.ABI-tag` indicating OS ABI baseline required by binaries linked with this libc.
- Important symbols/configuration: Static `__abi_tag` with `ElfW(Nhdr)`, vendor `"GNU"`, note type `1`, payload `{ __ABI_TAG_OS, __ABI_TAG_VERSION }`.
- Dependencies: `<link.h>`, `<config.h>`, generated `<abi-tag.h>`.
- Integration role: Linked into startfiles (`crt1` variants) so executables carry ABI note/PT_NOTE metadata.
- Risks: Incorrect generated ABI tag can misrepresent minimum OS ABI expectations.
- Study notes: Follow Makefile rule for `abi-tag.h` generation from `abi-tags`.

## `sources/base-system/glibc/csu/check_fds.c`
- Purpose: Security hardening for secure execution: verifies stdin/stdout/stderr are valid and safely bound.
- Important symbols/configuration: `__libc_check_standard_fds`, helper `check_one_fd`; uses `__fcntl64_nocancel`, `__open_nocancel`, `__fstat64_time64`; checks device major/minor for `/dev/null` or `/dev/full`; `ABORT_INSTRUCTION` infinite trap path.
- Dependencies: errno/fcntl/stat/sysmacros, `device-nrs.h`, `not-cancel.h`, `abort-instr.h`.
- Integration role: Called from static startup path (`libc-start.c`) when `__libc_enable_secure` is set (SUID-like contexts).
- Risks: Assumes fd ordering and device availability; failure path is intentional hard abort loop with no diagnostic.
- Study notes: Note unusual mode mapping (stdin checked via writable fallback to `/dev/full`) and strict anti-symlink stance via `O_NOFOLLOW`.

## `sources/base-system/glibc/csu/dso_handle.c`
- Purpose: Provides `__dso_handle` without relying on GCC `crtbegin`.
- Important symbols/configuration: Hidden `const void *const __dso_handle = &__dso_handle`.
- Dependencies: None beyond compiler attributes.
- Integration role: Used by C++/`__cxa_atexit` style destructor registration ownership.
- Risks: Visibility/name mismatch would impact destructor scoping.
- Study notes: Minimal but essential for glibc-owned crt path.

## `sources/base-system/glibc/csu/errno-loc.c`
- Purpose: Implements `__errno_location` returning address of thread-local/canonical `errno`.
- Important symbols/configuration: `int *__errno_location(void) { return &errno; }`, `libc_hidden_def`.
- Dependencies: `<errno.h>`, `<tls.h>`.
- Integration role: Core libc accessor used by code expecting function-based errno lookup.
- Risks: ABI-critical symbol; must match TLS model in `errno.c`.
- Study notes: Hidden def supports internal direct binding optimization.

## `sources/base-system/glibc/csu/errno.c`
- Purpose: Defines canonical `errno` storage, with rtld-private alternative.
- Important symbols/configuration: `RTLD_PRIVATE_ERRNO` switch; either hidden `rtld_errno` or `__thread int errno` plus hidden alias `__libc_errno`.
- Dependencies: `<errno.h>`, `<tls.h>`, `<dl-sysdep.h>`.
- Integration role: Supplies errno backing storage for libc and loader-specific builds.
- Risks: TLS/alias misconfiguration can desynchronize errno between loader/libc code paths.
- Study notes: Understand separate loader build mode versus normal libc build.

## `sources/base-system/glibc/csu/gmon-start.c`
- Purpose: Startup hook for gprof-style profiling (`gcrt1` path).
- Important symbols/configuration: `__gmon_start__`, one-time `called` guard, `__monstartup`, `atexit(_mcleanup)`; optional `.preinit_array` pointer when `!ELF_INITFINI`.
- Dependencies: `<sys/gmon.h>`, `<elf-initfini.h>`, linker symbols `__executable_start`, `etext`.
- Integration role: Linked into profiling startfiles (`g*crt1`) by Makefile rules.
- Risks: Multiple invocations across DSOs handled via static guard; incorrect section placement would miss startup call.
- Study notes: Two invocation strategies: crti special call vs preinit-array entry.

## `sources/base-system/glibc/csu/init-first.c`
- Purpose: Earliest libc-side initialization to capture argv/env and do misc init.
- Important symbols/configuration: `__libc_init_first`, shared-mode constructor `_init_first`, globals `__libc_argc/__libc_argv`, `__environ`, optional `_dl_non_dynamic_init`, `__init_misc`.
- Dependencies: libc internals, ldsodefs, FPU control headers.
- Integration role: Used in startup flow before normal program init arrays; static builds invoke explicit non-dynamic loader init.
- Risks: File must not leak into `ld.so`; sentinel `_dl_start` definition intentionally aborts to force link-time failure if mislinked.
- Study notes: Shared vs static behavior is split by `#ifdef SHARED`.

## `sources/base-system/glibc/csu/init.c`
- Purpose: Defines vestigial `_IO_stdin_used` marker symbol for historical libio checks.
- Important symbols/configuration: `const int _IO_stdin_used = 0x20001`.
- Dependencies: None.
- Integration role: Compatibility symbol in executable/startup link.
- Risks: Removing/changing may break old compatibility assumptions.
- Study notes: Value retained for caution, not active logic.

## `sources/base-system/glibc/csu/libc-start.c`
- Purpose: Central startup routine (`__libc_start_main` impl): sets process runtime state, runs constructors, and transfers control to `main`.
- Important symbols/configuration: `LIBC_START_MAIN` macro framework; static path setup (`__environ`, auxv parse, tunables, static PIE relocation, IFUNC IREL, TLS, guards, pthread minimal init); init/fini dispatch (`call_init`, `call_fini`); versioned aliases (`GLIBC_2.0` compat + `GLIBC_2.34` current).
- Dependencies: heavy libc/ld internals (`ldsodefs`, `dl-*`, `tls`, `libc-early-init`, `shlib-compat`, `libc_start_call_main.h`).
- Integration role: ABI entrypoint consumed by compiler/linker crt flow; orchestrates both dynamic and static executable startup sequences.
- Risks: Extremely sensitive ordering (relocation/TLS/canary/ifunc); symbol version mistakes break binary compatibility; security checks differ shared vs static.
- Study notes: Read with `Versions` and Makefile together; static and shared code paths differ significantly.

## `sources/base-system/glibc/csu/libc-tls.c`
- Purpose: Initializes TLS runtime structures for statically linked executables.
- Important symbols/configuration: global TLS state (`_dl_static_dtv`, `_dl_tls_*` vars), `init_slotinfo`, `__libc_setup_tls`; scans PT_TLS in program headers, computes offsets/surplus, allocates aligned TLS block, installs DTV, initializes TP and TLS image.
- Dependencies: loader internals (`ldsodefs`, `dl-tls.h`, `dl-extra_tls.h`, `dl-call_tls_init_tp.h`), pthread internals, ELF helpers.
- Integration role: Early static startup prerequisite before TLS-dependent code and guards.
- Risks: Allocation/alignment or dtv metadata bugs are fatal early-process failures; file enforces static-only with `#error` on shared builds.
- Study notes: Mirrors dynamic loader TLS logic in a static-exec context.

## `sources/base-system/glibc/csu/rtld-sizes.sym`
- Purpose: Exposes structure size/alignment constants for generated assembly constants headers.
- Important symbols/configuration: `R_DEBUG_SIZE`, `R_DEBUG_EXTENDED_SIZE`, `R_DEBUG_EXTENDED_ALIGN`.
- Dependencies: `<link.h>`.
- Integration role: Consumed by `gen-as-const-headers` pipeline (configured in Makefile).
- Risks: ABI/layout drift in `struct r_debug*` impacts debugger/loader interface assumptions.
- Study notes: Treat as build-time metadata source, not runtime logic.

## `sources/base-system/glibc/csu/sem_t-align.sym`
- Purpose: Exposes alignment constant for `sem_t`.
- Important symbols/configuration: `SEM_T_ALIGN`.
- Dependencies: `<semaphore.h>`.
- Integration role: Generated constants for low-level code needing exact semaphore alignment.
- Risks: Wrong alignment constant can cause ABI/runtime breakage on strict architectures.
- Study notes: Another build-time as-const input.

## `sources/base-system/glibc/csu/start.c`
- Purpose: Minimal generic startup object content shared with arch-specific entry implementations.
- Important symbols/configuration: defines `__data_start` and weak alias `data_start`.
- Dependencies: `weak_alias` macro from glibc headers/toolchain context.
- Integration role: Contributes early data symbol expected by toolchains/runtime.
- Risks: Small file, but symbol presence/order can matter for legacy expectations.
- Study notes: Actual low-level `_start` is architecture-specific elsewhere.

## `sources/base-system/glibc/csu/static-reloc.c`
- Purpose: Provides `_dl_relocate_static_pie` stub for non-PIE static executables when static PIE support is enabled.
- Important symbols/configuration: `#if ENABLE_STATIC_PIE` guarded empty function body.
- Dependencies: `<ldsodefs.h>`.
- Integration role: Linked into startfiles so startup call sites always resolve, while behavior can be no-op for this configuration.
- Risks: Wrong conditional or missing symbol would break static startup links.
- Study notes: Makefile intentionally links this object broadly for build-flag consistency.

## `sources/base-system/glibc/csu/sysdep.c`
- Purpose: Placeholder for shared system-dependent helpers (currently empty).
- Important symbols/configuration: None defined.
- Dependencies: None.
- Integration role: Included in routine lists as an extension point.
- Risks: Easy to overlook if port needs csu-level sysdep hooks.
- Study notes: Presence indicates per-arch/per-OS override potential.

## `sources/base-system/glibc/csu/version.c`
- Purpose: Implements libc version/release query functions and standalone shared-object entry behavior.
- Important symbols/configuration: internal `__libc_release/__libc_version`, banner text, `__libc_print_version`, weak aliases `gnu_get_libc_release/version`, `__libc_main` prints banner then `_exit(0)`.
- Dependencies: generated/version macros (`RELEASE`, `VERSION`, `PKGVERSION`, `REPORT_BUGS_TO`), `<gnu/libc-version.h>`, `<libc-abis.h>`, low-level `__write`.
- Integration role: Provides user-visible version APIs and behavior when libc shared object is executed as a program.
- Risks: Banner composition depends on build macros; ABI APIs are stable and should not change signatures/semantics.
- Study notes: Cross-check exported symbols with `Versions` (`GLIBC_2.1`).

