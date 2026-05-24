# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/compression/internal/types.go

Source group: `group-037521-139a9c2d941a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/compression/internal/types.go`

### Purpose
Defines the internal type system for compression algorithms in Podman image handling: function signatures for compression/decompression and an `Algorithm` value object that carries naming, stream-detection prefix, and codec handlers.

### Important Symbols / Configuration
- `type CompressorFunc func(io.Writer, map[string]string, *int) (io.WriteCloser, error)`
  - Contract: writes compressed output to provided writer.
  - Can emit integrity/seek-related metadata into `map[string]string` (e.g., OCI annotation data).
  - Accepts optional compression level via `*int`.
  - Caller must `Close()` returned writer.
- `type DecompressorFunc func(io.Reader) (io.ReadCloser, error)`
  - Wraps compressed input into decompressed stream.
  - Caller must `Close()` returned reader.
- `type Algorithm struct { ... }`
  - `name`: algorithm identifier.
  - `baseVariantName`: supports one-level variant relationship (`zstd:chunked` as `zstd` base).
  - `prefix []byte`: magic bytes for stream detection; empty disables detection.
  - `decompressor`, `compressor`: function handlers.
- `NewAlgorithm(...) Algorithm`
  - Normalizes `baseVariantName` to `name` unless explicitly overridden.
  - Central constructor to restrict who can instantiate valid `Algorithm`s.
- Access helpers (package-internal gate pattern):
  - `AlgorithmCompressor`
  - `AlgorithmDecompressor`
  - `AlgorithmPrefix`
- Read-only public-like methods:
  - `Name()`
  - `BaseVariantName()`

### Dependencies
- Standard library only: `io`.
- No direct third-party imports in this file; integration relies on callers supplying codec implementations.

### Integration Role
- Core abstraction boundary between higher-level image/compression orchestration and concrete codec implementations.
- Enables:
  - Algorithm identification and matching (by name / prefix).
  - Variant compatibility logic (`baseVariantName`).
  - Controlled access to codec internals through `internal` package scoping and helper functions.

### Risks / Caveats
- Lifecycle correctness depends on callers honoring the mandatory `Close()` contracts.
- `metadata map[string]string` is mutable shared state; misuse can lead to missing/incorrect integrity annotations.
- Prefix-based detection may be ambiguous if prefixes overlap or are too short.
- Variant model is explicitly single-level; more complex inheritance/aliasing is not represented.
- Constructor/accessor gating enforces boundaries, but misuse is still possible by allowed internal consumers.

### Study Notes
- This file is interface/contract-heavy, not algorithm-heavy: key value is understanding stream semantics and encapsulation rules.
- Follow-up reading should target where `Algorithm` instances are created and where metadata annotations are consumed in OCI manifest flows.
- Track callsites for `AlgorithmPrefix` and `BaseVariantName()` to understand detection precedence and variant fallback behavior.

