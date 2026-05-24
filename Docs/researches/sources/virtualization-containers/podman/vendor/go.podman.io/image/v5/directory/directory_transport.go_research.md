# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/directory/directory_transport.go

Source group: `group-035662-01a7f3388345`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/directory/directory_dest.go`

- **Purpose**: Implements `dir:` image destination (writer) semantics for local directory export, including blob/manifest/signature writes and final `version` metadata commit.
- **Important symbols/config**
  - `dirImageDestination`: core destination object; tracks `usesNonSHA256Digest` to decide transport version (`1.1` vs `1.2`).
  - `newImageDestination`: validates target dir safety, enforces overwrite rules, and sets compression policy from `SystemContext` (`DirForceCompress` / `DirForceDecompress`, mutually exclusive).
  - `ErrNotContainerImageDir`: safety guard to avoid deleting arbitrary non-transport directories.
  - `PutBlobWithOptions`: temp-file write + digest verification + chmod/sync + rename to digest-derived filename.
  - `CommitWithOptions`: writes `version` file; this is the marker of successful finalization.
- **Dependencies**
  - Internal image-copy plumbing: `imagedestination/impl`, `stubs`, `private`, `putblobdigest`, `signature`.
  - Digest + file helpers: `go-digest`, `fileutils`, `os/io/path`.
- **Integration role**
  - Called by `dirReference.NewImageDestination`; participates in generic containers/image copy pipeline.
  - File naming/path policy is delegated to `dirReference` helpers (`layerPath`, `manifestPath`, `signaturePath`, `versionPath`).
- **Risks / edge cases**
  - Existing non-empty directories are recursively wiped if recognized as valid `dir:` layout; misclassification risk is mitigated by strict `version` parsing but still destructive by design.
  - `PutBlobWithOptions` notes copy is not context-cancellable yet (TODO), so large writes may ignore cancellation.
  - Commit is non-transactional; partial artifacts may exist if interrupted before/without commit.
  - Windows-specific rename/chmod handling is explicit; platform differences are a maintenance hotspot.
- **Study notes**
  - Lifecycle: validate/prepare dir → write blobs/manifests/signatures → commit `version`.
  - Version bump behavior is tied only to digest algorithm class, not manifest format.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/directory/directory_src.go`

- **Purpose**: Implements `dir:` image source (reader) for manifests, layers, and signatures from directory transport layout.
- **Important symbols/config**
  - `dirImageSource`: source wrapper with thread-safety property (`HasThreadSafeGetBlob: false`).
  - `newImageSource`: optional `version` file validation; rejects unsupported future versions.
  - `GetManifest`: reads manifest path and guesses MIME via `manifest.GuessMIMEType`.
  - `GetBlob`: opens digest-named file, returns stream + stat size.
  - `GetSignaturesWithFormat`: sequentially reads `signature-N` files until first missing file.
- **Dependencies**
  - Internal source interfaces: `imagesource/impl`, `stubs`, `private`.
  - Signature and MIME helpers: `internal/signature`, `internal/manifest`.
- **Integration role**
  - Entry point for copy/pull-from-dir workflows via `dirReference.NewImageSource`.
  - Uses shared path derivation from `dirReference`, ensuring read/write naming compatibility.
- **Risks / edge cases**
  - Signature enumeration stops at first gap; missing intermediate file truncates later signature discovery.
  - `version` file is optional for backward compatibility, so some malformed directories may only fail later when specific artifacts are read.
  - No special concurrency protections for `GetBlob`; caller-side coordination matters.
- **Study notes**
  - Reader is intentionally thin: validates transport version, then maps API calls directly to filesystem operations.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/directory/directory_transport.go`

- **Purpose**: Registers and defines `dir` transport, reference parsing, policy scope behavior, and path conventions for artifacts.
- **Important symbols/config**
  - `Transport` / `dirTransport`: transport registration and parsing (`Name() == "dir"`).
  - `dirReference`: stores both user path (`path`) and canonical resolved path (`resolvedPath`).
  - Policy methods:
    - `PolicyConfigurationIdentity()` returns `resolvedPath`.
    - `PolicyConfigurationNamespaces()` walks parent directories (excluding `/`).
    - `ValidatePolicyConfigurationScope()` enforces absolute canonical scopes, rejects `/`.
  - Artifact naming helpers:
    - `manifestPath`, `layerPath`, `signaturePath`, `versionPath`.
    - Non-canonical digest algorithms are prefixed into filenames (`algo-encoded`).
- **Dependencies**
  - Transport framework: `transports`, `types`, `internal/image`.
  - Path canonicalization: `directory/explicitfilepath`.
  - Digest validation: `go-digest`.
- **Integration role**
  - Central glue between higher-level image APIs and filesystem-backed `dir` source/destination implementations.
  - Ensures policy lookup aligns with canonical filesystem identity while preserving user-intent path for I/O.
- **Risks / edge cases**
  - Comment explicitly acknowledges no full protection against concurrent hostile filesystem mutation (symlink/rename races).
  - Uses `ref.path` for actual file operations; behavior can differ from `resolvedPath` under path changes after reference creation.
  - `DeleteImage` unimplemented for `dir:`.
- **Study notes**
  - Security-sensitive detail: digest strings are validated before deriving filenames to avoid panic/path abuse from malformed digest input.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/directory/version.go`

- **Purpose**: Defines and validates `dir` transport version-file format and compatibility checks.
- **Important symbols/config**
  - `versionPrefix`: exact file prefix (`"Directory Transport Version: "`).
  - Supported versions: `1.1` (sha256-only), `1.2` (non-sha256 support), with `maxSupportedVersion = 1.2`.
  - `String()`: canonical serialized format with trailing newline.
  - `parseVersion()`: strict parse + round-trip equality check to reject loose formatting.
  - `UnsupportedVersionError`: structured error for forward-incompatible directories.
- **Dependencies**
  - Only `fmt`; logic is self-contained.
- **Integration role**
  - Used by both source and destination:
    - destination selects/version-writes on commit,
    - source validates and rejects unsupported future format.
- **Risks / edge cases**
  - Strict newline/format matching may reject files with harmless formatting differences; intentional for safety/canonicality.
  - Versioning scheme currently tracks digest algorithm capability, not broader feature matrix.
- **Study notes**
  - Compatibility policy is “accept up to max, fail closed on newer”; keeps old clients from misreading new layouts.

