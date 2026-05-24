# Research: sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sys/ptr_32_le.go

Source group: `group-037083-a04b735c787b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sys/doc.go`
- **Purpose:** Package doc stub for `internal/sys`; states this package is the BPF syscall binding layer.
- **Important symbols/config:** `//go:generate` runs `internal/cmd/gentypes` against `../../btf/testdata/vmlinux.btf.gz` to refresh `types.go`.
- **Dependencies:** Go generate toolchain + cilium’s `gentypes`.
- **Integration role:** Declares the regeneration contract for the syscall ABI mirror.
- **Risks:** Regeneration source (`vmlinux.btf.gz`) may lag kernel UAPI evolution.
- **Study notes:** Treat this as the provenance anchor for all generated syscall structs/constants.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sys/fd.go`
- **Purpose:** Safe lifecycle wrapper around raw file descriptors used by BPF syscalls.
- **Important symbols/config:** `FD`, `NewFD`, `Dup`, `Close`, `Disown`, `File`, `ObjGetTyped`, `readType`, `ErrClosedFd`.
- **Dependencies:** `internal/unix` (syscalls), `fdtrace` (leak/debug tracing), `/proc/self/fd` via `os.Readlink`.
- **Integration role:** Central fd ownership model for all generated `*GetFd*` / create calls in `types.go`.
- **Risks:** Finalizers are nondeterministic; `readType` depends on procfs and link format (`anon_inode:bpf-*`); using raw fd after `NewFD`/`Disown` can cause ownership bugs.
- **Study notes:** Key invariant: BPF UAPI treats `0` as “no fd”, so `NewFD(0)` forces dup-to-`>=1`.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sys/pinning.go`
- **Purpose:** Pin/unpin BPF objects in bpffs.
- **Important symbols/config:** `Pin`, `Unpin`, bpffs check via `linux.FSType(...)=BPF_FS_MAGIC`, rename via `unix.Renameat2(..., RENAME_NOREPLACE)`.
- **Dependencies:** `internal/linux`, `internal/unix`, `ObjPin` + `ObjPinAttr`.
- **Integration role:** Bridges in-kernel object fd lifecycle to persistent filesystem paths.
- **Risks:** Requires target directory on bpffs; rename fallback path may repin when FS state and internal state diverge; `newPath==""` hard error.
- **Study notes:** `runtime.KeepAlive(fd)` ensures fd survives until syscall completion.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sys/ptr.go`
- **Purpose:** Helpers to convert Go pointers/slices/strings into syscall-safe `Pointer`.
- **Important symbols/config:** `NewPointer`, `NewSlicePointer`, `NewSlicePointerLen`, `NewStringPointer`, `NewStringSlicePointer`.
- **Dependencies:** `unsafe`, `internal/unix.BytePtrFromString`.
- **Integration role:** Used by generated attr structs to fill pointer fields for `BPF(...)`.
- **Risks:** `NewStringPointer` silently returns zero pointer on string conversion error; `NewStringSlicePointer` panics on empty input (`&sp[0]`).
- **Study notes:** Caller must preserve backing memory lifetime across syscall (`runtime.KeepAlive` patterns elsewhere).

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sys/ptr_32_be.go`
- **Purpose:** Arch-specific `Pointer` layout for 32-bit big-endian targets.
- **Important symbols/config:** Build tags `armbe || mips || mips64p32`; struct field order `pad, ptr`.
- **Dependencies:** `unsafe`.
- **Integration role:** Preserves 64-bit UAPI pointer encoding across ABI variants.
- **Risks:** Wrong build-tag selection would corrupt syscall attr layout.
- **Study notes:** Field ordering is intentional for endian-correct 64-bit packing.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sys/ptr_32_le.go`
- **Purpose:** Arch-specific `Pointer` layout for 32-bit little-endian targets.
- **Important symbols/config:** Build tags `386 || amd64p32 || arm || mipsle || mips64p32le`; struct field order `ptr, pad`.
- **Dependencies:** `unsafe`.
- **Integration role:** Complements other pointer files to keep struct ABI compatible.
- **Risks:** ABI mismatch risk if tags/layout drift from kernel expectations.
- **Study notes:** Compare with BE/64 variants when debugging cross-arch issues.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sys/ptr_64.go`
- **Purpose:** `Pointer` definition for non-32-bit-special-case architectures.
- **Important symbols/config:** Negative build-tag expression; struct only `ptr unsafe.Pointer`.
- **Dependencies:** `unsafe`.
- **Integration role:** Default pointer wrapper for most modern 64-bit targets.
- **Risks:** Build-tag logic must stay mutually exclusive with 32-bit files.
- **Study notes:** Simplest ABI case; no pad fields needed.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sys/signals.go`
- **Purpose:** Temporarily masks `SIGPROF` during expensive BPF syscalls to avoid verifier livelock/interruption behavior.
- **Important symbols/config:** `maskProfilerSignal`, `unmaskProfilerSignal`, `profSet`, `sigsetAdd`, `sigprofBit`, `wordBits`.
- **Dependencies:** `runtime` thread pinning, `internal/unix.PthreadSigmask`.
- **Integration role:** Called by `BPF(...)` wrapper for `BPF_PROG_LOAD`/`BPF_PROG_RUN`.
- **Risks:** Panics on mask/unmask failure; thread pin/unpin discipline is critical; arch-dependent sigset word math must remain correct.
- **Study notes:** `sigsetAdd` is generic across `uint32/uint64` sigset storage.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sys/syscall.go`
- **Purpose:** Core syscall shim and shared types/helpers around `SYS_BPF`.
- **Important symbols/config:** `BPF`, `ENOTSUPP`, `Info` interface + `info()` implementations, `ObjInfo`, `ObjName`, `LogLevel`, flag constants, `wrappedErrno`, `syscallError`.
- **Dependencies:** `internal/unix.Syscall`, signal mask helpers, generated structs from `types.go`.
- **Integration role:** Execution path used by all generated wrapper functions (`MapCreate`, `ProgLoad`, etc.).
- **Risks:** Retries `EAGAIN` only for `BPF_PROG_LOAD`; errno wrapping intentionally breaks direct `unix.E*` equality checks unless unwrapped.
- **Study notes:** Error model is deliberate: callers should use `errors.Is`/unwrap semantics.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sys/types.go`
- **Purpose:** Generated kernel UAPI mirror: constants, enums, syscall attr structs, info structs, and thin command wrappers.
- **Important symbols/config:**  
  - Enums/constants: `Cmd`, `MapType`, `ProgType`, `AttachType`, `LinkType`, many `BPF_F_*`.  
  - Attr structs + wrappers: `MapCreateAttr/MapCreate`, `ProgLoadAttr/ProgLoad`, `ObjGetAttr/ObjGet`, `LinkCreate*`, `ProgQuery`, etc.  
  - Info structs: `MapInfo`, `ProgInfo`, `LinkInfo` variants, `BtfInfo`.
- **Dependencies:** `unsafe`, package-local `BPF(...)`, `Pointer`, `FD`.
- **Integration role:** Primary low-level API surface consumed by higher `ebpf` layers; this is the syscall ABI contract.
- **Risks:** Generated code can drift from running kernel capabilities; wrappers do minimal validation; pointer/length correctness is entirely caller-managed.
- **Study notes:** Best read by grouping into domains: command enums, attr/wrapper pairs, and info structs for `ObjGetInfoByFd`.

