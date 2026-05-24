# Research: sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sysenc/marshal.go

Source group: `group-033064-2e00f7dc4bae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sysenc/buffer.go`

- **Purpose**: Defines `Buffer`, a syscall-facing byte container that supports normal copy-based flow and zero-copy flow.
- **Important symbols/config**:
  - `type Buffer { ptr unsafe.Pointer; size int }`
  - `const syscallPointerOnly = -1` sentinel meaning “pointer is valid for syscall, byte-slice view disabled”.
  - `UnsafeBuffer(ptr)` creates pointer-only buffer for zero-copy unmarshal paths.
  - `SyscallOutput(dst, size)` tries to reuse destination backing memory via `unsafeBackingMemory`; otherwise allocates.
  - `Pointer()` always returns `sys.NewPointer(b.ptr)` (ignores `size` intentionally).
  - `Unmarshal()` no-ops for pointer-only buffers; otherwise calls package `Unmarshal`.
  - `Bytes()` returns `nil` for pointer-only buffers.
- **Dependencies**: `unsafe`, `github.com/cilium/ebpf/internal/sys`, and local `unsafeBackingMemory` / `Unmarshal`.
- **Integration role**: Core bridge between Go values and kernel syscall buffers in this package; used to avoid copies where layout allows.
- **Risks**:
  - Lifetime/aliasing hazards: pointer may reference caller memory that must stay valid and unchanged.
  - Pointer-only buffers silently disable `Bytes()`/`Unmarshal`, so misuse can look like empty data.
  - `SyscallOutput` docs note returned memory contents are undefined.
- **Study notes**: Trace callers of `SyscallOutput` and `UnsafeBuffer` to verify they only use `Pointer()` on pointer-only instances.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sysenc/doc.go`

- **Purpose**: Package-level statement: `sysenc` provides efficient conversion between Go values and syscall interfaces.
- **Important symbols/config**: No runtime code; documentation only.
- **Dependencies**: None.
- **Integration role**: Establishes package intent for `marshal.go`, `buffer.go`, and layout checks.
- **Risks**: None directly.
- **Study notes**: Use as scope anchor: optimizations here prioritize syscall encoding efficiency over strict safety ergonomics.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sysenc/layout.go`

- **Purpose**: Detects whether types include unexported fields, gating unsafe direct-memory encoding/decoding.
- **Important symbols/config**:
  - `hasUnexportedFieldsCache sync.Map` caches results by `reflect.Type`.
  - `hasUnexportedFields(typ)` recursively inspects slices/arrays/pointers and structs.
  - Special case: `_` struct fields are allowed (matching `encoding/binary` behavior of zero-written blanks).
- **Dependencies**: `reflect`, `sync`.
- **Integration role**: Safety filter used by `unsafeBackingMemory` to reject types that should not bypass `encoding/binary`.
- **Risks**:
  - Reflection recursion cost is mitigated by cache but still relevant for many unique types.
  - Non-struct kinds default to `false`; comment notes ambiguity for kinds like `Chan`.
- **Study notes**: Confirm all performance-critical structs are export-clean if zero-copy paths are desired.

### `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/internal/sysenc/marshal.go`

- **Purpose**: Implements native-endian `Marshal`/`Unmarshal` with fast paths and unsafe zero-copy fallback logic.
- **Important symbols/config**:
  - `Marshal(data, size)` supports:
    - `encoding.BinaryMarshaler`
    - primitives (`int16/32/64`, `uint16/32/64`)
    - `string` and `[]byte`
    - general fallback via `binary.Write`
    - zero-copy when `unsafeBackingMemory(data)` length matches `size`
  - `Unmarshal(data, buf)` supports:
    - `encoding.BinaryUnmarshaler`
    - `*string`
    - `*[]byte` (clones input for compatibility)
    - fallback via pooled `bytes.Reader` + `binary.Read`
    - direct copy when destination backing memory is safely exposable
  - `bytesReaderPool sync.Pool` reduces allocations.
  - `unsafeBackingMemory(data)`:
    - only pointer/slice forms
    - validates `binary.Size` equals computed byte size
    - rejects unexported-field types (`hasUnexportedFields`)
    - returns `unsafe.Slice((*byte)(value.UnsafePointer()), valueSize)`
- **Dependencies**: `bytes`, `encoding`, `encoding/binary`, `reflect`, `slices`, `sync`, `unsafe`, and `github.com/cilium/ebpf/internal` (`NativeEndian`, buffer pool helpers).
- **Integration role**: Serialization engine behind syscall argument/result handling across eBPF internal syscalls.
- **Risks**:
  - Unsafe reinterpretation relies on strict runtime checks; still intentionally bends `unsafe.Pointer` layout rules.
  - Returned marshaled buffers may alias caller memory; mutating source concurrently is unsafe.
  - Size mismatch is hard-fail (`%T doesn't marshal to %d bytes`), so caller-provided expected sizes are correctness-critical.
  - `string` marshal path uses underlying string data; safe for read-only use but tied to value lifetime.
- **Study notes**:
  - Inspect callsites for expected `size` constants and whether they track kernel struct ABI changes.
  - Review structs passed to `Marshal` for padding/unexported fields, since that toggles fast-path eligibility.

