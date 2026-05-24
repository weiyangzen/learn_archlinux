# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/blobinfocache/internal/prioritize/prioritize.go

Source group: `group-037511-fd4053591e06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/blobinfocache/internal/prioritize/prioritize.go`

- **Purpose**
  - Implements filtering and ranking for blob reuse candidates returned by BlobInfoCache `CandidateLocations` / `CandidateLocations2`.
  - Converts digest-level compressor metadata into reusable candidate templates, then prioritizes concrete candidates by digest class, recency, and location certainty.

- **Important symbols / configuration**
  - `replacementAttempts = 5`: max known-location candidates to return.
  - `replacementUnknownLocationAttempts = 2`: cap for unknown-location entries, only if capacity remains.
  - `CandidateTemplate`: digest + compression intent (`types.Compress`/`types.Decompress`) + algorithm/annotations.
  - `CandidateTemplateWithCompression(...)`: core filter gate for compression compatibility against `CandidateLocations2Options`.
  - `CandidateWithTime`: candidate plus `lastSeen` timestamp (unset for unknown location).
  - `candidateSortState.compare(...)`: ordering rule:
    - `primaryDigest` first,
    - `uncompressedDigest` last (if distinct and set),
    - otherwise newest-first, then digest string for deterministic tie-break.
  - `DestructivelyPrioritizeReplacementCandidates(...)`: public entry; sorts in place and trims.

- **Dependencies**
  - `manifest.CandidateCompressionMatchesReuseConditions`: enforces required compression + manifest format compatibility.
  - `compression.AlgorithmByName`: resolves compressor names to algorithm objects.
  - `blobinfocache` internal types (`DigestCompressorData`, `BICReplacementCandidate2`, options).
  - `slices.SortFunc`, `cmp.Compare`, `time.Time.Compare`, `logrus.Debugf`.

- **Integration role**
  - Sits between raw cache records and API return values.
  - Normalizes candidate metadata, discards incompatible/unknown compression records (for v2), and outputs bounded, prioritized candidate lists for blob reuse decisions.

- **Risks / edge cases**
  - Heuristic limits (`5`/`2`) can hide otherwise valid fallback candidates.
  - Many rejections are debug-log only; production visibility may be low.
  - Uses `for i := range unknownLocationCandidatesUsed` (integer range), which requires modern Go semantics; older toolchains may fail.
  - In-place sort is intentional but mutates caller slice; misuse could cause side effects if reused elsewhere.

- **Study notes**
  - Key behavior difference: `v2Options == nil` accepts any compression state (legacy path), while v2 is strict.
  - Unknown location candidates are always secondary: they are separated after sorting and only appended if known-location quota doesn’t consume total capacity.
  - The comparator intentionally prioritizes digest class over recency when digests differ and involve `primaryDigest`/`uncompressedDigest`.

