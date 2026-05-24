# Research: sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/variable.go

Source group: `group-033056-a630646bc4a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/variable.go`

**Purpose**
Implements two wrappers for eBPF global variable access:
- `VariableSpec`: pre-load mutation/read of globals via `CollectionSpec`/`MapSpec` data bytes.
- `Variable`: post-load mutation/read via direct mmap-backed memory (`Memory`) instead of map syscalls.

**Important symbols and behavior**
- `type VariableSpec` (`name`, `offset`, `size`, `m *MapSpec`, `t *btf.Var`)
  - `Set(in any)`: marshals input with host endianness (`sysenc.Marshal`), copies underlying map data slice defensively, writes at `[offset:offset+size]`, stores back into `m.Contents[0]`.
  - `Get(out any)`: reads bytes from map data section and unmarshals into `out`.
  - `Constant()`: proxies `m.readOnly()` (read-only from BPF program perspective).
  - `Type()`: exposes BTF var metadata (`*btf.Var`), can be `nil`.
  - `copy(cpy *CollectionSpec)`: rebinds to map of same name in copied collection; deep-copies BTF var (`btf.Copy`), returns `nil` if map not found.
- `type Variable` (`name`, `offset`, `size`, `t *btf.Var`, `mm *Memory`)
  - `newVariable(...)`: validates bounds against `mm.Size()` when memory exists.
  - `ReadOnly()`: `true` when mmap access unsupported (`mm == nil`) or memory marked read-only.
  - `Set(in any)`: requires Linux 5.5+ mmap support (`mm != nil`), rejects read-only (`ErrReadOnly`), marshals and `WriteAt` to mapped memory.
  - `Get(out any)`: requires `mm != nil`, bounds-checks, unmarshals from `mm.b` slice.

**Dependencies**
- `github.com/cilium/ebpf/internal/sysenc`: host-endian marshal/unmarshal and fixed-size encoding contract.
- `github.com/cilium/ebpf/btf`: variable type metadata and copy support.
- Internal types not defined here but relied on heavily: `MapSpec`, `CollectionSpec`, `Memory`, `MapKV`, `ErrNotSupported`, `ErrReadOnly`.

**Integration role**
- Bridges user-facing global variable APIs across lifecycle stages:
  - Before load: mutate ELF/map-backed initial values safely (`VariableSpec`).
  - After load: access live kernel-side backing memory directly (`Variable`) when kernel supports `BPF_F_MMAPABLE`.
- Preserves type introspection via BTF at both stages.

**Risks / edge cases**
- Size/offset mismatch triggers runtime errors; correctness depends on external symbol layout metadata.
- `VariableSpec.Set` assumes data map content shape (`Contents[0]` key `0`); malformed/atypical map content could break expectations.
- Direct access path hard-fails on older kernels (`ErrNotSupported` wrapped).
- Endianness is host-native only; cross-endian assumptions are invalid.
- `copy()` may silently drop variable (`nil`) if matching map name is absent in copied collection.

**Study notes**
- Distinguish semantics clearly: `Constant()` (BPF-side mutability) vs `ReadOnly()` (runtime mmap writability).
- Defensive full-slice copy in `VariableSpec.Set` is critical due to shallow `MapSpec.Copy()` behavior.
- Error wrapping includes variable/map names, which is useful for debugging multi-variable collections.

