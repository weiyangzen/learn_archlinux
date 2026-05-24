# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/le/libc_malloc_debug.abilist

Source group: `group-003112-108db47c6bc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/le/Implies`
- **Purpose:** Declares sysdeps inheritance for `microblaze/le` by implying `unix/sysv/linux/microblaze`.
- **Important config:** Little-endian variant reuses base Linux MicroBlaze sysdeps.
- **Dependencies/Integration:** Ties this directory into glibc’s sysdeps resolution chain during configure/build.
- **Risks:** Wrong/imprecise `Implies` target would silently select incorrect low-level implementations.
- **Study notes:** This is a routing file, not code; treat it as architecture-selection metadata.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/le/libBrokenLocale.abilist`
- **Purpose:** ABI symbol contract for `libBrokenLocale` on MicroBlaze LE.
- **Important symbols:** Only `__ctype_get_mb_cur_max@GLIBC_2.18`.
- **Dependencies/Integration:** Depends on libc locale/ctype internals; used for symbol-version ABI checks.
- **Risks:** Minimal surface, but any symbol rename/version bump breaks ABI validation.
- **Study notes:** Effectively a compatibility shim ABI.

### `.../libanl.abilist`
- **Purpose:** ABI list for `libanl` (async name lookup library facade).
- **Important symbols:** `__libanl_version_placeholder@GLIBC_2.18`.
- **Dependencies/Integration:** Placeholder-style ABI; often indicates merged/forwarded implementation behavior.
- **Risks:** Placeholder must stay version-stable for link compatibility.
- **Study notes:** No functional API surface exposed here beyond version anchor.

### `.../libc.abilist`
- **Purpose:** Full exported ABI map for `libc.so` on MicroBlaze LE, with symbol versions and some object sizes.
- **Important symbols/config:**
- Baseline starts at `GLIBC_2.18`; extends through newer versions (`2.43` entries shown).
- Covers major families: process/syscalls, stdio (`_IO_*`), locale/ctype, pthread APIs, resolver/RPC/NIS stubs, math-adjacent helpers, time64 transitions (`__*64` at `GLIBC_2.34`), C23/C2x additions, modern Linux APIs (`pidfd_*`, `openat2`, etc.).
- Data symbol sizes like `0x4` strongly indicate 32-bit ABI object layout for this target.
- **Dependencies/Integration:** Central ABI compliance artifact used by glibc tests/release gating to prevent ABI regressions on this arch.
- **Risks:**
- ABI drift (missing symbol, wrong version tag, wrong object size) causes hard compatibility breaks.
- Legacy/deprecated surfaces (malloc hooks, old RPC/NIS, legacy stdio internals) remain ABI obligations.
- Time64 dual-symbol period increases risk of wrapper/versioning mistakes.
- **Study notes:** Read by version epochs (`2.18` baseline, `2.34` time64/libpthread merge era, later incremental APIs) rather than line-by-line.

### `.../libc_malloc_debug.abilist`
- **Purpose:** ABI contract for malloc debug interface.
- **Important symbols:** malloc family + hooks (`__malloc_hook`, `__free_hook`, etc.), `mcheck/mtrace`, `mallinfo2` (`GLIBC_2.33`), sized-free APIs (`GLIBC_2.43`).
- **Dependencies/Integration:** Couples to libc allocator internals and debugging workflows.
- **Risks:** Hook APIs are historically fragile/deprecated in modern malloc designs; must remain ABI-visible anyway.
- **Study notes:** Tracks allocator evolution without breaking old tooling.

### `.../libdl.abilist`
- **Purpose:** ABI list for `libdl`.
- **Important symbols:** `__libdl_version_placeholder@GLIBC_2.18`.
- **Dependencies/Integration:** Version placeholder suggests `libdl` API surface is provided via libc integration while keeping SONAME ABI.
- **Risks:** Placeholder/version mismatch can break dynamic loader expectations.
- **Study notes:** Focus is compatibility, not function enumeration.

### `.../libm.abilist`
- **Purpose:** Exported ABI for libm on MicroBlaze LE across many glibc versions.
- **Important symbols/config:**
- Classical libm APIs plus complex math, fenv, classification, and finite variants.
- Extensive typed-float families (`f32`, `f32x`, `f64`) and C2x additions (`pown`, `powr`, `rootn`, `rsqrt`, trig-in-pi units, etc.).
- Version growth from `GLIBC_2.18` to `2.44`.
- **Dependencies/Integration:** Integrates compiler/libc math expectations with architecture-specific implementations and symbol versioning.
- **Risks:** High ABI and numerical-consistency risk; many aliases/typed variants increase chance of omission/versioning errors.
- **Study notes:** Group by standards wave (C99 core, TS 18661 typed variants, newer C2x math).

### `.../libnsl.abilist`
- **Purpose:** ABI map for legacy NIS/YP (`libnsl`) interfaces.
- **Important symbols:** `nis_*`, `yp_*`, helper `__nis*`, and many `xdr_*` serialization routines.
- **Dependencies/Integration:** Depends on RPC/XDR stack and name-service legacy components.
- **Risks:** Legacy protocol surface; security/maintenance burden despite low modern usage.
- **Study notes:** Strongly compatibility-driven; useful for old enterprise/NIS environments.

### `.../libpthread.abilist`
- **Purpose:** ABI placeholder map for `libpthread`.
- **Important symbols:** only `__libpthread_version_placeholder` at `GLIBC_2.18/2.28/2.30/2.31`.
- **Dependencies/Integration:** Reflects post-merge model where pthread functionality is in libc but compatibility SONAME/symbol version anchors remain.
- **Risks:** Placeholder versions must align with loader/linker expectations for old binaries.
- **Study notes:** Consistent with glibc’s libpthread-to-libc consolidation era.

### `.../libresolv.abilist`
- **Purpose:** ABI list for DNS resolver library internals/public helpers.
- **Important symbols:** `res_*`, `ns_*`, parser/formatter helpers, base64 and DNS name utilities, resolver hook setters.
- **Dependencies/Integration:** Tied to resolver state machine, DNS packet parsing, and libc networking stack.
- **Risks:** Parser-heavy API surface implies robustness/security sensitivity; ABI stability still mandatory.
- **Study notes:** Many symbols are low-level and semi-internal by naming (`__*`) but exported for compatibility.

### `.../librt.abilist`
- **Purpose:** ABI placeholder for `librt`.
- **Important symbols:** `__librt_version_placeholder@GLIBC_2.18`.
- **Dependencies/Integration:** Similar compatibility pattern to libpthread/libdl after functionality migration.
- **Risks:** Version anchor mismatch can break linkage of older binaries expecting `-lrt`.
- **Study notes:** Treat as ABI continuity marker.

### `.../libthread_db.abilist`
- **Purpose:** ABI for thread debugging support library (`libthread_db`), used by debuggers.
- **Important symbols:** `td_ta_*`, `td_thr_*`, register/TLS/event inspection APIs.
- **Dependencies/Integration:** Couples debugger tooling (e.g., gdb) to NPTL thread internals/metadata contracts.
- **Risks:** Tight coupling to thread internals; ABI break harms debugging capability even if runtime still works.
- **Study notes:** Critical for observability/tooling compatibility rather than app runtime.

### `.../libutil.abilist`
- **Purpose:** ABI placeholder for `libutil`.
- **Important symbols:** `__libutil_version_placeholder@GLIBC_2.18`.
- **Dependencies/Integration:** Compatibility shim pattern for historically separate utility library.
- **Risks:** Mainly linker/runtime compatibility risk if placeholder/versioning changes.
- **Study notes:** Another minimal ABI anchor file, not feature inventory.

