# Research: sources/base-system/glibc/misc/atomic_wide_counter.c

Source group: `group-002469-34f4a714f44b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/misc/Makefile`
- **Purpose:** Build manifest for `misc` subdir: exported headers, libc routines, tests, and per-file flags.
- **Important symbols/config:** `headers`, `routines`, `routines_no_fortify`, `tests`, `tests-time64`, `tests-container`; conditional generation via `run-built-tests`, `build-shared`, `PERL`.
- **Dependencies/integration:** Includes `../Makeconfig` and `../Rules`; wires special test env (`LD_PRELOAD`, `MALLOC_TRACE`), links select tests to `librt/libm`.
- **Risks/study notes:** Many routines are generic stubs in this directory; platform sysdeps may override. Flag exceptions (`-fexceptions`, no stack protector for early-init objects) are correctness-critical.

### `sources/base-system/glibc/misc/Versions`
- **Purpose:** Symbol version script for `libc` exports from misc area.
- **Important symbols/config:** Version blocks `GLIBC_2.0`..`GLIBC_2.32`, plus `GLIBC_PRIVATE`; exports legacy APIs (`ecvt`, `hsearch`, `syslog`, etc.) and internal/private hooks.
- **Dependencies/integration:** Governs ABI compatibility and symbol resolution during link/load.
- **Risks/study notes:** Wrong version tagging breaks backward compatibility; private symbols must stay internal despite being visible to libc internals.

### `sources/base-system/glibc/misc/acct.c`
- **Purpose:** Fallback `acct(2)` wrapper.
- **Important symbols/config:** `acct` returns `-1`, sets `errno=ENOSYS`, `stub_warning(acct)`.
- **Dependencies/integration:** Included in generic build unless overridden by sysdeps.
- **Risks/study notes:** Callers must handle unimplemented-accounting environments.

### `sources/base-system/glibc/misc/allocate_once.c`
- **Purpose:** Slow path for thread-safe one-time pointer allocation/publication.
- **Important symbols/config:** `__libc_allocate_once_slow`; weak-CAS loop; acquire/release atomics; optional custom deallocator.
- **Dependencies/integration:** Used by `allocate_once` helper users (e.g., lazy static buffers).
- **Risks/study notes:** Correct memory ordering is central; losing thread frees redundant allocation safely.

### `sources/base-system/glibc/misc/ar.h`
- **Purpose:** Public archive (`ar`) format constants and `struct ar_hdr`.
- **Important symbols/config:** `ARMAG`, `SARMAG`, `ARFMAG`, fixed-width ASCII fields.
- **Dependencies/integration:** Used by tooling/parsers needing classic Unix archive layout.
- **Risks/study notes:** Field sizes are protocol; any change is ABI/file-format breakage.

### `sources/base-system/glibc/misc/atomic_wide_counter.c`
- **Purpose:** 64-bit-like monotonic counter implementation when native 64-bit atomics are unavailable.
- **Important symbols/config:** `__atomic_wide_counter_fetch_add_relaxed`, `__atomic_wide_counter_load_relaxed`; split 31+31-bit scheme with overflow signaling bits.
- **Dependencies/integration:** Compiled only under `!HAVE_64B_ATOMICS`.
- **Risks/study notes:** Concurrency proof is subtle; overflow state machine (S1–S4) must preserve reader snapshot consistency.

### `sources/base-system/glibc/misc/brk.c`
- **Purpose:** Generic fallback for program-break control.
- **Important symbols/config:** global `__curbrk`; `__brk` stub with `ENOSYS`; weak alias `brk`.
- **Dependencies/integration:** `sbrk.c` depends on `__curbrk` and `__brk`.
- **Risks/study notes:** If not overridden, `sbrk/brk` unusable.

### `sources/base-system/glibc/misc/bug-hsearch1.c`
- **Purpose:** Regression test for basic `hcreate/hsearch` behavior.
- **Important symbols/config:** Ensures `ENTER` success and missing-key `FIND` returns `NULL`.
- **Dependencies/integration:** Uses `test-skeleton.c`.
- **Risks/study notes:** Very small-table edge behavior coverage.

### `sources/base-system/glibc/misc/bug18240.c`
- **Purpose:** Regression test for integer-wrap and huge-size behavior in `hcreate`.
- **Important symbols/config:** Tests near `INT_MAX/UINT_MAX`; limits address space via `RLIMIT_AS`.
- **Dependencies/integration:** Exercises `hcreate/hsearch/hdestroy`.
- **Risks/study notes:** Guards against overflow bugs becoming OOM/UB; accepts `ENOMEM` as valid failure.

### `sources/base-system/glibc/misc/chflags.c`
- **Purpose:** Fallback `chflags`.
- **Important symbols/config:** Validates `file!=NULL` (`EINVAL`), else `ENOSYS`.
- **Dependencies/integration:** Stub build path.
- **Risks/study notes:** API present but unsupported on many targets.

### `sources/base-system/glibc/misc/chroot.c`
- **Purpose:** Fallback `chroot`.
- **Important symbols/config:** Always `ENOSYS`, `stub_warning`.
- **Dependencies/integration:** Overridden by platform-specific syscalls where available.
- **Risks/study notes:** Privileged software must detect lack of support.

### `sources/base-system/glibc/misc/daemon.c`
- **Purpose:** BSD-style daemonization helper.
- **Important symbols/config:** `daemon(nochdir,noclose)`: `fork`, `setsid`, optional `chdir("/")`, redirects stdio to verified `/dev/null`.
- **Dependencies/integration:** Uses nocancel I/O wrappers and `device-nrs` major/minor checks.
- **Risks/study notes:** Security/correctness depends on validating opened fd is actual char `/dev/null`.

### `sources/base-system/glibc/misc/dirname.c`
- **Purpose:** XPG `dirname` implementation (may modify input buffer).
- **Important symbols/config:** Handles trailing slashes, root cases, special `//`, returns `"."` static string when no slash.
- **Dependencies/integration:** Declared via `libgen.h`.
- **Risks/study notes:** Caller mutability expectations are critical.

### `sources/base-system/glibc/misc/efgcvt-dbl-macros.h`
- **Purpose:** Parameterization macros for double-precision `ecvt/fcvt/gcvt` templates.
- **Important symbols/config:** `FLOAT_TYPE double`, `NDIGIT_MAX` by `DBL_MANT_DIG`, precomputed `FLOAT_MIN_10_NORM`.
- **Dependencies/integration:** Included by template C files.
- **Risks/study notes:** Compile-time `#error` ensures unsupported FP formats are explicitly handled.

### `sources/base-system/glibc/misc/efgcvt-ldbl-macros.h`
- **Purpose:** Long-double variant macro parameterization.
- **Important symbols/config:** `FUNC_PREFIX q`, larger `MAXDIG`, several `LDBL_MANT_DIG`/`LDBL_MIN_10_EXP` cases.
- **Dependencies/integration:** Feeds long-double template instantiations.
- **Risks/study notes:** Nonstandard long-double ABIs require precomputed constants.

### `sources/base-system/glibc/misc/efgcvt-template.c`
- **Purpose:** Non-reentrant compatibility implementations `__FCVT/__ECVT/__GCVT`.
- **Important symbols/config:** Static fixed buffers + lazily malloc’d larger `FCVT_BUFPTR`; `SPRINTF` formatting path.
- **Dependencies/integration:** Included by dbl/ldbl wrappers; freeres pointer exposed via alias.
- **Risks/study notes:** Non-thread-safe buffer semantics are legacy behavior.

### `sources/base-system/glibc/misc/efgcvt.c`
- **Purpose:** Instantiate double legacy `fcvt/ecvt/gcvt` symbols.
- **Important symbols/config:** Macro bindings then `efgcvt-template.c`; compat symbol mapping for long-double compatibility.
- **Dependencies/integration:** ABI glue for old exported interfaces.
- **Risks/study notes:** Versioning/alias logic is subtle and architecture-ABI dependent.

### `sources/base-system/glibc/misc/efgcvt_r-template.c`
- **Purpose:** Reentrant formatting backend for `*_cvt_r`.
- **Important symbols/config:** `__FCVT_R`, `__ECVT_R`; finite/NaN handling, manual exponent normalization without libm dependency.
- **Dependencies/integration:** Used by both double and long-double instantiations.
- **Risks/study notes:** Buffer length handling and decimal-point/exponent math are edge-case heavy.

### `sources/base-system/glibc/misc/efgcvt_r.c`
- **Purpose:** Instantiate reentrant double `ecvt_r/fcvt_r`.
- **Important symbols/config:** Template include + hidden defs + compat aliases.
- **Dependencies/integration:** Provides exported and internal symbol variants.
- **Risks/study notes:** ABI compatibility with historical `q*` symbols must remain stable.

### `sources/base-system/glibc/misc/err.c`
- **Purpose:** BSD `warn/err` family implementation.
- **Important symbols/config:** `warn`, `warnx`, `err`, `errx`, `vwarn*`, `verr*`; prints `__progname`, preserves errno semantics.
- **Dependencies/integration:** Uses libc internal formatted I/O and hidden defs.
- **Risks/study notes:** Thread-safe stderr locking is explicit; exit-on-error behavior impacts callers.

### `sources/base-system/glibc/misc/err.h`
- **Purpose:** Public declarations for BSD-style error helpers.
- **Important symbols/config:** format/noreturn attributes; long-double redirect includes (`bits/err-ldbl.h`) under ABI conditions.
- **Dependencies/integration:** Public header consumed by apps.
- **Risks/study notes:** ABI redirect macros can alter call targets depending on float ABI.

### `sources/base-system/glibc/misc/error.c`
- **Purpose:** GNU `error()` / `error_at_line()` implementation.
- **Important symbols/config:** global controls `error_print_progname`, `error_message_count`, `error_one_per_line`; cancellation-safe printing in libc build.
- **Dependencies/integration:** Shared with gnulib lineage; weak aliases to exported `error`.
- **Risks/study notes:** Dedup-by-line static state is process-global and not thread-aware; output locking/cancellation rules are nuanced.

### `sources/base-system/glibc/misc/error.h`
- **Purpose:** Public declarations and tunables for GNU `error` APIs.
- **Important symbols/config:** function prototypes + globals; includes compatibility redirect headers depending on long-double ABI.
- **Dependencies/integration:** Used by GNU userland and internal code.
- **Risks/study notes:** Inline redirects may change symbol usage at compile time.

### `sources/base-system/glibc/misc/fchflags.c`
- **Purpose:** Fallback `fchflags`.
- **Important symbols/config:** checks `fd>=0` else `EINVAL`; default `ENOSYS`.
- **Dependencies/integration:** Stub path.
- **Risks/study notes:** Callers may see interface but no kernel support.

### `sources/base-system/glibc/misc/fd_to_filename.c`
- **Purpose:** Build `/proc/self/fd/<n>` or platform prefix path string for an fd.
- **Important symbols/config:** `__fd_to_filename`, `FD_TO_FILENAME_PREFIX`, `_fitoa_word`.
- **Dependencies/integration:** Internal utility for APIs needing pathname fallback from fd.
- **Risks/study notes:** Assumes non-negative fd via `assert`.

### `sources/base-system/glibc/misc/fdatasync.c`
- **Purpose:** Generic `fdatasync` fallback maps to `fsync`.
- **Important symbols/config:** `fdatasync` returns `fsync(fildes)`.
- **Dependencies/integration:** relies on `fsync` implementation/override.
- **Risks/study notes:** If `fsync` is stub, `fdatasync` effectively unimplemented.

### `sources/base-system/glibc/misc/fgetxattr.c`
- **Purpose:** Stub `fgetxattr`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** xattr API surface placeholder.
- **Risks/study notes:** Runtime feature detection required in callers.

### `sources/base-system/glibc/misc/flistxattr.c`
- **Purpose:** Stub `flistxattr`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** xattr list API placeholder.
- **Risks/study notes:** Same as above.

### `sources/base-system/glibc/misc/fremovexattr.c`
- **Purpose:** Stub `fremovexattr`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** xattr mutation placeholder.
- **Risks/study notes:** Same pattern.

### `sources/base-system/glibc/misc/fsetxattr.c`
- **Purpose:** Stub `fsetxattr`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** xattr mutation placeholder.
- **Risks/study notes:** Same pattern.

### `sources/base-system/glibc/misc/fstab.c`
- **Purpose:** BSD-like `/etc/fstab` reader wrappers over `mntent`.
- **Important symbols/config:** stateful singleton `fstab_state`; `getfsent/getfsspec/getfsfile/setfsent/endfsent`; conversion logic to `struct fstab`.
- **Dependencies/integration:** Uses `__setmntent`, `__getmntent_r`, `__hasmntopt`.
- **Risks/study notes:** Global static state is not thread-safe; returned pointers alias internal buffer/state.

### `sources/base-system/glibc/misc/fstab.h`
- **Purpose:** Public BSD fstab API/types/constants.
- **Important symbols/config:** `struct fstab`, `FSTAB_*`, `_PATH_FSTAB`, function prototypes.
- **Dependencies/integration:** Consumed by mount/fs tools.
- **Risks/study notes:** Legacy semantics and string fields require lifetime care.

### `sources/base-system/glibc/misc/fsync.c`
- **Purpose:** Generic fallback `fsync`.
- **Important symbols/config:** stub returns `ENOSYS`; `libc_hidden_def(fsync)`.
- **Dependencies/integration:** Used by `fdatasync`.
- **Risks/study notes:** Overriding sysdeps required for real durability.

### `sources/base-system/glibc/misc/ftruncate.c`
- **Purpose:** Generic fallback `ftruncate`.
- **Important symbols/config:** `__ftruncate` stub + weak alias.
- **Dependencies/integration:** `ftruncate64` forwards here after range check.
- **Risks/study notes:** Stub behavior propagates to 64-bit variant.

### `sources/base-system/glibc/misc/ftruncate64.c`
- **Purpose:** 64-bit-length wrapper around `__ftruncate`.
- **Important symbols/config:** rejects values not representable in `off_t` (`EINVAL`), then delegates.
- **Dependencies/integration:** Bridges LFS/non-LFS builds.
- **Risks/study notes:** On 32-bit off_t, large lengths fail intentionally.

### `sources/base-system/glibc/misc/futimes.c`
- **Purpose:** Stub `futimes`.
- **Important symbols/config:** `__futimes` returns `ENOSYS`, weak alias.
- **Dependencies/integration:** time-setting API placeholder.
- **Risks/study notes:** Stub.

### `sources/base-system/glibc/misc/futimesat.c`
- **Purpose:** Stub `futimesat` with basic argument validation.
- **Important symbols/config:** invalid relative-fd/path combination yields `EBADF`, else `ENOSYS`.
- **Dependencies/integration:** API compatibility layer.
- **Risks/study notes:** Validation matches POSIX-ish semantics before stub failure.

### `sources/base-system/glibc/misc/getauxval.c`
- **Purpose:** Expose auxiliary vector values.
- **Important symbols/config:** `__getauxval2` (bool+out param), fast paths for `AT_HWCAP/AT_HWCAP2`; `__getauxval/getauxval` set `ENOENT` when absent.
- **Dependencies/integration:** Reads dynamic loader globals (`GLRO(dl_auxv)`).
- **Risks/study notes:** `0` return is ambiguous without checking `errno`.

### `sources/base-system/glibc/misc/getclktck.c`
- **Purpose:** Return `times()` tick frequency.
- **Important symbols/config:** `__getclktck` uses `CLK_TCK` if available else `60`.
- **Dependencies/integration:** Legacy utility function.
- **Risks/study notes:** Fallback 60 is heuristic/legacy.

### `sources/base-system/glibc/misc/getdomain.c`
- **Purpose:** `getdomainname` implementation or stub.
- **Important symbols/config:** if `_UTSNAME_DOMAIN_LENGTH`, pulls `u.domainname` from `uname`; else `ENOSYS`.
- **Dependencies/integration:** hidden def for internal calls.
- **Risks/study notes:** Behavior depends at compile time on UTS config.

### `sources/base-system/glibc/misc/getdtsz.c`
- **Purpose:** Fallback `getdtablesize`.
- **Important symbols/config:** `__getdtablesize` returns `ENOSYS`, weak alias.
- **Dependencies/integration:** stub path.
- **Risks/study notes:** Legacy callers should prefer `sysconf(_SC_OPEN_MAX)`.

### `sources/base-system/glibc/misc/gethostid.c`
- **Purpose:** Fallback `gethostid`.
- **Important symbols/config:** returns `-1L`, `ENOSYS`.
- **Dependencies/integration:** stub.
- **Risks/study notes:** Legacy API often unreliable anyway.

### `sources/base-system/glibc/misc/gethostname.c`
- **Purpose:** Fallback `gethostname`.
- **Important symbols/config:** `__gethostname` stub + weak alias.
- **Dependencies/integration:** overridden by sysdeps where syscall exists.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/getloadavg.c`
- **Purpose:** Stub `getloadavg`.
- **Important symbols/config:** always `-1`/`ENOSYS`.
- **Dependencies/integration:** load-average compatibility API.
- **Risks/study notes:** callers must gracefully degrade.

### `sources/base-system/glibc/misc/getpagesize.c`
- **Purpose:** Fallback `getpagesize`.
- **Important symbols/config:** returns `0` and `ENOSYS`; weak alias.
- **Dependencies/integration:** internal symbol `__getpagesize`.
- **Risks/study notes:** returning `0` can be dangerous if callers ignore `errno`.

### `sources/base-system/glibc/misc/getpass.c`
- **Purpose:** Legacy password prompt reader with echo suppression.
- **Important symbols/config:** opens `/dev/tty` if possible; toggles `ECHO|ISIG`; static reusable buffer via `getline`.
- **Dependencies/integration:** uses cleanup handlers and explicit stream locking.
- **Risks/study notes:** `getpass` is historically insecure/deprecated; static buffer and signal handling caveats remain.

### `sources/base-system/glibc/misc/getsysstats.c`
- **Purpose:** Fallback system stats (`get_nprocs*`, page counts).
- **Important symbols/config:** `get_nprocs*` always `1` with link warnings; `get_phys_pages/get_avphys_pages` are `ENOSYS`.
- **Dependencies/integration:** weak aliases to public names.
- **Risks/study notes:** Silent `1` can mislead parallelism logic.

### `sources/base-system/glibc/misc/getttyent.c`
- **Purpose:** Parse `/etc/ttys` entries (BSD interface).
- **Important symbols/config:** global file handle `tf`, global parse delimiter `zapchar`, functions `getttyent/setttyent/endttyent/getttynam`.
- **Dependencies/integration:** uses unlocked stdio with manual locking.
- **Risks/study notes:** Global mutable parser state is non-reentrant and thread-hostile.

### `sources/base-system/glibc/misc/getusershell.c`
- **Purpose:** Implement `getusershell/setusershell/endusershell`.
- **Important symbols/config:** parses `_PATH_SHELLS`, strips comments/whitespace, fallback to `DEFAULT_SHELLS`.
- **Dependencies/integration:** static process-global buffers and cursor.
- **Risks/study notes:** Not thread-safe due to global state; robust fallback behavior when file parse fails.

### `sources/base-system/glibc/misc/getxattr.c`
- **Purpose:** Stub `getxattr`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** xattr API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/gtty.c`
- **Purpose:** Legacy terminal getter API fallback.
- **Important symbols/config:** validates `params` non-NULL else `EINVAL`; otherwise `ENOSYS`.
- **Dependencies/integration:** paired with `stty`, `sgtty.h`.
- **Risks/study notes:** historical interface generally unsupported.

### `sources/base-system/glibc/misc/hash.c`
- **Purpose:** Generic chained-hash table implementation (gnulib-derived, also used inside libc).
- **Important symbols/config:** `Hash_table`, `Hash_tuning`, rehash grow/shrink thresholds, safe hasher/comparator defaults.
- **Dependencies/integration:** uses `next-prime`, overflow checks, optional obstack mode; powers internal lookup structures.
- **Risks/study notes:** Rehash rollback-on-OOM logic is complex; tuning validation fallback to defaults can mask bad settings.

### `sources/base-system/glibc/misc/hsearch.c`
- **Purpose:** Non-reentrant SysV hash API wrappers.
- **Important symbols/config:** single static `struct hsearch_data htab`; delegates to `__hcreate_r/__hsearch_r/__hdestroy_r`.
- **Dependencies/integration:** shares core with `hsearch_r.c`.
- **Risks/study notes:** Global table means non-thread-safe/shared-state behavior.

### `sources/base-system/glibc/misc/hsearch_r.c`
- **Purpose:** Reentrant hash table implementation for `hsearch_r`.
- **Important symbols/config:** `_ENTRY` with cached hash, prime-size table, open addressing + double hashing.
- **Dependencies/integration:** exports `__hcreate_r/__hsearch_r/__hdestroy_r` with weak aliases.
- **Risks/study notes:** No dynamic resize; full table returns `ENOMEM`; key ownership/lifetime is caller-managed.

### `sources/base-system/glibc/misc/ifunc-impl-list.c`
- **Purpose:** Generic stub for IFUNC implementation enumeration.
- **Important symbols/config:** `__libc_ifunc_impl_list` returns 0 entries.
- **Dependencies/integration:** arch-specific files typically provide real implementations.
- **Risks/study notes:** On generic build, introspection tooling sees no IFUNC candidates.

### `sources/base-system/glibc/misc/init-misc.c`
- **Purpose:** Initialize `__progname` / `program_invocation_*`.
- **Important symbols/config:** weak aliases for public variables; `__init_misc` parses `argv[0]`.
- **Dependencies/integration:** used in libc startup path.
- **Risks/study notes:** relies on argv presence; fallback empty strings are safe defaults.

### `sources/base-system/glibc/misc/insremque.c`
- **Purpose:** Implement BSD `insque/remque`.
- **Important symbols/config:** manipulates `struct qelem` forward/back pointers.
- **Dependencies/integration:** declared in `search.h`.
- **Risks/study notes:** Caller must pass correctly embedded `qelem`; no validation.

### `sources/base-system/glibc/misc/ioctl.c`
- **Purpose:** Fallback `ioctl`.
- **Important symbols/config:** `__ioctl` variadic stub `ENOSYS`, weak alias.
- **Dependencies/integration:** overridden by syscall-specific sysdeps.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/lgetxattr.c`
- **Purpose:** Stub `lgetxattr`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** xattr API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/libgen.h`
- **Purpose:** Public `dirname` and XPG `basename` declarations.
- **Important symbols/config:** maps `basename` macro to `__xpg_basename` when this header is included.
- **Dependencies/integration:** controls namespace behavior vs GNU `basename` in `<string.h>`.
- **Risks/study notes:** Including this header can change `basename` semantics in user code.

### `sources/base-system/glibc/misc/listxattr.c`
- **Purpose:** Stub `listxattr`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** xattr API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/llistxattr.c`
- **Purpose:** Stub `llistxattr`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** xattr API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/lremovexattr.c`
- **Purpose:** Stub `lremovexattr`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** xattr API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/lsearch.c`
- **Purpose:** Linear search/insert helpers `lfind/lsearch`.
- **Important symbols/config:** `lsearch` appends via `memcpy` when not found; comparator callback-based.
- **Dependencies/integration:** declared in `search.h`.
- **Risks/study notes:** `base` pointer arithmetic assumes byte-address semantics; no bounds check beyond caller’s `nmemb` capacity management.

### `sources/base-system/glibc/misc/lsetxattr.c`
- **Purpose:** Stub `lsetxattr`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** xattr API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/lutimes.c`
- **Purpose:** Stub `lutimes`.
- **Important symbols/config:** `__lutimes` returns `ENOSYS`, weak alias.
- **Dependencies/integration:** symlink timestamp API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/madvise.c`
- **Purpose:** Fallback `madvise`.
- **Important symbols/config:** `__madvise` stub + weak alias.
- **Dependencies/integration:** private symbol also exported in `GLIBC_PRIVATE`.
- **Risks/study notes:** stub unless arch/sysdep override.

### `sources/base-system/glibc/misc/makedev.c`
- **Purpose:** Out-of-line implementations for device-number macros.
- **Important symbols/config:** defines `__gnu_dev_major/minor/makedev`, weak aliases `gnu_dev_*`.
- **Dependencies/integration:** complements inline macros in `sys/sysmacros.h`.
- **Risks/study notes:** Symbol availability supports ABI when inlines cannot be used.

### `sources/base-system/glibc/misc/mincore.c`
- **Purpose:** Stub `mincore`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** memory residency API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/mkdtemp.c`
- **Purpose:** Secure temp directory creation wrapper.
- **Important symbols/config:** calls `__gen_tempname(...,__GT_DIR)` and returns template on success.
- **Dependencies/integration:** shared tempname backend with `mkstemp*`.
- **Risks/study notes:** Caller must provide mutable template ending in `XXXXXX`.

### `sources/base-system/glibc/misc/mkostemp.c`
- **Purpose:** Create temp file with caller-specified `open` flags.
- **Important symbols/config:** `mkostemp` -> `__gen_tempname(...,flags,__GT_FILE)`; may alias to `mkostemp64`.
- **Dependencies/integration:** depends on `O_LARGEFILE` configuration.
- **Risks/study notes:** Flag filtering/preservation handled in backend.

### `sources/base-system/glibc/misc/mkostemp64.c`
- **Purpose:** LFS-specific `mkostemp64` implementation.
- **Important symbols/config:** compiled only when `O_LARGEFILE` nonzero; forces `flags|O_LARGEFILE`.
- **Dependencies/integration:** otherwise provided as alias in `mkostemp.c`.
- **Risks/study notes:** Conditional compilation affects symbol provenance.

### `sources/base-system/glibc/misc/mkostemps.c`
- **Purpose:** `mkostemp` variant with fixed suffix length.
- **Important symbols/config:** validates `suffixlen>=0` else `EINVAL`; calls `__gen_tempname`.
- **Dependencies/integration:** alias to `mkostemps64` when no largefile distinction.
- **Risks/study notes:** Caller must ensure `XXXXXX` before suffix region.

### `sources/base-system/glibc/misc/mkostemps64.c`
- **Purpose:** LFS `mkostemps64`.
- **Important symbols/config:** same as above plus `O_LARGEFILE`.
- **Dependencies/integration:** built only if needed by ABI.
- **Risks/study notes:** same suffix validation caveat.

### `sources/base-system/glibc/misc/mkstemp.c`
- **Purpose:** Standard secure temp file creation.
- **Important symbols/config:** `mkstemp` delegates to `__gen_tempname`.
- **Dependencies/integration:** may alias to `mkstemp64`.
- **Risks/study notes:** safe alternative to `mktemp`.

### `sources/base-system/glibc/misc/mkstemp64.c`
- **Purpose:** LFS `mkstemp64`.
- **Important symbols/config:** forces `O_LARGEFILE` when distinct.
- **Dependencies/integration:** conditional compilation by `O_LARGEFILE`.
- **Risks/study notes:** same template constraints.

### `sources/base-system/glibc/misc/mkstemps.c`
- **Purpose:** `mkstemp` with suffix support.
- **Important symbols/config:** checks `suffixlen>=0`, calls backend with zero flags.
- **Dependencies/integration:** may alias to `mkstemps64`.
- **Risks/study notes:** invalid suffix length returns `EINVAL`.

### `sources/base-system/glibc/misc/mkstemps64.c`
- **Purpose:** LFS `mkstemps64`.
- **Important symbols/config:** uses `O_LARGEFILE`, validates suffix.
- **Dependencies/integration:** only built when largefile flag meaningful.
- **Risks/study notes:** same as above.

### `sources/base-system/glibc/misc/mktemp.c`
- **Purpose:** Legacy insecure temp-name generator.
- **Important symbols/config:** `__mktemp` uses backend in no-create mode, empties template on failure; link warning discourages use.
- **Dependencies/integration:** weak alias to `mktemp`.
- **Risks/study notes:** race-prone by design; callers should migrate to `mkstemp/mkdtemp`.

### `sources/base-system/glibc/misc/mlock.c`
- **Purpose:** Stub `mlock`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** memory-lock API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/mlockall.c`
- **Purpose:** Stub `mlockall`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/mmap.c`
- **Purpose:** Fallback `mmap`.
- **Important symbols/config:** `__mmap` returns `MAP_FAILED`, `ENOSYS`; weak alias.
- **Dependencies/integration:** `mmap64` delegates here after offset checks.
- **Risks/study notes:** must be overridden for usable virtual memory APIs.

### `sources/base-system/glibc/misc/mmap64.c`
- **Purpose:** 64-bit offset wrapper around `__mmap`.
- **Important symbols/config:** checks castability to `off_t`, else `EOVERFLOW`.
- **Dependencies/integration:** weak alias `mmap64`.
- **Risks/study notes:** large offsets unavailable on narrow `off_t` targets.

### `sources/base-system/glibc/misc/mntent.c`
- **Purpose:** Non-reentrant `getmntent` wrapper with lazy shared buffer allocation.
- **Important symbols/config:** static `mntent_buffer` allocated via `allocate_once`.
- **Dependencies/integration:** delegates to `__getmntent_r`.
- **Risks/study notes:** global buffer means non-thread-safe return storage reuse.

### `sources/base-system/glibc/misc/mntent.h`
- **Purpose:** Public mount-table API declarations and constants.
- **Important symbols/config:** `struct mntent`, `setmntent/getmntent/getmntent_r/addmntent/endmntent/hasmntopt`.
- **Dependencies/integration:** used by mount parsing/writing utilities.
- **Risks/study notes:** pointer fields refer into caller-provided/shared buffers.

### `sources/base-system/glibc/misc/mntent_r.c`
- **Purpose:** Reentrant parser/writer for mtab/fstab-style entries.
- **Important symbols/config:** `__setmntent`, `__getmntent_r`, `__addmntent`, `__hasmntopt`; escape decoding (`\040`, etc.), autofs-ignore handling.
- **Dependencies/integration:** backend for both `mntent.c` and `fstab.c`.
- **Risks/study notes:** Line truncation handling and escape parsing are correctness-sensitive.

### `sources/base-system/glibc/misc/mprotect.c`
- **Purpose:** Stub `mprotect`.
- **Important symbols/config:** `__mprotect` returns `ENOSYS`, weak alias.
- **Dependencies/integration:** mmap API family placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/msync.c`
- **Purpose:** Stub `msync`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** mmap sync API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/munlock.c`
- **Purpose:** Stub `munlock`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** memory-lock API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/munlockall.c`
- **Purpose:** Stub `munlockall`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** memory-lock API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/munmap.c`
- **Purpose:** Stub `munmap`.
- **Important symbols/config:** `__munmap` `ENOSYS`, weak alias.
- **Dependencies/integration:** mmap family placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/next-prime.c`
- **Purpose:** Utility to find next odd prime-ish size for hash tables.
- **Important symbols/config:** `is_prime`, `next_prime`; skips very small values in non-gettext builds.
- **Dependencies/integration:** used by generic `hash.c` sizing.
- **Risks/study notes:** Returns `SIZE_MAX` sentinel if no larger prime candidate fits.

### `sources/base-system/glibc/misc/preadv.c`
- **Purpose:** Stub `preadv`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** vectored I/O API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/preadv2.c`
- **Purpose:** Stub `preadv2`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** newer vectored I/O API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/preadv64.c`
- **Purpose:** Stub `preadv64`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** LFS vectored I/O placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/preadv64v2.c`
- **Purpose:** Stub `preadv64v2`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** LFS+flags vectored I/O placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/pselect.c`
- **Purpose:** Stub `pselect`.
- **Important symbols/config:** `__pselect` returns `ENOSYS`, weak alias.
- **Dependencies/integration:** select-family placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/ptrace.c`
- **Purpose:** Stub `ptrace` with request argument-shape validation.
- **Important symbols/config:** parses variadic args per request enum, rejects unknown requests with `EINVAL`, otherwise `ENOSYS`.
- **Dependencies/integration:** keeps ABI/calling-contract compatibility even without syscall backend.
- **Risks/study notes:** typo-like `PTRACE_GETFPGEGS` branch suggests portability macros need scrutiny.

### `sources/base-system/glibc/misc/pwritev.c`
- **Purpose:** Stub `pwritev`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** vectored I/O API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/pwritev2.c`
- **Purpose:** Stub `pwritev2`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** vectored I/O API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/pwritev64.c`
- **Purpose:** Stub `pwritev64`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** LFS vectored I/O placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/pwritev64v2.c`
- **Purpose:** Stub `pwritev64v2`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** LFS+flags vectored I/O placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/qefgcvt.c`
- **Purpose:** Long-double legacy `qecvt/qfcvt/qgcvt` instantiation.
- **Important symbols/config:** includes ldbl macro set + template; versioned symbol mapping for compat mode.
- **Dependencies/integration:** ABI bridge for historic `q*` APIs.
- **Risks/study notes:** long-double ABI variations strongly affect symbol versioning.

### `sources/base-system/glibc/misc/qefgcvt_r.c`
- **Purpose:** Reentrant long-double `qecvt_r/qfcvt_r`.
- **Important symbols/config:** template instantiation with hidden defs and versioning.
- **Dependencies/integration:** complements non-reentrant `qefgcvt.c`.
- **Risks/study notes:** same ABI sensitivity.

### `sources/base-system/glibc/misc/readv.c`
- **Purpose:** Stub `readv`.
- **Important symbols/config:** `__readv` returns `ENOSYS`, weak alias.
- **Dependencies/integration:** base for vectored read API.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/reboot.c`
- **Purpose:** Stub `reboot`.
- **Important symbols/config:** ignores arg, returns `ENOSYS`.
- **Dependencies/integration:** compatibility API placeholder.
- **Risks/study notes:** privileged management tools must handle unsupported path.

### `sources/base-system/glibc/misc/regexp.c`
- **Purpose:** Compatibility implementation for removed `<regexp.h>` APIs (`step`, `advance`, globals `loc1/loc2/locs`).
- **Important symbols/config:** enabled only for `SHLIB_COMPAT(GLIBC_2_0, GLIBC_2_23)`.
- **Dependencies/integration:** internally maps to POSIX regex (`regexec`) and exports compat symbols.
- **Risks/study notes:** legacy-only surface maintained for old binaries, not new source use.

### `sources/base-system/glibc/misc/regexp.h`
- **Purpose:** Hard deprecation header for obsolete API.
- **Important symbols/config:** emits compile-time `#error` directing users to `<regex.h>`.
- **Dependencies/integration:** prevents new code from using withdrawn interface.
- **Risks/study notes:** intentional source break to enforce migration.

### `sources/base-system/glibc/misc/remap_file_pages.c`
- **Purpose:** Stub `remap_file_pages`.
- **Important symbols/config:** `__remap_file_pages` `ENOSYS`, weak alias.
- **Dependencies/integration:** memory mapping API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/removexattr.c`
- **Purpose:** Stub `removexattr`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** xattr API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/revoke.c`
- **Purpose:** Stub `revoke`.
- **Important symbols/config:** `__revoke` `ENOSYS`, weak alias.
- **Dependencies/integration:** BSD-style descriptor revocation placeholder.
- **Risks/study notes:** rarely supported API.

### `sources/base-system/glibc/misc/sbrk.c`
- **Purpose:** `sbrk` implementation built over `__brk` and `__curbrk`.
- **Important symbols/config:** handles inner-libc namespace restrictions (`SHARED && !IS_IN(rtld)`), overflow checks, zero-increment query.
- **Dependencies/integration:** tightly coupled with startup/init and `brk.c`/sysdeps overrides.
- **Risks/study notes:** old API with global process memory side effects; overflow guards are critical.

### `sources/base-system/glibc/misc/search.h`
- **Purpose:** Public declarations for SysV/BSD search APIs (`hsearch`, `tsearch`, `lsearch`, `insque`).
- **Important symbols/config:** `ENTRY`, `ACTION`, `VISIT`, `struct hsearch_data`, callback typedefs.
- **Dependencies/integration:** contract header for many implementation files in this dir.
- **Risks/study notes:** mixed legacy/GNU extensions; opaque structure usage must match implementation expectations.

### `sources/base-system/glibc/misc/select.c`
- **Purpose:** Stub `select`.
- **Important symbols/config:** `__select` returns `ENOSYS`, weak alias.
- **Dependencies/integration:** select-family placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/setdomain.c`
- **Purpose:** Stub `setdomainname`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** privileged API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/setegid.c`
- **Purpose:** Stub `setegid`.
- **Important symbols/config:** returns `ENOSYS`; hidden def.
- **Dependencies/integration:** credential API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/seteuid.c`
- **Purpose:** Stub `seteuid`.
- **Important symbols/config:** returns `ENOSYS`; hidden def.
- **Dependencies/integration:** credential API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/sethostid.c`
- **Purpose:** Stub `sethostid`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** legacy host-id API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/sethostname.c`
- **Purpose:** Stub `sethostname`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** privileged API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/setregid.c`
- **Purpose:** Stub `setregid`.
- **Important symbols/config:** `__setregid` `ENOSYS`, weak alias.
- **Dependencies/integration:** credential API placeholder.
- **Risks/study notes:** signature parameter names appear swapped vs comment, but stub ignores both.

### `sources/base-system/glibc/misc/setreuid.c`
- **Purpose:** Stub `setreuid`.
- **Important symbols/config:** `__setreuid` `ENOSYS`, weak alias.
- **Dependencies/integration:** credential API placeholder.
- **Risks/study notes:** signature naming mismatch vs comment similarly present.

### `sources/base-system/glibc/misc/setxattr.c`
- **Purpose:** Stub `setxattr`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** xattr API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/sgtty.h`
- **Purpose:** Legacy terminal control declarations.
- **Important symbols/config:** forward-decl `struct sgttyb`; prototypes `gtty/stty`.
- **Dependencies/integration:** includes `sys/ioctl.h`; tied to stub behavior on unsupported systems.
- **Risks/study notes:** historical API mostly obsolete.

### `sources/base-system/glibc/misc/single_threaded.c`
- **Purpose:** Define `__libc_single_threaded` indicator for optimization paths.
- **Important symbols/config:** static linking initializes to `1`; shared builds initialize elsewhere.
- **Dependencies/integration:** exported via `<sys/single_threaded.h>` and hidden internal alias.
- **Risks/study notes:** Consumers must treat as runtime state, not compile-time constant in shared contexts.

### `sources/base-system/glibc/misc/sstk.c`
- **Purpose:** Legacy `sstk` compat symbol implementation.
- **Important symbols/config:** compiled only for `SHLIB_COMPAT(GLIBC_2_0, GLIBC_2_32)`; returns `ENOSYS`.
- **Dependencies/integration:** compat-only ABI retention.
- **Risks/study notes:** Exists for old binaries; function is obsolete.

### `sources/base-system/glibc/misc/stab.h`
- **Purpose:** Provide GNU stab enum values from `bits/stab.def`.
- **Important symbols/config:** `__GNU_STAB__`, `enum __stab_debug_code`.
- **Dependencies/integration:** debug-format constants for toolchain compatibility.
- **Risks/study notes:** Generated enum relies on included def file consistency.

### `sources/base-system/glibc/misc/stty.c`
- **Purpose:** Legacy terminal setter API fallback.
- **Important symbols/config:** validates `params`, else `EINVAL`; then `ENOSYS`.
- **Dependencies/integration:** pairs with `gtty`.
- **Risks/study notes:** obsolete interface.

### `sources/base-system/glibc/misc/swapoff.c`
- **Purpose:** Stub `swapoff`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** swap management placeholder.
- **Risks/study notes:** privileged API often unavailable in generic layer.

### `sources/base-system/glibc/misc/swapon.c`
- **Purpose:** Stub `swapon`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** swap management placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/sync.c`
- **Purpose:** Stub `sync`.
- **Important symbols/config:** sets `errno=ENOSYS` in `void` function.
- **Dependencies/integration:** API placeholder.
- **Risks/study notes:** unusual for `void` API; callers cannot read return status.

### `sources/base-system/glibc/misc/syncfs.c`
- **Purpose:** Stub `syncfs`.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** filesystem sync API placeholder.
- **Risks/study notes:** stub.

### `sources/base-system/glibc/misc/syscall.c`
- **Purpose:** Generic variadic `syscall` fallback.
- **Important symbols/config:** always `ENOSYS`.
- **Dependencies/integration:** architecture-specific syscall trampolines normally override.
- **Risks/study notes:** if not overridden, low-level syscall escape hatch unavailable.

### `sources/base-system/glibc/misc/syscall.h`
- **Purpose:** Thin include shim.
- **Important symbols/config:** just includes `<sys/syscall.h>`.
- **Dependencies/integration:** local compatibility include point.
- **Risks/study notes:** no logic; used for namespace/layout consistency.

