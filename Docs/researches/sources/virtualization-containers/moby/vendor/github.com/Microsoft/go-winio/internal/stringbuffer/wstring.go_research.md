# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/internal/stringbuffer/wstring.go

Source group: `group-032894-f3f20e04fe92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/internal/stringbuffer/wstring.go`

**Purpose**
- Implements a pooled UTF-16 buffer wrapper (`WString`) for Windows API interop in `go-winio`.
- Reduces allocations for repeated path/string marshaling by reusing `[]uint16` buffers via `sync.Pool`.

**Important symbols / configuration**
- `const MinWStringCap = 310`
  - Baseline capacity sized for common Windows path needs (`MAX_PATH` + volume GUID prefix + null terminator).
- `var pathPool sync.Pool`
  - Stores `*[]uint16` (not `[]uint16`) to avoid extra heap allocation of slice header in interface storage.
- `NewWString() *WString`
  - Pulls a buffer from pool; caller must later call `Free()`.
- `(*WString).Free()`
  - Returns current buffer to pool and nils internal slice.
- `(*WString).ResizeTo(c uint32) uint32`
  - Growth policy: at least `MinWStringCap`, and typically doubles capacity.
  - Copies old contents, frees old pooled buffer.
- Accessors:
  - `Buffer() []uint16`
  - `Pointer() *uint16` (first element pointer for syscall-style APIs)
  - `Cap() uint32`
  - `String() string` (null-terminated UTF-16 decode using `utf16.Decode`)

**Dependencies**
- Standard library only:
  - `sync` for pooling.
  - `unicode/utf16` for decode.
- Explicitly avoids `golang.org/x/sys/windows` to keep file non-Windows-build constrained.

**Integration role**
- Internal utility in vendored `go-winio`; likely used by Windows-facing code paths needing mutable UTF-16 buffers and raw pointers.
- Bridges Go strings/buffers to Win32 conventions (UTF-16 + null termination).

**Risks / edge cases**
- Not thread-safe per instance (`WString` methods mutate internal state).
- `String()` assumes null-terminated content; if missing terminator, decodes full buffer (including stale pooled data).
- Reused pooled buffers are not zeroed; callers must manage content hygiene before relying on string conversion.
- `Pointer()` becomes invalid after `ResizeTo`/`Free`; external code must not retain across mutations.
- `uint32` capacities avoid signed-int semantics but may still depend on architecture limits during `make([]uint16, c)` conversion/runtime allocation behavior.

**Study notes**
- Design emphasizes allocation behavior details (slice-header indirection in `sync.Pool`), indicating performance-sensitive syscall boundary code.
- `empty()` checks both nil receiver and zero-cap buffer; makes methods tolerant of post-`Free`/nil usage.
- Buffer growth mirrors common Go buffer doubling patterns, suggesting predictable amortized behavior.

