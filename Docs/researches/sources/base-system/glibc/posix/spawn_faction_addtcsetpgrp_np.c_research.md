# Research: sources/base-system/glibc/posix/spawn_faction_addtcsetpgrp_np.c

Source group: `group-002548-55c4f9ab1b71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/posix/regexec.c`
- **Purpose:** Core GNU/POSIX regex execution engine (`regexec`, `re_search*`, `re_match*`), including DFA/NFA traversal, backreference handling, register capture, and i18n/multibyte paths.
- **Important symbols/config:** `re_search_internal`, `check_matching`, `set_regs`, `prune_impossible_nodes`, `transit_state*`, `match_ctx_*`; feature gates like `RE_ENABLE_I18N`, libc symbol versioning/compat wrappers; fastmap optimization and `REG_*` flags.
- **Dependencies:** Internal regex types (`re_dfa_t`, `re_match_context_t`, node sets, dynamic array skeleton), locale/collation helpers, lock primitives, memory helpers, bitsets.
- **Integration role:** Backend used by POSIX API (`regexec`) and GNU regex API entry points; bridges compile-time DFA data to runtime matching behavior/captures.
- **Risks/study notes:** Very stateful and complex; correctness hinges on backtracking/fail-stack, state-log pruning, and multibyte offset conversions. Overflow/ENOMEM paths are explicitly guarded; performance and bug risk concentrate in backref + i18n paths.

### `sources/base-system/glibc/posix/register-atfork.c`
- **Purpose:** Registration, unregistration, and execution of `pthread_atfork`-style handlers.
- **Important symbols/config:** `__register_atfork`, `__unregister_atfork`, `__run_prefork_handlers`, `__run_postfork_handlers`; monotonic `id`/`fork_handler_counter`; dynarray-backed handler list.
- **Dependencies:** `libc-lock` low-level lock (`lll_lock`), dynarray skeleton, overflow helpers.
- **Integration role:** Coordinates prepare/parent/child callbacks around `fork`; handles concurrent mutation by ID-based traversal logic.
- **Risks/study notes:** Lock is intentionally dropped while invoking callbacks; code defends against list reordering/removal during callbacks. ID monotonicity is critical invariant.

### `sources/base-system/glibc/posix/runptests.c`
- **Purpose:** Driver for POSIX regex conformance-style test vectors (`ptestcases.h`).
- **Important symbols/config:** `struct test {start,end,reg,str,options}`, `regcomp`/`regexec`/`regfree` flow, special sentinel semantics (`start==-2` compile-fail expected, `-1` no match).
- **Dependencies:** `<regex.h>`, test-case include file.
- **Integration role:** Validates regex behavior and match offsets against expected outputs.
- **Risks/study notes:** Assumes offset convention from included test data (1-based comparison adjustment in success path).

### `sources/base-system/glibc/posix/runtests.c`
- **Purpose:** Older regex regression driver using `testcases.h`.
- **Important symbols/config:** `run_a_test`, cached compiled pattern reuse (`last_pattern`), expected result codes including compile-failure sentinel `2`.
- **Dependencies:** `<regex.h>`, test data include.
- **Integration role:** Low-level regression harness with detailed register dumps on mismatch.
- **Risks/study notes:** Shared static regex object requires strict pattern-switch cleanup; useful for debugging capture-register state.

### `sources/base-system/glibc/posix/sched.h`
- **Purpose:** Public POSIX scheduling API declarations/macros.
- **Important symbols/config:** `sched_*` prototypes, `struct sched_param` via `<bits/sched.h>`, CPU set macros (`CPU_SET`, `CPU_ALLOC`, etc.), GNU affinity APIs under `__USE_GNU`.
- **Dependencies:** feature-test macros, bits headers, time types, pid types.
- **Integration role:** ABI contract layer for scheduler and affinity functions with time64 redirect handling.
- **Risks/study notes:** Behavior and availability are heavily feature-macro and platform dependent.

### `sources/base-system/glibc/posix/sched_cpualloc.c`
- **Purpose:** Allocate dynamic CPU set object.
- **Important symbols/config:** `__sched_cpualloc`, `CPU_ALLOC_SIZE`.
- **Dependencies:** `<sched.h>`, `malloc`.
- **Integration role:** Backend for `CPU_ALLOC` macro family.
- **Risks/study notes:** No overflow/error decoration beyond `malloc` return semantics.

### `sources/base-system/glibc/posix/sched_cpucount.c`
- **Purpose:** Count set CPUs in a CPU mask.
- **Important symbols/config:** `__sched_cpucount`, local Kernighan `countbits`.
- **Dependencies:** `cpu_set_t` layout (`__bits`).
- **Integration role:** Backend for `CPU_COUNT_S`/`CPU_COUNT`.
- **Risks/study notes:** Iterates by `setsize`; correctness depends on caller passing matching storage size.

### `sources/base-system/glibc/posix/sched_cpufree.c`
- **Purpose:** Free dynamic CPU set object.
- **Important symbols/config:** `__sched_cpufree`.
- **Dependencies:** `free`.
- **Integration role:** Backend for `CPU_FREE`.
- **Risks/study notes:** Straight passthrough; caller must pair with matching allocator.

### `sources/base-system/glibc/posix/sched_getaffinity.c`
- **Purpose:** Generic stub for `sched_getaffinity`.
- **Important symbols/config:** returns `-1`, sets `errno=ENOSYS`, `stub_warning`.
- **Dependencies:** errno, pid/cpuset types.
- **Integration role:** Fallback when arch/sysdep implementation missing.
- **Risks/study notes:** Signals unimplemented API despite declaration in `sched.h`.

### `sources/base-system/glibc/posix/sched_getp.c`
- **Purpose:** Generic stub for `sched_getparam`.
- **Important symbols/config:** `__sched_getparam`, weak alias, hidden def, `ENOSYS`.
- **Dependencies:** scheduling types.
- **Integration role:** Placeholder symbol in generic posix layer.
- **Risks/study notes:** Runtime unavailability on targets lacking sysdep override.

### `sources/base-system/glibc/posix/sched_gets.c`
- **Purpose:** Generic stub for `sched_getscheduler`.
- **Important symbols/config:** `__sched_getscheduler`, weak alias, `ENOSYS`.
- **Dependencies:** scheduling headers.
- **Integration role:** Default fallback symbol.
- **Risks/study notes:** Same stub-pattern caveat as above.

### `sources/base-system/glibc/posix/sched_primax.c`
- **Purpose:** Generic stub for `sched_get_priority_max`.
- **Important symbols/config:** `__sched_get_priority_max`, weak alias, `ENOSYS`.
- **Dependencies:** `<sched.h>`.
- **Integration role:** Placeholder interface endpoint.
- **Risks/study notes:** Must be replaced by platform impl for real-time policy support.

### `sources/base-system/glibc/posix/sched_primin.c`
- **Purpose:** Generic stub for `sched_get_priority_min`.
- **Important symbols/config:** `__sched_get_priority_min`, weak alias, `ENOSYS`.
- **Dependencies:** `<sched.h>`.
- **Integration role:** Placeholder endpoint.
- **Risks/study notes:** Same unimplemented behavior risk.

### `sources/base-system/glibc/posix/sched_rr_gi.c`
- **Purpose:** Generic stub for `sched_rr_get_interval`.
- **Important symbols/config:** `__sched_rr_get_interval`, weak alias, `ENOSYS`.
- **Dependencies:** pid/time types.
- **Integration role:** Fallback symbol for RR quantum query.
- **Risks/study notes:** API exists but nonfunctional without sysdeps.

### `sources/base-system/glibc/posix/sched_setaffinity.c`
- **Purpose:** Generic stub for `sched_setaffinity`.
- **Important symbols/config:** sets `ENOSYS`, returns `-1`.
- **Dependencies:** pid/cpu_set types.
- **Integration role:** Fallback for affinity setter.
- **Risks/study notes:** Comment says “Retrieve” but function is setter (minor doc mismatch).

### `sources/base-system/glibc/posix/sched_setp.c`
- **Purpose:** Generic stub for `sched_setparam`.
- **Important symbols/config:** `__sched_setparam`, weak alias, hidden def, `ENOSYS`.
- **Dependencies:** scheduling types.
- **Integration role:** Placeholder symbol.
- **Risks/study notes:** Nonfunctional unless overridden per target.

### `sources/base-system/glibc/posix/sched_sets.c`
- **Purpose:** Generic stub for `sched_setscheduler`.
- **Important symbols/config:** `__sched_setscheduler`, weak alias, hidden def, `ENOSYS`.
- **Dependencies:** scheduling APIs.
- **Integration role:** Placeholder scheduler-set endpoint.
- **Risks/study notes:** Same stub behavior caveat.

### `sources/base-system/glibc/posix/sched_yield.c`
- **Purpose:** Generic stub for `sched_yield`.
- **Important symbols/config:** `__sched_yield`, weak alias, hidden def, `ENOSYS`.
- **Dependencies:** `<sched.h>`.
- **Integration role:** Default symbol where no real implementation exists.
- **Risks/study notes:** Behavioral mismatch with expected ubiquitous availability.

### `sources/base-system/glibc/posix/setgid.c`
- **Purpose:** Generic stub for `setgid`.
- **Important symbols/config:** `__setgid`, weak alias, `ENOSYS`.
- **Dependencies:** uid/gid types.
- **Integration role:** Placeholder identity-management syscall wrapper.
- **Risks/study notes:** Security-sensitive API deliberately unavailable in generic layer.

### `sources/base-system/glibc/posix/setgroups.c`
- **Purpose:** Generic stub for `setgroups`.
- **Important symbols/config:** `setgroups`, hidden def, `ENOSYS`.
- **Dependencies:** group types.
- **Integration role:** Placeholder supplementary groups setter.
- **Risks/study notes:** Fails unconditionally without sysdep implementation.

### `sources/base-system/glibc/posix/setpgid.c`
- **Purpose:** Generic stub for `setpgid`.
- **Important symbols/config:** `__setpgid`, weak alias, hidden def, `ENOSYS`.
- **Dependencies:** process-control headers.
- **Integration role:** Placeholder job-control primitive.
- **Risks/study notes:** Unimplemented generic layer.

### `sources/base-system/glibc/posix/setpgrp.c`
- **Purpose:** Compatibility wrapper implementing `setpgrp()` via `__setpgid(0,0)`.
- **Important symbols/config:** thin delegation only.
- **Dependencies:** `__setpgid`.
- **Integration role:** Legacy API mapping.
- **Risks/study notes:** In generic builds inherits `setpgid` stub failure.

### `sources/base-system/glibc/posix/setresgid.c`
- **Purpose:** Generic stub for `setresgid`.
- **Important symbols/config:** `__setresgid`, weak alias, hidden def, `ENOSYS`.
- **Dependencies:** gid types.
- **Integration role:** Placeholder extended gid setter.
- **Risks/study notes:** Nonfunctional without sysdep.

### `sources/base-system/glibc/posix/setresuid.c`
- **Purpose:** Generic stub for `setresuid`.
- **Important symbols/config:** `__setresuid`, weak alias, hidden def, `ENOSYS`.
- **Dependencies:** uid types.
- **Integration role:** Placeholder extended uid setter.
- **Risks/study notes:** Nonfunctional generic fallback.

### `sources/base-system/glibc/posix/setsid.c`
- **Purpose:** Generic stub for `setsid`.
- **Important symbols/config:** `__setsid`, weak alias, `ENOSYS`.
- **Dependencies:** unistd.
- **Integration role:** Placeholder session-creation primitive.
- **Risks/study notes:** Job/session control unavailable in generic layer.

### `sources/base-system/glibc/posix/setuid.c`
- **Purpose:** Generic stub for `setuid`.
- **Important symbols/config:** `__setuid`, weak alias, `ENOSYS`.
- **Dependencies:** uid types.
- **Integration role:** Placeholder identity syscall wrapper.
- **Risks/study notes:** Security API absent unless overridden.

### `sources/base-system/glibc/posix/shm-directory.c`
- **Purpose:** Build validated filesystem path for POSIX shm/sem names.
- **Important symbols/config:** `__shm_get_name`, `SHMDIR`, optional `SHM_ANON`/`O_TMPFILE` handling, `sem.` prefix logic, returns `EINVAL`/`ENAMETOOLONG` as codes.
- **Dependencies:** alloc-buffer utility, string/mman/fcntl/errno headers; compiled only under `_POSIX_MAPPED_FILES`.
- **Integration role:** Shared helper for `shm_open`/`sem_open` naming policy.
- **Risks/study notes:** Strips leading slashes and rejects embedded `/`; return convention is error code (not always errno-set syscall style).

### `sources/base-system/glibc/posix/sleep.c`
- **Purpose:** Generic stub for `sleep`.
- **Important symbols/config:** `__sleep` returns input `seconds` and sets `ENOSYS`; weak alias.
- **Dependencies:** signal/time/unistd.
- **Integration role:** Placeholder where platform sleep backend missing.
- **Risks/study notes:** Semantics preserve “unslept seconds” pattern, but no actual sleep.

### `sources/base-system/glibc/posix/spawn.c`
- **Purpose:** Public `posix_spawn` entry and symbol version wiring.
- **Important symbols/config:** `__posix_spawn` -> `__spawni(...,0)`; compat symbol uses `SPAWN_XFLAGS_TRY_SHELL`.
- **Dependencies:** `spawn_int.h`, shlib compatibility macros.
- **Integration role:** ABI front door for spawn implementation.
- **Risks/study notes:** Actual behavior delegated entirely to `__spawni` (stub in this set).

### `sources/base-system/glibc/posix/spawn.h`
- **Purpose:** Public API/type definitions for POSIX spawn.
- **Important symbols/config:** `posix_spawnattr_t`, `posix_spawn_file_actions_t`, flags (`POSIX_SPAWN_*` incl. GNU extensions), action/attr function prototypes, redirected XSI aliases.
- **Dependencies:** feature macros, `sched.h`, signal types, bits extension header.
- **Integration role:** Stable ABI contract for process-spawn configuration.
- **Risks/study notes:** Structs include reserved padding and GNU-only fields (`__cgroup`), so direct field use outside libc internals is fragile.

### `sources/base-system/glibc/posix/spawn_faction_addchdir.c`
- **Purpose:** Append `chdir` file action.
- **Important symbols/config:** `posix_spawn_file_actions_addchdir_np`; duplicates path with `__strdup`; tag `spawn_do_chdir`.
- **Dependencies:** `spawn_int.h`, allocation APIs.
- **Integration role:** Extends action list consumed by `__spawni`.
- **Risks/study notes:** Ownership transferred to action list; freed in destroy path.

### `sources/base-system/glibc/posix/spawn_faction_addclose.c`
- **Purpose:** Append `close(fd)` file action.
- **Important symbols/config:** `__posix_spawn_file_actions_addclose`; `__spawn_valid_fd`; tag `spawn_do_close`; weak alias.
- **Dependencies:** spawn internals, fd validation.
- **Integration role:** Standard POSIX file action builder.
- **Risks/study notes:** Uses `open_action.fd` union field for close (layout reuse, intentional but non-obvious).

### `sources/base-system/glibc/posix/spawn_faction_addclosefrom.c`
- **Purpose:** Append close-from action (GNU extension) when supported.
- **Important symbols/config:** `__SPAWN_SUPPORT_CLOSEFROM` gate; tag `spawn_do_closefrom`; weak alias to `_np`.
- **Dependencies:** spawn internals.
- **Integration role:** Bulk-FD cleanup instruction for spawned child.
- **Risks/study notes:** Returns `EINVAL` and optional `stub_warning` when feature disabled.

### `sources/base-system/glibc/posix/spawn_faction_adddup2.c`
- **Purpose:** Append `dup2(fd,newfd)` action.
- **Important symbols/config:** dual `__spawn_valid_fd` checks; tag `spawn_do_dup2`; weak alias.
- **Dependencies:** spawn internals.
- **Integration role:** Core redirection action for spawn pipelines.
- **Risks/study notes:** Only validates numeric range, not currently-open state.

### `sources/base-system/glibc/posix/spawn_faction_addfchdir.c`
- **Purpose:** Append `fchdir(fd)` action.
- **Important symbols/config:** `posix_spawn_file_actions_addfchdir_np`; tag `spawn_do_fchdir`.
- **Dependencies:** spawn internals.
- **Integration role:** Directory-change by fd in child setup.
- **Risks/study notes:** No explicit FD validity check in this helper (contrast with others).

### `sources/base-system/glibc/posix/spawn_faction_addopen.c`
- **Purpose:** Append `open(path,...)` action.
- **Important symbols/config:** `__posix_spawn_file_actions_addopen`; validates target fd; duplicates path; tag `spawn_do_open`; weak alias.
- **Dependencies:** spawn internals, allocation/string APIs.
- **Integration role:** Child-side file opening instruction.
- **Risks/study notes:** ENOMEM cleanup path explicitly frees copied path.

### `sources/base-system/glibc/posix/spawn_faction_addtcsetpgrp_np.c`
- **Purpose:** Append action to set foreground process group via terminal fd.
- **Important symbols/config:** `__posix_spawn_file_actions_addtcsetpgrp_np`; tag `spawn_do_tcsetpgrp`; weak alias.
- **Dependencies:** spawn internals/fd validation.
- **Integration role:** GNU extension for terminal job-control setup in spawned child.
- **Risks/study notes:** Requires valid fd; actual effect depends on `__spawni` backend support.

### `sources/base-system/glibc/posix/spawn_faction_destroy.c`
- **Purpose:** Destroy file-actions object and release owned resources.
- **Important symbols/config:** `__posix_spawn_file_actions_destroy`; frees path storage for `spawn_do_open` and `spawn_do_chdir`; frees action array.
- **Dependencies:** action tags from `spawn_int.h`.
- **Integration role:** Lifecycle cleanup complement to add/init APIs.
- **Risks/study notes:** Correctness depends on tag/union consistency across all add functions.

### `sources/base-system/glibc/posix/spawn_faction_init.c`
- **Purpose:** Initialize and grow file-actions array.
- **Important symbols/config:** `__posix_spawn_file_actions_init` (`memset` zero), `__posix_spawn_file_actions_realloc` (+8 growth step).
- **Dependencies:** allocation/string APIs.
- **Integration role:** Shared allocator used by all action-append helpers.
- **Risks/study notes:** Linear incremental growth may reallocate frequently for very large action sets.

### `sources/base-system/glibc/posix/spawn_int.h`
- **Purpose:** Internal spawn implementation contract.
- **Important symbols/config:** `struct __spawn_action` tag union, xflags (`USE_PATH`, `TRY_SHELL`, `RET_PIDFD`), declarations for `__spawni`, realloc helper, FD validator.
- **Dependencies:** `spawn.h`, `spawn_int_def.h`, `stdbool`.
- **Integration role:** Common internal schema linking public builders to execution backend.
- **Risks/study notes:** ABI-internal; mismatch between tag and union member use would be catastrophic.

### `sources/base-system/glibc/posix/spawn_valid_fd.c`
- **Purpose:** POSIX-compliant FD-range validity test.
- **Important symbols/config:** `__spawn_valid_fd`, `_SC_OPEN_MAX` via `__sysconf`.
- **Dependencies:** internal `__sysconf`, likely branch hints.
- **Integration role:** Shared precheck for spawn file-action builders.
- **Risks/study notes:** Uses configured max-open-files bound, not runtime open/closed status.

### `sources/base-system/glibc/posix/spawnattr_destroy.c`
- **Purpose:** Destroy spawn attributes object (no-op).
- **Important symbols/config:** `__posix_spawnattr_destroy`; weak alias.
- **Dependencies:** none beyond type definitions.
- **Integration role:** API symmetry for attr lifecycle.
- **Risks/study notes:** Safe no-op because attr struct is plain data here.

### `sources/base-system/glibc/posix/spawnattr_getdefault.c`
- **Purpose:** Getter for default-signal set in attrs.
- **Important symbols/config:** `posix_spawnattr_getsigdefault`, `memcpy` from `__sd`.
- **Dependencies:** signal type layout.
- **Integration role:** Read accessor for spawn attr state.
- **Risks/study notes:** No input validation/null checks here.

### `sources/base-system/glibc/posix/spawnattr_getflags.c`
- **Purpose:** Getter for attr flags.
- **Important symbols/config:** `posix_spawnattr_getflags` copies `__flags`.
- **Dependencies:** spawn attr struct.
- **Integration role:** Read accessor.
- **Risks/study notes:** Minimal wrapper.

### `sources/base-system/glibc/posix/spawnattr_getpgroup.c`
- **Purpose:** Getter for process group attr.
- **Important symbols/config:** `posix_spawnattr_getpgroup` copies `__pgrp`.
- **Dependencies:** pid types.
- **Integration role:** Read accessor.
- **Risks/study notes:** No range checks.

### `sources/base-system/glibc/posix/spawnattr_getschedparam.c`
- **Purpose:** Getter for scheduling param attr.
- **Important symbols/config:** `posix_spawnattr_getschedparam`, `memcpy` `__sp`.
- **Dependencies:** `struct sched_param`.
- **Integration role:** Read accessor for scheduler config.
- **Risks/study notes:** Blind copy.

### `sources/base-system/glibc/posix/spawnattr_getschedpolicy.c`
- **Purpose:** Getter for scheduling policy attr.
- **Important symbols/config:** `posix_spawnattr_getschedpolicy` copies `__policy`.
- **Dependencies:** scheduler constants.
- **Integration role:** Read accessor.
- **Risks/study notes:** No validation on getter side.

### `sources/base-system/glibc/posix/spawnattr_getsigmask.c`
- **Purpose:** Getter for signal mask attr.
- **Important symbols/config:** `posix_spawnattr_getsigmask`, `memcpy` from `__ss`.
- **Dependencies:** signal types.
- **Integration role:** Read accessor.
- **Risks/study notes:** Straight copy.

### `sources/base-system/glibc/posix/spawnattr_init.c`
- **Purpose:** Initialize spawn attributes to defaults.
- **Important symbols/config:** `__posix_spawnattr_init` zeroes struct; weak alias.
- **Dependencies:** `memset`.
- **Integration role:** Baseline attr state before setters.
- **Risks/study notes:** Defaults rely on zero representing desired policy/flags.

### `sources/base-system/glibc/posix/spawnattr_setdefault.c`
- **Purpose:** Setter for default-signal set.
- **Important symbols/config:** `__posix_spawnattr_setsigdefault`; weak alias; `memcpy` into `__sd`.
- **Dependencies:** signal types.
- **Integration role:** Writes attr signal-default behavior.
- **Risks/study notes:** No semantic validation of signal set content.

### `sources/base-system/glibc/posix/spawnattr_setflags.c`
- **Purpose:** Setter with validation for attr flags.
- **Important symbols/config:** `ALL_FLAGS` mask incl. GNU bits (`SETSID`, `USEVFORK`, `SETCGROUP`); returns `EINVAL` on unknown bits.
- **Dependencies:** spawn flag constants.
- **Integration role:** Main guardrail for attr flag correctness.
- **Risks/study notes:** Flag whitelist must track header extensions.

### `sources/base-system/glibc/posix/spawnattr_setpgroup.c`
- **Purpose:** Setter for attr process group.
- **Important symbols/config:** `posix_spawnattr_setpgroup` writes `__pgrp`.
- **Dependencies:** pid type.
- **Integration role:** Configures `POSIX_SPAWN_SETPGROUP` payload.
- **Risks/study notes:** No validity checks here.

### `sources/base-system/glibc/posix/spawnattr_setschedparam.c`
- **Purpose:** Setter for scheduling parameters.
- **Important symbols/config:** `posix_spawnattr_setschedparam` copies `struct sched_param`.
- **Dependencies:** scheduling types.
- **Integration role:** Configures `POSIX_SPAWN_SETSCHEDPARAM` payload.
- **Risks/study notes:** No policy-dependent validation.

### `sources/base-system/glibc/posix/spawnattr_setschedpolicy.c`
- **Purpose:** Setter for scheduling policy with validation.
- **Important symbols/config:** accepts only `SCHED_OTHER`, `SCHED_FIFO`, `SCHED_RR`; else `EINVAL`.
- **Dependencies:** scheduler constants.
- **Integration role:** Configures policy part of spawn attrs.
- **Risks/study notes:** Explicitly excludes other policy constants that may exist on some kernels.

### `sources/base-system/glibc/posix/spawnattr_setsigmask.c`
- **Purpose:** Setter for child signal mask.
- **Important symbols/config:** `__posix_spawnattr_setsigmask`; weak alias; `memcpy` into `__ss`.
- **Dependencies:** signal types.
- **Integration role:** Configures `POSIX_SPAWN_SETSIGMASK` payload.
- **Risks/study notes:** No semantic validation.

### `sources/base-system/glibc/posix/spawni.c`
- **Purpose:** Internal spawn executor stub.
- **Important symbols/config:** `__spawni` returns `-1/ENOSYS`; defines `SPAWN_ERROR` (127) per POSIX rationale.
- **Dependencies:** spawn internals.
- **Integration role:** Central backend target for `posix_spawn*` wrappers.
- **Risks/study notes:** In this generic file, all spawn operations fail; real behavior must come from platform-specific implementation.

### `sources/base-system/glibc/posix/spawnp.c`
- **Purpose:** Public `posix_spawnp` entry/version wrappers.
- **Important symbols/config:** `__posix_spawnp` -> `__spawni(..., SPAWN_XFLAGS_USE_PATH)`; compat variant adds `TRY_SHELL`.
- **Dependencies:** spawn internals, shlib compat.
- **Integration role:** PATH-search variant of spawn.
- **Risks/study notes:** Effectiveness depends on non-stub `__spawni`.

### `sources/base-system/glibc/posix/streams-compat.c`
- **Purpose:** Compatibility symbols for obsolete XSI STREAMS APIs.
- **Important symbols/config:** `fattach`, `fdetach`, `getmsg`, `getpmsg`, `putmsg`, `putpmsg` all `ENOSYS`; `isastream` returns `-1` on bad fd else `0`; exported only for GLIBC_2.1..2.30 compat window.
- **Dependencies:** shlib compat, `fcntl`.
- **Integration role:** ABI preservation without implementing STREAMS subsystem.
- **Risks/study notes:** Keeps old binaries linkable while signaling unsupported functionality.

### `sources/base-system/glibc/posix/sysconf.c`
- **Purpose:** Generic `sysconf` implementation with mixed constants and stubs.
- **Important symbols/config:** `__sysconf` switch: returns compile-time constants for some names, delegates to helpers for CPU/page counts, returns `EINVAL` for unknown and `ENOSYS` for many unimplemented names.
- **Dependencies:** limits, NSS buffer constants, sysinfo helpers (`__get_nprocs*`, `__get_phys_pages`).
- **Integration role:** Central runtime configuration query API.
- **Risks/study notes:** Many `_SC_*` values intentionally unimplemented in this generic file; consumers must handle `-1` + errno carefully.

### `sources/base-system/glibc/posix/tar.h`
- **Purpose:** POSIX tar format constants and mode/type definitions.
- **Important symbols/config:** permission bits (`TSUID` etc.), typeflag constants (`REGTYPE`, `DIRTYPE`, ...), magic/version (`TMAGIC`, `TVERSION`), detailed header layout docs.
- **Dependencies:** feature macros only.
- **Integration role:** Shared specification header for tar-aware tools/libs.
- **Risks/study notes:** Header is declarative; correctness relies on consumers honoring documented field sizes/encoding.

### `sources/base-system/glibc/posix/test-errno.c`
- **Purpose:** Regression test ensuring failing calls set expected `errno`.
- **Important symbols/config:** macros `test_wrp*` force errno sentinel and validate return/error pair; broad syscall sample emphasizing deterministic EBADF/EINVAL cases.
- **Dependencies:** many POSIX/syscall headers; support test driver.
- **Integration role:** Guards libc wrappers against errno propagation regressions.
- **Risks/study notes:** Not exhaustive; deliberately avoids EFAULT-only and privilege-sensitive paths.

### `sources/base-system/glibc/posix/test-ssize-max.c`
- **Purpose:** Compile-time test for `SSIZE_MAX` type/value.
- **Important symbols/config:** `_Static_assert` on value relative to `sizeof(ssize_t)`; type check via `extern __typeof(SSIZE_MAX) x`.
- **Dependencies:** limits and sys types.
- **Integration role:** ABI/header correctness check.
- **Risks/study notes:** Pure compile test; runtime is trivial.

### `sources/base-system/glibc/posix/test-vfork.c`
- **Purpose:** Runtime regression for `vfork` stack/return-path correctness.
- **Important symbols/config:** child calls `noop()` before `_exit(NR)` to stress parent return PC handling; parent validates `waitpid` status.
- **Dependencies:** process/wait/error APIs.
- **Integration role:** Detects architecture/runtime breakage in `vfork` semantics.
- **Risks/study notes:** Sensitive to low-level ABI behavior; intentionally minimal logic.

### `sources/base-system/glibc/posix/testfnm.c`
- **Purpose:** `fnmatch` behavior test matrix.
- **Important symbols/config:** array of `{name,pattern,flags,expected}` cases covering `FNM_PATHNAME`, `FNM_PERIOD`, `FNM_CASEFOLD`, character classes, escaping.
- **Dependencies:** `fnmatch.h`, stdio.
- **Integration role:** Regression coverage for wildcard/path matching semantics.
- **Risks/study notes:** Broad edge-case coverage, especially slash and leading-dot handling.

### `sources/base-system/glibc/posix/times.c`
- **Purpose:** Generic `times` implementation stub with argument check.
- **Important symbols/config:** returns `EINVAL` on null buffer, otherwise `ENOSYS`; weak alias.
- **Dependencies:** `<sys/times.h>`.
- **Integration role:** Placeholder interface with minimal contract checking.
- **Risks/study notes:** Distinguishes invalid input from unimplemented backend.

### `sources/base-system/glibc/posix/transbug.c`
- **Purpose:** Regex translation/case-fold regression test across locales.
- **Important symbols/config:** custom `casetable` translation map, `re_compile_pattern`/`re_search`, tests `[[:lower:]]+` vs `[[:upper:]]+` in `C` and `C.UTF-8`.
- **Dependencies:** GNU regex internals (`re_pattern_buffer`, `re_set_syntax`), locales.
- **Integration role:** Verifies equivalence under translation table behavior.
- **Risks/study notes:** Uses legacy GNU regex APIs and manual register handling; good for spotting locale-sensitive regressions.

### `sources/base-system/glibc/posix/tst-_Fork.c`
- **Purpose:** Functional tests for `_Fork` semantics (single-thread and multithread context).
- **Important symbols/config:** checks shared file description offsets/data across parent/child; verifies `_Fork` does **not** run `pthread_atfork` handlers.
- **Dependencies:** glibc support test helpers (`xwrite`, `xwaitpid`, `xpthread_*`, temp files), pthread, signals.
- **Integration role:** Regression guard for standards-compliant `_Fork` behavior distinct from `fork`.
- **Risks/study notes:** Critical invariant: atfork callbacks remain untouched; test explicitly exercises both ST and MT paths.

