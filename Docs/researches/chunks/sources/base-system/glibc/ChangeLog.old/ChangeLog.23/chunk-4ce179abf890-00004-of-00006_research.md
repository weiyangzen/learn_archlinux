# Chunk Research Report

- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.23`
- Chunk: `chunk-4ce179abf890-00004-of-00006`
- Byte range: `786432-1048576` (262,144 bytes)
- Observed span inside changelog text: roughly 2021-04-23 through 2021-05-06 entries
- Entry count in this chunk: 78 commit blocks with visible `COMMIT:` lines, plus one leading partial block without a visible `COMMIT:` label

## 1) Visible APIs / ABI-Surface Changes

This chunk is dominated by the glibc 2.34-era migration of `nptl`/threading and semaphore entry points from `libpthread` into `libc`, while preserving ABI via compatibility symbols.

### 1.1 Newly exposed or explicitly added APIs

- `execveat` wrapper added (GNU extension):
  - `posix/execveat.c` (new)
  - `sysdeps/unix/sysv/linux/execveat.c` (new)
  - `posix/unistd.h`: `[__USE_GNU](execveat): New function`
  - `posix/tst-execveat.c` (new test)
  - `NEWS`, `posix/Versions`, architecture `libc.abilist` files updated

### 1.2 Major symbol migration pattern (`libpthread` -> `libc`)

Across many commits, functions are removed/rebound in `nptl/*.c` and reintroduced with:
- `versioned_symbol` additions/changes
- `compat_symbol` additions guarded by `OTHER_SHLIB_COMPAT (...)`
- occasional `libc_hidden_ver` / `libc_hidden_proto`
- synchronized per-arch `libc.abilist` and `libpthread.abilist` updates

Moved API families visible in this chunk include:
- Barriers: `pthread_barrier_wait`, `pthread_barrier_init`, `pthread_barrier_destroy`, plus leading partial entry for `pthread_barrierattr_destroy`
- POSIX semaphores: `sem_wait`, `sem_trywait`, `sem_timedwait`, `sem_clockwait`, `sem_post`, `sem_init`, `sem_getvalue`, `sem_destroy`, `sem_unlink`, `sem_open`, `sem_close`
- Cancellation related surface: `pthread_testcancel`; async-cancel internals consolidated
- Scheduling/compat: `pthread_yield` migrated as compatibility symbol
- RW locks + attributes: `pthread_rwlock_*` and `pthread_rwlockattr_*` variants (including clock/timed paths)
- C11 thread APIs: `call_once`, `cnd_*`, `mtx_*`, `thrd_exit`, `tss_*`
- Spin locks: `pthread_spin_init`, `pthread_spin_lock`, `pthread_spin_trylock`, `pthread_spin_unlock`

### 1.3 Removals from `libpthread`

- `nptl: Remove __h_errno_location from libpthread` (`nptl/herrno.c` deleted)
- `nptl: Remove __res_state from libpthread` (`nptl/res.c` deleted)

### 1.4 Other exposed constants/macros/signatures

- Syscall list refresh for Linux 5.12 adds `__NR_mount_setattr` in many `arch-syscall.h` files.
- New warning-control attribute macro family in `misc/sys/cdefs.h`:
  - `__attr_access_none` variants keyed by GCC version checks.
- `pthread_setspecific` declarations adjusted (NPTL/HTL headers) and test updates to satisfy GCC 11 diagnostics.

## 2) Configuration / Build / Data Changes

### 2.1 Build-system knobs for pthread-in-libc transition

Commit `ad201afe...` adds build/config machinery:
- `pthread-in-libc`
- `libpthread-routines-var`
- `librt-routines-var`

Touched config/build files include:
- `Makeconfig`, `config.h.in`, `config.make.in`, `configure`, `configure.ac`
- Hurd-specific configure scripts
- `rt/Makefile`, `sysdeps/pthread/Makefile`

### 2.2 ABI listing churn across architectures

The chunk repeatedly updates `sysdeps/unix/sysv/linux/*/{libc,libpthread}.abilist` across many architectures (`aarch64`, `x86_64`, `riscv`, `s390`, `powerpc`, `mips`, etc.). This is a data-level ABI contract update driven by symbol relocation.

### 2.3 Performance/multiarch data and dispatch changes

- x86: optimized implementations for `memchr` (`avx2`, `evex`) and `strchr` (`avx2`, `evex`), plus benchmark expansions.
- x86 cache tuning: `rep_movsb_threshold` set to `2112` for FSRM-capable processors.
- powerpc64le POWER10 additions:
  - new assembly sources for `memset`, `memcpy`, `memmove`
  - IFUNC list updates (`ifunc-impl-list.c` etc.)
  - new POWER10 log multiarch files (`e_log*`, `w_log.c`) and related configure glue.

### 2.4 Tooling/data refresh

- Linux 5.12 syscall list update (`syscall-names.list`, arch syscall headers).
- Kernel constant test baseline update to 5.12 (`tst-mman-consts.py`).
- Build-many script branch/toolchain references updated for Linux 5.12/GCC 11.
- ULPS regenerated on `x86_64` with `-march=native`.

## 3) Control Flow / Behavioral Mechanics (as inferable from changelog)

Because this is a changelog chunk (not full source), control flow is inferred from function-level change notes:

- **Symbol resolution flow is intentionally redirected**:
  - public entry points now resolve from `libc` (via `versioned_symbol`) while old symbol versions remain reachable through `compat_symbol` compatibility wiring for `libpthread` consumers.

- **Cancellation flow is simplified and centralized** (`ce0b7961...`):
  - async cancel enable/disable logic moved into common libc-side implementation,
  - duplicate per-library macro paths (`LIBC_CANCEL_ASYNC/RESET` variants, `__libc_*`, `__librt_*`) removed,
  - low-level futex cancel wait helpers updated accordingly.

- **Static TLS init path moved toward loader (`ld.so`) ownership** (`7cbf1c84...`):
  - initialization helpers moved/renamed between `nptl` and `elf` components,
  - `dl_main` and TLS slot update/allocation helpers modified,
  - indicates startup/runtime control-flow shift earlier into dynamic loader execution.

- **Filesystem call path cleanup** (`77c1573d...`):
  - `fchmodat`/`fexecve` switched from `snprintf`-based fd path construction to shared helper (`fd_to_filename.h`), reducing ad-hoc formatting paths.

## 4) Dependency Landscape

- Linux syscall surface and kernel-version expectations (notably 5.12).
- GCC version behavior (10/11) influences header attributes and test-code adjustments.
- Cross-library coupling among `libc`, `libpthread`, `librt`, `ld.so` is explicit in this chunk.
- Heavy architecture-specific dependencies via multiarch/IFUNC and per-arch ABI lists.

## 5) Risks and Potential Regression Areas

- **ABI/symbol-version risk**: massive symbol moves across `libpthread` and `libc` can break runtime linking if any `compat_symbol`/`versioned_symbol` mapping is incomplete on a given architecture.
- **Cross-DSO behavior risk**: cancellation and TLS ownership shifts between `nptl` and loader code can cause subtle startup, cancellation-window, or threading regressions.
- **Arch skew risk**: large synchronized `.abilist` edits and multiarch IFUNC changes are prone to architecture-specific omissions.
- **Performance correctness tradeoff risk**: newly optimized assembly/IFUNC paths (x86/powerpc POWER10) can regress corner-case semantics if not fully covered by tests.
- **Toolchain warning-suppression risk**: attribute/macros added for GCC diagnostics may conceal real issues if overapplied.

## 6) Unresolved / Cross-Chunk References

These items are incomplete within this byte slice and require adjacent chunks for full context:

- **Leading partial commit**: chunk starts with `MIT: bbacf0f56...` and `nptl: Move pthread_barrierattr_destroy into libc` but lacks the standard preceding date line and visible `COMMIT:` line format; this entry clearly began before byte `786432`.
- **Trailing partial commit**: chunk ends mid-line (`.../powerpc/powerp`), inside commit `ce4b3b7b...` (`Move pthread_spin_init, Move pthread_spin_unlock into libc`), so its file list/closure continues past byte `1048576`.
- Any final validation of complete file lists, full function marker sets, and exact end-of-entry boundaries for the first/last commit in this chunk must be resolved from neighboring chunks.

## 7) Quick Quantitative Signals (from this chunk text)

- Approx commit blocks with explicit `COMMIT:`: 78
- `Move ... into libc` commit titles: 49
- Top touched tree: `sysdeps` (dominant), then `nptl`
- New files mentioned: 16
- Deleted files mentioned: 4 (`nptl/libc-cancellation.c`, `sysdeps/nptl/librt-cancellation.c`, `nptl/herrno.c`, `nptl/res.c`)

