# Research: sources/virtualization-containers/containerd/core/diff/stream_windows.go

Source group: `group-028369-b93d192deefd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/core/diff/diff.go`

- **Purpose**: Defines the core `diff` package interfaces and option/config types for two flows: creating filesystem diffs (`Comparer`) and applying diffs (`Applier`).
- **Important symbols / configuration**:
  - `Config`: compare-time settings (`MediaType`, `Reference`, `Labels`, custom `Compressor`, `SourceDateEpoch`).
  - `ApplyConfig`: apply-time settings (`ProcessorPayloads`, `SyncFs`, `Progress` callback).
  - Functional options: `Opt` and `ApplyOpt`, with helpers like `WithMediaType`, `WithReference`, `WithPayloads`, `WithProgress`, `WithSourceDateEpoch`.
  - `WithProgress` wraps descriptor-aware callback into `ApplyConfig.Progress func(int64)`.
- **Dependencies**:
  - `mount.Mount` (containerd mount abstraction).
  - OCI descriptor/media model (`ocispec.Descriptor`).
  - `typeurl.Any` for processor-specific payloads.
- **Integration role**:
  - Contract layer used by concrete differ/applier implementations elsewhere.
  - Option helpers are the primary API surface for callers to control diff format, content-store tracking, reproducibility, and processor behavior.
- **Risks / caveats**:
  - `WithCompressor` requires caller to also set matching `MediaType`; mismatch can cause downstream interpretation errors.
  - `WithLabels`/`WithPayloads` assign maps directly (no defensive copy), so caller mutation after option application can have side effects.
  - `WithSourceDateEpoch` comment notes whiteout timestamps are still zeroed since v2.0; reproducibility expectations must account for that.
- **Study notes**:
  - This file is intentionally interface-heavy; implementation behavior lives in differ/applier backends and stream processor code.
  - Good starting point for understanding containerd diff API contracts and extension points.

---

### `sources/virtualization-containers/containerd/core/diff/stream.go`

- **Purpose**: Implements stream processor registration/selection and default processing chain for diff payload media types (notably compression handling).
- **Important symbols / configuration**:
  - Global registry: `handlers []Handler`, with `RegisterProcessor`.
  - Resolution: `GetProcessor` walks handlers in reverse so later registrations override earlier ones.
  - Errors: `ErrNoProcessor`.
  - Processor types:
    - `StreamProcessor` (`io.ReadCloser` + `MediaType()`).
    - `RawProcessor` (`File() *os.File`) for direct-fd piping.
  - Default handler: `compressedHandler` registered in `init()`.
  - `BinaryHandler(...)`: factory for external-binary-backed processors keyed by processor `id` and accepted `mediaTypes`.
  - Constant `mediaTypeEnvVar = "STREAM_PROCESSOR_MEDIATYPE"`.
- **Dependencies**:
  - `images.DiffCompression` for media-type compression detection.
  - `compression.DecompressStream` for transparent decompression.
  - `typeurl.Any` payload map plumbed to processor inits.
- **Integration role**:
  - Central dispatch point between raw content streams and transformation processors (decompression, custom binary processors such as decryption/transcoding).
  - `NewProcessorChain` creates root processor wrapper around a plain `io.Reader`.
- **Risks / caveats**:
  - Global mutable `handlers` has no synchronization; runtime concurrent registration would be unsafe.
  - `stdProcessor.Close()` and `processorChain.Close()` are no-ops; upstream owner must ensure underlying resources are closed where needed.
  - Handler precedence depends on registration order; plugin loading order can change behavior.
- **Study notes**:
  - Reverse-order lookup is key to customization semantics.
  - `BinaryHandler` bridges payload routing (`payloads[id]`) with external process execution implemented per-OS.

---

### `sources/virtualization-containers/containerd/core/diff/stream_unix.go`

- **Purpose**: Unix implementation of `NewBinaryProcessor`, launching an external processor binary and wiring stream I/O + optional payload transfer.
- **Important symbols / configuration**:
  - Build tag: `//go:build !windows`.
  - `NewBinaryProcessor(...)`:
    - Starts `exec.CommandContext`.
    - Exposes input media type via `STREAM_PROCESSOR_MEDIATYPE`.
    - Sends optional serialized `typeurl.Any` payload through `cmd.ExtraFiles` pipe fd.
    - Uses `RawProcessor.File()` when available for stdin.
  - `binaryProcessor`:
    - Wraps stdout read pipe (`r`), result media type (`mt`), stderr capture.
    - Async `wait()` captures exit errors into `err`.
    - `Wait(ctx)` blocks on completion or context cancel.
- **Dependencies**:
  - OS/process APIs (`os/exec`, `os.Pipe`), protobuf marshalling (`proto.Marshal` + `typeurl.MarshalProto`).
- **Integration role**:
  - Runtime adapter used by `BinaryHandler` to execute external stream transforms in diff apply/processing pipeline.
  - Supports zero-copy-ish fd handoff path via `RawProcessor`.
- **Risks / caveats**:
  - Goroutine writing payload ignores `io.Copy`/`Close` errors.
  - `Close()` force-kills process; may truncate graceful shutdown paths.
  - Non-`ExitError` failures from `cmd.Wait()` are not stored in `c.err`.
  - Stderr text is returned as plain error string (no structured status).
- **Study notes**:
  - `done` channel specifically avoids race between `Wait()` completion and reading `c.err`.
  - Payload transport differs from Windows (extra file descriptor vs named pipe).

---

### `sources/virtualization-containers/containerd/core/diff/stream_windows.go`

- **Purpose**: Windows-specific binary processor implementation parallel to Unix, with payload transfer over named pipes.
- **Important symbols / configuration**:
  - `processorPipe = "STREAM_PROCESSOR_PIPE"` env var for payload channel path.
  - `NewBinaryProcessor(...)`:
    - Creates unique named pipe `\\.\pipe\containerd-processor-<id>-pipe`.
    - Accepts one connection and streams serialized payload bytes.
    - Sets both `STREAM_PROCESSOR_PIPE` and `STREAM_PROCESSOR_MEDIATYPE`.
  - `binaryProcessor` lifecycle mirrors Unix (`wait`, `Wait`, `Close`, `Err`).
  - `getUiqPath()` builds unique token via temp dir basename.
- **Dependencies**:
  - `go-winio` for named pipe listener.
  - containerd logging for pipe accept failures.
  - Same protobuf/typeurl serialization path as Unix.
- **Integration role**:
  - Enables external processor execution and payload passing on Windows where Unix-style `ExtraFiles` fd passing is unavailable.
- **Risks / caveats**:
  - Payload sender goroutine logs accept error but processor startup continues; downstream binary may block/fail waiting for payload.
  - `io.Copy`/`conn.Close` errors are ignored.
  - Same process-kill behavior and `Wait()` error-capture limitation as Unix.
  - Pipe name uniqueness relies on temp-path token generation; low collision risk but no explicit retry loop.
- **Study notes**:
  - Cross-platform parity is high; only payload transport mechanism differs materially.
  - Environment-variable contract (`STREAM_PROCESSOR_PIPE`, `STREAM_PROCESSOR_MEDIATYPE`) is part of external processor ABI.

