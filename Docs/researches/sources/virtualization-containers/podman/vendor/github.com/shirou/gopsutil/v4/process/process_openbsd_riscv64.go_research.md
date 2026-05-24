# Research: sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/process/process_openbsd_riscv64.go

Source group: `group-035476-3864ea30d396`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/process/process.go`
- **Purpose:** Cross-platform core API for `process` package: shared `Process` model, status constants, convenience wrappers (`Foo()` -> `FooWithContext()`), CPU/memory percent helpers, lifecycle checks.
- **Important symbols/config:** `Process` caches (`createTime`, `lastCPUTimes`, `lastCPUTime`, Linux/BSD identity fields), global `invoke`, `strictIntPtrn`, `enableBootTimeCache`, errors (`ErrorProcessNotRunning`, `ErrorNotPermitted`), RLIMIT constants, `convertStatusChar`.
- **Dependencies:** `cpu`, `mem`, `net`, `internal/common`, stdlib `context/time/runtime/sort`.
- **Integration role:** Defines stable public API used by all OS backends; OS files implement `*WithContext` methods behind this interface.
- **Risks:** Cache/state fields are mutable and not universally synchronized (except Windows parent cache); `Percent` behavior depends on call pattern; create-time caching can stale if PID reused.
- **Study notes:** Start here to understand semantic contracts (especially status mapping, “is running” identity check, and wrappers), then read per-OS implementations.

### FILE: `.../process_bsd.go`
- **Purpose:** Shared BSD build stub layer (`darwin|freebsd|openbsd`) for methods not implemented on those platforms.
- **Important symbols/config:** Empty `MemoryInfoExStat`/`MemoryMapsStat`; many methods return `common.ErrNotImplementedError`; `parseKinfoProc` binary-decodes kernel struct bytes.
- **Dependencies:** `encoding/binary`, `bytes`, `cpu`, `common`.
- **Integration role:** Prevents missing symbol errors while allowing each BSD OS file to implement supported subset.
- **Risks:** Callers may assume feature parity and hit `ErrNotImplementedError`.
- **Study notes:** Treat this as capability matrix baseline for BSD targets.

### FILE: `.../process_darwin.go`
- **Purpose:** Darwin-specific process inspection using sysctl, `ps`, and `libproc`.
- **Important symbols/config:** `pidsWithContext` via `unix.SysctlKinfoProcSlice`; `getKProc`; `callPsWithContext`; dynamic `dlFuncs` loader for Mach/libproc APIs; `CwdWithContext` uses `runtime.LockOSThread` + errno read; `NumFDsWithContext` two-call `ProcPidInfo`.
- **Dependencies:** `golang.org/x/sys/unix`, `internal/common`, `cpu`, `net`, `unsafe`.
- **Integration role:** Primary macOS backend implementing name/ppid/times/memory/cwd/exe/cmdline/threads/fds/connections.
- **Risks:** Mix of syscall + shell (`ps`) parsing; permissions commonly fail (`EPERM` mapped); unsafe pointer/ABI usage is brittle across OS changes.
- **Study notes:** Focus on `libproc` access patterns and command-line reconstruction (`kern.procargs2`).

### FILE: `.../process_darwin_amd64.go`
- **Purpose:** Generated Darwin/amd64 ABI type definitions used for binary struct decoding and libproc/sysctl interop.
- **Important symbols/config:** `KinfoProc`, `ExternProc`, `Eproc`, `ProcTaskInfo`, vnode path structs, size constants.
- **Dependencies:** None beyond package scope.
- **Integration role:** Supplies architecture-correct layouts consumed by Darwin backend.
- **Risks:** Generated layout drift vs OS headers can break parsing silently.
- **Study notes:** Do not edit manually; regenerate from `godefs` inputs when updating OS support.

### FILE: `.../process_darwin_arm64.go`
- **Purpose:** Darwin/arm64 generated ABI layouts (same role as amd64 file, different struct shapes/padding).
- **Important symbols/config:** arm64 variants of `KinfoProc`, `ProcTaskInfo`, vnode/audit structs, size constants.
- **Dependencies:** package-local only.
- **Integration role:** Enables Apple Silicon correctness for Darwin backend.
- **Risks:** Field type differences vs amd64 mean cross-arch assumptions are unsafe.
- **Study notes:** Compare with amd64 when debugging arch-specific parse bugs.

### FILE: `.../process_fallback.go`
- **Purpose:** Catch-all backend for unsupported OSes; declares types and returns `ErrNotImplementedError` for nearly all operations.
- **Important symbols/config:** Build tag excludes major supported OSes; `Signal = syscall.Signal`; placeholder `MemoryMapsStat`.
- **Dependencies:** `common`, `cpu`, `net`.
- **Integration role:** Maintains compileability while explicitly signaling unsupported runtime features.
- **Risks:** Consumers may not handle pervasive unimplemented errors.
- **Study notes:** Useful to identify minimum contract surface expected by callers.

### FILE: `.../process_freebsd.go`
- **Purpose:** FreeBSD backend via sysctl (`common.CallSyscall`) + generated `KinfoProc`.
- **Important symbols/config:** `getKProc`, `ProcessesWithContext`, `CwdWithContext` via `KernProcCwd`, `Exe/Cmdline` via proc sysctl keys, `MemoryInfoWithContext` page size from `vm.stats.vm.v_page_size`.
- **Dependencies:** `golang.org/x/sys/unix`, `common`, `cpu`, `net`.
- **Integration role:** Implements core proc metadata, IDs, times, memory, IO counts, children, connections.
- **Risks:** Some methods still unimplemented (`NumFDs`); parsing binary sysctl buffers is layout-sensitive.
- **Study notes:** Track CTL/Kern constants and per-arch struct sizes from generated files.

### FILE: `.../process_freebsd_386.go`
- **Purpose:** Generated FreeBSD/386 kernel struct and constant definitions.
- **Important symbols/config:** `sizeOfKinfoProc`, `sizeOfKinfoFile`, process state enums, `KinfoProc`, `kinfoFile`.
- **Dependencies:** none external.
- **Integration role:** Drives binary decode correctness on 32-bit FreeBSD.
- **Risks:** Contains TODOs noting machine-dependent sizes (`kinfoFile`), potential mismatch.
- **Study notes:** High-value when troubleshooting 32-bit FreeBSD parse failures.

### FILE: `.../process_freebsd_amd64.go`
- **Purpose:** Generated FreeBSD/amd64 ABI structs/constants.
- **Important symbols/config:** amd64 `KinfoProc`/`KinfoVmentry`/`kinfoFile`, size constants.
- **Dependencies:** package-local.
- **Integration role:** Backend data model for amd64 FreeBSD sysctl parsing.
- **Risks:** OS header/version drift impacts field offsets.
- **Study notes:** Compare with arm/386 for portability assumptions.

### FILE: `.../process_freebsd_arm.go`
- **Purpose:** Generated FreeBSD/arm ABI layouts/constants.
- **Important symbols/config:** arm-specific `KinfoProc`, size constants, state enums.
- **Integration role:** Enables FreeBSD ARM parsing compatibility.
- **Risks:** Includes TODO comments around static sizes.
- **Study notes:** Keep separate from arm64; types differ materially.

### FILE: `.../process_freebsd_arm64.go`
- **Purpose:** Generated FreeBSD/arm64 ABI layout/constants.
- **Important symbols/config:** arm64 `KinfoProc` (some hand-adjusted fields), size constants.
- **Integration role:** FreeBSD arm64 runtime support.
- **Risks:** Hand-edited field comments (“changed from uint8 by hand”) indicate manual drift risk.
- **Study notes:** Audit hand-modified fields during upgrades.

### FILE: `.../process_linux.go`
- **Purpose:** Full Linux backend using `/proc` and selected syscalls for process metrics/control data.
- **Important symbols/config:** `clockTicks` init from `sysconf.SC_CLK_TCK`; extensive `fillFrom*` parsers (`stat`, `status`, `statm`, `io`, `limits`, `smaps`, `fd`); `splitProcStat` handles command names in parentheses.
- **Dependencies:** `os/path/filepath/strconv/strings`, `golang.org/x/sys/unix`, `go-sysconf`, `common`, `cpu`, `net`.
- **Integration role:** Most complete backend (ppid/name/tgid/cmd/cwd/status/ids/nice/rlimit/io/threads/times/memory/pagefaults/children/openfiles/maps/environ/connections).
- **Risks:** Procfs parsing is format-sensitive; transient process exit races; mixed data sources (`stat` + `getpriority`); some features unimplemented (`IOnice`, `CPUAffinity`).
- **Study notes:** Prioritize `fillFromStatusWithContext`, `fillFromTIDStatWithContext`, and `MemoryMapsWithContext` for behavior understanding and bug triage.

### FILE: `.../process_openbsd.go`
- **Purpose:** OpenBSD backend using `sysctl` and generated `KinfoProc`.
- **Important symbols/config:** `callKernProcSyscall` two-phase SYS___SYSCTL query; argv decoding from pointer table (`readPtr`); status mapping includes `SONPROC`.
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`, `common`, `cpu`, `mem`, `net`.
- **Integration role:** Implements core metadata/time/memory/IDs/terminal/children; connections and many extras remain unimplemented.
- **Risks:** Pointer arithmetic/endianness assumptions in argv parsing; create time unavailable (returns not implemented).
- **Study notes:** `callKernProcSyscall` is key kernel interop path.

### FILE: `.../process_openbsd_386.go`
- **Purpose:** Generated OpenBSD/386 ABI types/constants.
- **Important symbols/config:** CTL/Kern constants, `sizeOfKinfoProc`, `KinfoProc`, process state enums.
- **Integration role:** Enables 32-bit OpenBSD binary decode.
- **Risks:** ABI mismatch risk across OS versions.
- **Study notes:** Needed for interpreting `parseKinfoProc` output on 386.

### FILE: `.../process_openbsd_amd64.go`
- **Purpose:** Generated OpenBSD/amd64 ABI definitions.
- **Important symbols/config:** amd64 `KinfoProc` and `KinfoVmentry` layouts.
- **Integration role:** Supports amd64 OpenBSD backend parsing.
- **Risks:** Struct field alignment drift can corrupt decoded values.
- **Study notes:** Check here first for arch-specific oddities.

### FILE: `.../process_openbsd_arm.go`
- **Purpose:** Generated OpenBSD/arm ABI definitions.
- **Important symbols/config:** arm pointer sizes and `KinfoProc` layout.
- **Integration role:** OpenBSD ARM compatibility layer.
- **Risks:** Same generated-ABI drift concerns.
- **Study notes:** Mirrors 386 more than amd64 in widths.

### FILE: `.../process_openbsd_arm64.go`
- **Purpose:** Generated OpenBSD/arm64 ABI definitions.
- **Important symbols/config:** arm64 `KinfoProc` includes `Pledge` field and unsigned string arrays.
- **Integration role:** OpenBSD arm64 backend support.
- **Risks:** subtle signed/unsigned char differences can affect string conversion.
- **Study notes:** Watch manual conversions of byte arrays in consumer code.

### FILE: `.../process_openbsd_riscv64.go`
- **Purpose:** Generated OpenBSD/riscv64 ABI definitions.
- **Important symbols/config:** riscv64-specific `sizeOfKinfoProc` and `KinfoProc` fields (`Name`, `Pledge` present).
- **Integration role:** Extends backend to riscv64 builds.
- **Risks:** Least-common arch likely less battle-tested.
- **Study notes:** Good candidate for platform-specific regression tests.

### FILE: `.../process_plan9.go`
- **Purpose:** Plan9 fallback; almost all APIs return `ErrNotImplementedError`.
- **Important symbols/config:** `Signal = syscall.Note`, placeholder stats structs.
- **Dependencies:** `common`, `cpu`, `net`.
- **Integration role:** compile-time support with explicit runtime limitations.
- **Risks:** Feature expectations must be guarded by OS checks.
- **Study notes:** Equivalent intent to generic fallback, but separate Plan9 signal type.

### FILE: `.../process_posix.go`
- **Purpose:** Shared POSIX helpers (Linux/BSD/Darwin/Solaris) for pid existence, signal operations, username lookup, terminal map.
- **Important symbols/config:** `getTerminalMap` scans `/dev` and `/dev/pts`; `isMount` checks procfs mount semantics; `PidExistsWithContext` chooses procfs stat vs signal(0).
- **Dependencies:** `os/user`, `golang.org/x/sys/unix`, `common`.
- **Integration role:** Common control-plane logic used by multiple OS backends.
- **Risks:** Device scanning can fail/slow; procfs mount detection assumptions may vary in containers/chroots.
- **Study notes:** Important for cross-platform behavior consistency of liveness and signaling.

### FILE: `.../process_solaris.go`
- **Purpose:** Solaris backend with partial `/proc` support (pid listing, cmdline/cwd/exe, fd count).
- **Important symbols/config:** `ExeWithContext` fallback path (`path/a.out` then `execname`), Linux-like procfs readers.
- **Dependencies:** `os`, `common`, `cpu`, `net`.
- **Integration role:** Minimal Solaris implementation; many metrics remain unimplemented.
- **Risks:** Broad unimplemented surface; behavior heavily depends on Solaris `/proc` layout.
- **Study notes:** Useful baseline if expanding Solaris coverage.

### FILE: `.../process_windows.go`
- **Purpose:** Main Windows backend using Win32/NT APIs for process enumeration, metadata, CPU/memory/IO, handles, children, cwd/cmdline/env extraction, suspend/resume/terminate.
- **Important symbols/config:** Dynamic DLL proc bindings (`ntdll`, `psapi`, `advapi32`, `kernel32`); init enables `SeDebugPrivilege`; architecture-aware logic (`is32BitProcess`); PEB + remote memory readers for cmdline/cwd/env.
- **Dependencies:** `golang.org/x/sys/windows`, `syscall/unsafe/reflect`, `common`, `cpu`, `net`.
- **Integration role:** Rich Windows implementation; fills cross-platform API where possible.
- **Risks:** Extensive unsafe pointer and cross-bitness memory parsing; permission/timeouts (notably open-files enumeration); many APIs still unimplemented (status, ids/groups, affinity, etc.).
- **Study notes:** Key hotspots: `PidExistsWithContext`, `OpenFilesWithContext`, and PEB-reading helpers (`getUserProcessParams*`, `readProcessMemory`).

### FILE: `.../process_windows_32bit.go`
- **Purpose:** 32-bit Windows support helpers for memory counters, PEB address lookup, and remote memory reading (including Wow64 64-bit target path).
- **Important symbols/config:** `PROCESS_MEMORY_COUNTERS` 32-bit layout; `queryPebAddress`; `readProcessMemory` with `NtReadVirtualMemory` and `NtWow64ReadVirtualMemory64`.
- **Dependencies:** `windows`, `syscall`, `unsafe`, `common`.
- **Integration role:** Architecture-specific backend utility called by main Windows file.
- **Risks:** 32/64 transition logic is fragile and API-availability dependent.
- **Study notes:** Critical when debugging cmdline/cwd/env failures from 32-bit builds.

### FILE: `.../process_windows_64bit.go`
- **Purpose:** 64-bit Windows helper implementations for memory counter layout, PEB address resolution, remote memory reading.
- **Important symbols/config:** 64-bit `PROCESS_MEMORY_COUNTERS`; `queryPebAddress` distinguishes wow64 vs native; `readProcessMemory` via `NtReadVirtualMemory`.
- **Dependencies:** `windows`, `syscall`, `unsafe`, `common`.
- **Integration role:** Completes architecture abstraction for Windows backend.
- **Risks:** NT API status handling and pointer size correctness are critical.
- **Study notes:** Pair with main Windows file to trace end-to-end process memory reads.

