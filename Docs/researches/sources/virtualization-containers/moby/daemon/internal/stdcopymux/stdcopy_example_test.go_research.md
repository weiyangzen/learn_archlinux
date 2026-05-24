# Research: sources/virtualization-containers/moby/daemon/internal/stdcopymux/stdcopy_example_test.go

Source group: `group-032493-812d258e28bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/internal/stdcopymux/stdcopy_example_test.go`

- **Purpose**: Executable example showing end-to-end multiplexing (`NewStdWriter`) and demultiplexing (`stdcopy.StdCopy`) across `stdout`, `stderr`, and `Systemerr`.
- **Important symbols/config**:
  - `io.Pipe()` simulates a live stream connection.
  - `stdcopymux.NewStdWriter(..., stdcopy.Stdout|Stderr|Systemerr)` creates per-stream writers over one shared pipe writer.
  - Goroutine runs `stdcopy.StdCopy` before writes begin, matching real streaming behavior.
  - `for range 10` emits repeated frames (requires modern Go integer-range support).
- **Dependencies**: `github.com/moby/moby/api/pkg/stdcopy`, `github.com/moby/moby/v2/daemon/internal/stdcopymux`, plus stdlib `io`, `os`, `time`, `fmt`, `errors`.
- **Integration role**: Documentation-quality regression check for wire compatibility between this package’s writer framing and `stdcopy` demux logic.
- **Risks/edge cases**:
  - Uses timing (`Sleep`) to interleave writes; example output depends on deterministic framing but not strict scheduling.
  - Uses `os.Stdout` for both out/err in example; does not validate separation at terminal level.
- **Study notes**: Confirms `Systemerr` is surfaced as demux error text (`error from daemon in stream: ...`), not normal stream payload.

---

### FILE: `sources/virtualization-containers/moby/daemon/internal/stdcopymux/stdcopy_test.go`

- **Purpose**: Unit/benchmark coverage for `stdWriter` behavior and compatibility contract with `stdcopy.StdCopy`.
- **Important symbols/config**:
  - `startingBufLen = 32*1024 + 8 + 1` stresses frame boundaries around header-size-adjacent payloads.
  - `errWriter` simulates downstream write failures/short writes/negative counts.
  - `customReader` simulates read-path failures after controlled successful calls.
  - `getSrcBuffer()` builds a muxed test stream via `NewStdWriter`.
- **Dependencies**: stdlib `bytes`, `errors`, `io`, `strings`, `testing`; external `stdcopy`.
- **Integration role**:
  - Validates that framed output from this package is consumable by `stdcopy.StdCopy`.
  - Verifies error propagation semantics in both directions (read errors, write errors, short writes, `Systemerr` stream errors).
- **Risks/edge cases surfaced by tests**:
  - Nil writer receiver/path must fail (`writer not instantiated` path in implementation).
  - Nil payload writes are treated as no-op.
  - Underlying writer returning fewer than header bytes must not produce negative user-visible `n`.
  - Corrupted/invalid prefixes should not panic; behavior for malformed input is explicitly asserted.
  - `Systemerr` frames terminate with returned error containing system message.
- **Study notes**:
  - Tests intentionally assert nuanced `StdCopy` behavior (some corruption yields nil error + partial/zero written).
  - `TestNewStdWriter` failure message mentions “invalid StdType” but test passes `Stdout`; message text appears stale.

---

### FILE: `sources/virtualization-containers/moby/daemon/internal/stdcopymux/writer.go`

- **Purpose**: Implements stream-framing writer used to multiplex multiple logical streams over one `io.Writer` for Docker/Moby stdcopy protocol.
- **Important symbols/config**:
  - Header constants: `stdWriterPrefixLen=8`, FD byte at index `0`, payload size (big-endian uint32) at index `4`.
  - `stdWriter` embeds `io.Writer` and stores stream prefix byte.
  - `Write(p)` prepends 8-byte header then writes header+payload in one underlying write call.
  - `bufPool` (`sync.Pool` of `*bytes.Buffer`) reduces allocation churn.
  - `NewStdWriter(w, streamType)` wraps writer with selected stream tag.
- **Dependencies**: stdlib `bytes`, `encoding/binary`, `errors`, `io`, `sync`; external `stdcopy` for stream type constants.
- **Integration role**: Producer side of the mux protocol consumed by `stdcopy.StdCopy`; used by daemon-side streaming paths to combine stdout/stderr/system errors onto one channel.
- **Risks/edge cases**:
  - No validation of `streamType`; arbitrary byte can be emitted.
  - `bufPool` can retain large buffers after large writes (memory retention tradeoff).
  - Return count is adjusted by subtracting header bytes from underlying `Write` result; relies on downstream writer semantics.
  - `nil` payload is silently accepted as zero write.
- **Study notes**:
  - Protocol framing is minimal and fixed-size, making compatibility sensitive to header layout constants.
  - `Systemerr` semantics are not implemented here directly, but enabled by stream prefix and enforced by `stdcopy.StdCopy`.

