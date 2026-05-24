# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/encoding/encoding_v2.go

Source group: `group-028164-e30878b9a0ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/encoding/encoding.go`

- **Purpose**
  - Defines gRPC encoding extension points for payload compression (`Compressor`) and message serialization (`Codec`).
  - Provides global registration/lookup APIs used by gRPC client/server runtime.

- **Important symbols / configuration**
  - `const Identity = "identity"`: canonical no-compression encoding marker (internal use).
  - `type Compressor` with `Compress`, `Decompress`, `Name`.
  - `var registeredCompressor map[string]Compressor`: process-global compressor registry.
  - `RegisterCompressor` / `GetCompressor`: register and resolve compressors by exact name.
  - `type Codec` with `Marshal`, `Unmarshal`, `Name`.
  - `var registeredCodecs map[string]any`: shared codec registry (also used by v2 file).
  - `RegisterCodec` lowercases `Name()` before storing; panics on `nil` or empty name.
  - `GetCodec` does type assertion from `any` to `Codec`.

- **Dependencies**
  - Standard: `io`, `strings`, `slices`.
  - Internal gRPC: `encoding/internal` (test hook wiring), `internal/grpcutil` (global compressor name list and lookup helper).

- **Integration role**
  - Central registry layer between codec/compressor implementations and transport/RPC handling.
  - `init()` installs `internal.RegisterCompressorForTesting` to support temporary test registration and rollback.
  - Maintains `grpcutil.RegisteredCompressorNames` for visibility/negotiation of supported compressors.

- **Risks / constraints**
  - Registration is explicitly **not thread-safe** and intended only during `init()`.
  - Global mutable maps and name collisions are “last write wins”.
  - Compressor names are case-sensitive; codec names are normalized to lowercase (inconsistent semantics to remember).
  - `registeredCodecs` typed as `any` allows mixed `Codec`/`CodecV2`; wrong getter returns `nil` via failed assertion.

- **Study notes**
  - Track all call sites of `RegisterCompressor`/`RegisterCodec` to ensure init-time-only usage.
  - Verify interoperability expectations for codec subtype casing at protocol boundaries.

---

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/encoding/encoding_v2.go`

- **Purpose**
  - Introduces `CodecV2`, a newer codec API using `mem.BufferSlice` for buffer/reference-aware encoding and decoding.
  - Extends the same global codec registry with v2 entries.

- **Important symbols / configuration**
  - `type CodecV2`:
    - `Marshal(v any) (mem.BufferSlice, error)` with ownership/refcount contract.
    - `Unmarshal(data mem.BufferSlice, v any) error` with explicit lifetime warning (data freed after return unless retained).
    - `Name() string`.
  - `RegisterCodecV2` lowercases name, panics on `nil`/empty, stores into shared `registeredCodecs`.
  - `GetCodecV2` resolves by subtype and type-asserts to `CodecV2`.
  - Commented rule: if both `Codec` and `CodecV2` share a name, **CodecV2 should be used**.

- **Dependencies**
  - Standard: `strings`.
  - gRPC: `google.golang.org/grpc/mem` for buffer abstractions and memory lifecycle.

- **Integration role**
  - Migration path toward more efficient/controlled memory handling without separate registry plumbing.
  - Coexists with v1 `Codec` through shared map + type assertions in getters.

- **Risks / constraints**
  - Same global-registration/thread-safety constraints as v1.
  - Memory ownership mistakes in `CodecV2` implementations can cause leaks or use-after-free style bugs.
  - Shared `registeredCodecs` map means type replacement is possible across v1/v2 registrations for same subtype.

- **Study notes**
  - Review concrete `CodecV2` implementations for correct `mem.BufferSlice` reference management.
  - Confirm runtime selection path actually prioritizes `CodecV2` when both versions are registered under one subtype.

