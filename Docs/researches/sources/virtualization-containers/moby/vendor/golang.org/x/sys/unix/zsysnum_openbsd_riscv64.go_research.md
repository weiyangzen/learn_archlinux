# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsysnum_openbsd_riscv64.go

Source group: `group-034322-44faf1ee5dd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsysnum_openbsd_riscv64.go`
- **Purpose:** Generated OpenBSD/riscv64 syscall number table (`SYS_*`) for `x/sys/unix`.
- **Important symbols/config:** `//go:build riscv64 && openbsd`; very large `const` block mapping syscall names to numeric ABI IDs; explicit deprecation note to prefer libc wrappers.
- **Dependencies:** Consumed by generated syscall wrappers and any low-level paths using numeric syscall IDs.
- **Integration role:** Provides compile-time syscall ABI constants for OpenBSD+riscv64 target in vendored `unix` package.
- **Risks:** Numeric drift if OpenBSD syscall master changes and file is not regenerated; direct syscall use can bypass libc behavior and portability guarantees.
- **Study notes:** Treat as generated ABI data, not business logic; compare with other OpenBSD `zsysnum_*` files for cross-arch deltas.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsysnum_zos_s390x.go`
- **Purpose:** Generated z/OS s390x symbol-number table used by `x/sys/unix` z/OS glue.
- **Important symbols/config:** `//go:build zos && s390x`; massive `SYS_*` mapping including POSIX, networking, pthread, math/libc, and many alias pairs (`SYS_FOO`/`SYS___FOO`).
- **Dependencies:** Paired with z/OS-specific generated syscall/asm files (`zsyscall_zos_s390x.go`, `zsymaddr_zos_s390x.s`) referenced in header generator command.
- **Integration role:** Central ID dictionary enabling wrappers to resolve z/OS entry points consistently.
- **Risks:** High complexity and many aliases increase misuse risk; regeneration mismatches can silently break ABI for niche targets.
- **Study notes:** Read by category (filesystem/network/threading/locale/math) instead of linearly; aliases indicate compatibility shims and alternate symbol spellings.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_aix_ppc.go`
- **Purpose:** Generated AIX 32-bit PPC type/layout definitions for `unix` structs and constants.
- **Important symbols/config:** `//go:build ppc && aix`; pointer/word sizes (`SizeofPtr=4`, `SizeofLong=4`), 32-bit `Timespec/Timeval`, AIX socket, poll, termios, stat/statfs structs.
- **Dependencies:** Used by syscall wrappers and unsafe marshaling code expecting exact C ABI layout.
- **Integration role:** Ensures AIX/ppc builds serialize kernel structs correctly.
- **Risks:** ABI breakage if field offsets/types drift; especially sensitive for `Stat_t`, `Msghdr`, `FdSet`.
- **Study notes:** Compare with `ztypes_aix_ppc64.go` to understand 32/64-bit differences (`off`, `dev_t`, `Iovec.Len`, `FdSet` packing).

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_aix_ppc64.go`
- **Purpose:** Generated AIX 64-bit PPC type/layout bindings.
- **Important symbols/config:** `//go:build ppc64 && aix`; 64-bit sizes (`SizeofPtr=8`, `SizeofLong=8`), wider `off`, `dev_t`, `Time_t`, larger `Msghdr/Iovec` footprints.
- **Dependencies:** Same `x/sys/unix` syscall/type consumers as ppc variant, but with 64-bit ABI layouts.
- **Integration role:** Keeps AIX ppc64 struct ABI consistent for file, socket, poll, and signal operations.
- **Risks:** Mixed-arch assumptions (reusing 32-bit struct expectations) can corrupt syscall arguments.
- **Study notes:** Key deltas vs ppc: `Stat_t` includes `Ssize` + tail `Size`, `Sigset_t` shape differs, `Statfs_t` uses 64-bit capacity counters.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_darwin_amd64.go`
- **Purpose:** Generated Darwin amd64 syscall-related C type mirrors.
- **Important symbols/config:** `//go:build amd64 && darwin`; rich Darwin-specific networking and routing structs (`IfMsghdr*`, `RtMsghdr*`, `Bpf*`, `KinfoProc`, `XSocket/XVSock*`, `RawSockaddrVM`).
- **Dependencies:** Used by Darwin-specific syscalls, routing sockets, proc inspection, BPF, and socket ancillary data handling.
- **Integration role:** Provides exact memory layouts required by macOS kernel interfaces in `unix`.
- **Risks:** High offset sensitivity in kernel-interfacing structs; mistakes usually show up as subtle runtime parsing bugs.
- **Study notes:** `Sizeof*` constants are critical guardrails; `IfData` vs `IfData64` and `XSocket` vs `XSocket64` are common pitfalls.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_darwin_arm64.go`
- **Purpose:** Generated Darwin arm64 counterpart to amd64 type definitions.
- **Important symbols/config:** `//go:build arm64 && darwin`; largely same API surface as amd64 with arm64 ABI layout guarantees.
- **Dependencies:** Same Darwin subsystems (routing, BPF, proc, sockets, poll/termios).
- **Integration role:** Enables Apple Silicon builds to interoperate with kernel/userland structs correctly.
- **Risks:** Assuming amd64 binary layout in shared code; cross-arch unsafe casts must rely on these generated types.
- **Study notes:** Diff against amd64 to verify parity and identify any architecture-only struct padding changes before low-level refactors.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_dragonfly_amd64.go`
- **Purpose:** Generated DragonFly BSD amd64 ABI types for `unix`.
- **Important symbols/config:** `//go:build amd64 && dragonfly`; DragonFly-specific `Statfs_t`, routing/interface message structs, `BpfHdr` with 64-bit `Timeval`.
- **Dependencies:** Used by syscall wrappers parsing filesystem/network kernel messages.
- **Integration role:** Supplies DragonFly-specific binary contract for portable `x/sys/unix` calls.
- **Risks:** BSD-family similarity can hide incompatible layout details (`RtMetrics`, `IfData`, sockaddr datalink shape).
- **Study notes:** Treat BSD targets independently; constants like `AT_*`, `POLL*`, and message sizes vary materially.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_freebsd_386.go`
- **Purpose:** Generated FreeBSD 386 ABI type map.
- **Important symbols/config:** `//go:build 386 && freebsd`; 32-bit pointer/iovec/msg header sizing, `_statfsVersion`, `_dirblksiz`, ptrace register/fp structs for i386.
- **Dependencies:** FreeBSD syscall glue, ptrace tooling, BPF/routing data handling.
- **Integration role:** Maintains correctness for legacy 32-bit FreeBSD builds.
- **Risks:** 32-bit truncation/packing hazards (`Iovec.Len`, register structs, `Kevent_t` ident width).
- **Study notes:** Compare with amd64/arm64 FreeBSD files for architecture-specific `Reg/FpReg`, `IfData`, and size constants.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_freebsd_amd64.go`
- **Purpose:** Generated FreeBSD amd64 ABI definitions.
- **Important symbols/config:** `//go:build amd64 && freebsd`; 64-bit `Iovec`, `IfData`, `BpfZbuf`; ptrace register layout for x86_64; extensive routing/netlink-like message structs.
- **Dependencies:** Used across file/socket/poll/ptrace/system introspection paths on FreeBSD amd64.
- **Integration role:** Primary FreeBSD 64-bit struct contract for vendored `unix`.
- **Risks:** Confusing “native” vs translated struct forms (`ifMsghdr`/`IfMsghdr`, `ifData`/`IfData`) can cause incorrect decoding.
- **Study notes:** Pay attention to duplicated internal/public structs and `sizeof*` constants that document kernel vs exposed layout.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_freebsd_arm.go`
- **Purpose:** Generated FreeBSD ARM (32-bit) ABI types.
- **Important symbols/config:** `//go:build arm && freebsd`; `Timespec/Timeval` include explicit padding, ARM `Reg`/`FpReg` definitions, 32-bit iovec/msg sizes.
- **Dependencies:** FreeBSD ARM syscall wrappers, ptrace, routing/BPF layers.
- **Integration role:** Ensures correct ABI packing on 32-bit ARM FreeBSD targets.
- **Risks:** Padding fields are easy to overlook in unsafe code; ptrace structs are architecture-specific and not interchangeable.
- **Study notes:** ARM file uses both 64-bit time values and 32-bit pointer-related fields; verify mixed-width assumptions carefully.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_freebsd_arm64.go`
- **Purpose:** Generated FreeBSD ARM64 ABI type definitions.
- **Important symbols/config:** `//go:build arm64 && freebsd`; 64-bit `Timespec/Timeval`, arm64 `Reg` with `X[30]`, arm64 `FpReg`, 64-bit `Iovec`/message sizes.
- **Dependencies:** Same FreeBSD subsystems as other arches, with arm64-specific ptrace/register ABI.
- **Integration role:** Supports FreeBSD arm64 portability of `x/sys/unix` consumers.
- **Risks:** Reusing amd64 ptrace/register assumptions on arm64 will break debugger/tracer features.
- **Study notes:** Structure families are consistent with amd64 FreeBSD, but CPU register and some event/ptrace layouts are arch-unique.

