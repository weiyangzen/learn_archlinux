# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.19`
- Chunk id: `chunk-238e26ceed92-00005-of-00007`
- Byte range: `1048576-1310720` (262,144 bytes)
- Constraint handling: analysis is limited to this byte slice only; no web browsing and no cross-file deep reads.

## Boundary / Integrity Notes
- The chunk starts mid-entry (first visible text begins with trailing `.../tilegx64/libm.abilist` list item continuation).
- The chunk ends mid-entry (last line truncates at `* include/libc-symbols.h (__hidden_proto_hiddenattr): Add c`).
- Therefore, first and last logical commits are incomplete in this slice and require adjacent chunk context for full semantics.

## High-Level Change Themes In This Chunk
- FloatN / libm symbol-alias expansion and cleanup across many architectures (`_Float32`, `_Float64`, `_Float32x`, alias macros, weak aliases).
- Linux API surface growth for memory protection keys (`pkey_*`) and related test/support scaffolding.
- Build/configuration simplification: lock elision moved from configure-time switch to runtime tunables; add-ons mechanism removed (`--enable-add-ons` removed).
- Robustness fixes in runtime behavior (`abort` no longer flushing stdio, `openpty` error-path fd close, `malloc` tcache leak fix).
- Locale/collation test-data additions for several locales.
- Architecture-specific performance and correctness updates (powerpc, sparc, aarch64, tilegx, s390, x86).

## Quantitative Signals (from this chunk text)
- Approximate file-bullet entries in slice: `2599`
- Top changed path prefixes:
  - `sysdeps`: `1520`
  - `localedata`: `641`
  - `nptl`: `45`
  - `math`: `44`
  - `locale`: `35`
  - `support`: `34`
- Bugzilla references observed: `82` mentions, `75` unique IDs.
- Common version tag observed: `GLIBC_2.27`.

## Visible APIs / ABI / Data Surface

### New or explicitly updated public/externally visible interfaces
- Linux pkeys interfaces added and versioned (GLIBC_2.27):
  - `pkey_alloc`, `pkey_free`, `pkey_set`, `pkey_get`, `pkey_mprotect`
  - Declared in linux mman-related headers and wired via `syscalls.list` and arch files.
- FloatN conversion/format interfaces and aliases expanded:
  - `strtof32`, `wcstof32`, `strtof32_l`, `wcstof32_l`
  - `strtof64`, `wcstof64`, `strtof64_l`, `wcstof64_l`
  - `strtof32x`, `wcstof32x`, `strtof32x_l`, `wcstof32x_l`
  - `strfromf32`, `strfromf64`, `strfromf32x`
- Feature-test behavior for C++ modes adjusted (C++17/C++11 defines impacting C library exposure) via `features.h` entry.

### ABI list and version bookkeeping
- Widespread `*.abilist` updates across many Linux arch variants indicate symbol-table changes tied to floatN and pkey work.
- `math/Versions`, `stdlib/Versions`, `wcsmbs/Versions`, and Linux `Versions` entries updated for GLIBC_2.27 symbols.

### Data/config constants/macros (visible in changelog)
- Float support macros/features touched: `__HAVE_FLOAT32`, `__HAVE_FLOAT64`, `__HAVE_FLOAT32X`, distinctness flags, and related alias logic.
- Signal constants mention: `SEGV_BNDERR`, `SEGV_PKUERR` additions in siginfo constants.
- Tunables and lock-elision configuration moved to runtime callback-driven controls; compile-time `ENABLE_LOCK_ELISION` path deleted.

## Control Flow / Behavioral Changes

### Runtime behavior shifts
- `abort` path changed to stop flushing stdio streams before termination (explicit BZ reference in chunk).
- `openpty` updated to:
  - close slave pty fd on error path;
  - use `TIOCGPTPEER` ioctl when available to obtain slave fd.
- `malloc` tcache shutdown behavior adjusted:
  - `tcache_shutting_down` type and sequencing changed;
  - new leak regression test added.

### Alias-dispatch and symbol-resolution flow
- Major refactor to `libm_alias_*` macro families (`double`, `float`, `float128`, `ldouble`) introducing `*_other_r` style helpers and semicolon/call-site hygiene.
- Numerous math wrappers switched to standardized alias macros, reducing ad hoc alias definitions.
- Multiple ldbl variant source removals indicate consolidation of long-double implementation paths and dispatch glue.

### Build-time vs runtime decision flow
- Lock elision no longer controlled by configure option; runtime tunables/callbacks in arch-specific elision config files decide effective behavior.
- `--enable-add-ons` path removed from configure/build graph; inet/libidn integration moved into main tree mechanics.

## Dependencies and Couplings

### Internal module dependencies
- Tight coupling among:
  - `bits/floatn*.h`, `math/Versions`, `stdlib/Versions`, `wcsmbs/Versions`, `libm-alias-*` headers, and arch `abilist` files.
- Linux pkey interfaces couple:
  - headers (`bits/mman-linux.h`, siginfo consts), syscall declarations, arch implementations (`x86/*`), tests, and version scripts.
- Build-system edits couple:
  - `configure.ac`/generated `configure`, `Makeconfig`, `config.make.in`, manual docs, and helper scripts.

### Test/benchmark dependencies introduced
- New support wrappers (`xraise`, `xsignal`, `xsigaction`, `xsysconf`) added to support library, implying broader test harness reuse.
- New tests/benchmarks span `malloc`, `misc/linux`, `math`, `locale`, `string` bench tests, and nss/nscd validation.

## Risks and Regression Hotspots
- ABI synchronization risk: very broad `abilist` and version-script edits across architectures can cause symbol drift if any arch list is missed.
- FloatN aliasing risk: weak-alias + macro-undef sequencing is sensitive; wrong distinctness conditions can create duplicate/missing symbols.
- Lock elision policy risk: removing compile-time guard in favor of tunables can alter behavior in hardened or legacy deployments.
- Abort semantics risk: stopping stdio flush on abort changes observability/logging expectations for existing applications.
- `openpty` compatibility risk: `TIOCGPTPEER` path must preserve fallback behavior on older kernels.
- Long-double consolidation risk: deletion of ldbl variant files may expose edge-case platform differences if alias redirection is incomplete.

## Notable Bug References In This Slice
- Examples explicitly visible here include: `BZ #22561`, `#22515`, `#22517`, `#21326`, `#22111`, `#15142`, `#15436`, and many others (75 unique IDs appear in this chunk text).

## Unresolved Cross-Chunk References
- Start-of-chunk continuation: initial `*.abilist` list belongs to a prior commit entry not fully visible here.
- End-of-chunk truncation: `2017-10-04 H.J. Lu` entry is cut mid-line (`__hidden_proto_hiddenattr` update), requiring next chunk for completion.
- Several very large multi-file sweeps (libm alias conversions, locale test matrix updates, sparc/powerpc multiarch updates) likely begin or end outside this byte range; only partial commit context is present in-slice.

## Worker Notes
- This report intentionally avoids producing any merged per-file conclusion and documents only this assigned chunk.
