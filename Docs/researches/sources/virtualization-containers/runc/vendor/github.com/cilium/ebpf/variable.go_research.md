# Research: sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/variable.go

Source group: `group-037076-435e08477fe5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/variable.go`

**Purpose**
- Provides two wrappers for eBPF global-variable access:
- `VariableSpec`: pre-load mutation/read on `CollectionSpec` data sections.
- `Variable`: post-load direct memory access to globals in loaded collections (mmap-based).

**Important symbols / configuration**
- `VariableSpec` fields: `name`, `offset`, `size`, underlying `*MapSpec`, optional `*btf.Var`.
- `VariableSpec.Set/Get`: encode/decode with host endianness via `sysenc`; bounds-check `offset+size`; update map data blob at key `0`.
- `VariableSpec.copy`: deep-copies BTF var and rebinds to map with same name in copied `CollectionSpec`.
- `Variable` fields: `name`, `offset`, `size`, `t`, and `mm *Memory`.
- `newVariable`: validates bounds against memory region size.
- `Variable.ReadOnly`: true when mmap unsupported (`mm == nil`) or memory mapping is readonly.
- `Variable.Set/Get`: require direct access support; return `ErrNotSupported` on older kernels; `Set` rejects readonly with `ErrReadOnly`.

**Dependencies**
- `github.com/cilium/ebpf/btf`: type metadata (`btf.Var`) and cloning (`btf.Copy`).
- `github.com/cilium/ebpf/internal/sysenc`: marshaling/unmarshaling in native endianness.
- Internal types not defined here but required: `MapSpec`, `CollectionSpec`, `MapKV`, `Memory`, `ErrNotSupported`, `ErrReadOnly`.
- Standard `fmt`, `io` (`io.EOF` for out-of-bounds read semantics).

**Integration role**
- Bridges high-level typed variable operations to low-level storage:
- Before load: edits `.data`/`.rodata`-backed map payloads in specs.
- After load: reads/writes mapped memory directly, bypassing map syscalls for globals.
- Supports BTF-aware introspection via `Type()` for tooling/debug metadata workflows.

**Risks / edge cases**
- Native-endian encoding means cross-endian assumptions can break portability.
- `offset+size` casting to `int` can theoretically overflow on extreme values.
- `VariableSpec.Set` must copy map bytes to avoid aliasing due to shallow `MapSpec.Copy`; this code handles it explicitly.
- Post-load access hard-fails on kernels lacking mmapable global-variable support (documented as < Linux 5.5 behavior).
- `Variable.Get` uses raw slice access after bounds check; correctness depends on `Memory.bounds` and stable mapping lifetime.

**Study notes**
- Distinguish lifecycle clearly: `VariableSpec` (ELF/spec time) vs `Variable` (runtime/kernel-loaded).
- Error messages are contextual and preserve wrapped causes, useful for tracing variable name/map/offset failures.
- `Constant()` and `ReadOnly()` are related but not identical concepts: spec-time map mutability vs runtime mmap mutability.


