# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobinfocache/internal/prioritize/prioritize.go

Source group: `group-035702-69b736ca5504`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobinfocache/internal/prioritize/prioritize.go`

### Purpose
Provides the prioritization pipeline for blob reuse candidates returned by BlobInfoCache (`CandidateLocations` / `CandidateLocations2`), including:
- compression-compatibility filtering
- digest/time-based ranking
- capped output sizing with separate handling for known vs unknown locations

### Important symbols and configuration
- `replacementAttempts = 5`: max known-location candidates returned.
- `replacementUnknownLocationAttempts = 2`: cap for unknown-location candidates, also bounded by remaining total capacity.
- `CandidateTemplate`: digest + compression intent metadata (compress/decompress + algorithm + annotations), later combined with location info.
- `CandidateTemplateWithCompression(...)`: key gatekeeper for CandidateLocations2 compatibility; rejects entries that don’t match required compression / manifest constraints.
- `CandidateWithTime`: sortable wrapper (`BICReplacementCandidate2` + `lastSeen`).
- `candidateSortState.compare(...)`: ordering rule:
  - `primaryDigest` first
  - `uncompressedDigest` (if distinct) last
  - otherwise newest `lastSeen` first, then digest lexical tie-break.
- `DestructivelyPrioritizeReplacementCandidates(...)`: public entry point that sorts, splits known/unknown location candidates, truncates, and returns prioritized `[]BICReplacementCandidate2`.

### Dependencies
- stdlib: `cmp`, `slices`, `time`
- OCI digest: `github.com/opencontainers/go-digest`
- logging: `github.com/sirupsen/logrus`
- internal image libs:
  - `internal/blobinfocache` (candidate/data structs, compression markers)
  - `internal/manifest` (reuse-condition compression checks)
  - `pkg/compression` (algorithm resolution)
  - `types` (location refs, compression ops)

### Integration role
This file sits between raw cache records and caller-facing candidate lists. It normalizes compression semantics into `BICReplacementCandidate2`, applies policy constraints (format/compression), then emits a bounded prioritized list consumed by pull/copy reuse flows.

### Risks / edge cases
- Destructive sort/mutation of input slice is intentional; callers must not reuse `cs` after call.
- Compression unknown/unrecognized paths are silently dropped except debug logs; troubleshooting depends on debug log visibility.
- Heuristic caps (`5`/`2`) may underfit some workloads.
- Uses `for i := range unknownLocationCandidatesUsed` (range-over-int), requiring modern Go semantics; older toolchains would fail.

### Study notes
- Read this alongside `manifest.CandidateCompressionMatchesReuseConditions` to understand why a candidate is accepted/rejected.
- Track how `primaryDigest` vs `uncompressedDigest` ordering affects fallback behavior in real cache-hit scenarios.
- Verify end-to-end behavior for `CandidateLocations` (v1, `v2Options=nil`) vs `CandidateLocations2` (strict compression-known requirement).

