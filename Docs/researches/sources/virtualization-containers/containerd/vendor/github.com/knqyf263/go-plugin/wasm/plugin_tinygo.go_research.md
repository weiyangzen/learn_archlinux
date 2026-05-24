# Research: sources/virtualization-containers/containerd/vendor/github.com/knqyf263/go-plugin/wasm/plugin_tinygo.go

Source group: `group-028911-faf2e0cf1198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/knqyf263/go-plugin/wasm/host.go`

- **Purpose**
  - Host-side WASM memory helpers (non-`wasip1` build): safe-ish wrappers to read/write plugin linear memory.
- **Important symbols / configuration**
  - Build tag: `//go:build !wasip1`.
  - `ReadMemory(mem api.Memory, offset, size uint32) ([]byte, error)`: bounds-checked read via `mem.Read`.
  - `WriteMemory(ctx, m, data) (uint64, error)`:
    - Requires exported plugin function `malloc`.
    - Calls `malloc(len(data))`, then writes bytes at returned pointer.
    - Returns pointer (`uint64`) for later ABI calls.
- **Dependencies**
  - `github.com/tetratelabs/wazero/api` (`api.Memory`, `api.Module`).
  - `context`, `errors`, `fmt`.
- **Integration role**
  - Core host/plugin ABI bridge: host allocates space inside guest memory and copies request payloads before invoking plugin functions.
- **Risks**
  - Hard dependency on plugin exporting `malloc`; otherwise immediate failure.
  - No automatic free from host helper; caller must manage lifecycle/protocol.
  - Pointer cast/write assumes 32-bit linear memory offsets (`uint32(dataPtr)`).
- **Study notes**
  - Track where returned pointer is paired with length and whether/when plugin-side `free` is invoked.

---

## `sources/virtualization-containers/containerd/vendor/github.com/knqyf263/go-plugin/wasm/plugin.go`

- **Purpose**
  - Plugin-side memory ABI for `wasip1` (non-TinyGo): expose allocation functions and pointer/byte conversion helpers.
- **Important symbols / configuration**
  - Build tag: `//go:build wasip1 && !tinygo.wasm`.
  - Global `allocations map[uint32][]byte`: pins allocated slices to prevent GC reclaim.
  - `allocate(size uint32) uint32`: heap-alloc slice, returns fake pointer (`unsafe` address cast to `uint32`).
  - `//go:wasmexport malloc` → `Malloc`.
  - `//go:wasmexport free` → `Free` (deletes from map).
  - `PtrToByte(ptr,size)` and `ByteToPtr(buf)` for pointer/length ABI conversion.
- **Dependencies**
  - `unsafe` package and Go WASM export directives.
- **Integration role**
  - Counterpart to host `WriteMemory`: host calls exported `malloc`; plugin code uses pointer helpers to read/write buffers.
- **Risks**
  - Uses `unsafe` pointer reinterpretation; correctness tied to wasm32 assumptions.
  - `allocations` can leak if `free` not called.
  - Global map has no synchronization (likely acceptable in single-threaded WASM, but assumption matters).
- **Study notes**
  - Confirm all exported plugin entrypoints document ownership/free rules for buffers.

---

## `sources/virtualization-containers/containerd/vendor/github.com/knqyf263/go-plugin/wasm/plugin_tinygo.go`

- **Purpose**
  - TinyGo-specific plugin memory implementation using C allocator instead of Go-map pinning.
- **Important symbols / configuration**
  - Build tag: `//go:build tinygo.wasm`.
  - `ByteToPtr(buf)` allocates with `C.malloc`, copies bytes, returns pointer/len.
  - `PtrToByte(ptr,size)` creates unsafe slice view.
  - `Free(ptr)` calls `C.free`.
- **Dependencies**
  - cgo import `C` (`stdlib.h`), `unsafe`.
- **Integration role**
  - Alternate backend for same pointer/length ABI under TinyGo toolchain.
- **Risks**
  - Manual memory management: leaks if `Free` missed.
  - Unsafe slice views require valid pointer/size from caller.
  - Behavior depends on TinyGo+cgo/WASM runtime compatibility.
- **Study notes**
  - Compare call sites to ensure `Free` is consistently used for TinyGo-returned buffers, not only host-allocated ones.

