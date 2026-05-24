# Research: sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sysenc/marshal.go

Source group: `group-037084-8a94c32b635e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sysenc/buffer.go`

**Purpose**
- Defines `Buffer`, a thin unsafe wrapper for syscall-oriented byte storage.
- Supports normal copy-based marshaling and zero-copy modes for performance-sensitive paths.

**Important symbols / configuration**
- `type Buffer { ptr unsafe.Pointer; size int }`: pointer + logical size.
- `const syscallPointerOnly = -1`: sentinel meaning “pointer valid for syscalls, byte view disabled”.
- `newBuffer([]byte)`: internal constructor from slice backing memory.
- `UnsafeBuffer(ptr)`: builds pointer-only buffer for zero-copy unmarshaling.
- `SyscallOutput(dst, size)`: allocates syscall write target; attempts zero-copy reuse of `dst` backing memory via `unsafeBackingMemory`.
- `Pointer() sys.Pointer`: always returns syscall pointer, even in pointer-only mode.
- `Unmarshal(data any)`: no-op in pointer-only mode; otherwise decodes from `Bytes()`.
- `Bytes()`: returns `nil` in pointer-only mode.

**Dependencies**
- `unsafe` for pointer/slice reinterpretation.
- `github.com/cilium/ebpf/internal/sys` for syscall pointer abstraction.
- Local `Unmarshal` and `unsafeBackingMemory` helpers from package.

**Integration role**
- Acts as the exchange type between encode/decode logic (`marshal.go`) and low-level syscall APIs.
- Enables fast path where kernel writes directly into destination memory, avoiding extra copy.

**Risks**
- Pointer-only sentinel is stateful and easy to misuse if callers assume `Bytes()` is always non-nil.
- Unsafe pointer lifetime/aliasing rules depend on caller discipline.
- Zero-copy path requires exact size/layout matching; mismatch falls back but logic relies on runtime checks.

**Study notes**
- Key behavior hinge: `size == syscallPointerOnly`.
- `SyscallOutput` can make `Unmarshal` a deliberate no-op when destination already aliases syscall output memory.
- Read together with `unsafeBackingMemory` for safety gates.

---

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sysenc/doc.go`

**Purpose**
- Package doc: `sysenc` provides efficient conversion of Go values to syscall interfaces.

**Important symbols / configuration**
- No executable symbols; only package-level intent.

**Dependencies**
- None in file.

**Integration role**
- Establishes package scope: performance-oriented marshaling/unmarshaling for kernel/syscall interaction.

**Risks**
- None directly; conceptual risk is that “efficient conversion” implies unsafe optimizations elsewhere.

**Study notes**
- Use as the framing statement for `buffer.go`, `layout.go`, and `marshal.go`.

---

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sysenc/layout.go`

**Purpose**
- Detects whether a type tree contains unexported fields, blocking unsafe fast-path byte reinterpretation.

**Important symbols / configuration**
- `hasUnexportedFieldsCache sync.Map`: memoizes per-`reflect.Type` result.
- `hasUnexportedFields(typ reflect.Type) bool`:
  - Recurses through `Slice`, `Array`, `Pointer` element types.
  - For `Struct`, flags unexported fields except `_` (aligned with `encoding/binary` underscore behavior).
  - Returns false for non-aggregate kinds.

**Dependencies**
- `reflect` for structural inspection.
- `sync` for concurrent cache.

**Integration role**
- Safety/predictability filter used by `unsafeBackingMemory` in `marshal.go`.
- Prevents bypassing `encoding/binary` semantics for types with inaccessible/internal fields.

**Risks**
- Cache is unbounded over distinct reflected types (usually acceptable, but lifetime-long).
- Non-struct kinds default false; correctness depends on other checks in `unsafeBackingMemory`.

**Study notes**
- This is a guardrail, not a full layout validator; padding/unsupported-type checks are handled separately via `binary.Size`.

---

### `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/internal/sysenc/marshal.go`

**Purpose**
- Core encode/decode engine for native-endian syscall data, with aggressive zero-copy/low-allocation fast paths.

**Important symbols / configuration**
- `Marshal(data any, size int) (Buffer, error)`:
  - Rejects `nil`.
  - Special-cases `encoding.BinaryMarshaler`, `string`, `[]byte`, and scalar int/uint widths.
  - Attempts `unsafeBackingMemory(data)` if size matches.
  - Fallback: `binary.Write` into pooled internal buffer.
  - Enforces exact output size match.
- `Unmarshal(data interface{}, buf []byte) error`:
  - Special-cases `encoding.BinaryUnmarshaler`, `*string`, `*[]byte`.
  - Attempts direct copy into unsafe backing memory when exact-size compatible.
  - Fallback: pooled `bytes.Reader` + `binary.Read`, and verifies full buffer consumption.
- `bytesReaderPool sync.Pool`: reduces reader allocations.
- `unsafeBackingMemory(data any) []byte`:
  - Supports pointer/slice inputs only.
  - Validates runtime layout via `binary.Size` vs computed size.
  - Rejects unexported-field types via `hasUnexportedFields`.
  - Reinterprets memory as `[]byte` via `unsafe.Slice`.

**Dependencies**
- Stdlib: `bytes`, `encoding`, `encoding/binary`, `errors`, `fmt`, `reflect`, `slices`, `sync`, `unsafe`.
- Internal: `github.com/cilium/ebpf/internal` for `NativeEndian` and pooled buffer helpers.
- Local: `hasUnexportedFields` from `layout.go`, `Buffer` from `buffer.go`.

**Integration role**
- Central conversion layer for eBPF syscall structs/attributes in vendored cilium/ebpf internals.
- Balances binary compatibility with performance by gating unsafe fast paths behind runtime checks.

**Risks**
- Unsafe reinterpretation explicitly violates strict unsafe-pointer equivalence rules; safety is “safe-ish” by assumptions documented in comments.
- Zero-copy marshal means caller must not mutate source for `Buffer` lifetime.
- Behavior differs by input shape (`*[]byte` replace semantics, string copy semantics), which can surprise callers.
- Relies on `binary.Size`; edge runtime/compiler behavior changes could affect fast-path eligibility.

**Study notes**
- Fast-path eligibility checklist: pointer/slice kind, non-nil, `binary.Size` exact, no unexported fields.
- Native endianness is intentional (`internal.NativeEndian`) and critical for syscall ABI correctness.
- Exact-size checks in both marshal/unmarshal are key correctness constraints, not just optimization details.

