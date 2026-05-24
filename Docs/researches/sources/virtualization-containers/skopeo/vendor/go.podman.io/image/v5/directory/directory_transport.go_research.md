# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/directory/directory_transport.go

Source group: `group-037472-87d985891e25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `directory_dest.go`
**Purpose**
- Implements `dirImageDestination`, the write-side of the `dir:` transport for container images.
- Handles directory safety checks, blob/manifest/signature writes, and final version-file commit.

**Important symbols / configuration**
- `ErrNotContainerImageDir`: prevents overwriting arbitrary non-image directories.
- `newImageDestination(sys, ref)`: enforces compression flags (`DirForceCompress` vs `DirForceDecompress`), validates existing directory layout, and wipes existing valid `dir:` content before rewrite.
- `PutBlobWithOptions`: streams blob to temp file, computes/validates digest+size, sets readable mode, then atomic-ish move via `os.Rename`.
- `usesNonSHA256Digest`: tracked across blobs/manifests/signatures; controls version written in `CommitWithOptions`.
- `CommitWithOptions`: writes `version` file (`1.1` for sha256-only, `1.2` otherwise).

**Dependencies**
- Internal destination scaffolding: `imagedestination/impl`, `stubs`, `private`.
- Integrity helpers: `putblobdigest`, `go-digest`.
- Signature serialization: `internal/signature`.
- Filesystem helpers: `os`, `filepath`, `fileutils`.
- Logging: `logrus`.

**Integration role**
- Concrete backend for `dirReference.NewImageDestination` in transport layer.
- Works with filename conventions from `directory_transport.go` (`layerPath`, `manifestPath`, `signaturePath`, `versionPath`).

**Risks / edge cases**
- `io.Copy` is explicitly not cancellable via `ctx` yet; large blob writes may ignore cancellation latency.
- Non-transactional semantics: partial visibility before commit; cleanup on failure is best-effort.
- Existing directory contents are deleted once recognized as `dir:` format; destructive by design.
- Windows-specific rename/permission behavior is handled, but cross-platform FS quirks remain a concern.

**Study notes**
- Safety model is “format guard + overwrite,” not snapshot/rollback.
- Version bump logic is digest-algorithm-driven, not manifest-schema-driven.

---

## `directory_src.go`
**Purpose**
- Implements `dirImageSource`, the read-side of `dir:` transport.
- Reads manifest, blobs, and signatures from local directory layout.

**Important symbols / configuration**
- `newImageSource(ref)`: reads/validates optional `version` file; rejects unsupported future versions.
- `GetManifest`: loads manifest bytes and derives MIME via `manifest.GuessMIMEType`.
- `GetBlob`: opens blob path by digest and returns stream + file size.
- `GetSignaturesWithFormat`: enumerates `signature-{n}` (or digest-prefixed equivalents) until first missing file.

**Dependencies**
- Internal source scaffolding: `imagesource/impl`, `stubs`, `private`.
- Manifest parsing helper: `internal/manifest`.
- Signature decoding: `internal/signature`.
- Filesystem I/O: `os`, `io`.

**Integration role**
- Concrete backend for `dirReference.NewImageSource`.
- Consumes the exact path conventions shared with destination and transport helpers.

**Risks / edge cases**
- Stops signature scan at first gap; sparse numbering would hide later signatures.
- `HasThreadSafeGetBlob` is `false`; callers should not assume concurrent safe reads on one source instance.
- Missing `version` file is tolerated, so legacy/unversioned dirs are accepted if file layout works.

**Study notes**
- Read path is intentionally simple and local-only; no caching or remote fallback.
- Version enforcement is only a maximum check, not strict equality to current writer version.

---

## `directory_transport.go`
**Purpose**
- Registers and defines `dir` transport and `dirReference` behavior.
- Encapsulates path identity, policy scope handling, and directory filename conventions.

**Important symbols / configuration**
- `Transport` (`Name() == "dir"`), registered in `init()`.
- `ParseReference` -> `NewReference(path)` resolves explicit absolute path for policy identity.
- `ValidatePolicyConfigurationScope`: requires absolute, canonical path; rejects `/`.
- `dirReference` fields:
  - `path`: user-intent path for file operations.
  - `resolvedPath`: canonical absolute path for policy identity/namespaces.
- Path builders:
  - `manifestPath`, `layerPath`, `signaturePath`, `versionPath`.
  - Explicit digest validation prevents malformed/path-traversal-like digest strings.

**Dependencies**
- Transport/policy plumbing: `transports`, `types`, `internal/image`.
- Path resolution: `directory/explicitfilepath`.
- Digest/reference types: `go-digest`, `docker/reference`.
- Standard path/string utilities.

**Integration role**
- Entry point tying user references to source/destination constructors.
- Defines the on-disk naming contract used by both reader and writer implementations.

**Risks / edge cases**
- File operations use `path` (user-specified), while policy uses `resolvedPath`; symlink/rename races are acknowledged and not fully mitigated.
- `DeleteImage` unimplemented; lifecycle management is create/read-oriented.
- Non-canonical digest algorithms alter filenames (algorithm prefix), requiring strict consistency across components.

**Study notes**
- Clear split between “user intent path” and “policy canonical identity” is central to trust-policy behavior.
- Namespace generation walks parent directories, excluding root `/` by design.

---

## `version.go`
**Purpose**
- Defines directory transport version format, parsing, comparisons, and unsupported-version error type.

**Important symbols / configuration**
- `versionPrefix = "Directory Transport Version: "`.
- Supported versions:
  - `version1_1` for sha256-only content.
  - `version1_2` when non-sha256 digests are used.
  - `maxSupportedVersion = version1_2`.
- `String()`: canonical serialized form with trailing newline.
- `parseVersion()`: strict parse+roundtrip check (`versionStr == v.String()`).
- `isGreaterThan()`: manual major/minor comparison.
- `UnsupportedVersionError`: carries raw version string and directory path.

**Dependencies**
- Only `fmt`; intentionally minimal utility module.

**Integration role**
- Consumed by destination initialization/commit and source initialization for compatibility gating.
- Governs overwrite safety and forward-compat behavior in directory read/write flows.

**Risks / edge cases**
- Strict newline/format requirement can reject near-valid manual edits.
- Versioning tracks digest algorithm capability, not broader feature flags; future extensions may need richer negotiation.

**Study notes**
- Strict string roundtrip is a deliberate hardening choice against loose `Sscanf` parsing.
- Comparison helper has TODO for potential refactor toward generic comparison utilities.

