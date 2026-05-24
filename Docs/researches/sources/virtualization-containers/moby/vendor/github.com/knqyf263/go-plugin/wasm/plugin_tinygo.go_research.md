# Research: sources/virtualization-containers/moby/vendor/github.com/knqyf263/go-plugin/wasm/plugin_tinygo.go

Source group: `group-033521-7449f7503327`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/knqyf263/go-plugin/wasm/host.go`

**Purpose**
- Host-side WASM interop helpers (non-WASI plugin build), mainly for reading/writing guest linear memory.
- Provides a safe-ish wrapper around wazero memory/function calls with range/error checks.

**Important symbols / configuration**
- Build tag: `//go:build !wasip1` (host/importer side).
- `ReadMemory(mem api.Memory, offset, size uint32) ([]byte, error)`
  - Calls `mem.Read`, returns error on out-of-range.
- `WriteMemory(ctx context.Context, m api.Module, data []byte) (uint64, error)`
  - Requires exported guest `malloc`.
  - Calls `malloc(len(data))`, then writes bytes into `m.Memory()` at returned pointer.

**Dependencies**
- `github.com/tetratelabs/wazero/api` for `Memory`/`Module` abstraction.
- `context`, `errors`, `fmt`.

**Integration role**
- Bridges host code to plugin memory ABI: host allocates inside guest (`malloc`) then copies payload in.
- Implicitly pairs with plugin-side exported allocator (`malloc`) in `plugin.go`.

**Risks**
- No automatic free path on host side; caller must coordinate guest `free` (if needed) to avoid leaks.
- Assumes `malloc` result is a valid linear-memory offset.
- `uint64` pointer return from `malloc.Call` is downcast to `uint32` for memory write; relies on WASM32 assumptions.

**Study notes**
- Verify all call sites that use `WriteMemory` also manage lifecycle for allocated guest buffers.
- Track ABI contract: exported function names (`malloc`) are hard requirements.

---

## `sources/virtualization-containers/moby/vendor/github.com/knqyf263/go-plugin/wasm/plugin.go`

**Purpose**
- Plugin-side memory utilities for WASI (`wasip1`) non-TinyGo builds.
- Exposes `malloc`/`free` for host allocation and provides pointer/slice conversion helpers.

**Important symbols / configuration**
- Build tag: `//go:build wasip1 && !tinygo.wasm`.
- Global `allocations map[uint32][]byte`
  - Keeps allocated slices strongly referenced to prevent GC from reclaiming them.
- `allocate(size uint32) uint32`
  - Creates `[]byte`, stores in `allocations`, returns fake pointer (`uint32` cast of address).
- `//go:wasmexport malloc` -> `Malloc(size uint32) uint32`
- `//go:wasmexport free` -> `Free(ptr uint32)`
- `PtrToByte(ptr, size uint32) []byte`
- `ByteToPtr(buf []byte) (uint32, uint32)`

**Dependencies**
- `unsafe` only.

**Integration role**
- Defines the guest allocator ABI expected by host code (`malloc` export).
- Supports marshalling raw buffers across host/plugin boundary.

**Risks**
- Uses `unsafe` pointer arithmetic and `uintptr -> uint32` truncation assumptions (WASM32-dependent).
- `allocations` map is package-global and unsynchronized; concurrent access from multiple goroutines can race.
- Memory lifecycle correctness depends on external callers invoking `free`.
- `PtrToByte` can create invalid slices if ptr/size are untrusted.

**Study notes**
- Confirm concurrency model of plugin runtime (single-threaded vs concurrent host callbacks).
- Audit whether every host-side allocation path eventually calls exported `free`.

---

## `sources/virtualization-containers/moby/vendor/github.com/knqyf263/go-plugin/wasm/plugin_tinygo.go`

**Purpose**
- TinyGo-specific plugin memory interop implementation using C allocator.
- Provides pointer/byte conversion compatible with TinyGo WASM constraints.

**Important symbols / configuration**
- Build tag: `//go:build tinygo.wasm`.
- cgo import: `#include <stdlib.h>` with `C.malloc` / `C.free`.
- `PtrToByte(ptr, size uint32) []byte`
- `ByteToPtr(buf []byte) (uint32, uint32)`
  - Allocates C memory, copies buffer, returns pointer+length.
- `Free(ptr uint32)`
  - Frees via `C.free`.

**Dependencies**
- `import "C"` (`stdlib.h`), `unsafe`.

**Integration role**
- Alternate ABI-compatible backend for plugin memory management when compiled with TinyGo.
- Matches host expectations around passing raw pointer/length pairs.

**Risks**
- Manual memory management required; leaked C allocations if `Free` not called.
- `unsafe` slice construction can panic/corrupt if ptr/size invalid.
- Same WASM32 pointer-size assumption via `uint32` pointer transport.

**Study notes**
- Compare call sites between TinyGo and non-TinyGo paths to ensure identical ownership semantics.
- Validate that any returned pointer from `ByteToPtr` is always later released with `Free`.

