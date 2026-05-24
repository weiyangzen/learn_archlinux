# Research: sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/image/resolve.go

Source group: `group-033757-a517c575f85f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/image/dhi.go`

- **Purpose:** Detects Docker Hardened Images (DHI) indexes and tags request context so downstream referrer/content fetches can apply DHI-specific behavior.
- **Important symbols/config:**
  - `isDHIIndex(idx ocispecs.Index) bool`: Requires every manifest to have non-empty `com.docker.dhi.build.id` and index title annotation prefixed with `dhi/`.
  - `contextWithDHI` / `IsDHI`: Context marker via private key `dhiKey`.
  - `dhiReferrersProvider`: Wrapper around `ReferrersProvider` that injects DHI context in `FetchReferrers` and `ReaderAt`.
- **Dependencies:** `context`, `strings`, containerd `content` and `remotes`, OCI descriptor/index types, `go-digest`.
- **Integration role:** Used by signature resolution path to switch provider calls into “DHI mode” without changing provider interface.
- **Risks/edge cases:**
  - `isDHIIndex` returns true for zero manifests if title starts with `dhi/` (loop never falsifies), which may over-classify malformed/empty indexes.
  - DHI signaling depends on context propagation; if downstream code ignores context, behavior silently degrades.
- **Study notes:** Trace all `IsDHI(ctx)` call sites to understand concrete DHI behavior changes (cache, auth, registry query, etc.).

## `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/image/resolve.go`

- **Purpose:** Resolves an OCI image index into a platform-specific manifest plus optional attestation and signature manifests, producing a cached `SignatureChain`.
- **Important symbols/config:**
  - `ReferrersProvider`: Combines `content.Provider` + `remotes.ReferrersFetcher`.
  - Constants for Docker attestation annotations and artifact/predicate media types (`in-toto`, sigstore bundle, cosign, SLSA v0.2/v1).
  - `resolveImageManifest`: Filters index manifests to image manifests, platform-matches with `platforms.Only`, stable-sorts by platform preference.
  - `Manifest`: Descriptor with lazy cached bytes/parsed OCI manifest guarded by `sync.Mutex`.
  - `SignatureChain`: Holds `ImageManifest`, optional `AttestationManifest`, optional `SignatureManifest`, provider, and `DHI` flag.
  - `ResolveSignatureChain`: Main orchestration; DHI and non-DHI attestation discovery diverge.
  - `ReadBlob`: Reads + verifies digest.
- **Dependencies:** containerd `content/images/remotes`, `platforms`, OCI spec, `go-digest`, `pkg/errors`, stdlib `encoding/json`, `sync`, `sort`, `slices`.
- **Integration role:** Core helper for policy evaluation/verification pipelines that need manifest-attestation-signature linkage independent of registry quirks.
- **Risks/edge cases:**
  - **Bug:** `ReadBlob` digest mismatch path wraps `err` (likely `nil`) instead of creating a new error; mismatch can return `nil` error.
  - DHI attestation selection takes first filtered referrer (`refs[0]`) with no deterministic ordering rule.
  - Signature selection is intentionally single-result and prefers bundle; multi-signature scenarios are collapsed.
  - `resolveImageManifest` skips nested indexes (`TODO`), so some multi-level OCI layouts are unsupported.
  - Non-DHI attestation lookup depends on Docker-specific annotations in index manifests.
- **Study notes:**
  - Verify fix for digest-mismatch error construction is required before trusting content integrity checks.
  - Review registry compatibility assumptions around referrer filtering and ordering.
  - Check callers’ behavior when `AttestationManifest`/`SignatureManifest` are absent (graceful degradation path).

