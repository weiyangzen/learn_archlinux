# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_freebsd_riscv64.go

Source group: `group-029156-3c82b4b05181`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_freebsd_386.go`
- **Purpose:** Generated FreeBSD `386` syscall glue for `golang.org/x/sys/unix`; exposes Go wrappers for process, file, socket, memory, time, and capability syscalls.
- **Important symbols/config:** `//go:build freebsd && 386`; heavy use of `Syscall`, `Syscall6`, `Syscall9`, `RawSyscall`; helpers `errnoErr`, `BytePtrFromString`, `_zero`; many wrappers (`open/openat`, `read/write`, `kevent`, `mmap`, `capRightsLimit`, etc.).
- **Dependencies:** `syscall`, `unsafe`, plus package-local types (`Timespec`, `Rusage`, `RawSockaddrAny`, `_Socklen`, `CapRights`, etc.) and syscall number constants (`SYS_*`).
- **Integration role:** Architecture-specific backend used by higher-level `unix` APIs in vendored containerd builds when targeting FreeBSD 32-bit.
- **Risks:** 32-bit ABI handling is delicate (split 64-bit args/returns, e.g., `Seek`, `mmap`, `Ftruncate`); unsafe pointer passing can fail if buffer/type assumptions are wrong; generated file must not be hand-edited.
- **Study notes:** Compare with `amd64`/`arm` variants to see exact 64-bit argument packing differences and why `Syscall9` appears on 32-bit targets.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_freebsd_amd64.go`
- **Purpose:** Same syscall wrapper surface as above, specialized for FreeBSD `amd64`.
- **Important symbols/config:** `//go:build freebsd && amd64`; simpler 64-bit calling patterns (no hi/lo splitting for most `int64` params); wrappers still map 1:1 to `SYS_*`.
- **Dependencies:** Same runtime dependencies as other FreeBSD files (`unsafe`, syscall trampolines, package structs/constants).
- **Integration role:** Primary FreeBSD 64-bit syscall binding used by `unix` package consumers.
- **Risks:** Generated-code drift if upstream syscall tables change; unsafe pointer/string conversion hazards remain; behavior is kernel/ABI dependent.
- **Study notes:** Use this as baseline when reviewing other FreeBSD arch files, since argument marshalling is most straightforward here.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_freebsd_arm.go`
- **Purpose:** FreeBSD `arm` generated syscall wrappers with ARM EABI-specific argument layout.
- **Important symbols/config:** `//go:build freebsd && arm`; generation command includes `-l32 -arm`; several syscalls insert padding/reorder args for 64-bit alignment (`Fadvise`, `Ftruncate`, `Truncate`, `Mknodat`, `pread/pwrite`, `Seek`, `mmap`).
- **Dependencies:** Same `unsafe`/`syscall`/package-internal syscall machinery as other FreeBSD variants.
- **Integration role:** Ensures `unix` package compiles and executes correctly on FreeBSD ARM, especially for 64-bit offset/file APIs.
- **Risks:** Highest ABI-footgun surface in this set due to alignment/padding-sensitive calling convention; easy to break if manually altered.
- **Study notes:** Review alongside `freebsd_386` to understand two different 32-bit syscall marshalling patterns.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_freebsd_arm64.go`
- **Purpose:** FreeBSD `arm64` syscall wrapper set, functionally parallel to `amd64`.
- **Important symbols/config:** `//go:build freebsd && arm64`; mostly direct 64-bit argument passing via `Syscall/Syscall6`; covers broad syscall families (filesystem, sockets, process control, VM, capsicum).
- **Dependencies:** Same shared `unix` internals (`errnoErr`, type definitions, syscall constants).
- **Integration role:** FreeBSD ARM64 platform binding for vendored `x/sys/unix`.
- **Risks:** Unsafe pointer and NUL-terminated string conversion concerns remain; generated file should be regenerated, not edited, when ABI changes.
- **Study notes:** Contrast with `arm` file to isolate which complexity comes from 32-bit ABI rather than FreeBSD API semantics.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_freebsd_riscv64.go`
- **Purpose:** FreeBSD `riscv64` generated syscall wrapper layer.
- **Important symbols/config:** `//go:build freebsd && riscv64`; syscall surface mirrors other 64-bit FreeBSD targets; direct `int64` handling similar to `amd64/arm64`.
- **Dependencies:** Same syscall trampoline functions, `unsafe`, and package structs/constants.
- **Integration role:** Provides architecture completion for FreeBSD riscv64 builds of consumers using vendored `unix`.
- **Risks:** Runtime correctness depends on syscall number/type alignment with FreeBSD riscv64 kernel ABI; low visibility since this target is less commonly exercised.
- **Study notes:** Good candidate for cross-arch parity checks (same wrappers/signatures expected as other 64-bit FreeBSD files).

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsyscall_illumos_amd64.go`
- **Purpose:** Illumos `amd64` syscall bindings for vectored I/O and `accept4`, using dynamic libc/libsocket symbols instead of direct `SYS_*` traps.
- **Important symbols/config:** `//go:build illumos && amd64`; `//go:cgo_import_dynamic` and `//go:linkname` bind `readv/preadv/writev/pwritev` from `libc.so` and `accept4` from `libsocket.so`; calls routed via `sysvicall6`; symbol holders typed as `syscallFunc`.
- **Dependencies:** Go linker directives, runtime support for `sysvicall6`, `unsafe`, and illumos shared libraries/symbol availability.
- **Integration role:** OS-specific shim where FreeBSD-style direct syscall generation is not used; enables `unix` package APIs on illumos.
- **Risks:** Fragile to dynamic symbol/version mismatches; relies on linker/runtime internals (`linkname`), which are sensitive and non-portable; still unsafe-pointer based for iovec/socket structs.
- **Study notes:** Key contrast point versus FreeBSD files: this path is libc-call based, not kernel-syscall-number based.

