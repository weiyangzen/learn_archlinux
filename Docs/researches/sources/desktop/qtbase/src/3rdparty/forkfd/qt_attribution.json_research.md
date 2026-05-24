# Research: sources/desktop/qtbase/src/3rdparty/forkfd/qt_attribution.json

Source group: `group-013895-749594088e02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/forkfd/LICENSE`
- **Purpose:** Declares MIT license terms for bundled `forkfd` third-party code.
- **Important symbols/configuration:** None (legal text only).
- **Dependencies:** None.
- **Integration role:** Defines redistribution/warranty terms that Qt must preserve when shipping this subtree.
- **Risks:** Compliance risk if copyright + permission notice is omitted in redistributed binaries/sources.
- **Study notes:** Standard MIT grant + “AS IS” disclaimer.

## `sources/desktop/qtbase/src/3rdparty/forkfd/REUSE.toml`
- **Purpose:** REUSE metadata mapping license/copyright to files (`forkfd*`).
- **Important symbols/configuration:** `version = 1`; annotation with `SPDX-License-Identifier = "MIT"` and combined `SPDX-FileCopyrightText`.
- **Dependencies:** REUSE/SPDX tooling conventions.
- **Integration role:** Enables automated license scanning/compliance reporting for this subtree.
- **Risks:** Path glob is broad but simple; if files are renamed outside `forkfd*`, annotation may no longer apply.
- **Study notes:** `precedence = "closest"` means local annotation should win for matching files.

## `sources/desktop/qtbase/src/3rdparty/forkfd/forkfd.c`
- **Purpose:** Core cross-platform implementation of fd-based child lifecycle APIs: `forkfd`, `vforkfd`, `spawnfd`, `forkfd_wait4`, `forkfd_close`.
- **Important symbols/configuration:**
  - Build toggles: `FORKFD_NO_FORKFD`, `FORKFD_NO_SPAWNFD`, `FORKFD_DISABLE_FORK_FALLBACK`.
  - Capability macros: `HAVE_WAIT4`, `HAVE_WAITID`, `HAVE_PIPE2`, `HAVE_EVENTFD`, `HAVE_BROKEN_WAITID`.
  - Runtime state: global `children` registry (`SmallArray` + chained `BigArray`), `forkfd_status`, `old_sigaction`, `pthread_once`.
  - Key helpers: `allocateInfo`, `reapChildProcesses`, `tryReaping`, `create_pipe`, `forkfd_initialize`.
- **Dependencies:** POSIX process/signal/wait APIs (`fork`, `wait4/waitid/waitpid`, `sigaction`, `pipe/pipe2`, `fcntl`, `posix_spawn*`), optional Linux/FreeBSD backends via included `.c` files, atomics abstraction header.
- **Integration role:** Provides a pollable/readable fd abstraction for child exit notifications used by Qt Core on Unix-like systems, with system-backend fast paths and pipe-based fallback.
- **Risks:**
  - Explicitly documented SIGCHLD handler race around `sigaction` old-handler copy.
  - Signal-path complexity and async-signal-safety constraints are high-risk maintenance areas.
  - `FIXME` comments in reaping path (“what if `tryReaping` returns false?”) indicate unresolved edge handling.
  - `cleanup()` is intentionally not thread-safe at shutdown.
  - Fallback semantics depend on signal delivery and per-process global handler chaining.
- **Study notes:** Read in this order: public entrypoints (`forkfd`/`vforkfd`/`spawnfd`) -> allocation/reaping model -> platform include tail (`forkfd_freebsd.c`/`forkfd_linux.c`) -> wait path (`forkfd_wait4`).

## `sources/desktop/qtbase/src/3rdparty/forkfd/forkfd.h`
- **Purpose:** Public C API and flags for forkfd subsystem.
- **Important symbols/configuration:**
  - Flags: `FFD_CLOEXEC`, `FFD_NONBLOCK`, `FFD_USE_FORK`; spawn flag `FFD_SPAWN_SEARCH_PATH`.
  - Special return: `FFD_CHILD_PROCESS`.
  - Wait options: `FFDW_NOHANG`, `FFDW_NOWAIT`.
  - Data contract: `struct forkfd_info { code, status }`.
  - APIs: `forkfd`, `vforkfd`, `forkfd_wait4`, inline `forkfd_wait`, `forkfd_close`, optional `spawnfd`.
- **Dependencies:** `<fcntl.h>`, `<stdint.h>`, `<sys/wait.h>`, `<unistd.h>`, `<spawn.h>` (conditional).
- **Integration role:** Stable interface boundary consumed by Qt/other C/C++ call sites.
- **Risks:** Flag namespace reuses `O_RDWR` for `FFD_SPAWN_SEARCH_PATH`; works internally but worth careful call-site handling.
- **Study notes:** API is intentionally minimal; behavior details are in `forkfd.c` docs/comments.

## `sources/desktop/qtbase/src/3rdparty/forkfd/forkfd_atomic.h`
- **Purpose:** Selects atomic backend (`forkfd_c11.h` or `forkfd_gcc.h`) and enforces availability.
- **Important symbols/configuration:** Include gate and compile-time error if `FFD_ATOMIC_RELAXED` not defined.
- **Dependencies:** Compiler/language feature detection (`__cplusplus`, `__STDC_VERSION__`, `__GNUC__`).
- **Integration role:** Central portability shim used by all concurrency-sensitive parts of forkfd.
- **Risks:** Preprocessor condition uses bitwise `&` instead of logical `&&`; usually functional with `defined(...)` values, but non-idiomatic and brittle.
- **Study notes:** Ensure chosen backend exports the exact macro surface used in `forkfd.c`.

## `sources/desktop/qtbase/src/3rdparty/forkfd/forkfd_c11.h`
- **Purpose:** Implements atomic abstraction using C11 `<stdatomic.h>` or C++11 `<atomic>`.
- **Important symbols/configuration:** `ffd_atomic_int`, `ffd_atomic_pointer(type)`, memory-order constants, wrappers for load/store/exchange/CAS/add-fetch.
- **Dependencies:** C11/C++11 atomic support; `__cpp_lib_atomic_value_initialization` branch for init macro.
- **Integration role:** Preferred modern backend for thread-safe PID registry and state flags.
- **Risks:** Mixed C/C++ macro surface depends on consistent `atomic_*_explicit` availability; portability hinges on toolchain conformance.
- **Study notes:** Memory ordering is mostly relaxed/acquire/release; no seq-cst usage.

## `sources/desktop/qtbase/src/3rdparty/forkfd/forkfd_freebsd.c`
- **Purpose:** FreeBSD-specific system backend using process descriptors (`pdfork`/`pdgetpid`) as native forkfd.
- **Important symbols/configuration:**
  - `system_forkfd_state` runtime capability tracking (version-dependent init).
  - Backend hooks: `system_has_forkfd`, `system_forkfd`, `system_forkfd_wait`.
  - Requires `HAVE_WAITID`.
- **Dependencies:** `<sys/procdesc.h>`, `wait4`, `fcntl`, atomic shim.
- **Integration role:** Overrides generic fallback when PROCDESC is available, giving kernel-native fd process tracking.
- **Risks:** Runtime detection logic differs for FreeBSD 9 vs >=10; behavior tied to kernel feature availability and errno interpretation.
- **Study notes:** Wait path maps forkfd wait flags to wait options and honors fd nonblocking mode.

## `sources/desktop/qtbase/src/3rdparty/forkfd/forkfd_gcc.h`
- **Purpose:** Atomic abstraction backend via GCC/Clang builtins.
- **Important symbols/configuration:** Uses `__atomic*` on newer compilers; fallback to `__sync*` on older ones.
- **Dependencies:** GNU-family compiler feature/version macros.
- **Integration role:** Enables forkfd atomics on non-C11 toolchains.
- **Risks:** In the legacy-compiler branch, macro names are `ffd_atomic_load_n`/`store_n` etc., while main code expects `ffd_atomic_load`/`store`; this looks like a compatibility hazard on very old compilers.
- **Study notes:** Modern branch is straightforward; legacy path deserves compile validation if old toolchains are in scope.

## `sources/desktop/qtbase/src/3rdparty/forkfd/forkfd_linux.c`
- **Purpose:** Linux-specific native backend using `clone` + `CLONE_PIDFD` and `waitid(P_PIDFD, ...)`.
- **Important symbols/configuration:**
  - Feature constants: `CLONE_PIDFD`, `P_PIDFD`, `SYSTEM_FORKFD_CAN_VFORK`.
  - Runtime probe: `detect_clone_pidfd_support()` via errno behavior on `waitid`.
  - Syscall wrappers: `sys_waitid` (raw syscall for rusage), `sys_clone` (arch-specific syscall signatures).
  - Backend hooks: `system_has_forkfd`, `system_forkfd`, `system_vforkfd`, `system_forkfd_wait`.
- **Dependencies:** Linux syscalls (`clone`, `waitid`), libc headers, atomic shim.
- **Integration role:** Provides more direct fd-based child handling than pipe fallback, including `vforkfd` semantics with `CLONE_VFORK|CLONE_VM`.
- **Risks:**
  - Arch-specific syscall argument ordering is complex and easy to regress.
  - Runtime detection tied to errno contract (`EBADF` vs `EINVAL`) could be sensitive to kernel quirks.
  - `system_vforkfd` uses stack buffer for `clone` child entry; correctness relies on strict clone semantics.
- **Study notes:** Key behavior gate is Linux >=5.4-level pidfd wait support; otherwise code falls back to generic path.

## `sources/desktop/qtbase/src/3rdparty/forkfd/qt_attribution.json`
- **Purpose:** Qt third-party attribution metadata for this component.
- **Important symbols/configuration:** `Id`, `Name`, `QDocModule`, `QtUsage`, `License`/`LicenseId`, `LicenseFile`, `Files`, copyright.
- **Dependencies:** Qt’s attribution/compliance tooling.
- **Integration role:** Declares this bundled code as third-party MIT content used by Qt Core on Unix platforms.
- **Risks:** `Files` list is partial (not all files in directory), so tooling interpretation must match expected scope rules.
- **Study notes:** Comment says no upstream/PURL/CPE; treat vendored snapshot as authoritative local source.

