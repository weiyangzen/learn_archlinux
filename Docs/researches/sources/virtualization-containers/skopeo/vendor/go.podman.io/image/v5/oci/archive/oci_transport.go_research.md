# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/oci/archive/oci_transport.go

Source group: `group-037506-47a599c53ccc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/oci/archive/oci_dest.go`

**Purpose**
Implements OCI-archive destination writes by delegating all image-content operations to an unpacked OCI layout destination in a temp dir, then tarring that directory into the final archive file on commit.

**Important symbols / configuration**
- `ociArchiveImageDestination`: wrapper holding `ref`, `unpackedDest`, `tempDirRef`.
- `newImageDestination(...)`: creates temp OCI layout (`createOCIRef`), opens underlying destination, wires compat.
- `CommitWithOptions(...)`: commits underlying layout first, then `tarDirectory(src, dst, options.Timestamp)`.
- `tarDirectory(...)`: uses `archive.TarWithOptions` with:
  - `Compression: Uncompressed`
  - `ChownOpts: UID/GID 0` (normalizes ownership metadata)
  - `Timestamp` override from commit options
- `Close()`: closes underlying destination; deferred temp-dir deletion attempt is only logged.

**Dependencies**
- Internal image plumbing: `private.ImageDestination`, `impl.Compat`, `imagedestination.FromPublic`.
- OCI/image types: `go-digest`, OCI spec v1 image config.
- Storage/archive stack: `go.podman.io/storage/pkg/archive`, `idtools`.
- Logging: `logrus`.

**Integration role**
Acts as adapter between `oci-archive:` transport and `oci/layout` destination semantics:
- Blob/manifest/signature APIs are pass-through to `unpackedDest`.
- Archive-specific behavior is only in final packaging (`CommitWithOptions`) and temp-dir lifecycle.

**Risks / edge cases**
- `Close()` ignores temp-dir deletion failures (debug log only), so cleanup issues can be silent operationally.
- `io.Copy` tar write is not context-cancellable (explicit TODO), so large archive commits can block.
- Archive write is non-transactional; partial output may exist if failure occurs mid-copy.
- `HasThreadSafePutBlob()` hardcoded `false`, constraining concurrent copy optimizations.

**Study notes**
- Key behavior boundary: all OCI correctness is delegated to `oci/layout`; archive layer mainly handles staging/packaging.
- Reproducibility knobs are `Timestamp` and root ownership rewrite; useful for deterministic artifact analysis.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/oci/archive/oci_src.go`

**Purpose**
Implements OCI-archive source reads by untarring archive content to a temp OCI layout and delegating read APIs to the unpacked source.

**Important symbols / configuration**
- `ociArchiveImageSource`: wrapper with `ref`, `unpackedSrc`, `tempDirRef`.
- `newImageSource(...)`: untars via `createUntarTempDir`, opens `oci/layout` source, maps `ocilayout.ImageNotFoundError` to local `ImageNotFoundError`.
- `LoadManifestDescriptorWithContext(...)`: utility path that untars and calls `ocilayout.LoadManifestDescriptor`.
- Custom errors:
  - `ImageNotFoundError` for valid archive structure with missing requested image reference.
  - `ArchiveFileNotFoundError` (defined here, produced in transport helper).
- `Close()`: closes underlying source and deferred temp-dir cleanup (debug logging on cleanup failure).

**Dependencies**
- Internal source plumbing: `private.ImageSource`, `imagesource.FromPublic`, `impl.Compat`.
- OCI layout package for descriptor loading and error typing.
- Signature types for signature passthrough retrieval.

**Integration role**
Read-side adapter for `oci-archive:`:
- Manifest/blob/signature/layer-info methods are pass-through to unpacked OCI source.
- Archive-specific concerns are extraction and error normalization.

**Risks / edge cases**
- Untar/read path also lacks context cancellation for heavy archives (implemented in helper, TODO in transport file).
- `HasThreadSafeGetBlob()` is `false`; callers must not assume safe parallel blob fetch.
- Cleanup failures are not propagated (debug logs only).

**Study notes**
- Error translation improves UX consistency (`no descriptor found for reference ...`) compared to raw `oci/layout` errors.
- Descriptor loading helper duplicates untar lifecycle logic; useful for tooling that needs index metadata without full image object flow.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/oci/archive/oci_transport.go`

**Purpose**
Defines and registers the `oci-archive` transport, reference parsing/validation, policy identity semantics, and temp-dir tar/untar staging helpers used by source/destination.

**Important symbols / configuration**
- `Transport` / `ociArchiveTransport`: registered in `init()` via `transports.Register`.
- `ociArchiveReference` fields:
  - `file` (user path form)
  - `resolvedFile` (fully explicit path for policy identity)
  - `image` (optional OCI image name annotation)
- `ParseReference` / `NewReference`:
  - `internal.SplitPathAndImage`
  - `explicitfilepath.ResolvePathToFullyExplicit`
  - validation via `internal.ValidateOCIPath` and `internal.ValidateImageName`
- Policy methods:
  - `PolicyConfigurationIdentity()` returns `resolvedFile` only (intentionally ignores `image`)
  - `PolicyConfigurationNamespaces()` walks parent path namespaces.
- Image ops:
  - `NewImage`, `NewImageSource`, `NewImageDestination` delegate to standard image pipeline/wrappers.
  - `DeleteImage` intentionally unimplemented.
- Temp-dir helper types/functions:
  - `tempDirOCIRef` with `deleteTempDir()`
  - `createOCIRef(...)` uses `tmpdir.MkDirBigFileTemp` and `ocilayout.NewReference`
  - `createUntarTempDir(...)` opens archive, handles `fs.ErrNotExist` as `ArchiveFileNotFoundError`, untars with `NoLchown: true`.

**Dependencies**
- Transport framework: `go.podman.io/image/v5/transports`, `types`.
- OCI internals/layout: validation helpers + `ocilayout`.
- Tempdir and archive extraction from storage/pkg.
- Docker reference type for interface compliance (`DockerReference() == nil`).

**Integration role**
Central glue for archive transport lifecycle:
- Parse/ref/policy identity for trust policy lookup.
- Shared staging primitives consumed by both `oci_src.go` and `oci_dest.go`.

**Risks / edge cases**
- `StringWithinTransport()` always formats `file:image`; empty image yields trailing colon shape (depends on parser tolerance elsewhere).
- `createUntarTempDir()` error text on untar failure references temp dir path in message label (`untarring file %q` with temp dir), which may be less intuitive than source archive path.
- Untar is non-cancellable (TODO comment), impacting large-file responsiveness.
- Policy identity ignoring `image` reduces granularity by design; can broaden policy scope unintentionally if users expect per-image differentiation.

**Study notes**
- `resolvedFile` usage is security/policy-relevant: avoids ambiguity from relative paths/symlinks.
- `NoLchown: true` plus destination-side tar ownership normalization creates a deliberate host-ownership isolation pattern across extract/repack flows.

