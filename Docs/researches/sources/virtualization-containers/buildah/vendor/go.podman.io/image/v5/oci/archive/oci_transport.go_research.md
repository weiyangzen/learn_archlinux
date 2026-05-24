# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/oci/archive/oci_transport.go

Source group: `group-027975-77a590065412`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/oci/archive/oci_dest.go`

**Purpose**
- Implements `private.ImageDestination` for `oci-archive:` by writing image content into a temporary OCI-layout directory, then tarring that directory into the final archive file on commit.

**Important symbols / configuration**
- `ociArchiveImageDestination`: wrapper struct delegating most behavior to `unpackedDest` (OCI layout destination).
- `newImageDestination(...)`: creates temp OCI ref via `createOCIRef`, opens underlying destination, wires compatibility adapter (`impl.AddCompat`).
- `CommitWithOptions(...)`: commits underlying destination, then calls `tarDirectory(tempDir, resolvedFile, options.Timestamp)`.
- `tarDirectory(...)`: uses `archive.TarWithOptions` with:
  - `Compression: Uncompressed`
  - `ChownOpts: UID=0,GID=0` (normalizes ownership metadata)
  - `Timestamp: contentModTimes` (supports reproducibility/stable timestamps)
- `Close()`: closes underlying destination and deletes temp dir in `defer` (deletion error only logged at debug level).

**Dependencies**
- Podman image internals: `private`, `impl`, `imagedestination`, `signature`, `types`.
- OCI spec/digest types: `imgspecv1`, `go-digest`.
- Storage archive/id tools: `go.podman.io/storage/pkg/archive`, `idtools`.
- Logging: `logrus`.

**Integration role**
- Acts as archive transport’s write-side adapter: all blob/manifest/signature operations flow through underlying OCI-layout destination; only archive packaging lifecycle is transport-specific.

**Risks / edge cases**
- Long operations (`io.Copy` tar write) are explicitly non-cancellable (TODO notes context support missing).
- `HasThreadSafePutBlob()` is hardcoded `false`; concurrent callers must serialize.
- Temp-dir cleanup failures are not surfaced as hard failures in `Close` path (debug log only).
- Tar output is written directly to destination path; partial/corrupt files possible on interruption.

**Study notes**
- Reproducibility-sensitive behavior is concentrated in `tarDirectory` (`Timestamp`, `ChownOpts`).
- Behavioral correctness mainly inherits from `unpackedDest`; this file mostly handles staging and final archive materialization.

---

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/oci/archive/oci_src.go`

**Purpose**
- Implements `private.ImageSource` for `oci-archive:` by untarring archive content into a temp OCI-layout directory, then delegating all read operations to underlying OCI source.

**Important symbols / configuration**
- `ociArchiveImageSource`: wrapper around `unpackedSrc` + temp dir lifecycle.
- `newImageSource(...)`: untars via `createUntarTempDir`, opens underlying source, maps `ocilayout.ImageNotFoundError` to transport-specific `ImageNotFoundError`.
- `ArchiveFileNotFoundError`: explicit error when archive path does not exist.
- `LoadManifestDescriptorWithContext(...)`: utility that untars archive and loads descriptor via `ocilayout.LoadManifestDescriptor`.
- `Close()`: closes source and removes temp dir in deferred cleanup.
- `HasThreadSafeGetBlob()` returns `false`.

**Dependencies**
- Podman image internals: `imagesource`, `impl`, `private`, `signature`, `types`.
- OCI layout package: `go.podman.io/image/v5/oci/layout`.
- Digest/spec types and logging: `go-digest`, `imgspecv1`, `logrus`.

**Integration role**
- Read-side counterpart to `oci_dest.go`; converts an archive transport input into standard OCI-layout source semantics consumed by copy/inspect/signature flows.

**Risks / edge cases**
- Untar and temp extraction are required upfront; startup can be expensive for large archives.
- Untar/read path lacks cancellable context in the extraction helper (implemented in transport file, with TODO there).
- Cleanup errors are only debug-logged in deferred `Close`/descriptor helper.
- `HasThreadSafeGetBlob=false` implies upper layers should avoid parallel blob reads from one source instance.

**Study notes**
- Error normalization is important: callers can distinguish “archive missing” vs “archive exists but requested image descriptor missing.”
- Most operational behavior is delegated; this file is primarily lifecycle/error adaptation glue.

---

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/oci/archive/oci_transport.go`

**Purpose**
- Defines and registers `oci-archive` transport, reference parsing/identity behavior, and shared temp-dir helpers for tar extraction/creation.

**Important symbols / configuration**
- `Transport` / `ociArchiveTransport`: transport registration via `init()`.
- `ociArchiveReference{file,resolvedFile,image}`:
  - `ParseReference`/`NewReference`: split `path:image`, resolve explicit file path, validate path/image.
  - `StringWithinTransport()`: `file:image`.
  - `PolicyConfigurationIdentity()`: uses `resolvedFile` only (intentionally ignores `image`).
  - `PolicyConfigurationNamespaces()`: walks parent path namespaces for policy lookup.
  - `NewImageSource`/`NewImageDestination`: bridge to source/destination constructors.
- `tempDirOCIRef`: temp extraction/build directory + OCI-layout reference.
- `createOCIRef(...)`: creates temp dir with `tmpdir.MkDirBigFileTemp(sys,"oci")` and OCI layout reference.
- `createUntarTempDir(...)`: opens archive, maps missing file to `ArchiveFileNotFoundError`, untars with `NoLchown: true`.

**Dependencies**
- Transport/core libs: `transports`, `types`, `internal/image`.
- OCI helpers: `oci/internal`, `oci/layout`.
- Filesystem/path: `explicitfilepath`, `os`, `fs`, `strings`.
- Temp/archive: `tmpdir`, `storage/pkg/archive`.

**Integration role**
- Central glue for turning user-facing `oci-archive:` references into operational OCI-layout temp workspaces used by `oci_src.go` and `oci_dest.go`.

**Risks / edge cases**
- `DeleteImage` is unimplemented (returns error), so lifecycle support is partial.
- `createUntarTempDir` untar step is non-cancellable (TODO); large archives may block long time.
- Policy identity ignoring `image` may reduce granularity for multi-image archives, by design.
- Temp-dir cleanup on untar failure is attempted; if cleanup fails, returned error path changes to cleanup error.

**Study notes**
- This file is the transport contract surface; source/destination files are implementation adapters behind it.
- `resolvedFile` use is important for stable policy matching and avoiding relative-path ambiguity.

