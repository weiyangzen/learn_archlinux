# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/libc_malloc_debug.abilist

Source group: `group-003082-7cc0eef89545`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/Implies`
- Purpose: Declares that `arm/le` sysdeps inherits from `unix/sysv/linux/arm`.
- Important configuration: Single inheritance edge; this is part of glibc sysdeps resolution order.
- Dependencies: The generic Linux ARM sysdeps tree provides most implementation/version-script content.
- Integration role: Makes little-endian ARM reuse ARM Linux baseline while allowing `le/` overrides.
- Risks: Wrong or missing parent path would silently change symbol selection and ABI composition.
- Study notes: Compare with sibling `arm/be/Implies` and parent directory to isolate LE-specific deltas.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/ld.abilist`
- Purpose: Versioned exported ABI for the runtime dynamic loader (`ld-linux`) on ARM LE.
- Important symbols: `__tls_get_addr`, `_r_debug`, `__stack_chk_guard`, `__libc_stack_end`, and rseq globals (`__rseq_flags`, `__rseq_offset`, `__rseq_size`).
- Dependencies: Dynamic linker internals, TLS runtime, debugger rendezvous, kernel rseq support.
- Integration role: Enforces stable loader-visible symbols used by debuggers, startup code, and TLS callers.
- Risks: Data symbol size/layout drift (notably 32-bit-sized entries) can break tooling and startup assumptions.
- Study notes: Track rseq-related entries (`GLIBC_2.35`) and confirm cross-arch consistency of loader exports.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/libBrokenLocale.abilist`
- Purpose: ABI list for legacy `libBrokenLocale`.
- Important symbols: Only `__ctype_get_mb_cur_max`.
- Dependencies: Locale/ctype internals in libc.
- Integration role: Compatibility shim for old binaries expecting this DSO.
- Risks: Extremely thin API surface; accidental removal breaks legacy runtime linking.
- Study notes: Verify whether distro packaging still ships this library or maps it via compatibility packages.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/libanl.abilist`
- Purpose: ABI compatibility surface for `libanl` (async name lookup library).
- Important symbols: `__libanl_version_placeholder` only.
- Dependencies: libc now carries functional symbols; this keeps historical SONAME/version node compatibility.
- Integration role: Prevents link/runtime failures for binaries with `-lanl`.
- Risks: Placeholder-only DSOs can confuse audits that expect functional symbols in the old library.
- Study notes: Correlate with `libc.abilist` where `getaddrinfo_a`/`gai_*` symbols are exported.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/libc.abilist`
- Purpose: Canonical exported ABI contract for `libc.so` on Linux ARM little-endian.
- Important symbols/configuration:
- Broad symbol-version timeline from `GLIBC_2.4` through `GLIBC_2.44`.
- ARM/EABI-specific symbols (for example `__aeabi_*`, `__gnu_Unwind_Find_exidx`).
- Large `GLIBC_2.34` wave shows consolidation of former `libpthread`/`libdl`/`librt` interfaces into libc.
- Time64 transition symbols (`__*_time64`) and modern interfaces (rseq-adjacent, C23 `__isoc23_*`, sized free APIs, new syscall wrappers).
- Dependencies: Linux syscall surface, dynamic loader behavior, threading/NPTL internals, NSS/resolver/RPC stacks, ARM ABI rules.
- Integration role: Primary ABI gate for distro compatibility testing and symbol-version enforcement.
- Risks:
- Any symbol removal, version-node move, or data size change is ABI-breaking.
- 32-bit data object sizes (`0x4`) reflect ARM ABI and are sensitive to struct/layout churn.
- Massive surface increases merge/conflict risk during backports.
- Study notes:
- Diff against non-`le` ARM and non-ARM abilists to isolate architecture-only exports.
- Track additions by GLIBC version to map kernel/toolchain prerequisites.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/libc_malloc_debug.abilist`
- Purpose: ABI list for malloc debug support library.
- Important symbols: Legacy hooks (`__malloc_hook`, `__free_hook`, etc.), tracing/checking APIs (`mtrace`, `mcheck`, `mprobe`), allocator APIs, and newer `free_sized`/`free_aligned_sized`.
- Dependencies: glibc malloc internals and debug instrumentation paths.
- Integration role: Preserves compatibility for legacy debugging workflows and binaries expecting this debug DSO.
- Risks: Hook-based interfaces are legacy/deprecated territory; behavior can diverge from modern allocator internals.
- Study notes: Validate which symbols are compatibility-only versus actively supported debugging paths.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/libdl.abilist`
- Purpose: Compatibility ABI list for `libdl`.
- Important symbols: `__libdl_version_placeholder` only.
- Dependencies: Actual `dlopen`/`dlsym` family lives in libc symbol map for modern glibc.
- Integration role: Keeps `-ldl` linked binaries loadable without exporting the full legacy surface from a separate implementation.
- Risks: Misinterpreting placeholder-only library as functional implementation source.
- Study notes: Cross-check `libc.abilist` entries for full `dl*` API versions.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/libm.abilist`
- Purpose: Versioned ABI for math library on ARM LE.
- Important symbols/configuration:
- Core C/POSIX math API at `GLIBC_2.4`.
- Finite-check wrapper family (`__*_finite`) and IEEE/TS18661 expansions (`f32/f64/f32x`, `totalorder*`, payload APIs).
- Newer C2x/C23 math additions (for example `exp10m1*`, `logp1*`, `sinpi*`, `pown*`, `powr*`, `rootn*`, `rsqrt*`) and recent updates up to `GLIBC_2.44`.
- Dependencies: libm implementation kernels, floating-point environment (`fenv`), ARM FP ABI conventions.
- Integration role: Stable entry-point/version contract for toolchains and numerics-heavy applications.
- Risks: Float-ABI or symbol-alias mistakes can create subtle runtime incompatibilities; versioned symbol overlap is high-risk.
- Study notes: Compare with ARM hard/soft-float variants and verify which additions are wrappers vs new implementations.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/libnsl.abilist`
- Purpose: ABI for legacy NIS/YP and related RPC/XDR interfaces.
- Important symbols: Large `nis_*`, `yp_*`, and `xdr_*` families plus helper internals (`__nis*`, `__yp_check`).
- Dependencies: RPC/XDR stack, network naming subsystems, historical NIS infrastructure.
- Integration role: Legacy compatibility for applications using NIS/YP APIs.
- Risks: Obsolete/insecure protocol surface; runtime availability often depends on distro split packages and policy.
- Study notes: Treat as compatibility surface; modern identity stacks typically bypass these APIs.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/libpthread.abilist`
- Purpose: Compatibility symbol-version anchors for historical `libpthread.so`.
- Important symbols: Multiple `__libpthread_version_placeholder` entries across version nodes (`2.4`..`2.31`).
- Dependencies: Real pthread functionality exported from libc in modern glibc.
- Integration role: Preserves loader/version-node expectations for old binaries linked against separate libpthread.
- Risks: Tooling may incorrectly assume pthread symbols should still originate from this DSO.
- Study notes: Tie this to libc’s `GLIBC_2.34` consolidation of thread APIs.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/libresolv.abilist`
- Purpose: ABI list for DNS resolver and packet-format helper APIs.
- Important symbols: `res_*`, `ns_*`, low-level parser/formatter helpers, and exported lookup tables (`__p_class_syms`, `__p_type_syms`, `_res_opcodes`).
- Dependencies: libc networking and resolver internals, DNS wire-format parsing routines.
- Integration role: Supports legacy and specialized resolver consumers outside high-level `getaddrinfo`.
- Risks: Global-state and low-level parser APIs can be misuse-prone; compatibility surface is broad for an old subsystem.
- Study notes: Compare with libc exports for duplicated resolver namespaces after library consolidation.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/librt.abilist`
- Purpose: Compatibility ABI map for historical realtime library.
- Important symbols: Placeholder-only (`__librt_version_placeholder`) for `GLIBC_2.4` and `GLIBC_2.7`.
- Dependencies: Realtime functions (`mq_*`, timers, etc.) are now exported from libc.
- Integration role: Keeps old `-lrt` link/runtime expectations valid.
- Risks: Assumptions about separate librt implementation can break static analysis/tooling scripts.
- Study notes: Confirm realtime symbol ownership in `libc.abilist` for current runtime behavior.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/libthread_db.abilist`
- Purpose: ABI for thread debugging helper library used by debuggers.
- Important symbols: `td_ta_*` process-agent APIs and `td_thr_*` per-thread inspection/control APIs (register/TLS/event interfaces).
- Dependencies: Tight coupling to NPTL thread internals and debugger proc-service interactions.
- Integration role: Enables GDB-like tools to enumerate/inspect/control user threads in glibc processes.
- Risks: Version skew between `libthread_db` and target libc can degrade or break thread debugging.
- Study notes: Validate against target glibc build when debugging ARM systems to avoid symbol/protocol mismatch.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/le/libutil.abilist`
- Purpose: Compatibility ABI surface for legacy `libutil`.
- Important symbols: `__libutil_version_placeholder` only.
- Dependencies: Functional interfaces (for example `openpty`/`forkpty` families) are in libc symbol map.
- Integration role: Maintains historical SONAME/version-node compatibility for old link targets.
- Risks: Placeholder DSOs hide where real implementation lives, which can mislead dependency audits.
- Study notes: Confirm util-family symbol versions directly in `libc.abilist` during ABI tracing.

