# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/containerblob/identifier.go

Source group: `group-033631-c98859b18eb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/containerblob/identifier.go`

**Purpose**
- Defines `ImageBlobIdentifier`, the typed source identifier for image-blob inputs (registry or OCI layout), and provenance capture validation for pinned digests.

**Important symbols / configuration**
- `ImageBlobIdentifier` fields: `Reference`, `SchemeName`, OCI session/store IDs, usage record metadata, and file materialization attrs (`Filename`, `Perm`, `UID`, `GID`).
- `NewImageBlobIdentifier(str, scheme)`:
  - Parses container reference (`reference.Parse`).
  - Requires `ref.Object` (must include digest object portion).
- `Scheme()`:
  - Defaults to `srctypes.DockerImageBlobScheme` when `SchemeName` empty.
- `Capture(c, pin)`:
  - Parses provided `pin` digest and validates it against `Reference.Object` (must start with `@` and match exactly).
  - Emits provenance via `c.AddImageBlob(...)`, marking `Local` true for OCI blob scheme.

**Dependencies**
- `containerd/reference` for parsing refs.
- `opencontainers/go-digest` for digest parsing/validation.
- BuildKit provenance packages for source attestation.
- `source.Identifier` interface conformance.

**Integration role**
- This is the trust boundary object passed from source resolution into pull/execution paths; also ensures provenance links exact digest used in build.

**Risks**
- Strict digest equality can reject slightly different but semantically related references (intentional but brittle if callers pass inconsistent pins).
- `Capture` depends on `Reference.Object` format (`@sha256:...`); malformed refs fail late here.

**Study notes**
- Key invariant: source must be digest-pinned, not tag-based.
- `SchemeName` controls local-vs-remote provenance semantics.


## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/containerblob/pull.go`

**Purpose**
- Implements source instance (`puller`) behavior: cache key computation and snapshot materialization of a fetched blob into a filesystem ref.

**Important symbols / configuration**
- `puller.hash()`:
  - Cache identity = digest + output file attrs (`Filename`, `Perm`, `UID`, `GID`) JSON-hashed.
- `ensureResolver(...)`:
  - Lazy-fetches blob stream (`p.rc`) through `blobfetch.FetchBlob` with scheme/ref/digest and OCI session/store routing.
- `CacheKey(...)`:
  - Validates digest.
  - Checks content store metadata (`contentutil.HasSource`) but currently returns same computed hash either way.
- `Snapshot(...)`:
  - Creates retained mutable cache ref.
  - Mounts snapshot, writes blob to file (default mode `0600`, filename defaults to digest hex, optional sanitized custom name).
  - Sets ownership (`UID/GID`, identity-mapped if needed) and deterministic timestamps (`Unix(0,0)`), then commits immutable ref.

**Dependencies**
- BuildKit cache/snapshot/session/solver APIs.
- `blobfetch` for actual blob retrieval backend.
- `pathutil.SafeFileName` for filename sanitization.
- `containerd/errdefs` for not-found checks.
- Go stdlib I/O, hashing, OS/file ops.

**Integration role**
- Core execution path turning blob source references into reproducible filesystem snapshots for downstream LLB operations.

**Risks**
- `CacheKey` logic appears redundant: `HasSource` branch and fallback return same value; possible missed optimization or dead branch.
- No explicit content digest verification of streamed bytes against expected digest in this function (assumes `FetchBlob` enforces integrity).
- Defaults to restrictive perms (`0600`), which may surprise consumers unless attrs override.
- Ownership/chown can fail under constrained environments or incompatible id mappings.

**Study notes**
- Reproducibility controls are explicit: sanitized filename + fixed mtime + keyed attrs.
- OCI layout path depends on session/store plumbing passed into `FetchBlob`.


## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/containerblob/source.go`

**Purpose**
- Registers and resolves the container-blob source type, mapping schemes/attrs into `ImageBlobIdentifier` and producing `puller` instances.

**Important symbols / configuration**
- `SourceOpt`: injectable infra (`ContentStore`, `CacheAccessor`, `RegistryHosts`).
- `Schemes()` supports:
  - `docker-image-blob` scheme (`srctypes.DockerImageBlobScheme`)
  - OCI blob scheme (`srctypes.OCIBlobScheme`)
- `Identifier(...)` dispatches to:
  - `registryIdentifier`
  - `ociLayoutIdentifier` (requires OCI `StoreID`)
- `parseIdentifierAttrs(...)` handles attrs:
  - File output attrs: filename/perm/uid/gid
  - Usage record type: `pb.AttrImageRecordType`
  - OCI routing attrs (conditionally allowed): session/store ID
- `parseImageRecordType(...)` validates record type enum values.

**Dependencies**
- BuildKit `source.Source`/`source.SourceInstance` lifecycle.
- Solver protobuf attrs (`pb.Attr*`) as configuration contract.
- Path sanitization via `pathutil`.
- Session manager injected at resolve-time.

**Integration role**
- Entry point wiring frontend-provided source attrs into runtime behavior in `puller`.
- Enforces minimal scheme-specific policy (notably OCI store ID requirement).

**Risks**
- Attr parsing is permissive to unknown keys (ignored), which can hide caller mistakes.
- `strconv.ParseInt(..., 0, 64)` accepts multiple numeric bases; could cause unexpected perms/IDs if input formatting is inconsistent.
- `RecordType` parsed and stored here, but usage is not visible in provided files (possible dead/config drift unless used elsewhere).

**Study notes**
- Clear separation:
  - `source.go` = validation + construction
  - `identifier.go` = identity/provenance
  - `pull.go` = fetch + filesystem realization
- OCI-specific controls are deliberately gated via `allowOCIStore` and required store ID check.

