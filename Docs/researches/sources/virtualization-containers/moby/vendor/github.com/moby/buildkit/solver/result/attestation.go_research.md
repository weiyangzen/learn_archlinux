# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/result/attestation.go

Source group: `group-033629-67780b32e08f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/result/attestation.go`

**Purpose**
Defines generic attestation data structures attached to solver results, plus helpers for digest conversion and reference-type transformation.

**Important symbols / configuration**
- `Attestation[T any]`: core generic container with:
  - `Kind` (`pb.AttestationKind`)
  - `Metadata` (`map[string][]byte`)
  - reference-bearing fields: `Ref`, `Path`, `ContentFunc`
  - `InToto` structured provenance/SBOM metadata.
- Constants:
  - metadata keys: `AttestationReasonKey`, `AttestationSBOMCore`, `AttestationInlineOnlyKey`
  - reason values: `AttestationReasonSBOM`, `AttestationReasonProvenance`
- `InTotoAttestation` / `InTotoSubject`: typed representation of in-toto predicate type + subject identity/digests.
- `ToDigestMap` and `FromDigestMap`: convert between `[]digest.Digest` and `map[algo]encoded`.
- `ConvertAttestation[U,V]`: maps `Ref` from one comparable type to another via callback; zero `Ref` is preserved without conversion.

**Dependencies**
- `pb` from BuildKit gateway protobufs for attestation/in-toto enum kinds.
- `go-digest` for OCI-style digest algorithm/value handling.
- `context` for lazy content generation callback signature.

**Integration role**
This is a bridge type between solver internals and attestation consumers (e.g., provenance/SBOM pathways), designed to survive ref-type changes when results are remapped (`ConvertAttestation` used by `ConvertResult`).

**Risks / caveats**
- `FromDigestMap` iterates map order nondeterministically; digest slice order is unstable.
- `ConvertAttestation` shallow-copies `Metadata` map and `InToto` slice fields; callers may share mutable backing data.
- Zero-value detection (`var zero U`) means “unset ref” semantics depend on type zero value.

**Study notes**
Track where metadata keys are read/written to understand policy decisions (`inline-only`, reason selection). Also verify whether ordering of subjects/digests matters downstream before relying on map-based conversions.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/result/result.go`

**Purpose**
Implements generic `Result[T]` aggregation for solver outputs: single ref, keyed refs, metadata, and keyed attestations; includes conversion and paired iteration utilities.

**Important symbols / configuration**
- `Result[T comparable]` fields:
  - synchronization: `mu sync.Mutex`
  - data: `Ref`, `Refs`, `Metadata`, `Attestations`
- Mutation helpers (lock-protected): `AddMeta`, `AddRef`, `AddAttestation`.
- Read/access helpers:
  - `SingleRef()`: rejects “map result with empty primary `Ref`”.
  - `FindRef(key)`: key lookup with single-entry fallback.
  - `IsEmpty()`: true only when no mapped refs and `Ref` is zero.
- Iterators:
  - method `EachRef(fn)` across `Ref`, `Refs`, and attestation refs.
  - package-level `EachRef(a,b,fn)` for aligned traversal between two `Result`s by key/index.
- Transform:
  - `ConvertResult[U,V]` maps refs and attestation refs via callback, preserving zero values.
- `Clone()` uses `maps.Clone` for top-level maps.

**Dependencies**
- Go stdlib: `maps`, `sync`.
- `github.com/pkg/errors` for formatted error in `SingleRef`.
- Local dependency on `Attestation`/`ConvertAttestation`.

**Integration role**
This is the central typed carrier for BuildKit solver artifacts and metadata, enabling downstream components to consume either singular or keyed outputs and to remap reference types across phases.

**Risks / caveats**
- Concurrency consistency is partial:
  - some methods lock (`Add*`, `SingleRef`, `FindRef`, `IsEmpty`), others do not (`SetRef`, `EachRef`, `ConvertResult`, package `EachRef`), so callers must avoid concurrent mutation during unlocked reads/iteration.
- `Clone()` is shallow for nested data:
  - `Metadata` values (`[]byte`) are shared slices.
  - `Attestations` map clone does not deep-copy underlying attestation slices/contents.
- `SingleRef()` behavior is strict and may surprise callers using only `Refs`.
- Package-level `EachRef(a,b,fn)` assumes aligned key sets and attestation ordering; mismatches are silently skipped/truncated.

**Study notes**
Focus on call sites to confirm expected lifecycle (mutable build phase vs immutable consumption phase). If used across goroutines, validate external synchronization assumptions and whether deep-copy semantics are required for safety.

