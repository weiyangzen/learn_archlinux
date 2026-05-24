# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/encoding/encoding_v2.go

Source group: `group-035942-39263d4021a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/encoding/encoding.go`

- **Purpose**
  - Defines gRPC’s core pluggable encoding contracts: `Compressor` and `Codec`.
  - Provides global registration/lookup for compressors and codecs used by all clients/servers in-process.
  - Exposes `Identity = "identity"` for uncompressed stream signaling (noted as internal-use intent).

- **Important symbols / configuration**
  - `type Compressor` with `Compress`, `Decompress`, `Name`.
  - `RegisterCompressor`, `GetCompressor`, `registeredCompressor map[string]Compressor`.
  - `type Codec` with `Marshal`, `Unmarshal`, `Name`.
  - `RegisterCodec`, `GetCodec`, `registeredCodecs map[string]any`.
  - `init()` wires `internal.RegisterCompressorForTesting` to allow test-time temporary replacement and cleanup.
  - Name handling differences:
    - Compressor names stored as-is.
    - Codec names normalized to lowercase (`strings.ToLower`) before storage/lookup.
  - Registration guardrails:
    - `RegisterCodec(nil)` and empty codec `Name()` panic.
    - Last registration wins on name collisions.
    - Registration is explicitly documented as init-time only, not thread-safe.

- **Dependencies**
  - Stdlib: `io`, `strings`, `slices`.
  - gRPC internal packages:
    - `encoding/internal` for test hook injection.
    - `internal/grpcutil` for global compressor-name tracking (`RegisteredCompressorNames`, lookup helper).

- **Integration role**
  - Sits on the boundary between transport/content-type metadata and payload transformation.
  - Called by higher-level gRPC send/receive paths to resolve encoding by header subtype/content-coding.
  - Shared global registry means all imported codec/compressor plugins affect process-wide behavior.

- **Risks / edge cases**
  - Global mutable maps are not synchronized; late/runtime registration can race.
  - Duplicate names silently override prior implementations.
  - Mixed case codec subtype lookups fail unless caller lowercases consistently.
  - Compressor registry side-effect on `grpcutil.RegisteredCompressorNames` can create ordering/global-state coupling.
  - Test hook modifies global state; incorrect cleanup can leak registry mutations between tests.

- **Study notes**
  - Track where `GetCodec`/`GetCompressor` are invoked in RPC path to understand fallback/error behavior.
  - Verify how `grpcutil.RegisteredCompressorNames` is used in negotiation/headers.
  - Note this package is marked **EXPERIMENTAL**, so API stability is weaker even though widely used in vendored trees.

---

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/encoding/encoding_v2.go`

- **Purpose**
  - Introduces `CodecV2`, a newer codec interface using `mem.BufferSlice` for buffer ownership/refcount-aware encoding.
  - Extends same global registration table to support both legacy `Codec` and `CodecV2`.

- **Important symbols / configuration**
  - `type CodecV2`:
    - `Marshal(v any) (mem.BufferSlice, error)` with explicit requirement buffers hold references for gRPC to release later.
    - `Unmarshal(data mem.BufferSlice, v any) error` with warning that input data is freed after return unless codec retains refs.
    - `Name() string`.
  - `RegisterCodecV2`:
    - Panic on `nil` or empty `Name()`.
    - Lowercases name; writes into shared `registeredCodecs`.
    - Documented precedence: if both v1 and v2 registered under same name, v2 should be used.
  - `GetCodecV2` type-asserts from shared map.

- **Dependencies**
  - Stdlib: `strings`.
  - gRPC package: `google.golang.org/grpc/mem` for managed buffer abstractions.

- **Integration role**
  - Migration path toward lower-copy / memory-managed serialization in gRPC internals.
  - Coexists with v1 `Codec` via shared registry keyed by content subtype; consumers can choose v2-aware retrieval.

- **Risks / edge cases**
  - Shared `registeredCodecs map[string]any` means type ambiguity if retrieval path (`GetCodec` vs `GetCodecV2`) is inconsistent.
  - Same thread-safety and global override concerns as v1 registration.
  - Memory-lifetime contract is easy to misuse:
    - Returning buffers without proper refs risks use-after-free.
    - Retaining decode input without taking own refs risks dangling access.
  - “V2 wins” behavior depends on caller using v2-aware resolution path in upstream code.

- **Study notes**
  - Inspect call sites that prefer `GetCodecV2` to confirm actual precedence in runtime path.
  - Review `mem.BufferSlice` semantics (retain/release) before implementing custom codecs.
  - For vendor maintenance, watch for mixed v1/v2 codec registrations by third-party packages under same subtype.

