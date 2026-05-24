# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/libc_malloc_debug.abilist

Source group: `group-003161-cb008cf477d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/Implies`
- **Purpose:** Declares sysdeps inheritance for `powerpc64le`; this directory reuses `unix/sysv/linux/powerpc/powerpc64`.
- **Important config:** Single line `unix/sysv/linux/powerpc/powerpc64` is a build-time dependency edge in glibc’s sysdeps resolver.
- **Dependencies:** glibc sysdeps selection logic (`configure`/make-time path resolution).
- **Integration role:** Prevents code duplication by pulling common ppc64 Linux definitions into LE variant.
- **Risks:** Wrong/missing parent path can silently change selected implementations and ABI.
- **Study note:** `Implies` files are structural metadata, not runtime code.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/float128-abi.h`
- **Purpose:** Central ABI tag for `_Float128` introduction on this target.
- **Important symbols:** `FLOAT128_VERSION GLIBC_2.26`, `FLOAT128_VERSION_M GLIBC_2_26`.
- **Dependencies:** Referenced by version scripts/macros that emit symbol version nodes.
- **Integration role:** Keeps `_Float128` symbol versioning consistent across libc/libm exports.
- **Risks:** Version macro drift breaks compatibility tagging for new or aliased symbols.
- **Study note:** Dual macro style (`GLIBC_2.26` vs `GLIBC_2_26`) matches different macro consumers.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/ld.abilist`
- **Purpose:** ABI contract for dynamic loader (`ld.so`) exported symbols on ppc64le.
- **Important symbols/config:** Baseline at `GLIBC_2.17`; later additions include TLS/hwcap parser and rseq metadata (`__rseq_*` in 2.35), plus newer hwcap parser in 2.39.
- **Dependencies:** rtld implementation, symbol version scripts, ABI-check tooling.
- **Integration role:** Locks loader-visible symbol set and version progression.
- **Risks:** Any symbol removal/retagging is ABI break; size-tagged data symbols (`D 0x...`) are sensitive.
- **Study note:** `ld.abilist` is small but high-impact because rtld is process bootstrap code.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/ldbl-128ibm-compat-abi.h`
- **Purpose:** Encodes ABI transition point where `long double` moved from IBM128 to IEEE `_Float128` behavior for selected interfaces.
- **Important symbols:** `LDBL_IBM128_VERSION GLIBC_2.32`, `LDBL_IBM128_COMPAT_VERSION GLIBC_2_32`.
- **Dependencies:** Used by `Versions` and `math_ldbl_opt.h` in `sysdeps/ieee754/ldbl-128ibm-compat/`.
- **Integration role:** Enables compatibility symbol routing between old/new `long double` ABIs.
- **Risks:** Incorrect version boundary causes wrong symbol binding for `*l` APIs.
- **Study note:** This file is key to mixed-ABI long-double compatibility strategy.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/libBrokenLocale.abilist`
- **Purpose:** ABI list for `libBrokenLocale`.
- **Important symbols:** Only `__ctype_get_mb_cur_max` at `GLIBC_2.17`.
- **Dependencies:** Symbol versioning and ABI tests.
- **Integration role:** Minimal compatibility shim library with tiny exported surface.
- **Risks:** Even single-symbol changes can break legacy linkers/apps expecting this SONAME contract.
- **Study note:** Good example of a deliberately minimal legacy ABI.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/libanl.abilist`
- **Purpose:** ABI list for async name lookup helper library `libanl`.
- **Important symbols:** Placeholder `__libanl_version_placeholder` (`GLIBC_2.17`).
- **Dependencies:** Version scripts and ABI checks for a mostly-empty compatibility DSO.
- **Integration role:** Preserves historical SONAME/version node presence.
- **Risks:** Removing placeholder can break programs linked against legacy libanl expectations.
- **Study note:** Placeholder-only abilists often exist to keep old ABI nodes alive post-merges.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/libc.abilist`
- **Purpose:** Master exported ABI map for `libc.so` on ppc64le.
- **Important symbols/config:**
  - Massive `GLIBC_2.17` baseline (target ABI floor).
  - Progressive additions through newer releases (seen up to `GLIBC_2.44` here).
  - Includes post-2.34 merged interfaces historically from `libpthread`, `libdl`, `librt`, etc.
  - Contains IEEE128-related symbol families (`...ieee128`, `_Float128`, `f32/f64/f128` variants).
- **Dependencies:** Version scripts, headers, many sysdeps implementations, ABI regression tests.
- **Integration role:** Canonical compatibility contract for nearly all userspace binaries.
- **Risks:** Highest ABI risk file in this group; accidental symbol/version edits cause wide breakage. Data object sizes and compat aliases are especially fragile.
- **Study note:** Treat as generated/validated artifact of symbol policy, not hand-edited casually.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/libc_malloc_debug.abilist`
- **Purpose:** ABI list for malloc debug/tuning interface DSO.
- **Important symbols:** Hooks (`__malloc_hook`, `__free_hook`, etc.), allocator APIs, debug helpers (`mcheck`, `mtrace`), newer `mallinfo2` and sized free APIs in `GLIBC_2.43`.
- **Dependencies:** malloc subsystem, compatibility layer for deprecated hook-based tooling.
- **Integration role:** Preserves debug allocator ABI even as internals evolve.
- **Risks:** Hook symbol handling is legacy-sensitive; removals can break diagnostics tooling.
- **Study note:** Presence of old hooks indicates compatibility retention beyond modern best practice.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/libdl.abilist`
- **Purpose:** ABI list for `libdl`.
- **Important symbols:** Placeholder `__libdl_version_placeholder` (`GLIBC_2.17`).
- **Dependencies:** libc/libdl consolidation compatibility.
- **Integration role:** Maintains historical `libdl` version node visibility.
- **Risks:** Placeholder changes can disrupt old link/runtime assumptions.
- **Study note:** Ties to glibc’s “libdl APIs now in libc but ABI still preserved” model.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/libm.abilist`
- **Purpose:** Exported ABI contract for `libm` on ppc64le.
- **Important symbols/config:**
  - Classic math APIs plus finite/internal variants.
  - Extensive type-generic growth: `_Float128`, `f32/f64/f32x/f64x`, `ieee128` wrappers.
  - Newer standardized math additions across GLIBC_2.35+ and later.
- **Dependencies:** libm implementation sets, long-double/IEEE128 compatibility headers, version scripts.
- **Integration role:** Ensures stable numerical API/ABI while adding new C/C2x math families.
- **Risks:** High risk around symbol-version correctness for overload families; easy to mis-tag float-format variants.
- **Study note:** Strong signal that ppc64le math ABI is heavily shaped by IEEE128 transition work.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/libnsl.abilist`
- **Purpose:** ABI list for NIS/YP (`libnsl`) interfaces.
- **Important symbols:** NIS CRUD/query APIs, YP client APIs, many XDR helpers, all at `GLIBC_2.17`.
- **Dependencies:** ONC RPC/XDR layers and legacy naming services.
- **Integration role:** Retains legacy network information service ABI for old consumers.
- **Risks:** Legacy/protocol-heavy API surface; compatibility matters more than feature growth.
- **Study note:** No newer version nodes shown, indicating mostly frozen legacy ABI.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/libpthread.abilist`
- **Purpose:** ABI list for legacy `libpthread` SONAME surface.
- **Important symbols:** Only version placeholders at `GLIBC_2.17`, `2.18`, `2.28`, `2.30`, `2.31`.
- **Dependencies:** libc/libpthread merge compatibility (glibc 2.34 era and later).
- **Integration role:** Keeps historical version nodes despite pthread symbols now living in libc.
- **Risks:** Removing placeholders may break binaries expecting separate libpthread metadata.
- **Study note:** Placeholder progression reflects historical version-node continuity rather than API growth.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/libresolv.abilist`
- **Purpose:** ABI contract for resolver support library (`libresolv`).
- **Important symbols:** DNS packet/parser helpers (`ns_*`, `res_*`), legacy host table helpers, symbol tables (`__p_*_syms`, `_res_opcodes`).
- **Dependencies:** resolver code, DNS name/message parsing internals.
- **Integration role:** Exposes lower-level resolver utilities beyond standard libc name lookups.
- **Risks:** Parser/helper ABI is niche but used by diagnostics and networking tools; data symbol sizes are fixed ABI.
- **Study note:** Entirely `GLIBC_2.17` here, suggesting stable long-lived surface.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/librt.abilist`
- **Purpose:** ABI list for legacy `librt`.
- **Important symbols:** Placeholder `__librt_version_placeholder` at `GLIBC_2.17`.
- **Dependencies:** libc+librt symbol merge compatibility.
- **Integration role:** Preserves old SONAME/version expectations.
- **Risks:** Placeholder/node removal breaks backward-compatible linkage.
- **Study note:** Same pattern as `libdl`/`libpthread` compatibility stubs.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/libthread_db.abilist`
- **Purpose:** ABI list for thread debugger interface library (`libthread_db`).
- **Important symbols:** `td_*` APIs for thread agent creation, register access, TLS inspection, event control.
- **Dependencies:** NPTL internals and debugger integrations (e.g., GDB).
- **Integration role:** Critical tooling ABI between debuggers and glibc threading runtime.
- **Risks:** ABI drift breaks debugger compatibility; register/TLS APIs are architecture-sensitive.
- **Study note:** Surface is relatively fixed and specialized; stability is prioritized.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/libutil.abilist`
- **Purpose:** ABI list for legacy `libutil`.
- **Important symbols:** Placeholder `__libutil_version_placeholder` (`GLIBC_2.17`).
- **Dependencies:** post-merge compatibility handling.
- **Integration role:** Maintains historical version-node presence after API relocation.
- **Risks:** Same placeholder ABI fragility as other compatibility DSOs.
- **Study note:** Indicates minimal standalone `libutil` ABI on this target.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/le/sysctl.c`
- **Purpose:** ppc64le-specific shared-library stub/compat glue for `__sysctl`.
- **Important symbols/config:**
  - `#ifdef SHARED` restricts to shared build.
  - Includes generic Linux `sysctl.c` implementation.
  - `strong_alias (___sysctl, ___sysctl2)` and `compat_symbol (..., __sysctl, GLIBC_2_2)` preserve old symbol version.
- **Dependencies:** generic Linux sysctl stub, glibc symbol versioning macros.
- **Integration role:** Special-cases ppc64le: ABI baseline is `GLIBC_2.17`, but it still exports legacy `__sysctl` compatibility symbol.
- **Risks:** Misconfigured alias/version tag can break old binaries expecting `GLIBC_2.2` `__sysctl`; shared/static divergence if guard logic changes.
- **Study note:** Clear example of architecture-specific ABI exception handling layered atop common sysdeps code.

