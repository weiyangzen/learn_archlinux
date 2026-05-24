# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/sourceresolver/imageresolver.go

Source group: `group-033552-bb96bfcd5cd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/sourceresolver/imageresolver.go`

### Purpose
Thin adapter that exposes image-config resolution (`ImageMetaResolver`) on top of a generic `MetaResolver`. It normalizes image refs, builds a `pb.SourceOp`, delegates metadata resolution, then extracts image digest/config bytes.

### Important symbols and behavior
- `type ImageMetaResolver interface`
  - Contract: `ResolveImageConfig(ctx, ref, opt) -> (resolvedRef string, imageDigest, imageConfigJSON, error)`.
- `type imageMetaResolver struct { mr MetaResolver }`
  - Concrete wrapper around a pluggable resolver backend.
- `NewImageMetaResolver(mr MetaResolver)`
  - Constructor; dependency injection point.
- `ResolveImageConfig(...)`
  - Parses `ref` via `reference.ParseNormalizedNamed` (canonical Docker reference normalization).
  - Builds `pb.SourceOp.Identifier` as:
    - `docker-image://<ref>` by default.
    - `oci-layout://<ref>` when `opt.OCILayoutOpt != nil`.
  - For OCI layout mode, sets `pb.AttrOCILayoutSessionID` / `pb.AttrOCILayoutStoreID` in `op.Attrs` if present.
  - Calls `mr.ResolveSourceMetadata(ctx, op, opt)`.
  - Validates `res.Image != nil`; otherwise returns `imageutil.ResolveToNonImageError`.
  - Strips scheme prefix from `res.Op.Identifier` before returning final ref.

### Dependencies
- External:
  - `github.com/distribution/reference` (ref parsing/normalization).
  - `github.com/opencontainers/go-digest` (content digests).
  - `github.com/pkg/errors` (wrapped errors).
- BuildKit internals:
  - `solver/pb` (`SourceOp`, OCI layout attrs).
  - `util/imageutil` (`ResolveToNonImageError`).
  - Local `MetaResolver` and `Opt` types from same package.

### Integration role
Client-side source-resolution bridge in BuildKit LLB flow: converts high-level image reference requests into source metadata operations understood by underlying resolver implementations, while unifying registry and OCI-layout pathways.

### Risks / edge cases
- Prefix stripping is string-based and assumes only `docker-image://` or `oci-layout://`; unexpected schemes may leak through.
- If underlying resolver mutates identifier format, returned ref may differ from caller expectations.
- `res.Image == nil` indicates non-image source; explicit typed error helps, but callers must handle it.
- Behavior depends heavily on passed `Opt`; incorrect `OCILayoutOpt.Store` metadata can break local OCI layout resolution.

### Study notes
- Follow call chain from `MetaResolver.ResolveSourceMetadata` implementations to see where `res.Op.Identifier` may be rewritten (policy/redirect effects).
- Compare with other source resolvers (git/http) to understand package-wide metadata resolution patterns.


## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/sourceresolver/types.go`

### Purpose
Defines shared type system for source metadata resolution across multiple source kinds (image, OCI layout, git, HTTP), including request options and response payloads.

### Important symbols and configuration surface
- Core abstractions:
  - `ResolverType` enum: `ResolverTypeRegistry`, `ResolverTypeOCILayout`.
  - `MetaResolver` interface: `ResolveSourceMetadata(ctx, op, opt)`.
  - `Opt`: top-level per-request options, including:
    - `LogName`
    - `SourcePolicies []*spb.Policy`
    - per-source opts: `ImageOpt`, `OCILayoutOpt`, `GitOpt`, `HTTPOpt`.
- Unified response:
  - `MetaResponse` with original/possibly-updated `Op` and optional source-specific result (`Image`, `Git`, `HTTP`).
- Image-specific:
  - `ResolveImageOpt` (`Platform`, `ResolveMode`, `NoConfig`, attestation controls).
  - `ResolveImageResponse` (`Digest`, `Config`, optional `AttestationChain`).
  - `AttestationChain` and `Blob` model provenance-related manifests/blobs.
- Git-specific:
  - `ResolveGitOpt.ReturnObject`.
  - `ResolveGitResponse` checksum/ref + optional raw commit/tag objects.
- HTTP-specific:
  - `ResolveHTTPOpt.ChecksumReq`.
  - Checksum algo enum (`SHA256/SHA384/SHA512`) + request/response suffix fields.
  - `ResolveHTTPResponse` digest, filename, last-modified, optional checksum info.
- OCI layout:
  - `ResolveOCILayoutOpt` with `Platform` and `Store` (`SessionID`, `StoreID`).

### Dependencies
- BuildKit protobuf types:
  - `solver/pb` (`SourceOp`), `sourcepolicy/pb` (`Policy`).
- OCI/image ecosystem:
  - `opencontainers/go-digest`, `opencontainers/image-spec/v1`.
- Stdlib:
  - `context`, `time`.

### Integration role
This file is the contract boundary between LLB client-side callers and concrete source resolver backends. It enables a single resolution pipeline to support heterogeneous sources with optional policy and platform-aware behavior.

### Risks / edge cases
- `Opt` has many pointer fields; nil-handling correctness is critical in implementations.
- `MetaResponse` allows multiple optional payloads; ambiguous population rules can cause misuse if callers assume exclusivity without checks.
- Enum/int-based checksum algorithm may be brittle across version mismatches if not validated defensively.
- Attestation fields are optional/complex; partial population must be handled safely by consumers.

### Study notes
- Map each `Opt` branch to concrete resolver codepaths to understand which fields are actually honored.
- Trace how `SourcePolicies` alter `MetaResponse.Op` or selected source artifacts.
- Verify whether callers expect exactly one of `Image/Git/HTTP` versus permissive mixed responses.

