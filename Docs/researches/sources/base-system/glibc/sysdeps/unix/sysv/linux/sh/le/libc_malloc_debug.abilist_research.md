# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/libc_malloc_debug.abilist

Source group: `group-003182-13d87fcf36e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/ld.abilist`
- **Purpose:** ABI contract for SH little-endian dynamic loader (`ld.so`) exports.
- **Important symbols/config:** Core loader/runtime symbols: `_r_debug`, `__tls_get_addr`, `__libc_stack_end`, `__stack_chk_guard`, rseq globals (`__rseq_{size,offset,flags}`), and version placeholder (`__rtld_version_placeholder`).
- **Dependencies/integration:** Consumed by runtime linker, debuggers, TLS setup, stack protector runtime, and kernel rseq support paths.
- **Risks:** Any symbol size/version/type drift can break startup, debugging, TLS, or hardening behavior.
- **Study notes:** Small file but high criticality; verify exact data sizes (`D 0x4`, etc.) for ABI stability.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/libBrokenLocale.abilist`
- **Purpose:** ABI list for legacy `libBrokenLocale`.
- **Important symbols/config:** Only `__ctype_get_mb_cur_max` exported.
- **Dependencies/integration:** Locale/ctype compatibility shim; mostly legacy consumers.
- **Risks:** Minimal surface, but removing/changing symbol breaks old binaries.
- **Study notes:** Indicates this library is effectively a compatibility wrapper.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/libanl.abilist`
- **Purpose:** ABI for async name lookup library (`libanl`).
- **Important symbols/config:** Only `__libanl_version_placeholder`.
- **Dependencies/integration:** Post-libpthread/libdl merge behavior: compatibility SONAME kept, real APIs resolved elsewhere.
- **Risks:** Placeholder must remain versioned correctly for dynamic linking compatibility.
- **Study notes:** Strong sign this target uses compatibility-only `libanl` ABI.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/libc.abilist`
- **Purpose:** Master ABI surface of `libc.so` for SH LE Linux; extremely broad and versioned from very old GLIBC up through recent releases.
- **Important symbols/config:**  
  - Core POSIX/C runtime (`open/read/write`, `malloc/free`, stdio, locale, time, pthread APIs now in libc).  
  - Loader/dlopen APIs (`dlopen/dlsym/...`) and resolver APIs (`res_*`, `ns_*`) also present under newer versions.  
  - Fortify/check symbols (`__*_chk`), time64 transition symbols (`__*64` in GLIBC_2.34), modern additions (`close_range`, `pidfd_*`, C23 `__isoc23_*`, sized free APIs in GLIBC_2.43).  
  - Symbol-version coexistence shows backward ABI continuity (`GLIBC_2.2` base plus many later version nodes).
- **Dependencies/integration:** Central integration point for kernel syscalls, NSS, locale, threading, dynamic loading, resolver, math wrappers, and toolchain unwind symbols.
- **Risks:**  
  - ABI drift (symbol moved/removed/retyped) is catastrophic for binary compatibility.  
  - Version-node mistakes can silently regress old/new binary loading.  
  - Data symbol size mismatches (`D 0x...`) are especially risky across arch/endianness.
- **Study notes:** This file is the key compatibility ledger; changes should be reviewed with symbol version scripts, ABI diff tooling, and cross-release test binaries.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/libc_malloc_debug.abilist`
- **Purpose:** ABI list for malloc debug support library.
- **Important symbols/config:** Classic hooks (`__malloc_hook`, `__free_hook`, etc.), tracing/checking (`mtrace`, `mcheck`, `mprobe`), allocator APIs, plus newer `mallinfo2`, `free_sized`, `free_aligned_sized`.
- **Dependencies/integration:** Tied to libc allocator internals and debug/profiling workflows.
- **Risks:** Hook-era APIs are legacy and fragile; divergence from libc allocator behavior can break diagnostics or apps relying on old hooks.
- **Study notes:** Useful to track allocator API evolution and deprecation pressure.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/libdl.abilist`
- **Purpose:** Compatibility ABI for `libdl`.
- **Important symbols/config:** Only version-placeholder exports across multiple GLIBC versions.
- **Dependencies/integration:** Reflects merged `libdl` functionality into libc while retaining link compatibility.
- **Risks:** Placeholder/version node removal would break binaries linked with `-ldl`.
- **Study notes:** No functional surface here; compatibility artifact.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/libm.abilist`
- **Purpose:** ABI contract for `libm` math functions on SH LE.
- **Important symbols/config:**  
  - Traditional libm and complex math APIs (`sin/cos/log/exp/...`, `c*` complex funcs).  
  - Finite/internal variants (`__*_finite`), floating env APIs, and many new TS/C23-style additions (`fmaximum*`, `powr`, `rootn`, `rsqrt`, `compoundn`, `*pi` functions).  
  - Multi-format families (`f32`, `f32x`, `f64`) and ongoing versioned replacements.
- **Dependencies/integration:** Consumed by compilers, numerics libraries, scientific apps; tightly coupled to libm implementation choices and IEEE behavior.
- **Risks:** Numerical ABI/API expansion is large; wrong symbol versioning can redirect calls to incompatible semantics/perf paths.
- **Study notes:** Good file for tracing standards adoption timeline and float-format namespace growth.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/libnsl.abilist`
- **Purpose:** ABI for legacy NIS/YP and NIS+ APIs.
- **Important symbols/config:** `yp_*`, `nis_*`, and related XDR serializers (`xdr_yp*`, `xdr_obj_p`, etc.).
- **Dependencies/integration:** RPC/XDR stack and legacy network naming services.
- **Risks:** Old protocols and low modern usage increase bit-rot risk; ABI must remain for legacy enterprise workloads.
- **Study notes:** Primarily compatibility-heavy surface; security posture should be reviewed where enabled.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/libpthread.abilist`
- **Purpose:** Compatibility ABI for `libpthread`.
- **Important symbols/config:** Only `__libpthread_version_placeholder` across many version nodes.
- **Dependencies/integration:** Indicates pthread API has moved into libc (post-2.34 model) but SONAME compatibility remains.
- **Risks:** Incorrect placeholder/version nodes break existing dynamically linked binaries expecting `libpthread.so.0`.
- **Study notes:** Architectural marker of glibc library consolidation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/libresolv.abilist`
- **Purpose:** ABI surface for resolver-specific helpers (DNS packet parsing/printing, resolver hooks).
- **Important symbols/config:** `__res_*`, `ns_*`, `inet_net_*`, parser/formatter utilities, and some resolver state tables (`_res_opcodes`, `__p_*_syms`).
- **Dependencies/integration:** Works with libc resolver paths and DNS toolchains; used by networking utilities and diagnostics.
- **Risks:** Resolver internals are sensitive to protocol/parser correctness; ABI shifts can break tooling that uses non-public-ish helpers.
- **Study notes:** Smaller than libc resolver exports; focuses on specialized DNS support functions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/librt.abilist`
- **Purpose:** Compatibility ABI for `librt`.
- **Important symbols/config:** Only `__librt_version_placeholder` entries.
- **Dependencies/integration:** Real-time APIs are now provided via libc; `librt` retained for link compatibility.
- **Risks:** Placeholder/version compatibility is the only critical concern.
- **Study notes:** Another consolidation artifact (like `libdl`/`libpthread`).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/libthread_db.abilist`
- **Purpose:** ABI for thread debugging library used by debuggers (`libthread_db`).
- **Important symbols/config:** `td_*` interfaces for thread agent attach, iteration, register access, TLS address/base introspection.
- **Dependencies/integration:** Tight coupling with debugger (e.g., GDB) and NPTL/libpthread internals.
- **Risks:** Mismatch between `libthread_db` and runtime threading internals can break thread debugging features.
- **Study notes:** High integration sensitivity despite moderate symbol count.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/le/libutil.abilist`
- **Purpose:** Compatibility ABI for `libutil`.
- **Important symbols/config:** Only `__libutil_version_placeholder`.
- **Dependencies/integration:** Indicates former libutil APIs are provided elsewhere (primarily libc), while SONAME compatibility is preserved.
- **Risks:** Version placeholder must remain stable for old link targets.
- **Study notes:** Pure compatibility stub in this arch profile.

