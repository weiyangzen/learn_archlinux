# Research: sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sys/ptr_32_be.go

Source group: `group-033063-f38cae56c734`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sys/doc.go`
- **Purpose:** Package doc for low-level `SYS_BPF` bindings; declares this as syscall-facing internal layer.
- **Important symbols/config:** `//go:generate` runs `internal/cmd/gentypes` against `../../btf/testdata/vmlinux.btf.gz` to regenerate `types.go`.
- **Dependencies:** Go toolchain + cilium `gentypes` generator + bundled BTF input.
- **Integration role:** Root contract that `types.go` is generated, not hand-maintained.
- **Risks:** Generated output can drift from runtime kernel capabilities if source BTF is stale.
- **Study notes:** Treat this package as ABI glue; check generator inputs first when syscall structs/constants look wrong.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sys/fd.go`
- **Purpose:** Safe fd lifecycle wrapper (`FD`) with ownership, duplication, close, and leak tracing.
- **Important symbols/config:** `NewFD`, `Dup`, `Close`, `Disown`, `File`, `ObjGetTyped`, `readType`; `ErrClosedFd`; runtime finalizer + `fdtrace`.
- **Dependencies:** `internal/unix` syscalls, `/proc/self/fd` readlink behavior, `fdtrace`.
- **Integration role:** Central fd type returned by generated syscall wrappers in `types.go`; enforces BPF-specific fd rules (notably disallowing `0`).
- **Risks:**  
  - Finalizers are best-effort/non-deterministic (resource release timing not guaranteed).  
  - `Disown` misuse can leak fds.  
  - `readType` only recognizes `bpf-map|bpf-prog|bpf-link`; other anon inode names fail.  
  - `Uint()` maps invalid/closed fd to `MaxUint32`, which is sentinel-style, not hard validation.
- **Study notes:** Ownership transfer points (`Disown`, `File`) are key for correctness review.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sys/pinning.go`
- **Purpose:** Pin/unpin BPF objects in bpffs and move existing pins safely.
- **Important symbols/config:** `Pin(currentPath, newPath, fd)`, `Unpin(pinnedPath)`; bpffs check via `linux.FSType(...) == unix.BPF_FS_MAGIC`; move via `Renameat2(..., RENAME_NOREPLACE)`.
- **Dependencies:** `internal/linux` fs-type probe, `internal/unix` rename flags, `ObjPin` syscall wrapper.
- **Integration role:** Higher-level path management on top of raw `BPF_OBJ_PIN`.
- **Risks:**  
  - Requires destination dir on bpffs (no auto-create).  
  - Rename fallback (`ENOENT` => re-pin) assumes state desync recovery path is safe.  
  - `newPath == ""` hard error; `currentPath == newPath` silent no-op.
- **Study notes:** This code intentionally avoids overwriting existing pin targets.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sys/ptr.go`
- **Purpose:** Helpers to build syscall-safe `Pointer` values from Go pointers/slices/strings.
- **Important symbols/config:** `NewPointer`, `NewSlicePointer`, `NewSlicePointerLen`, `NewStringPointer`, `NewStringSlicePointer`.
- **Dependencies:** `unsafe`, `internal/unix.BytePtrFromString`.
- **Integration role:** Used by syscall attr structs in `types.go` to populate pointer fields with ABI-correct wrapper type.
- **Risks:**  
  - `NewStringPointer` returns zero pointer on string conversion error (e.g., embedded NUL).  
  - `NewStringSlicePointer` dereferences `sp[0]`; empty input would panic.  
  - Caller must ensure backing memory lifetime through syscall.
- **Study notes:** Pointer creation here is convenience only; lifetime safety is enforced at call sites (`runtime.KeepAlive` patterns).

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sys/ptr_32_be.go`
- **Purpose:** 32-bit big-endian `Pointer` layout matching 64-bit syscall field ABI.
- **Important symbols/config:** Build tags `armbe || mips || mips64p32`; struct fields ordered `pad uint32` then `ptr`.
- **Dependencies:** `unsafe`.
- **Integration role:** Architecture-specific memory layout for all syscall attr pointer fields.
- **Risks:** Wrong build-tag selection/layout would corrupt syscall argument encoding.
- **Study notes:** Endianness-driven field order is deliberate ABI packing logic.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sys/ptr_32_le.go`
- **Purpose:** 32-bit little-endian `Pointer` layout for 64-bit syscall pointer slots.
- **Important symbols/config:** Build tags `386 || amd64p32 || arm || mipsle || mips64p32le`; fields `ptr` then `pad`.
- **Dependencies:** `unsafe`.
- **Integration role:** Complements BE/64 variants to keep attr structs ABI-correct across arches.
- **Risks:** Same ABI-packing sensitivity as other pointer-layout files.
- **Study notes:** Compare with `_be` variant to understand endian-dependent padding position.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sys/ptr_64.go`
- **Purpose:** Native 64-bit pointer wrapper for non-32-bit targets.
- **Important symbols/config:** Negative build-tag set excludes all 32-bit variants; struct holds only `ptr unsafe.Pointer`.
- **Dependencies:** `unsafe`.
- **Integration role:** Default pointer representation for most modern Linux targets.
- **Risks:** Build constraint errors would miscompile pointer ABI.
- **Study notes:** Simplest case; no explicit pad required on 64-bit.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sys/signals.go`
- **Purpose:** Temporarily mask `SIGPROF` on current OS thread around expensive BPF syscalls.
- **Important symbols/config:** `maskProfilerSignal`, `unmaskProfilerSignal`, `profSet`, `sigsetAdd`, constants `sigprofBit`/`wordBits`.
- **Dependencies:** `runtime.LockOSThread`, `unix.PthreadSigmask`, `unix.Sigset_t`.
- **Integration role:** Supports `BPF()` wrapper behavior in `syscall.go` to reduce verifier interruption/livelock risk.
- **Risks:**  
  - Panics on signal-mask syscall failure.  
  - Correct lock/unlock pairing is mandatory to avoid thread pinning bugs.
- **Study notes:** `sigsetAdd` is written to work with arch-dependent `Sigset_t` word size.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sys/syscall.go`
- **Purpose:** Core `SYS_BPF` dispatcher and shared syscall-level types/errors.
- **Important symbols/config:** `BPF(cmd, attr, size)`, `ENOTSUPP`, `Info` interface, `ObjInfo`, `ObjName`, flag constants, `wrappedErrno`, `syscallError`.
- **Dependencies:** `internal/unix.Syscall`, signal masking helpers, generated structs/types from `types.go`.
- **Integration role:** Single choke point for all generated wrappers (`types.go` functions call `BPF`).
- **Risks:**  
  - `BPF_PROG_LOAD` retries on `EAGAIN` in loop; relies on eventual success/failure.  
  - Error wrapping intentionally blocks direct errno equality checks; callers must use `errors.Is`.
- **Study notes:** `runtime.KeepAlive(attr)` and similar patterns are critical to avoid GC-related pointer invalidation across syscall boundaries.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sys/types.go`
- **Purpose:** Auto-generated BPF UAPI surface: constants, enums, syscall attribute structs, info structs, and thin wrappers per command.
- **Important symbols/config:**  
  - Enums/types like `Cmd`, `MapType`, `ProgType`, `AttachType`, `LinkType`, `ObjType`, `FunctionId`.  
  - Attr structs for each BPF command (`MapCreateAttr`, `ProgLoadAttr`, `LinkCreate*Attr`, etc.).  
  - Wrapper funcs (`MapCreate`, `ProgLoad`, `ObjGet`, `LinkUpdate`, etc.) calling `BPF(...)`.
- **Dependencies:** `unsafe`, local `BPF`, `FD`, and `Pointer` abstractions.
- **Integration role:** Primary ABI contract between Go code and kernel `bpf(2)` interface; everything else in `internal/sys` supports this file.
- **Risks:**  
  - Generated against a specific BTF snapshot; may lag or differ from running kernel feature set.  
  - Struct padding/alignment fields (`_ [N]byte`) are correctness-critical.  
  - Wrappers generally do minimal semantic validation; caller must supply coherent attrs and memory lifetimes.
- **Study notes:** For behavior debugging, start from wrapper function -> attr struct layout -> `BPF()` in `syscall.go` -> kernel cmd constant mapping.

