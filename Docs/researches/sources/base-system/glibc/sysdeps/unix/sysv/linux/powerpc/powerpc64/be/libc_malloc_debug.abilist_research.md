# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/libc_malloc_debug.abilist

Source group: `group-003155-0edd564cc760`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/ld.abilist`
- **Purpose:** ABI baseline for the dynamic loader (`ld.so`) on ppc64 big-endian Linux; records exported loader/runtime-linker symbols by GLIBC version.
- **Important symbols/config:** TLS resolver symbols (`__tls_get_addr`, `__tls_get_addr_opt`), loader state/data (`_r_debug`, `__libc_stack_end`), hwcap parsers (`__parse_hwcap_*`), restartable sequences metadata (`__rseq_*`), and version placeholder.
- **Dependencies:** ELF runtime linker internals, thread-local storage model, kernel-provided auxv/hwcap data, rseq ABI.
- **Integration role:** Enforces stable loader ABI used by debuggers/profilers and startup/runtime relocation paths.
- **Risks:** Any symbol removal/size change (notably `D` objects with fixed sizes) can break debugger attachment, TLS relocation, or startup on this arch.
- **Study notes:** `F` = function symbol, `D` = data symbol with size; compare with other arch `ld.abilist` for ppc64-specific deltas.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/libBrokenLocale.abilist`
- **Purpose:** ABI list for `libBrokenLocale` compatibility library.
- **Important symbols/config:** Only `__ctype_get_mb_cur_max` exported (GLIBC_2.3).
- **Dependencies:** Locale/ctype internals in libc.
- **Integration role:** Minimal legacy shim for old locale behavior expectations.
- **Risks:** Small surface, but removing this single symbol would break legacy binaries still linking `libBrokenLocale`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/libanl.abilist`
- **Purpose:** ABI compatibility marker for `libanl` (asynchronous name lookup library).
- **Important symbols/config:** Only `__libanl_version_placeholder`.
- **Dependencies:** Primarily libc symbol-versioning framework.
- **Integration role:** Keeps SONAME/version compatibility even when functionality is consolidated elsewhere.
- **Risks:** Placeholder version mismatch can break dynamic linking for old binaries expecting `libanl`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/libc.abilist`
- **Purpose:** Master ABI contract for libc on ppc64 BE; extremely broad symbol/version ledger from GLIBC_2.3 through newer revisions.
- **Important symbols/config:** Core process/syscall wrappers, stdio (`_IO_*`), pthread APIs (including post-2.34 merged exports), resolver, RPC/NIS, math-adjacent helpers, fortified `__*_chk`, C23 `__isoc23_*`, and recent additions (`openat2`, `pidfd_*`, `stdc_* bit ops`, sized deallocation).
- **Dependencies:** Linux kernel syscall surface, rtld symbol versioning, NPTL threading, NSS/resolver subsystems, locale/stdio internals.
- **Integration role:** Primary ABI stability anchor for nearly all user-space binaries; drives symbol-version resolution at runtime.
- **Risks:** Highest ABI risk file: wrong version tags, duplicate/moved symbols across merged libraries, and data symbol size drift can cause hard runtime failures.
- **Study notes:** Group by version epochs: legacy GLIBC_2.3 base, hardening waves (`__*_chk`), pthread/libdl/librt merge period (2.34), and modern syscall/C23 waves (2.38+).

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/libc_malloc_debug.abilist`
- **Purpose:** ABI baseline for malloc debug/compat surface.
- **Important symbols/config:** Classic hooks (`__malloc_hook`, `__free_hook`, etc.), allocator APIs (`malloc`, `mallopt`, `mcheck`), state helpers, and newer `mallinfo2`/`free_sized` family.
- **Dependencies:** ptmalloc internals and debug instrumentation interfaces.
- **Integration role:** Supports legacy debugging/profiling workflows and binaries expecting historical malloc hook symbols.
- **Risks:** Hook symbols are legacy-sensitive; accidental removal or semantic drift can break tooling even if normal allocation still works.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/libdl.abilist`
- **Purpose:** ABI compatibility list for `libdl`.
- **Important symbols/config:** Only `__libdl_version_placeholder` across multiple versions.
- **Dependencies:** libc/rtld versioning machinery.
- **Integration role:** Maintains backward compatibility after `libdl` functionality migration/merging.
- **Risks:** Missing placeholder versions can break old dynamically linked applications.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/libm.abilist`
- **Purpose:** ABI ledger for libm math exports on ppc64 BE.
- **Important symbols/config:** Huge coverage: classic libm, finite variants, complex math, IEEE/fenv controls, TS 18661 `_f32/_f64/_f32x`, C23-like additions, and newer specialized functions (`powr`, `rootn`, `rsqrt`, `exp10m1`, etc.).
- **Dependencies:** floating-point ABI, libm implementation variants, long-double/nldbl compatibility layers.
- **Integration role:** Guarantees stable math symbol/version mapping across compiler/runtime expectations and language standards evolution.
- **Risks:** High risk of subtle ABI regressions due to many type-family variants and long-double compatibility wrappers.
- **Study notes:** Track function families by type suffixes and GLIBC version waves; nldbl-prefixed symbols indicate compatibility shims worth separate verification.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/libnsl.abilist`
- **Purpose:** ABI list for legacy NIS/YP network information services library.
- **Important symbols/config:** `nis_*`, `yp_*`, `xdr_yp*`, and internal helper exports.
- **Dependencies:** RPC/XDR stack, name-service legacy protocols.
- **Integration role:** Preserves compatibility for older enterprise/Unix network directory integrations.
- **Risks:** Legacy protocol surface is large and less commonly tested; symbol drift can silently break aging infrastructure.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/libpthread.abilist`
- **Purpose:** Compatibility-only ABI list for `libpthread` SONAME.
- **Important symbols/config:** Version placeholders only (`__libpthread_version_placeholder`) across many GLIBC versions.
- **Dependencies:** libc symbol versioning after libpthread merge.
- **Integration role:** Ensures old binaries linked against standalone `libpthread` still resolve.
- **Risks:** Placeholder/version omissions can create link-time/runtime incompatibility despite functional pthread APIs existing in libc.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/libresolv.abilist`
- **Purpose:** ABI list for resolver/DNS helper library exports.
- **Important symbols/config:** low-level resolver/parsing helpers (`__res_*`, `ns_*`, base64/DNS name formatting, opcode/type tables as data symbols).
- **Dependencies:** DNS resolver internals, libc networking stack.
- **Integration role:** Supports apps and libraries that consume resolver internals beyond high-level `getaddrinfo`.
- **Risks:** Data symbol size/version mismatches (`__p_*_syms`, `_res_opcodes`) can break binary compatibility for tooling that inspects resolver tables.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/librt.abilist`
- **Purpose:** ABI compatibility list for `librt`.
- **Important symbols/config:** only `__librt_version_placeholder` across several versions.
- **Dependencies:** libc consolidation and symbol-version machinery.
- **Integration role:** Maintains runtime compatibility for binaries that still link `-lrt`.
- **Risks:** Version placeholder gaps can break older link expectations.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/libthread_db.abilist`
- **Purpose:** ABI contract for thread-debugger interface library (`libthread_db`).
- **Important symbols/config:** `td_*` APIs for thread agent lifecycle, register access, TLS lookup, event handling, thread iteration/mapping.
- **Dependencies:** NPTL internals, debugger integration (e.g., GDB), thread state metadata.
- **Integration role:** Critical bridge enabling external debuggers to inspect/control glibc threads.
- **Risks:** ABI drift can break debugger thread introspection without affecting normal program execution, making regressions easy to miss in standard tests.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/libutil.abilist`
- **Purpose:** ABI compatibility list for `libutil`.
- **Important symbols/config:** single `__libutil_version_placeholder`.
- **Dependencies:** libc symbol/version compatibility framework.
- **Integration role:** Preserves legacy linkage expectations for `libutil` after consolidation.
- **Risks:** Minimal surface, but placeholder/version removal causes immediate compatibility break for old binaries.

