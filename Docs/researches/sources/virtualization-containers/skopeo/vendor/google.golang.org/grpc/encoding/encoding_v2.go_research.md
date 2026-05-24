# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/encoding/encoding_v2.go

Source group: `group-037698-504d0f780787`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/encoding/encoding.go`

- **Purpose**: Core gRPC encoding registry layer for legacy `Codec` and stream `Compressor` abstractions; defines interfaces plus global registration/lookup helpers.
- **Important symbols/configuration**:
  - `const Identity = "identity"`: reserved name for uncompressed transport (internal intent).
  - `type Compressor`: `Compress`, `Decompress`, `Name`.
  - `var registeredCompressor map[string]Compressor`: global mutable registry.
  - `RegisterCompressor` / `GetCompressor`: add and resolve compressors by exact name.
  - `type Codec`: byte-slice marshal/unmarshal API with `Name`.
  - `var registeredCodecs map[string]any`: shared registry (stores both `Codec` and, in v2 file, `CodecV2`).
  - `RegisterCodec` lowercases `Name()` and panics on nil/empty name.
  - `GetCodec` type-asserts from shared map.
  - `init()` wires `internal.RegisterCompressorForTesting` to allow temporary override/restore and cleanup of `grpcutil.RegisteredCompressorNames`.
- **Dependencies**:
  - Stdlib: `io`, `strings`, `slices`.
  - gRPC internals: `encoding/internal`, `internal/grpcutil`.
- **Integration role**:
  - Acts as process-wide plugin point used at gRPC init/startup time.
  - Bridges compressor registration with `grpcutil.RegisteredCompressorNames` for advertised/known compressor names.
  - Provides compatibility base for both old codec API and new v2 API via shared registry map.
- **Risks / caveats**:
  - Explicitly not thread-safe for registration; intended only during `init()`.
  - Last-write-wins collisions on same codec/compressor name.
  - Shared `registeredCodecs map[string]any` relies on runtime type assertions; wrong type for a name yields `nil` on getter.
  - Compressor names are case-sensitive in this file; codec names normalized to lowercase.
- **Study notes**:
  - Key behavioral contract is static `Name()` output and concurrency safety of codec methods.
  - Testing hook in `init()` is important for isolation in unit tests and reveals expected override semantics.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/encoding/encoding_v2.go`

- **Purpose**: Introduces `CodecV2`, a newer gRPC codec API built around `mem.BufferSlice` lifecycle/reference management, and registers it into the same global codec registry.
- **Important symbols/configuration**:
  - `type CodecV2`: `Marshal(v) (mem.BufferSlice, error)`, `Unmarshal(mem.BufferSlice, v) error`, `Name() string`.
  - Ownership contract:
    - `Marshal`: returned buffers must each hold at least one reference for gRPC to free later.
    - `Unmarshal`: input data may be freed when function returns unless codec retains its own refs.
  - `RegisterCodecV2`: panics on nil/empty `Name()`, lowercases name, writes into `registeredCodecs`.
  - `GetCodecV2`: type-asserts `CodecV2` from shared map.
- **Dependencies**:
  - Stdlib: `strings`.
  - gRPC package: `google.golang.org/grpc/mem`.
- **Integration role**:
  - Coexists with legacy codec API; comment specifies `CodecV2` takes precedence when both versions share a name.
  - Reuses `registeredCodecs` from `encoding.go`, so lookup behavior is unified by content subtype.
- **Risks / caveats**:
  - Same registration-time thread-safety and overwrite risks as v1.
  - Memory-management errors are possible if codec implementations mishandle `BufferSlice` references.
  - Mixed v1/v2 registration with same name depends on registration order and runtime type assertions in getters.
- **Study notes**:
  - Main architectural shift is zero-/low-copy friendly buffer API plus explicit lifetime semantics.
  - Shared registry design keeps compatibility but increases importance of strict naming and type discipline.

