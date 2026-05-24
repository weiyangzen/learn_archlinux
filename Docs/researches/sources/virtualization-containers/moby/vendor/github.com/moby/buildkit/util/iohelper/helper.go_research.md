# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/iohelper/helper.go

Source group: `group-033671-1f821eace32f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/iohelper/helper.go`

**Purpose**
- Provides small IO utility wrappers used to compose `io.Reader`/`io.Writer`/`io.Closer` behaviors in BuildKit vendored code.
- Focuses on close-chaining, adapter types, and lightweight byte counting.

**Important symbols / configuration**
- `NopWriteCloser`: wraps an `io.Writer` and implements `Close()` as no-op.
- `closeFunc`: function type adapter implementing `io.Closer`.
- `WithCloser(r io.ReadCloser, closer func() error) io.ReadCloser`:
  - Returns a combined closer that closes `r` then runs `closer`.
  - If `r.Close()` fails, wraps that error and includes second close error text.
- `WriteCloser` struct:
  - Embeds `io.WriteCloser` plus `CloseFunc func() error`.
  - `Close()` executes both and wraps primary close failure similarly.
- `Counter`:
  - Thread-safe write byte counter via `sync.Mutex`.
  - `Write` increments internal `n` and discards payload.
  - `Size()` returns accumulated bytes.
- `ReaderAtCloser` interface:
  - Requires `io.ReaderAt`, `io.Closer`, and `Size() int64`.
- `ReadCloser(in ReaderAtCloser) io.ReadCloser`:
  - Builds section reader over full `[0, Size())` range and preserves original closer.
- `readCloser`: internal struct combining `io.Reader` + `io.Closer`.

**Dependencies**
- Standard library: `io`, `sync`.
- External: `github.com/pkg/errors` for `Wrapf`-style error context.

**Integration role**
- Common glue layer where callers need to:
  - Add cleanup logic without rewriting stream types.
  - Expose `io.ReadCloser` from random-access backends.
  - Measure bytes through writer-compatible interfaces.
- Likely used in data-transfer, export/import, and content streaming paths where cleanup ordering matters.

**Risks / edge cases**
- `WithCloser`/`WriteCloser` always run both close operations; secondary close can still fail even after primary failure.
- Error wrapping favors the first close error as primary; second is embedded in message, not as structured multi-error.
- `Counter.Write` ignores downstream IO semantics (always succeeds, no passthrough), so it is only suitable as a sink/side counter.
- `ReadCloser` trusts `Size()`; incorrect size can truncate or overstate readable range.

**Study notes**
- Pattern to remember: embedding interfaces in small structs (`readCloser`) for adapter composition.
- This file is intentionally minimal and reusable; no package-level state, no config knobs.
- If modernizing, compare with Go 1.20+ multi-error patterns (`errors.Join`) vs current `pkg/errors` text wrapping.

