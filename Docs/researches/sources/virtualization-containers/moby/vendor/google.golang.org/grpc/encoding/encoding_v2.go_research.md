# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/encoding/encoding_v2.go

Source group: `group-034423-8ee5fcf3e35b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/encoding/encoding.go`

- **Purpose**
  - Defines gRPC’s experimental encoding extension points for message compression (`Compressor`) and payload serialization (`Codec`), plus global registration/lookup functions.
  - Maintains process-wide registries for compressors and codecs.

- **Important symbols / configuration**
  - `const Identity = "identity"`: marker for uncompressed stream encoding (noted as internal-use intent).
  - `type Compressor` with `Compress`, `Decompress`, `Name`.
  - `var registeredCompressor map[string]Compressor`: global compressor registry keyed by exact `Name()`.
  - `RegisterCompressor(c Compressor)`: last-write-wins; appends compressor name into `grpcutil.RegisteredCompressorNames` if new.
  - `GetCompressor(name string)`.
  - `type Codec` with `Marshal`, `Unmarshal`, `Name`.
  - `var registeredCodecs map[string]any`: shared registry for both legacy `Codec` and newer `CodecV2` (in other file).
  - `RegisterCodec(codec Codec)`: panics on nil/empty name; lowercases `Name()` for case-insensitive content-subtype matching.
  - `GetCodec(contentSubtype string)`: type-asserts registry entry to `Codec`.
  - `init()` hook sets `internal.RegisterCompressorForTesting` to a helper that temporarily swaps compressor registrations and restores prior state; also cleans `grpcutil.RegisteredCompressorNames` via `slices.DeleteFunc`.

- **Dependencies**
  - Stdlib: `io`, `strings`, `slices`.
  - Internal gRPC packages:
    - `google.golang.org/grpc/encoding/internal` (testing hook wiring).
    - `google.golang.org/grpc/internal/grpcutil` (global list of registered compressor names and helper check).

- **Integration role**
  - Called by codec/compressor implementations (typically in `init()`), then consumed by client/server transport paths selecting serialization/compression based on content headers and RPC options.
  - Acts as central registry bridge between user/plugin encoding implementations and runtime RPC framing.

- **Risks / caveats**
  - Explicitly **not thread-safe** for registration; safe use is init-time only.
  - Global mutable state means test/process coupling; order-dependent last registration wins.
  - `registeredCodecs` is `map[string]any`; mixed-type storage requires type assertions and can silently return nil for wrong type.
  - `RegisterCompressor` does not guard against nil compressor; calling `c.Name()` would panic.
  - Case handling differs by registry: codec keys are normalized to lowercase, compressor keys are not.

- **Study notes**
  - The testing injection in `init()` is a key pattern: internal package exposes test-only override without exporting mutable hooks broadly.
  - The shared codec registry design anticipates transition to v2 codecs while keeping backward compatibility.

---

### FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/encoding/encoding_v2.go`

- **Purpose**
  - Adds `CodecV2`, a newer serialization interface using `mem.BufferSlice` for buffer-lifecycle-aware, potentially lower-copy encoding/decoding.

- **Important symbols / configuration**
  - `type CodecV2`:
    - `Marshal(v any) (mem.BufferSlice, error)` with ownership/refcount expectations.
    - `Unmarshal(data mem.BufferSlice, v any) error` with explicit lifetime warning (data freed after return unless retained).
    - `Name() string`.
  - `RegisterCodecV2(codec CodecV2)`:
    - panics on nil/empty name.
    - lowercases name and stores into the same `registeredCodecs` map from `encoding.go`.
    - documented precedence: if both `Codec` and `CodecV2` share name, V2 should be used.
  - `GetCodecV2(contentSubtype string)` type-asserts registry entry to `CodecV2`.

- **Dependencies**
  - Stdlib: `strings`.
  - gRPC package: `google.golang.org/grpc/mem` for buffer/reference-managed payloads.

- **Integration role**
  - Provides migration path from byte-slice codecs to memory-managed codecs.
  - Coexists with legacy codec API via shared content-subtype registry and runtime type selection.

- **Risks / caveats**
  - Same registration constraints: init-time only, non-thread-safe, last-write-wins.
  - Correct buffer reference management is critical; misuse can cause leaks or use-after-free style bugs in higher layers.
  - Shared `registeredCodecs` map keeps API compatibility but increases reliance on correct type assertion and registration ordering.

- **Study notes**
  - The V2 API codifies memory ownership contracts in interface docs, signaling performance-oriented internals.
  - Because V1 and V2 share the same keyspace, subtype naming discipline is important during incremental migrations.

