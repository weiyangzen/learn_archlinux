# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/libc_malloc_debug.abilist

Source group: `group-003080-7f4cfe533200`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/Implies`
- **Purpose:** Declares that `arm/be` inherits from `unix/sysv/linux/arm`.
- **Important config:** Single inheritance edge; no symbols here.
- **Dependencies:** Depends on parent ARM Linux sysdeps tree for actual implementations and ABI baselines.
- **Integration role:** Keeps big-endian ARM variant thin by reusing common ARM Linux definitions.
- **Risks:** Wrong parent path would silently pull incorrect defaults for this ABI slice.
- **Study notes:** Start from parent `.../linux/arm` files, then diff `be/` overrides.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/Versions`
- **Purpose:** Version-script fragment adding symbol versioning for this sub-arch.
- **Important symbols/config:** `GLIBC_2.31 { msgctl; semctl; shmctl; }`.
- **Dependencies:** Consumed by glibc symbol version scripts during link.
- **Integration role:** Pins these SysV IPC entry points to `GLIBC_2.31` for this target.
- **Risks:** Version-node mismatch versus `libc.abilist` causes ABI check failures.
- **Study notes:** Cross-check these three symbols against `libc.abilist` entries and generic ARM `Versions`.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/ld.abilist`
- **Purpose:** ABI contract for `ld-linux` exported dynamic linker symbols on ARM BE.
- **Important symbols/config:** `_r_debug`, `__tls_get_addr`, `__libc_stack_end`, stack canary guard, `__rseq_*` data (`GLIBC_2.35`), placeholder at `GLIBC_2.34`.
- **Dependencies:** Runtime linker internals, TLS/rseq support, debugger handshake.
- **Integration role:** Used by ABI tests to ensure loader-visible symbol set and data sizes stay stable.
- **Risks:** Data-size drift (`0x4`, `0x14`) or accidental symbol removal breaks tooling/debugger expectations.
- **Study notes:** Treat `__rseq_*` as newer ABI surface; verify against kernel/userspace rseq enablement changes.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/libBrokenLocale.abilist`
- **Purpose:** ABI list for legacy `libBrokenLocale`.
- **Important symbols/config:** Only `__ctype_get_mb_cur_max` at `GLIBC_2.4`.
- **Dependencies:** Locale/ctype internals.
- **Integration role:** Minimal compatibility DSO surface.
- **Risks:** Small surface but easy to regress if legacy library cleanup is over-aggressive.
- **Study notes:** Likely compatibility-only; validate whether this DSO is still built/installed in this repo snapshot.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/libanl.abilist`
- **Purpose:** ABI list for async name lookup library compatibility.
- **Important symbols/config:** `__libanl_version_placeholder` at `GLIBC_2.4`.
- **Dependencies:** `libanl` compatibility packaging.
- **Integration role:** Maintains SONAME/version-node continuity even with reduced symbol surface.
- **Risks:** Removing placeholder can break binaries that expect versioned `libanl`.
- **Study notes:** Check whether functional `getaddrinfo_a` APIs now resolve via libc with compat stubs.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/libc.abilist`
- **Purpose:** Primary ABI manifest for `libc.so` on Linux ARM big-endian.
- **Important symbols/config:**
  - Massive baseline at `GLIBC_2.4` including ARM EABI symbols (`__aeabi_*`) and classic libc/pthread/resolver/RPC surfaces.
  - Incremental version growth through newer nodes (up to `GLIBC_2.44` in this snapshot).
  - Notable epochs: `GLIBC_2.34` consolidation of many formerly separate libpthread/librt/libdl symbols into libc ABI; `*_time64` symbol family; C23/fortify additions (`__isoc23_*`, `strlcpy/strlcat` + chk); newer process/pidfd/spawn and stdc-bit helpers.
  - Data symbol sizes use 32-bit widths (`0x4`, etc.), critical for ARM ABI.
- **Dependencies:** Kernel syscall wrappers, NPTL, resolver, RPC/XDR, loader interfaces, ARM ABI helpers.
- **Integration role:** Canonical “what this target exports” file for ABI compliance tests/regression gating.
- **Risks:**
  - Any symbol add/remove/reversion-node error breaks ABI compatibility checks.
  - Data size/type drift is high impact on old binaries.
  - Backporting features without aligned versioning can create inconsistent ABI history.
- **Study notes:** Read by version-node clusters, not line-by-line; diff against `arm/le` and parent `arm` to isolate BE-specific deltas.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/libc_malloc_debug.abilist`
- **Purpose:** ABI surface for malloc debug/diagnostic library.
- **Important symbols/config:** Classic hooks (`__malloc_hook`, `__free_hook`, etc.), allocator APIs (`malloc`, `realloc`, `mallinfo2`), tracing/probing (`mtrace`, `mcheck`, `mprobe`), newer `free_sized`/`free_aligned_sized` at `GLIBC_2.43`.
- **Dependencies:** ptmalloc internals and debug instrumentation paths.
- **Integration role:** Preserves debugging/profiling ABI separate from core libc surface.
- **Risks:** Hook deprecation/cleanup can conflict with historical ABI commitments.
- **Study notes:** Track migration away from old hooks while keeping exported symbols for compatibility.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/libdl.abilist`
- **Purpose:** ABI list for `libdl` compatibility DSO.
- **Important symbols/config:** `__libdl_version_placeholder` only.
- **Dependencies:** Post-merge compat setup (functional `dl*` APIs are in libc ABI list here).
- **Integration role:** Keeps old link expectations satisfied.
- **Risks:** Removing placeholder or version node can break legacy dynamic-linker usage patterns.
- **Study notes:** Confirm packaging still ships compat `libdl.so` shim for this target.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/libm.abilist`
- **Purpose:** ABI manifest for `libm.so` on ARM BE.
- **Important symbols/config:**
  - Base math/cmath/fenv exports at `GLIBC_2.4`.
  - Later additions: finite variants, TS 18661 floatN/floatNx families (`f32`, `f32x`, `f64`), IEC 60559 helpers (`totalorder*`, `fmaximum*`, `fminimum*`, `roundeven*`, etc.), newer transcendentals (`*pi`, `exp10m1`, `logp1`, `rsqrt`, `pown`, `rootn`).
  - Data symbols like `_LIB_VERSION`, `signgam`/`__signgam`.
- **Dependencies:** libm implementation, compiler FP ABI expectations, libc symbol-versioning.
- **Integration role:** Ensures numerics ABI continuity across standards-driven expansions.
- **Risks:** Very broad surface; accidental alias/version mistakes are easy during math refactors.
- **Study notes:** Group by standard wave (C99, TS18661, C2x/IEC60559 extensions) for review.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/libnsl.abilist`
- **Purpose:** ABI list for NIS/YP/NIS+ networking services library.
- **Important symbols/config:** `nis_*`, `yp_*`, numerous `xdr_*` encoders/decoders, internal helpers (`__nis*`, `__yp_check`), all under `GLIBC_2.4`.
- **Dependencies:** RPC/XDR stack and legacy directory/name service protocols.
- **Integration role:** Maintains old enterprise/network auth naming APIs.
- **Risks:** Legacy protocol code is high-maintenance and security-sensitive; ABI frozen despite deprecation pressure.
- **Study notes:** Separate protocol families (`nis_` vs `yp_`) when auditing usage/removal feasibility.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/libpthread.abilist`
- **Purpose:** Compatibility ABI list for `libpthread`.
- **Important symbols/config:** Only `__libpthread_version_placeholder` across multiple version nodes (`2.4`, `2.11`, `2.12`, `2.18`, `2.28`, `2.30`, `2.31`).
- **Dependencies:** NPTL merge model where real pthread APIs are provided by libc ABI.
- **Integration role:** Preserves historical SONAME/version expectations for old binaries/linkers.
- **Risks:** Version-node omissions can break runtime loading for binaries linked against older pthread nodes.
- **Study notes:** Cross-check with `libc.abilist` for actual pthread symbol ownership.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/libresolv.abilist`
- **Purpose:** ABI surface for resolver library internals and DNS utilities.
- **Important symbols/config:** `res_*`, `ns_*`, parsing/printing helpers (`__p_*`), encoding helpers (`__b64_*`), opcode/type symbol tables with fixed sizes.
- **Dependencies:** DNS packet parser/formatter stack and resolver state machinery.
- **Integration role:** Supports both public and semi-internal resolver APIs used by legacy software.
- **Risks:** Internal-style symbols (`__*`) are still ABI commitments once exported.
- **Study notes:** Audit data symbols (`__p_type_syms`, `__p_class_syms`, `_res_opcodes`) for layout stability.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/librt.abilist`
- **Purpose:** Compatibility ABI list for realtime library.
- **Important symbols/config:** Placeholders at `GLIBC_2.4` and `GLIBC_2.7`.
- **Dependencies:** Post-merge compat (POSIX timer/mqueue/etc. now visible from libc ABI list).
- **Integration role:** Keeps old `-lrt` linked binaries loadable.
- **Risks:** Dropping placeholder/version node harms backward compatibility.
- **Study notes:** Validate that functional RT symbols in `libc.abilist` match expected historical exports.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/libthread_db.abilist`
- **Purpose:** ABI manifest for thread debugging support library (`libthread_db`).
- **Important symbols/config:** `td_*` APIs for thread agent attach, iteration, register access, TLS lookup, event control.
- **Dependencies:** Tight coupling with pthread/NPTL internals and debugger integration.
- **Integration role:** Enables GDB-like tools to inspect/manage pthread state in target processes.
- **Risks:** Interface is brittle across threading internal changes; symbol stability is mandatory for debuggers.
- **Study notes:** Track compatibility between `libthread_db` exports and pthread internal data model evolution.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/be/libutil.abilist`
- **Purpose:** Compatibility ABI list for `libutil`.
- **Important symbols/config:** `__libutil_version_placeholder` only.
- **Dependencies:** Compat packaging after symbol migration into libc.
- **Integration role:** Maintains legacy linkage expectations for `libutil.so`.
- **Risks:** Placeholder/version changes can break old binaries even if no functional symbols remain here.
- **Study notes:** Verify corresponding user-facing APIs (`openpty`, `forkpty`, etc.) are exported from `libc.abilist` for this target.

