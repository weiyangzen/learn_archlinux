# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_freebsd_riscv64.go

Source group: `group-034313-6ff936d2c8a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_freebsd_386.go`

- **Purpose**: Auto-generated FreeBSD `386` syscall shim layer for `golang.org/x/sys/unix`; exposes low-level wrappers for process, fs, memory, time, polling, and socket syscalls.
- **Important symbols/config**: `//go:build freebsd && 386`; generator command includes `-l32`; wrappers use `RawSyscall`, `Syscall`, `Syscall6`, `Syscall9`; helpers like `errnoErr`, `BytePtrFromString`, `_zero`; many `SYS_*` constants.
- **Dependencies**: Go `syscall`, `unsafe`, plus package-local types (`Timespec`, `Rusage`, `RawSockaddrAny`, `_Socklen`, `CapRights`, etc.) and syscall-number/type definitions from sibling generated files.
- **Integration role**: Architecture-specific backend that higher-level `unix` APIs call indirectly; ensures Moby’s vendored x/sys can run on FreeBSD/i386 with correct ABI marshalling.
- **Risks**: 32-bit ABI handling is fragile (manual high/low splitting for `int64`/`uint64`, e.g., `Seek`, `pread/pwrite`, `mmap`, `Ftruncate`, `Mknodat`); extensive `unsafe.Pointer` use; editing is unsafe because file is generated.
- **Study notes**: Pay attention to 64-bit argument packing and return reconstruction (`Seek` combines `r0/r1`); compare with amd64 version to spot ABI-only differences.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_freebsd_amd64.go`

- **Purpose**: Generated FreeBSD `amd64` syscall wrapper set for `unix` package.
- **Important symbols/config**: `//go:build freebsd && amd64`; generator lacks `-l32`; same wrapper surface as 386 but mostly simpler call signatures (`int64` passed directly).
- **Dependencies**: Same core deps (`syscall`, `unsafe`, package-local syscall helpers/types/constants).
- **Integration role**: Primary 64-bit FreeBSD syscall glue for vendored x/sys used by container/runtime paths needing direct OS interaction.
- **Risks**: Still uses `unsafe` and raw syscall conventions; subtle divergence from other arches can cause cross-arch regressions if regenerated inconsistently.
- **Study notes**: Use this as baseline when auditing other FreeBSD arches; e.g., `Seek` is single-return-word style (`int64(r0)`), unlike 32-bit split/recombine logic.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_freebsd_arm.go`

- **Purpose**: Generated FreeBSD `arm` syscall bridge for `unix`.
- **Important symbols/config**: `//go:build freebsd && arm`; generator includes `-l32 -arm`; wrappers show ARM-specific argument alignment/padding in several 64-bit syscalls (`Fadvise`, `Ftruncate`, `Truncate`, `Mknodat`, `pread/pwrite`, `mmap`, `Seek`).
- **Dependencies**: Same syscall machinery + package-local types/constants.
- **Integration role**: Ensures FreeBSD ARM targets get correct syscall ABI behavior from shared `unix` APIs.
- **Risks**: Highest ABI complexity among these FreeBSD files due to ARM EABI-style register alignment for 64-bit values; easy to break if hand-modified.
- **Study notes**: Track inserted zero placeholders around 64-bit params; compare call argument order carefully against 386/amd64 before blaming logic bugs.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_freebsd_arm64.go`

- **Purpose**: Generated FreeBSD `arm64` syscall wrappers for x/sys/unix.
- **Important symbols/config**: `//go:build freebsd && arm64`; 64-bit ABI means simpler forms similar to amd64 (`Ftruncate`, `pread/pwrite`, `Seek`, `mmap` use direct 64-bit passing).
- **Dependencies**: `syscall`, `unsafe`, package-local syscall/type ecosystem.
- **Integration role**: FreeBSD ARM64 backend enabling portable higher-level unix operations in vendored Moby dependencies.
- **Risks**: Raw syscall boundary + `unsafe` pointer lifetime assumptions; generated file drift across x/sys updates can introduce behavior changes.
- **Study notes**: Good “modern 64-bit” reference alongside amd64/riscv64; differences here are mostly syscall availability/signature, not packing tricks.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_freebsd_riscv64.go`

- **Purpose**: Generated FreeBSD `riscv64` syscall adaptation layer.
- **Important symbols/config**: `//go:build freebsd && riscv64`; function set mirrors other FreeBSD wrappers; direct 64-bit argument forms like arm64/amd64.
- **Dependencies**: Same standard and package-local syscall scaffolding.
- **Integration role**: Adds FreeBSD RISC-V compatibility for the same `unix` API surface without changing call sites.
- **Risks**: Architecture support tends to receive less runtime coverage; subtle syscall-number or signature mismatches may escape CI if not built/tested on riscv64.
- **Study notes**: Treat as parity target with arm64/amd64; validate generated provenance when updating vendored x/sys to avoid unsupported-arch regressions.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zsyscall_illumos_amd64.go`

- **Purpose**: Generated Illumos `amd64` wrappers for a small syscall subset implemented via dynamic libc/libsocket calls rather than direct `SYS_*` traps.
- **Important symbols/config**: `//go:build illumos && amd64`; `//go:cgo_import_dynamic` for `readv`, `preadv`, `writev`, `pwritev`, `accept4`; `//go:linkname` binds to `syscallFunc` vars; calls routed through `sysvicall6`.
- **Dependencies**: `unsafe`, internal `sysvicall6`, `syscallFunc`, `errnoErr`, and Illumos-compatible struct types (`Iovec`, `RawSockaddrAny`, `_Socklen`).
- **Integration role**: Platform-specific dynamic-link shim where direct syscall paths differ; keeps unix API stable while sourcing functions from `libc.so`/`libsocket.so`.
- **Risks**: Runtime symbol-resolution fragility (library/symbol availability), linker/runtime coupling via `linkname`, and generated-code maintenance constraints.
- **Study notes**: This file is structurally different from FreeBSD ones; focus on dynamic import/link mechanics and why only a narrow syscall subset is present.

