# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/directory/directory_transport.go

Source group: `group-027941-b7b2f35f4a4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/directory/directory_dest.go`

- **Purpose**
  - Implements `dirImageDestination`, the write path for the `dir:` transport (store image blobs/manifest/signatures into a filesystem directory).
  - Enforces overwrite safety: only rewrites non-empty directories that already look like a valid container image directory.

- **Important symbols/configuration**
  - `ErrNotContainerImageDir`: guardrail to avoid deleting arbitrary non-image directory contents.
  - `newImageDestination(sys, ref)`: validates/composes destination and maps `SystemContext` flags:
    - `DirForceCompress` and `DirForceDecompress` are mutually exclusive.
    - sets `DesiredLayerCompression` to preserve/compress/decompress.
  - `PutBlobWithOptions`: streams blob to temp file, computes/validates digest+size, fsyncs, chmods (non-Windows), renames atomically-ish into final layer path.
  - `TryReusingBlobWithOptions`: local existence check by digest and file stat.
  - `PutManifest`, `PutSignaturesWithFormat`: write manifest/signature files using transport naming conventions.
  - `CommitWithOptions`: writes `version` file (`1.1` for sha256-only, `1.2` if any non-canonical digest seen via `usesNonSHA256Digest`).
  - Helpers: `pathExists`, `isDirEmpty`, `removeDirContents`.

- **Dependencies**
  - Internal image libs: `imagedestination/impl`, `stubs`, `private`, `putblobdigest`, `signature`.
  - External: `go-digest`, `logrus`, `fileutils`, stdlib fs/io/runtime/path APIs.

- **Integration role**
  - Concrete destination implementation used by `dirReference.NewImageDestination` in `directory_transport.go`.
  - Works with `version.go` for compatibility signaling and with path builders on `dirReference`.

- **Risks / edge cases**
  - `io.Copy` is noted as not context-cancellable; large blob writes may ignore cancellation until read/write fails.
  - `removeDirContents` is destructive once directory is accepted as image dir.
  - Non-transactional semantics: partial visibility/remnants possible if interrupted pre/post commit.
  - Uses user-intent path (`ref.path`) for file operations; concurrent fs changes/symlinks can still affect behavior (explicitly acknowledged in transport comments).

- **Study notes**
  - Key invariant: only one image per destination directory at a time.
  - Version bump logic is lazy and stateful (`usesNonSHA256Digest` toggled from blob/manifest/signature writes).

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/directory/directory_src.go`

- **Purpose**
  - Implements `dirImageSource`, the read path for `dir:` transport (manifest, blobs, signatures from filesystem directory).

- **Important symbols/configuration**
  - `newImageSource(ref)`:
    - Reads optional `version` file.
    - Validates format via `parseVersion`.
    - Rejects newer-than-supported versions (`UnsupportedVersionError`).
    - If version file missing, proceeds (backward compatibility path).
  - `GetManifest`: reads per-instance or default manifest path, returns guessed MIME (`manifest.GuessMIMEType`).
  - `GetBlob`: opens layer by digest and reports size via `Stat`.
  - `GetSignaturesWithFormat`: sequentially reads `signature-1`, `signature-2`, ... until first missing file.

- **Dependencies**
  - Internal image libs: `imagesource/impl`, `stubs`, `manifest`, `private`, `signature`.
  - External: `go-digest`, stdlib fs/io.

- **Integration role**
  - Concrete source implementation used by `dirReference.NewImageSource`.
  - Consumes naming/version conventions defined in transport + `version.go`.

- **Risks / edge cases**
  - Signature enumeration stops at first missing index, so gaps terminate discovery.
  - No thread-safe blob getter (`HasThreadSafeGetBlob: false`).
  - Relies on file integrity and expected layout; malformed signature blobs fail parsing hard.

- **Study notes**
  - Read path is simple and filesystem-native; compatibility checking is front-loaded in constructor.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/directory/directory_transport.go`

- **Purpose**
  - Defines and registers `dir` transport, reference parsing, policy scope behavior, and filename/path conventions for manifests/layers/signatures/version.

- **Important symbols/configuration**
  - `Transport` (`dirTransport`) with `Name() == "dir"` and `ParseReference`.
  - `ValidatePolicyConfigurationScope(scope)`:
    - requires absolute path,
    - rejects `/`,
    - requires canonical `filepath.Clean(scope) == scope`.
  - `dirReference` fields:
    - `path`: user-provided path used for I/O.
    - `resolvedPath`: fully explicit absolute path used mainly for policy identity/namespaces.
  - `NewReference(path)`: resolves with `explicitfilepath.ResolvePathToFullyExplicit`.
  - Policy mapping:
    - `PolicyConfigurationIdentity()` -> `resolvedPath`.
    - `PolicyConfigurationNamespaces()` -> parent directory chain (excluding `/`).
  - Image lifecycle methods delegate to source/destination constructors and generic image creation.
  - Path constructors:
    - `manifestPath`, `layerPath`, `signaturePath`, `versionPath`.
    - Validate digests before `Encoded()` to avoid panic/path injection.
    - Non-sha256 digests encoded with `algo-encoded` filename prefix.

- **Dependencies**
  - Internal: `explicitfilepath`, `internal/image`, `transports`, `types`.
  - External: `go-digest`, docker `reference`, stdlib string/path/context/errors.

- **Integration role**
  - Central glue for the directory transport: policy, reference semantics, and path conventions consumed by both source and destination.

- **Risks / edge cases**
  - Filesystem TOCTOU/symlink race risks are acknowledged; intent is usability over hostile-fs hardening.
  - `DeleteImage` explicitly unsupported.
  - Digest-specific filename logic must remain in sync across read/write paths to avoid lookup mismatches.

- **Study notes**
  - Design intentionally separates UX intent (`path`) from policy canonicalization (`resolvedPath`).
  - Namespace derivation enables hierarchical trust policy fallback by directory ancestry.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/directory/version.go`

- **Purpose**
  - Defines directory transport version format, parsing, comparison, and unsupported-version error type.

- **Important symbols/configuration**
  - `versionPrefix = "Directory Transport Version: "`.
  - Supported versions:
    - `version1_1` (sha256-only images),
    - `version1_2` (non-sha256 digests present),
    - `maxSupportedVersion = version1_2`.
  - `version.String()` emits strict on-disk format with trailing newline.
  - `parseVersion`:
    - parses via `fmt.Sscanf`,
    - then strict round-trip check (`versionStr == v.String()`) to reject loose parses.
  - `isGreaterThan` compares major/minor.
  - `UnsupportedVersionError` captures raw version string + path.

- **Dependencies**
  - stdlib `fmt` only.

- **Integration role**
  - Used by `directory_dest.go` to write compatibility marker and by `directory_src.go`/destination init to validate existing directories.

- **Risks / edge cases**
  - Strict parser requires exact newline and prefix formatting; minor formatting drift will invalidate file.
  - Comparison is simple semantic-major/minor only (no pre-release metadata).

- **Study notes**
  - Version file is the key overwrite/compatibility sentinel for directory transport safety and forward-compat checks.

