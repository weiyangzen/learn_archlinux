# Research Report: `ChangeLog.18` (chunk-4edf02053b2e-00002-of-00015)

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.18`
- Byte range analyzed: `262144-524288` only
- Worker slot: `52`
- Chunk characteristics:
  - Starts mid-entry (first visible text is continuation lines, first complete header is `2017-04-13`)
  - Ends mid-entry (truncated at `2016-12-14` long-double/wordsize cleanup sequence)

## Chronological Span in This Chunk
- First complete entry header visible: `2017-04-13`
- Last complete/partial entry header visible: `2016-12-14`
- Approximate entry count in this slice: `302`
- Approximate changelog bullets in this slice: `3164`

## High-Level Content Map
This chunk is a dense maintenance/rework band touching many subsystems. Dominant areas:
- `sysdeps/*` (largest share): architecture-specific ABI, syscall wrappers, ifunc/multiarch, kernel-feature assumptions
- `math/*`: new libm APIs, test infrastructure refactors, wrapper templating, ABI list updates
- `elf/*`: tunables, loader security behavior, runtime/IFUNC behavior, tests
- `resolv/*`, `nss/*`, `sunrpc/*`: DNS/RPC hardening and API/internal boundary cleanups
- `nptl/*`: condvar/rwlock/robust-lock internals and type layout updates
- `support/*`: substantial test infrastructure and utility wrapper expansion
- `configure`/`Makefile`/manual updates tied to feature flags and build behavior

---

## Visible APIs, Configuration, and Data

### 1) Resolver / DNS / RPC API surface and internalization
- Public/internal split tightened in resolver:
  - `resolv/resolv.h` removes public definitions/declarations for `RES_EXHAUSTIVE`, `p_section`, `res_npquery`, `res_nisourserver`.
  - Resolver internal flags (`RES_F_VC`, `RES_F_CONN`, `RES_F_EDNS0ERR`) moved to `resolv/resolv-internal.h`.
  - `resolv/res_send.c` and `resolv/res_query.c` switch include dependency to internal resolver header.
  - `resolv/res_debug.c` makes `p_section` static.
- Resolver query behavior and types:
  - `res_nmkquery` IQUERY support removed.
  - QTYPE validation/out-of-range checks added (`BZ #18784`).
  - DNS RR type enum/compat macro set updated (`BZ #20593`) via `resolv/arpa/nameser.h` and `resolv/arpa/nameser_compat.h`.
- NSS/DNS internals:
  - `__ns_name_ntop`/`__ns_name_unpack` declaration placement moved to `<arpa/nameser.h>` usage path.
  - `dns-network.c` removes unused `__dn_expand` call.
- SunRPC API behavior path changes:
  - AF_INET lookup path forced through NSS (`BZ #20964`) with new `__libc_rpc_gethostbyname` declaration.

### 2) New public/libm APIs and symbol versioning (GLIBC_2.25 era changes)
This chunk includes multiple additions to libm API sets plus ABI list churn:
- `roundeven*` API family introduced:
  - Declared in `math/bits/mathcalls.h` and `math/tgmath.h`
  - New symbols in `math/Versions`
  - Implementations added (`s_roundeven*`, `nldbl-roundeven.c`)
- `fmaxmag*` and `fminmag*` introduced:
  - Declarations in `mathcalls.h`/`tgmath.h`, symbols in `math/Versions`
  - Implementations/templates and nldbl compat paths added
- `fromfp*`, `ufromfp*`, `fromfpx*`, `ufromfpx*` introduced:
  - New rounding-direction enum macros in `math/math.h` (`FP_INT_*`)
  - Declarations and tgmath integration
  - New implementations across dbl/flt/ldbl targets and compat wrappers
  - Extensive test generation additions (`gen-fromfp-tests.py`, tgmath/libm test updates)
- `explicit_bzero` added to libc API set:
  - Declared in `string/string.h` (`__USE_MISC`)
  - Fortified path added (`__explicit_bzero_chk`)
  - Symbol/version entries updated in `string/Versions`, `debug/Versions`, many arch `libc.abilist` files

### 3) Tunables configuration and security-level model
Large tunables feature evolution appears in this chunk:
- Build/config options and macros:
  - `--enable-tunables` handling in `configure.ac`, `config.h.in`, `config.make.in`, `Makeconfig`, `INSTALL`, `manual/install.texi`
  - `have-tunables` conditionals in Makefiles
- Runtime parsing front-end variants:
  - `TUNABLES_FRONTEND_valstring` support and conditional GLIBC_TUNABLES processing
- Security model upgrade (`BZ #21073`):
  - `tunable_seclevel_t` and per-tunable `security_level` annotations in `elf/dl-tunables.list`
  - secure-execution erase behavior for sensitive tunables
  - tests for setuid/setgid filtering behavior (`elf/tst-env-setuid*`)
- Related environment-hardening entries:
  - `LD_HWCAP_MASK` filtering under AT_SECURE (`BZ #21209`)

### 4) Stack protector and startup hardening configuration
Repeated `BZ #7065` entries describe a broad SSP integration:
- New configure-time stack protector controls (`--enable-stack-protector`, `STACK_PROTECTOR_LEVEL`, `no-stack-protector` paths)
- Dynamic linker and selected code paths compiled without SSP where required
- Early static startup ordering changed so stack guard setup happens earlier (`csu/libc-start.c`/TLS setup changes)
- PLT avoidance for `__stack_chk_fail*` and hidden alias handling
- `inhibit_stack_protector` macro introduced/expanded usage including IFUNC-related code paths

### 5) Threading type/layout data changes (NPTL)
- Condition variable algorithm rewrite (`BZ #13165`) with major `pthread_cond_*` internals changes.
- `pthread_cond_t` layout and related constants updated across many arch `bits/pthreadtypes.h` files.
- Reader-writer lock implementation refresh (new `pthread_rwlock_common.c`, old design docs/symbol files removed).
- Robust mutex and fork interaction fixes (`BZ #19402`, `BZ #20973`, `BZ #20985`).

### 6) Linux syscall wrapper/data model updates
This chunk contains extensive wrapper modernization:
- Network syscall assumption macro refactors (`__ASSUME_*`) and autogenerated syscall list adjustments for:
  - `send`, `sendto`, `recv`, `recvfrom`, `connect`, `accept`
- UID/GID syscall wrapper cleanup and legacy per-arch file removals; unified code uses `*32` syscalls where appropriate.
- SysV IPC wrappers/tests overhaul:
  - direct syscall paths for `shm*`, `sem*`, `msg*`
  - many per-arch `syscalls.list` removals and arch override file removals
  - `ipc_priv.h`/`ipc_ops.h` factoring and `__ASSUME_DIRECT_SYSVIPC_SYSCALLS`
  - new tests: `test-sysvshm`, `test-sysvsem`, `test-sysvmsg`

### 7) Build/test infrastructure APIs and conventions
- Many tests migrated from `test-skeleton.c` to `support/test-driver.c`.
- `support/*` wrapper/API expansion (examples):
  - `xclose`, `xwrite`, `xfork`, `xwaitpid`, socket helpers, namespace helpers, pthread helper wrappers
- Test-failure accounting utilities added (`support_record_failure`, `TEST_VERIFY*`, verbose mode paths).
- Conformance test harness options/flow:
  - `conformtest.pl --cross`, `--xfail=` and conditional execution behavior

---

## Control Flow and Behavior Changes

### Resolver and DNS behavior
- `ns_name_pack` path (`BZ #21359`) explicitly fixes destination-buffer logic and avoids out-of-bounds pointer arithmetic.
- Query composition rejects out-of-range QTYPE values (`BZ #18784`).
- Resolver-related tests added/expanded for canonical names, compression, query types, and name unpacking/packing edge cases.

### Loader/runtime and security behavior
- Tunables parser behavior changes include explicit secure-context erasure/update semantics.
- `process_envvars` behavior adjusted for secure execution and specific envvars (`LD_HWCAP_MASK`, tunables vars).
- IFUNC and trampoline handling receives architecture-specific safety updates (`_dl_runtime_resolve_opt`, x86 CPU-feature checks).

### Math and floating-point behavior
- Multiple bug-driven correctness changes in exception signaling and special values:
  - sNaN behavior for fmax/fmin families (`BZ #20947`)
  - y0/y1 divide-by-zero signaling (`BZ #21134`)
  - lgamma/log handling for edge cases (`BZ #21171`, etc.)
- Large refactor of libm test driver/control flow:
  - decomposition into `libm-test-driver.c` + `libm-test-support*`
  - generation flow split across per-function includes and generated outputs
  - multiple control flags (`flag_test_*`) and test-dispatch macros revised

### NPTL synchronization behavior
- Condvar algorithm rewrite changes waiter bookkeeping and wake/cancel paths.
- Robust lock behavior and robust list maintenance changed to fix lost wakeups and fork-state issues.
- RW lock implementation semantics and structure updated broadly.

### Syscall wrapper behavior
- Wrapper selection now more directly follows syscall availability and kernel feature macros.
- Fallback/assumption logic simplified in many Linux sysdeps code paths.

---

## Dependencies and Coupling

### Build-time dependencies
- Heavy `configure` + `Makefile` coupling:
  - feature gates (`tunables`, `obsolete-nsl`, SSP)
  - compiler/flag capability checks
  - conditional test inclusion
- Documentation/config regeneration tightly coupled (`INSTALL`, manuals, generated headers/scripts).

### Runtime/library dependencies
- Test linking is made explicit in multiple places:
  - resolver/sunrpc tests linked with `libresolv`, `libc.so`, and `libpthread` where needed
- ELF/tunables implementation depends on generated tunables metadata (`gen-tunables.awk`, tunables list semantics).

### ABI coupling
- Many `*.abilist` updates indicate ABI-sensitive additions across architectures.
- `math/Versions`, `string/Versions`, `debug/Versions`, and `elf/Versions` reflect symbol-surface changes.

---

## Risks Observed in This Chunk

### 1) Compatibility and ABI risk
- Public/internal resolver symbol movement can break out-of-tree code relying on previous declarations.
- New symbol additions and compat renames (`*_compat`, `*_compat2`) imply careful linker/version-script coordination risk.
- Broad `bits/*` header moves (`bits/types.h` relocation wrappers, long-double header reshaping) can affect include-order assumptions.

### 2) Security-sensitive code path risk
- Tunables filtering under secure execution is complex; misclassification of tunable security levels could expose privileged-process behavior.
- SSP rollout and rtld/no-SSP carve-outs are high-impact startup/toolchain interactions.
- Resolver QTYPE/packing and memchr/str* overflow fixes indicate prior edge vulnerabilities; regressions here are high-severity.

### 3) Concurrency/regression risk
- Major condvar/rwlock robust-lock rewrites have nontrivial memory-ordering and wakeup semantics risk.
- Atomic transition changes on s390/powerpc lock elision paths can regress under contention if assumptions differ by micro-arch.

### 4) Test and harness migration risk
- Moving large test sets to support-driver APIs changes expected lifecycle semantics and could hide ordering-sensitive failures if not uniformly updated.

---

## Bug References Visible in This Chunk
Unique BZ IDs observed: `76` (multiple repeated mentions). Examples include:
- Resolver/DNS and related: `21359`, `20593`, `18784`, `20964`
- Tunables/security/env: `21209`, `21073`
- Math/libm behavior: `20947`, `21134`, `21130`, `21171`, `21028`
- Threading/locks: `13165`, `19402`, `20973`, `20985`
- Syscall/wrapper/platform: `21029`, `21019`, `21014`, `21075`, `16640`
- Tooling/assert/infra: `20386`, `7065`, `11941`, `20978`

(Full BZ list remains chunk-local and should be consolidated during later merge.)

---

## Cross-Chunk / Boundary Unresolved References
1. Start boundary is incomplete:
- Opening lines belong to a prior entry (before first visible `2017-04-13` header), so complete intent/context requires previous chunk.

2. End boundary is incomplete:
- Final `2016-12-14` long-double/mathdef/wordsize cleanup continues beyond this chunk.

3. Multi-entry long refactors span chunks:
- Tunables introduction/hardening sequence
- Libm test framework decomposition
- SysV IPC direct-syscall migration
- NPTL condvar/rwlock redesign
These are only partially visible here and require adjacent chunks for full causality.

4. Several long “Likewise” blocks in this chunk depend on earlier lead bullets for semantics; if those lead bullets are outside this chunk, interpretation should be deferred until merge.

---

## Notes on Method
- Analysis was constrained strictly to byte range `262144-524288` of `ChangeLog.18`.
- No web browsing was used.
- No per-file merged report was produced.
