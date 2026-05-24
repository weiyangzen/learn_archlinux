## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/u32/u32.go`

### Purpose
Provides a tiny utility to encode a `uint32` into 4 bytes in little-endian order.

### Important symbols / configuration
- `func LeBytes(v uint32) []byte`
  - Returns a newly allocated `[]byte` of length 4.
  - Byte layout: least significant byte first (`v`, `v>>8`, `v>>16`, `v>>24`).

No runtime configuration or build tags in this file.

### Dependencies
- Uses only Go built-ins (`byte`, bit shifts, slice literal).
- No imports; no external package dependencies.

### Integration role
- Internal helper under `wazero/internal/u32`, likely used where deterministic LE encoding is needed without pulling in `encoding/binary` helpers at call sites.
- In vendored `wazero` code, this is part of low-level binary/data-path utilities (e.g., serialization, memory encoding, protocol/runtime internals).

### Risks / caveats
- Allocates on each call; in hot paths this may add GC pressure versus writing into a caller-provided buffer.
- Name `LeBytes` implies endian contract; misuse in big-endian contexts would be a logic bug.
- Returns mutable slice; callers can modify contents (usually fine but worth noting).

### Study notes
- Equivalent behavior to `binary.LittleEndian.PutUint32(buf, v)` with `buf` size 4, but packaged as a convenience allocator.
- Good candidate to trace usages when studying performance-sensitive encoding in wazero/containerd vendored paths.
