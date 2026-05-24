# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/detach/copy.go

Source group: `group-035620-cabe32cd1f0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/detach/copy.go`

### Purpose
Implements detach-aware stream copying for interactive container attach sessions. It behaves like `io.Copy`, but intercepts a configured byte sequence (`keys`) and returns `ErrDetach` to signal user-initiated detach.

### Important symbols / configuration
- `ErrDetach`: sentinel error (`"detached from container"`) used by callers to distinguish detach from I/O failure.
- `Copy(dst io.Writer, src io.Reader, keys []byte) (int64, error)`:
  - Main loop reads from `src` into a 32 KiB buffer.
  - If input appears to match the detach sequence byte-by-byte (currently only robustly when each read yields one byte), returns `(0, ErrDetach)`.
  - Otherwise writes buffered/preserved data to `dst`, tracks `written`, and propagates write/read errors similarly to `io.Copy`.

### Dependencies
- Standard library only:
  - `errors` for sentinel creation.
  - `io` for interfaces and `io.ErrShortWrite`/`io.EOF`.

### Integration role
This is a low-level utility in Podman common code, likely used by attach/exec terminal paths where stdin/stdout copying must support escape key sequences (e.g., detach without killing container process). Callers should branch on `ErrDetach` for control-flow behavior instead of treating it as fatal.

### Risks / edge cases
- **Partial-match handling across reads is fragile**: logic assumes per-byte progression (`nr == 1`) for multi-byte key sequences; typical buffered reads can contain multiple bytes, so detach detection may fail or behave inconsistently.
- **Potential duplication bug**: `preservBuf` appends `buf[0:nr]` on each key-iteration before deciding; for multi-key paths this can duplicate content written to `dst`.
- **Return value inconsistency on detach**: returns `0, ErrDetach` even after prior bytes may already have been written in earlier loop iterations; can surprise callers relying on `written`.
- **Empty `keys` behavior**: no detach possible (falls through to normal copy), which may be fine but is implicit.

### Study notes
- Compare with upstream/current Podman detach handling to confirm whether this vendored implementation has known fixes.
- Trace call sites to verify how `written` is used and whether `(0, ErrDetach)` is expected.
- If modifying, consider a small state machine for streaming sequence detection across arbitrary read boundaries (no duplication, deterministic matching).

