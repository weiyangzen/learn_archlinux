# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/libc_malloc_debug.abilist

Source group: `group-003110-c9a6e91ef95f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/Implies`
- **Purpose:** Declares sysdeps inheritance for the MicroBlaze big-endian Linux variant.
- **Important config:** Single entry `unix/sysv/linux/microblaze` means `be` reuses generic MicroBlaze Linux sysdeps.
- **Dependencies:** Glibc sysdeps resolver and parent MicroBlaze Linux directory.
- **Integration role:** Keeps BE-specific tree minimal by inheriting common arch/Linux behavior.
- **Risks:** Wrong or missing `Implies` entry can silently select incorrect low-level implementations.
- **Study notes:** Compare with other arch-endianness `Implies` files to see what is overridden vs inherited.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/Versions`
- **Purpose:** Adds/overrides symbol version mapping for this target.
- **Important symbols/config:** In `libc` version node `GLIBC_2.31`, exports `msgctl`, `semctl`, `shmctl`.
- **Dependencies:** `libc.abilist` versioned exports and glibc version scripts.
- **Integration role:** Ensures these SysV IPC control APIs are bound to the intended ABI version on microblaze/be.
- **Risks:** Version-node mismatch causes runtime link failures or ABI incompatibility.
- **Study notes:** Cross-check with non-BE MicroBlaze `Versions` and corresponding `libc.abilist` entries.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/libBrokenLocale.abilist`
- **Purpose:** ABI contract for `libBrokenLocale` on this target.
- **Important symbols/config:** Only `__ctype_get_mb_cur_max` at `GLIBC_2.18`.
- **Dependencies:** Locale/ctype internals provided by glibc core.
- **Integration role:** Very thin compatibility surface for legacy locale behavior.
- **Risks:** Even tiny symbol-set changes can break strict ABI checks in packaging/toolchains.
- **Study notes:** Treat this as a minimal compatibility DSO, not an active feature area.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/libanl.abilist`
- **Purpose:** ABI list for `libanl`.
- **Important symbols/config:** Only `__libanl_version_placeholder` (`GLIBC_2.18`).
- **Dependencies:** Symbol-versioning infrastructure rather than functional API.
- **Integration role:** Preserves SONAME/version-node expectations even when APIs are folded elsewhere.
- **Risks:** Removing placeholder can break link/load for binaries expecting `libanl`.
- **Study notes:** Placeholder-only abilists usually indicate compatibility shell libraries.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/libc.abilist`
- **Purpose:** Full exported ABI surface for `libc.so` on microblaze/be.
- **Important symbols/config:** Massive `GLIBC_2.18` baseline plus incremental nodes through `GLIBC_2.44`; includes stdio internals (`_IO_*`), pthread APIs, resolver, RPC/NIS, syscall wrappers, C23/TS additions, and newer APIs (`openat2`, `pidfd_*`, `memset_explicit`, etc.).
- **Dependencies:** Linux syscall ABI, NPTL/thread internals, dynamic loader interfaces, resolver/RPC subsystems, math/string/malloc internals.
- **Integration role:** Primary ABI authority for dynamic linking and compatibility tests on this architecture/endianness.
- **Risks:** Highest regression risk file in group: symbol add/remove/version changes, wrong symbol sizes (`D 0x4` etc.), or incorrect version node assignment can break old binaries.
- **Study notes:** Track by version epochs: `2.31` SysV IPC versioning, `2.34` post-libpthread/librt consolidation effects, `2.38+` C23 symbols, `2.42+` new utility/math/system calls.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/libc_malloc_debug.abilist`
- **Purpose:** ABI for malloc debug/interposition interface.
- **Important symbols/config:** Classic hooks (`__malloc_hook`, `__free_hook`, etc.), allocator APIs, diagnostics (`mcheck`, `mtrace`), newer `mallinfo2` (`2.33`), and sized-free APIs (`2.43`).
- **Dependencies:** `malloc` implementation and debug allocator entry points.
- **Integration role:** Keeps tooling/debug workflows stable for binaries expecting legacy malloc-debug symbols.
- **Risks:** Hook symbol compatibility is fragile; changes can disrupt debuggers/profilers and old instrumentation.
- **Study notes:** Compare with main `libc.abilist` malloc exports to detect duplication vs debug-only surface.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/libdl.abilist`
- **Purpose:** ABI list for `libdl`.
- **Important symbols/config:** Only `__libdl_version_placeholder` (`GLIBC_2.18`).
- **Dependencies:** Dynamic loader compatibility/versioning.
- **Integration role:** Compatibility stub for historical `libdl` linkage.
- **Risks:** Placeholder removal can break binaries linked against `-ldl` on older assumptions.
- **Study notes:** Likely tied to libc/libdl consolidation patterns; verify with `libc.abilist` `dl*` exports.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/libm.abilist`
- **Purpose:** ABI contract for `libm` exports.
- **Important symbols/config:** Large base math surface (`GLIBC_2.18`), finite/checking wrappers, C99 complex math, TS 18661 `f32/f64/f32x` families (`2.27+`), IEEE helpers (`fmaximum*`/`fminimum*`), and recent extensions up to `GLIBC_2.44`.
- **Dependencies:** Core libm implementations, floating-point environment, architecture math backends.
- **Integration role:** Ensures numerical API/version stability for scientific and system software on microblaze/be.
- **Risks:** Version-node drift or missing aliases in floatN families can cause subtle link/runtime incompatibilities.
- **Study notes:** Analyze by feature waves: legacy finite APIs, floatN expansion, C2x/IEEE additions, and late-version corrections.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/libnsl.abilist`
- **Purpose:** ABI list for NIS/YP (`libnsl`) functionality.
- **Important symbols/config:** NIS object/group ops, YP client calls (`yp_*`), and many XDR serializers.
- **Dependencies:** RPC/XDR stack and legacy network naming services.
- **Integration role:** Preserves legacy network information service compatibility.
- **Risks:** Legacy subsystem with high deprecation/maintenance risk; ABI must remain stable for old enterprise workloads.
- **Study notes:** Group symbols into NIS core, YP wrappers, and XDR marshalling for easier impact analysis.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/libpthread.abilist`
- **Purpose:** ABI file for `libpthread` compatibility library.
- **Important symbols/config:** Only `__libpthread_version_placeholder` across `GLIBC_2.18/2.28/2.30/2.31`.
- **Dependencies:** Thread APIs now largely surfaced via `libc` ABI versioning.
- **Integration role:** Maintains historical `-lpthread` link compatibility/version nodes.
- **Risks:** Incorrect placeholder version set can break binary compatibility across distro/toolchain mixes.
- **Study notes:** Correlate with `libc.abilist` `GLIBC_2.34`+ pthread symbol migration patterns.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/libresolv.abilist`
- **Purpose:** ABI surface for resolver helper library.
- **Important symbols/config:** DNS parsing/formatting (`ns_*`, `res_*`, `__p_*`, base64 helpers), and resolver hook APIs.
- **Dependencies:** BIND-style resolver code, DNS message parsing structures, network stack.
- **Integration role:** Supports DNS resolution internals and compatibility for resolver-aware applications.
- **Risks:** Internal-ish symbols (`__*`) are still ABI commitments here; accidental removal is high-risk.
- **Study notes:** Distinguish public-ish `res_*` from low-level parser helpers when assessing churn risk.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/librt.abilist`
- **Purpose:** ABI list for `librt` compatibility shell.
- **Important symbols/config:** `__librt_version_placeholder` (`GLIBC_2.18`) only.
- **Dependencies:** Versioning/compatibility machinery; real-time APIs likely exported from `libc` now.
- **Integration role:** Keeps legacy `-lrt` linkage expectations valid.
- **Risks:** Placeholder/version-node mistakes can break old binaries despite no functional symbols here.
- **Study notes:** Check corresponding realtime symbols in `libc.abilist` for canonical export location.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/libthread_db.abilist`
- **Purpose:** ABI contract for thread debugging library (`libthread_db`).
- **Important symbols/config:** `td_*` APIs for thread-agent lifecycle, event control, register access, TLS lookup, iteration, and stats.
- **Dependencies:** Tight coupling with NPTL internals and debugger integrations (e.g., GDB usage model).
- **Integration role:** Enables external debuggers/profilers to inspect/manage user threads.
- **Risks:** Interface drift with pthread internals can break debugger functionality even if `libpthread` loads.
- **Study notes:** Focus on `td_ta_*` (process/thread-agent) and `td_thr_*` (per-thread ops) as two major API domains.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/be/libutil.abilist`
- **Purpose:** ABI list for `libutil` compatibility library.
- **Important symbols/config:** Single `__libutil_version_placeholder` at `GLIBC_2.18`.
- **Dependencies:** Compatibility/version script handling.
- **Integration role:** Preserves historical `-lutil` link-time/runtime expectations.
- **Risks:** Small file but high compatibility significance for legacy binaries.
- **Study notes:** Validate that any formerly `libutil` APIs are versioned in `libc.abilist` for this target.

