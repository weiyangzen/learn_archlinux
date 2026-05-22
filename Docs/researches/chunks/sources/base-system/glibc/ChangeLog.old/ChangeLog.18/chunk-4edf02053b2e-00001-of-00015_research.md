# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.18`
- Chunk id: `chunk-4edf02053b2e-00001-of-00015`
- Byte range: `0-262144`
- Coverage note: This chunk spans changelog entries from `2017-08-02` down to a **truncated** entry beginning `2017-04-13  Florian W...`.

## High-Level Character of This Chunk
- This slice is dense with platform and ABI work, especially under `sysdeps/*`.
- Major themes:
  - Resolver (`resolv`) architecture refactors and behavior changes.
  - `_Float128` enablement across IA64/x86/powerpc and corresponding libm/test/ABI updates.
  - CPU dispatch/tunables changes (`ifunc`/`hwcaps`), multiarch string/memory tuning.
  - Threading and synchronization correctness fixes in `nptl`.
  - New libc/public interfaces and Linux flag/header exposure (`reallocarray`, `RWF_NOWAIT`).
  - Broad ucontext/signal frame header cleanups for namespace and consistency.

## Visible APIs / Config / Data Changes

### Public or externally visible APIs
- `reallocarray` introduced:
  - New declarations in stdlib/malloc headers.
  - Versioned symbol and abilist updates across many Linux architectures.
  - New implementation `malloc/reallocarray.c` and test `malloc/tst-reallocarray.c`.
- `RWF_NOWAIT` support surfaced:
  - New GNU/Linux extension flag in `bits/uio-ext.h` and Linux variant headers.
  - Documentation updated in `manual/llio.texi`.
- Resolver interface/behavior exposure:
  - `RES_NORELOAD` added (resolver option semantics change).
  - Internal/public symbol set shifted in resolver versions blocks (exports of context functions; removals of legacy internal entry points).

### ABI- and header-visible namespace adjustments
- Large `ucontext` namespace cleanup:
  - `struct ucontext` renamed to `struct ucontext_t` in many arch headers.
  - Introduction/use of `__ctx` naming macros and reserved-name hygiene across signal/ucontext related definitions.
- `_Float128`-related headers and ABI markers:
  - New `bits/floatn.h` variants and arch-specific `float128-abi.h` files.
  - Multiple `libc.abilist`/`libm.abilist` updates indicating symbol/ABI surface movement.

### Tunables / startup config surface
- Tunables evolution in x86 path:
  - `glibc.tune.ifunc` removed from generic tunables list, replaced by x86-specific `glibc.tune.hwcaps` path.
  - `set_ifunc` callback renamed to `set_hwcaps` in CPU tunables flow.
- Startup hook reshaping:
  - `ARCH_INIT_CPU_FEATURES` integration in `libc-start` path and arch-specific startup adjustments.

### Data structure model changes (notable)
- Resolver core now centered around structured config/context objects:
  - `struct resolv_conf` expanded to mirror full DNS configuration (nameservers, sortlist, search list, ndots/retry/retrans/options).
  - `struct resolv_context` and helper APIs introduced for temporary/explicit resolver contexts.
  - Resolver global state tracks config file metadata (`mtime`, `ctime`, `size`, `ino`) for reload logic.
- Free-list based slot management introduced for resolver config indices (memory lifetime/ownership model changed).

## Control Flow and Behavioral Changes

### Resolver (`resolv`) control-flow refactor
- Prior ad hoc/legacy init and query flow was split into context-based common paths:
  - `context_*_common` helpers added for mkquery/query/search/querydomain/hostalias/send.
  - Legacy entry points reimplemented or renamed to call context-backed logic.
- Auto-reload behavior:
  - `/etc/resolv.conf` reload triggered by file metadata changes unless `RES_NORELOAD` is set.
  - Matching logic tightened for nameserver/sort/search list consistency.
- EDNS behavior changed in two steps visible in this chunk:
  - EDNS buffer capped to `[512, 1200]` with a defined constant.
  - EDNS fallback removed (`RES_F_EDNS0ERR` handling removed in query/send path).

### Threading / locking correctness
- `pthread_mutex_*` and `pthread_rwlock_*` logic fixes:
  - Explicit mention of CAS failure handling correction in mutex timedlock/lock path.
  - RW lock hand-over fix and dedicated regression tests (`tst-rwlock20`, `tst-mutex7robust`).
- Additional support wrappers for rwlock test ergonomics (`xpthread_rwlock_*`).

### Process/thread creation path adjustments
- Many arch `clone.S` implementations changed to invoke `exit` syscall directly instead of jumping to `_exit`.
- Associated removal of stale clone-related macro defines in assembly paths.

### Fortify/fatal path behavior
- `__fortify_fail_abort` handling altered to avoid unnecessary backtrace/env probing when not needed.
- Related `__libc_message` path changed accordingly.

## Dependencies and Coupling Signals
- Strong Linux-kernel feature coupling:
  - `accept4`, `O_CLOEXEC`/`O_NOFOLLOW` assumptions, `RWF_NOWAIT`, clone syscall details.
- Compiler/toolchain coupling:
  - `_Float128` enablement and checks tied to GCC feature thresholds on some architectures.
  - INSTALL/manual updates include tested/recommended tool versions.
- Multiarch dispatch coupling:
  - Heavy churn in `ifunc` implementation lists and CPU feature/tunable plumbing for x86/powerpc/aarch64/s390.
- Resolver changes cross-cut:
  - `resolv`, `nss`, `getaddrinfo`, test harnesses, and symbol version files move in lockstep.

## Risk Assessment (from this chunk)
- ABI/compatibility risk:
  - Extensive header namespace edits (`ucontext`) and abilist updates imply potential source/binary compatibility edges, especially for low-level consumers.
- Resolver behavioral risk:
  - Auto-reload semantics + context refactor + EDNS fallback removal can change runtime DNS behavior under real-world network conditions.
- Architecture divergence risk:
  - Many arch-specific assembly/header updates (`clone.S`, signal/ucontext, ifunc paths) raise cross-arch regression potential.
- Security posture tradeoff:
  - Tunables changes around hwcaps/ifunc and hardening path adjustments improve some areas but can alter operational assumptions for legacy deployments.

## Tests and Validation Signals in This Chunk
- Multiple new tests added or adjusted, especially for resolver and threading:
  - `resolv/tst-resolv-res_ninit.c`, `resolv/tst-resolv-threads.c`, `resolv/tst-resolv-rotate.c`, `resolv/tst-resolv-edns.c`.
  - `nptl/tst-rwlock20.c`, `nptl/tst-mutex7robust.c`.
  - `malloc/tst-reallocarray.c`, `sysdeps/unix/sysv/linux/tst-clone3.c`, and others.
- A high volume of test mentions in this chunk suggests active regression coverage during refactors.

## Unresolved / Cross-Chunk References
- The chunk ends mid-header at `2017-04-13  Florian W...`; subsequent entries are outside this chunk and may complete or qualify nearby changes.
- Many changelog lines use "Likewise"/renamed/moved phrasing that depend on surrounding entries for full rationale; this report captures visible intent but not full proof-level implementation details.
- Resolver and tunables transitions are large enough that final behavior should be confirmed against later chunks (older entries in this file) and the corresponding source files.

## Notable Bugzilla References Seen
- Sample of prominent BZ items in this slice:
  - `#21298` (rwlock hand-over), `#21778` (mutex CAS handling),
  - `#21668` (temporary resolver contexts), `#19569` + `#21475` (search domains),
  - `#984` (resolv.conf reload), `#21361` (EDNS size limit), `#21369` (remove EDNS fallback),
  - `#21512` (clone path cleanup), `#21744` (tunables/not-errno interaction).

## Quantitative Snapshot (chunk-local)
- Approximate line count in extracted chunk text: `6673`.
- Date headers observed: `430`.
- Approximate touched-file bullets: `2633` (`2261` unique file targets parsed from `* file:` lines).
- Most active top-level area by far: `sysdeps`, followed by `resolv`, then `manual`, `math`, `include`, and `nptl`.
