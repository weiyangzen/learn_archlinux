# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/libc_malloc_debug.abilist

Source group: `group-003177-dcae7617718c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/Versions`
- **Purpose:** Symbol version script fragment for SH big-endian Linux SysV; binds selected SysV IPC APIs to `GLIBC_2.31`.
- **Important symbols/config:** `msgctl`, `semctl`, `shmctl` explicitly versioned under `libc { GLIBC_2.31 { ... } }`.
- **Dependencies/integration:** Works with glibc symbol-versioning machinery and must match entries in `libc.abilist`.
- **Risks/study notes:** Mismatch between `Versions` and ABI lists can cause versioned symbol regressions at link/load time.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/ld.abilist`
- **Purpose:** ABI contract for dynamic loader (`ld.so`) exported symbols on SH BE.
- **Important symbols/config:** Core loader/debug/TLS/rseq markers: `__libc_stack_end`, `_r_debug`, `__tls_get_addr`, `__rseq_{flags,offset,size}`, `__stack_chk_guard`.
- **Dependencies/integration:** Consumed by glibc ABI-check tooling; tied to rtld internals and debugger/runtime expectations.
- **Risks/study notes:** Data symbol size/type drift (`D 0x4`, `D 0x14`) is ABI-sensitive across toolchains/debuggers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/libBrokenLocale.abilist`
- **Purpose:** ABI list for `libBrokenLocale`.
- **Important symbols/config:** Only `__ctype_get_mb_cur_max` at `GLIBC_2.2`.
- **Dependencies/integration:** Minimal compatibility shim; depends on libc locale/ctype internals.
- **Risks/study notes:** Tiny surface area means any removal is high-impact for legacy binaries using this library.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/libanl.abilist`
- **Purpose:** ABI placeholder list for asynchronous name lookup library `libanl`.
- **Important symbols/config:** `__libanl_version_placeholder` at `GLIBC_2.2.3`.
- **Dependencies/integration:** Acts as version-node anchor even when functional surface is merged/reduced.
- **Risks/study notes:** Placeholder-only libs are easy to overlook; dropping them can still break ABI checks/old link targets.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/libc.abilist`
- **Purpose:** Primary exported ABI manifest for `libc.so` on SH BE, with symbol names, versions, type (`F`/`D`), and data sizes.
- **Important symbols/config:**  
  - Very broad baseline at `GLIBC_2.2` plus incremental nodes through `GLIBC_2.44`.  
  - `GCC_3.0` unwind/frame symbols included.  
  - Post-`GLIBC_2.34` consolidation exports many pthread/dl/rt symbols from libc.  
  - Time64/internal transition symbols (`__*64`, `__*_time64`) and newer APIs (`openat2`, `pidfd_*`, C23/bit utility symbols, etc.).
- **Dependencies/integration:** Central input to glibc ABI regression tests; must align with version scripts, architecture sysdeps, and shared-object split/merge policy.
- **Risks/study notes:** Highest ABI risk file. Any symbol add/remove/retype/resizing or wrong version node can break runtime compatibility for existing binaries.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/libc_malloc_debug.abilist`
- **Purpose:** ABI list for malloc debug interface library.
- **Important symbols/config:** Classic hooks (`__malloc_hook`, `__free_hook`, etc.), alloc APIs, mcheck/mtrace suite, and newer `mallinfo2`, `free_sized`, `free_aligned_sized`.
- **Dependencies/integration:** Couples to libc allocator internals and debug compatibility layer.
- **Risks/study notes:** Hook symbols are legacy-sensitive; allocator evolution can accidentally desync debug ABI from libc behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/libdl.abilist`
- **Purpose:** ABI placeholders for `libdl`.
- **Important symbols/config:** `__libdl_version_placeholder` across multiple version nodes (`2.0`, `2.1`, `2.3.3`, `2.3.4`).
- **Dependencies/integration:** Supports compatibility after `libdl` functionality migration into libc in newer glibc.
- **Risks/study notes:** Placeholder continuity is required for old binaries linked against historical `libdl` SONAME/version nodes.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/libm.abilist`
- **Purpose:** Full math-library ABI manifest for SH BE.
- **Important symbols/config:**  
  - Core libm/libcomplex/libfenv surface (`GLIBC_2.2` baseline).  
  - Finite/checking wrappers (`__*_finite`), IEEE helpers, and extensive `f32/f64/f32x` families.  
  - Newer math additions through `GLIBC_2.44` (e.g., `exp10m1`, `logp1`, `*_pi`, `pown/powr/rootn/rsqrt`, recent float variants).
- **Dependencies/integration:** Tied to compiler expectations for libm symbol versions and type-generic entry points.
- **Risks/study notes:** High churn and many near-duplicate names increase risk of missing/incorrect version tags, especially on less-common arch/endianness targets.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/libnsl.abilist`
- **Purpose:** ABI list for legacy NIS/YP and NIS+ networking services library APIs.
- **Important symbols/config:** `yp_*`, `nis_*`, and many `xdr_*` serialization helpers across `GLIBC_2.0`/`2.1`/`2.2`.
- **Dependencies/integration:** Depends on RPC/XDR stack and legacy name service mechanisms.
- **Risks/study notes:** Legacy subsystem with compatibility burden; low active use but high breakage impact for old enterprise environments.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/libpthread.abilist`
- **Purpose:** Placeholder ABI list for `libpthread`.
- **Important symbols/config:** Repeated `__libpthread_version_placeholder` across historical nodes (`GLIBC_2.2`…`2.31`).
- **Dependencies/integration:** Reflects modern glibc move of pthread APIs into libc while retaining link-time compatibility.
- **Risks/study notes:** Version-node preservation is critical; removing placeholders can break binaries expecting `libpthread`-scoped versions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/libresolv.abilist`
- **Purpose:** ABI manifest for resolver support library (DNS parsing/formatting helpers).
- **Important symbols/config:** Legacy resolver internals (`__p_*`, `__res_*`, `res_gethost*`) and modern `ns_*` parser helpers (`GLIBC_2.9` set).
- **Dependencies/integration:** Integrates with libc resolver stack and BIND-derived name service routines.
- **Risks/study notes:** Mixture of internal-style and public helpers; symbol stability matters for tooling and network stacks that call libresolv directly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/librt.abilist`
- **Purpose:** Placeholder ABI list for realtime library.
- **Important symbols/config:** `__librt_version_placeholder` for `GLIBC_2.1`, `2.2`, `2.3.4`, `2.4`, `2.7`.
- **Dependencies/integration:** Maintains compatibility after librt API consolidation into libc.
- **Risks/study notes:** Placeholder-only manifests still enforce ABI continuity for historical linkage patterns (`-lrt`).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/libthread_db.abilist`
- **Purpose:** ABI for thread debugging support library used by debuggers (`libthread_db`).
- **Important symbols/config:** `td_*` thread-agent APIs, register/state accessors, TLS helpers (`td_thr_tls_get_addr`, `td_thr_tlsbase`).
- **Dependencies/integration:** Coupled to NPTL internals and debugger integration (e.g., GDB thread inspection).
- **Risks/study notes:** Tight coupling with pthread internals makes ABI drift particularly risky for debugging/profiling tools.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/be/libutil.abilist`
- **Purpose:** Placeholder ABI list for `libutil`.
- **Important symbols/config:** Single `__libutil_version_placeholder` at `GLIBC_2.0`.
- **Dependencies/integration:** Compatibility anchor for historical `libutil` consumers after symbol migration.
- **Risks/study notes:** Even single-symbol placeholder files are ABI-significant and should be kept synchronized with global version policy.

