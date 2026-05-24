# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/libc_malloc_debug.abilist

Source group: `group-003106-fd12bfe192ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/ld.abilist`
- **Purpose:** ABI contract for `ld.so` (dynamic loader) symbols on Linux/m68k ColdFire.
- **Important symbols/config:** Loader/runtime globals (`_r_debug`, `__libc_stack_end`, `__stack_chk_guard`), TLS entry (`__tls_get_addr`), and rseq metadata (`__rseq_{offset,size,flags}` in `GLIBC_2.35`).
- **Dependencies/integration:** Tied to ELF dynamic linking, debugger rendezvous, TLS model, and loader internals.
- **Risks/study notes:** Data symbol size/offset mismatches (`D 0x...`) are ABI breaks; rseq symbols indicate newer kernel/userspace coordination expectations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/libBrokenLocale.abilist`
- **Purpose:** ABI list for `libBrokenLocale`.
- **Important symbols/config:** Only `__ctype_get_mb_cur_max`.
- **Dependencies/integration:** Locale/ctype internals; effectively a compatibility shim.
- **Risks/study notes:** Very small surface suggests legacy/compat-only usage; low change tolerance because even one symbol matters.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/libanl.abilist`
- **Purpose:** ABI presence marker for asynchronous name lookup library.
- **Important symbols/config:** `__libanl_version_placeholder`.
- **Dependencies/integration:** Indicates compatibility soname/symbol version continuity rather than functional surface here.
- **Risks/study notes:** Placeholder-only libraries are fragile if packaging/link rules drop them unexpectedly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/libc.abilist`
- **Purpose:** Primary ABI contract for `libc.so` on this arch, spanning baseline `GLIBC_2.4` through newer versions (`2.44` entries present).
- **Important symbols/config:** Massive exported surface: core POSIX/syscall wrappers, stdio, locale, resolver, pthread APIs, time64 variants (`GLIBC_2.34`), C23 additions (`__isoc23_*`, bit ops), newer process/pidfd/openat2 APIs.
- **Dependencies/integration:** Central integration point across kernel syscalls, loader (`dl*`), threading, math/resolver helpers, and historical compatibility symbols.
- **Risks/study notes:**  
  - Symbol-version drift is the main risk (wrong version tag, dropped legacy alias, changed data symbol size).  
  - `GLIBC_2.34` concentration of pthread/dl/rt-style symbols reflects post-merge ABI exposure in `libc`; compat handling must remain exact.  
  - `GLIBC_2.4` baseline is huge for this target, so regression testing must include old binaries.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/libc_malloc_debug.abilist`
- **Purpose:** ABI list for malloc-debug support library/surface.
- **Important symbols/config:** Allocation APIs plus debug hooks (`__malloc_hook`, `__free_hook`, etc.), tracing/checking (`mtrace`, `mcheck`), and newer sized free APIs (`free_sized`, `free_aligned_sized`).
- **Dependencies/integration:** Depends on ptmalloc internals and compatibility hooks.
- **Risks/study notes:** Hook symbols are legacy-sensitive; allocator evolution can accidentally break debugger/profiler tooling expectations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/libdl.abilist`
- **Purpose:** Compatibility ABI placeholder for `libdl`.
- **Important symbols/config:** `__libdl_version_placeholder`.
- **Dependencies/integration:** Reflects libdl-to-libc consolidation while preserving link/runtime compatibility.
- **Risks/study notes:** Removing placeholder/version node can break existing binaries/scripts expecting `-ldl` behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/libm.abilist`
- **Purpose:** ABI contract for math library exports on this arch.
- **Important symbols/config:**  
  - Classic libm surface at `GLIBC_2.4`.  
  - Finite/checking variants (`__*finite`) and TS 18661-style `f32/f64/f32x` families.  
  - Newer math APIs through `GLIBC_2.44` (e.g., `exp10m1`, `sinpi`, `powr`, `rootn`, `rsqrt`, recent versioned replacements).
- **Dependencies/integration:** Tied to libm implementation details, IEEE-754 behavior, and compiler/libgcc expectations.
- **Risks/study notes:** Math symbol reversioning is subtle: behavior fixes often require new symbol versions while old semantics stay preserved.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/libnsl.abilist`
- **Purpose:** ABI list for NIS/YP/NIS+ client APIs.
- **Important symbols/config:** `nis_*`, `yp_*`, many `xdr_*` serialization helpers.
- **Dependencies/integration:** RPC/XDR stack and legacy network naming services.
- **Risks/study notes:** Mostly legacy ecosystem; risk is accidental de-support of rarely tested symbols that old enterprise environments still depend on.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/libpthread.abilist`
- **Purpose:** Compatibility ABI placeholder list for `libpthread`.
- **Important symbols/config:** Multiple `__libpthread_version_placeholder` nodes (`2.4`, `2.11`, `2.12`, `2.18`, `2.28`, `2.30`, `2.31`).
- **Dependencies/integration:** Preserves version-node history after pthread symbol integration into `libc`.
- **Risks/study notes:** Version-node continuity is crucial for old binaries and linkers; placeholders document that requirement.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/libresolv.abilist`
- **Purpose:** ABI contract for resolver library exports.
- **Important symbols/config:** Resolver/parser internals (`__res_*`, `__p_*`), DNS utility functions (`ns_*` in `GLIBC_2.9`), and legacy host lookup helpers.
- **Dependencies/integration:** DNS wire parsing, resolver state, and libc name service integration.
- **Risks/study notes:** Internal-prefixed symbols are still ABI-visible; parser behavior changes can regress tooling that links against these non-public-looking interfaces.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/librt.abilist`
- **Purpose:** Compatibility ABI placeholder for `librt`.
- **Important symbols/config:** `__librt_version_placeholder` for `GLIBC_2.4` and `GLIBC_2.7`.
- **Dependencies/integration:** Reflects librt symbol migration/compat retention.
- **Risks/study notes:** Packaging/link-compat risk similar to `libpthread`/`libdl`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/libthread_db.abilist`
- **Purpose:** ABI list for thread debugging library (`libthread_db`).
- **Important symbols/config:** `td_*` interfaces for thread agent attach, register access, TLS lookup, event control.
- **Dependencies/integration:** Consumed by debuggers (e.g., GDB) to introspect NPTL threads in inferior processes.
- **Risks/study notes:** Tight coupling with pthread internals; ABI mismatch causes debugger thread visibility failures.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/libutil.abilist`
- **Purpose:** Compatibility ABI placeholder for `libutil`.
- **Important symbols/config:** `__libutil_version_placeholder`.
- **Dependencies/integration:** Maintains historical soname/version expectations post-consolidation.
- **Risks/study notes:** Minimal surface but high compatibility importance for legacy link lines.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/localplt.data`
- **Purpose:** Declares expected local-PLT calls for this target.
- **Important symbols/config:** `libc.so` (`__m68k_read_tp`, `malloc/calloc/realloc/free`) and `libm.so` (`matherr`).
- **Dependencies/integration:** Used by ABI/link checks to control/validate PLT usage patterns.
- **Risks/study notes:** Changes can indicate relocation model regressions or unexpected interposition exposure.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/shlib-versions`
- **Purpose:** Sets default symbol version baseline for this sub-architecture.
- **Important symbols/config:** `DEFAULT GLIBC_2.4`.
- **Dependencies/integration:** Drives symbol version assignment policy during build.
- **Risks/study notes:** Baseline bumps are high-impact and can drop old-binary compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/coldfire/sysdep.h`
- **Purpose:** ColdFire-specific Linux syscall/ABI glue header.
- **Important symbols/config:** Includes generic Unix + m68k ColdFire + Linux/m68k sysdep layers; defines `SYSCALL_ERROR_LOAD_GOT(reg)` to compute GOT base with PC-relative sequence.
- **Dependencies/integration:** Assembly syscall stubs and error paths rely on this macro for PIC/GOT access correctness.
- **Risks/study notes:** Architecture-specific asm is brittle; small instruction-sequence changes can break PIC error handling or unwind assumptions.

