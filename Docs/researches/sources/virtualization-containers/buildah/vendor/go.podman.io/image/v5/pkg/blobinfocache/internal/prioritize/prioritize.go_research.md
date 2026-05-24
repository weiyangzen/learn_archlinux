# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/blobinfocache/internal/prioritize/prioritize.go

Source group: `group-027981-9beef8a2401e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/blobinfocache/internal/prioritize/prioritize.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/blobinfocache/internal/prioritize/prioritize.go)

**Purpose**
- Implements filtering, shaping, sorting, and trimming logic for blob reuse candidates returned by blob info cache lookup paths (`CandidateLocations` / `CandidateLocations2`).
- Converts raw digest+compression metadata into `BICReplacementCandidate2` entries and enforces priority heuristics.

**Important symbols/configuration**
- `replacementAttempts = 5`: max known-location candidates returned.
- `replacementUnknownLocationAttempts = 2`: cap for unknown-location candidates, also bounded by remaining capacity.
- `CandidateTemplate`: intermediate digest/compression payload before location binding.
- `CandidateTemplateWithCompression(...)`: compatibility gate for compression constraints and manifest reuse conditions.
- `CandidateWithTime`: candidate + `lastSeen` timestamp for prioritization.
- `candidateSortState.compare(...)`: core ordering:
  - requested digest first,
  - optional uncompressed digest de-prioritized to end,
  - otherwise newest-first by `lastSeen`,
  - deterministic digest tie-break.
- `DestructivelyPrioritizeReplacementCandidates(...)`: exported entrypoint; sorts in place and returns bounded result.

**Dependencies**
- Standard libs: `cmp`, `slices`, `time`.
- OCI digest: `github.com/opencontainers/go-digest`.
- Logging: `github.com/sirupsen/logrus` (debug-only rejection reasons).
- Internal image plumbing:
  - `internal/blobinfocache` for candidate/data types.
  - `internal/manifest` for compression/manifest compatibility checks.
  - `pkg/compression` for algorithm lookup.
  - `types` for compression operation and location reference types.

**Integration role**
- Sits on the hot path of image layer reuse optimization in Podman/containers-image vendor code.
- Bridges stored cache metadata and API-level candidate returns, ensuring callers get a small, ordered set likely to succeed quickly.

**Risks / edge cases**
- Heuristic limits (`5`/`2`) may underfit some environments and reduce cache-hit effectiveness.
- Function is intentionally destructive; callers must not reuse input slice ordering/content assumptions.
- Compression records with unknown/unrecognized algorithms are dropped for v2 flows; older/dirty cache entries can reduce reuse.
- Ordering relies heavily on `lastSeen`; skewed timestamps can bias candidate quality.
- Uses `for i := range unknownLocationCandidatesUsed` (range over int), requiring newer Go semantics; older toolchains would fail.

**Study notes**
- Key behavioral split is `v2Options == nil` vs non-nil: v1 accepts “anything goes”, v2 is strict about compression knowledge/compatibility.
- `UnknownLocation` candidates are only appended after known-location candidates and only if capacity remains.
- Determinism is explicitly preserved via digest tie-break when timestamps match exactly.

