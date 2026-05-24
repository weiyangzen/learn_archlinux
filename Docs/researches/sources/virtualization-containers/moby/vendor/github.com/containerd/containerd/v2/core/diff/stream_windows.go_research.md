# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/diff/stream_windows.go

Source group: `group-033138-65eaa15ea2f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/diff/diff.go`

- **Purpose:** Defines the core diff/apply interfaces and option plumbing for containerd filesystem layer diffs.
- **Important symbols/config:**
  - `Config`: compare-time settings (`MediaType`, `Reference`, `Labels`, custom `Compressor`, `SourceDateEpoch`).
  - `ApplyConfig`: apply-time settings (`ProcessorPayloads`, `SyncFs`, `Progress` callback).
  - Interfaces: `Comparer.Compare(...)`, `Applier.Apply(...)`.
  - Option types: `Opt` and `ApplyOpt`, with helpers `WithCompressor`, `WithMediaType`, `WithReference`, `WithLabels`, `WithPayloads`, `WithSyncFs`, `WithProgress`, `WithSourceDateEpoch`.
- **Dependencies:** `mount.Mount` (containerd mount model), `ocispec.Descriptor` (OCI content metadata), `typeurl.Any` (typed payloads for processors).
- **Integration role:** This is the API contract layer used by concrete differ/applier implementations and caller code; it standardizes how diff behavior is configured without binding to a specific backend.
- **Risks/edge cases:**
  - `WithCompressor` requires caller to also set `MediaType`; file documents this but does not enforce it.
  - `WithLabels`/`WithPayloads` pass maps directly (shared mutable map risk if caller mutates later).
  - `WithProgress` behavior frequency is implementation-defined; callers must not assume granular updates.
- **Study notes:** `SourceDateEpoch` note indicates reproducibility support, but whiteout timestamps are explicitly zeroed since v2.0 (important when validating reproducible layers).

---

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/diff/stream.go`

- **Purpose:** Implements stream-processor registration/selection and default media-type handling for diff content streams.
- **Important symbols/config:**
  - Global `handlers []Handler`, `RegisterProcessor`, `GetProcessor`.
  - `ErrNoProcessor` when no matching handler exists.
  - Types: `Handler`, `StreamProcessorInit`, `StreamProcessor`, `RawProcessor`.
  - `compressedHandler` (registered in `init`) auto-decompresses compressed diff media types via `images.DiffCompression`.
  - Utility constructors: `StaticHandler`, `BinaryHandler`, `NewProcessorChain`.
  - `mediaTypeEnvVar = "STREAM_PROCESSOR_MEDIATYPE"` passed to binary processors.
- **Dependencies:** `images.DiffCompression`, `archive/compression.DecompressStream`, OCI layer media type constants, `typeurl.Any` payload channel.
- **Integration role:** Acts as the dispatch layer between raw content streams and transformation processors (decompression or external binaries) before apply/unpack logic consumes data.
- **Risks/edge cases:**
  - Global `handlers` has no synchronization; concurrent registration would be unsafe.
  - Handler resolution is reverse-order (last registered wins), which is powerful but can silently override defaults.
  - `stdProcessor.Close()` is a no-op; upstream stream ownership/lifecycle must be handled correctly.
- **Study notes:** `BinaryHandler` ties processor-specific payload lookup to `id`; caller must keep payload map keys aligned with processor IDs.

---

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/diff/stream_unix.go`

- **Purpose:** Unix implementation of external binary-backed stream processors.
- **Important symbols/config:**
  - `NewBinaryProcessor(...)` launches command with `exec.CommandContext`.
  - Injects `STREAM_PROCESSOR_MEDIATYPE=<input-media-type>`.
  - Optional payload is protobuf-encoded (`typeurl.MarshalProto` + `proto.Marshal`) and passed via `ExtraFiles` pipe fd.
  - `binaryProcessor` implements `StreamProcessor` + `RawProcessor` + async `Wait(ctx)`/`Err()`.
- **Dependencies:** OS process APIs, protobuf/typeurl, pipe I/O, context cancellation.
- **Integration role:** Enables pluggable transform stages (e.g., decrypt/decode/custom formats) using external executables while preserving stream semantics.
- **Risks/edge cases:**
  - On `cmd.Start()` failure, opened pipes/buffers are not explicitly closed in this function path.
  - `wait()` stores stderr only for `*exec.ExitError`; non-exit errors may be dropped from `Err()`.
  - `Close()` force-kills process; callers needing graceful completion should use `Wait(...)` semantics carefully.
- **Study notes:** `RawProcessor` fast-path passes file descriptors directly, avoiding an extra copy layer when chaining processors.

---

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/diff/stream_windows.go`

- **Purpose:** Windows counterpart of binary stream processor with named-pipe payload transport.
- **Important symbols/config:**
  - Same command launch flow as Unix plus `processorPipe = "STREAM_PROCESSOR_PIPE"`.
  - Payload delivery uses `winio.ListenPipe` on `\\.\pipe\containerd-processor-<id>-pipe`.
  - Also sets `STREAM_PROCESSOR_MEDIATYPE`.
  - `binaryProcessor` structure and methods mirror Unix implementation.
  - `getUiqPath()` derives a unique suffix via temp-dir basename.
- **Dependencies:** `github.com/Microsoft/go-winio` for named pipes, containerd `log` for accept errors, plus protobuf/typeurl.
- **Integration role:** Preserves the same plugin processor model on Windows where `ExtraFiles` fd passing is not used in the same way.
- **Risks/edge cases:**
  - Similar potential resource-leak path if `cmd.Start()` fails after pipe setup.
  - Background goroutine logs accept failures but does not propagate them directly to constructor return.
  - Same stderr/error-capture limitation as Unix (`Err()` mainly reflects exit-error stderr).
- **Study notes:** Cross-platform design keeps processor contract consistent while changing payload transport mechanism (fd vs named pipe).

