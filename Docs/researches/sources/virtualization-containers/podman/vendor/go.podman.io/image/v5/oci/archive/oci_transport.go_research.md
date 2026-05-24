# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/oci/archive/oci_transport.go

Source group: `group-035696-dfdd5eb751ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/oci/archive/oci_dest.go`
- **Purpose:** Implements OCI-archive **destination** writes by staging into a temporary OCI layout directory, then tarring that directory to the target archive file on commit.
- **Important symbols/config:**
  - `ociArchiveImageDestination` wraps `private.ImageDestination` (`unpackedDest`) plus temp-dir state (`tempDirRef`).
  - `newImageDestination(...)` creates temp OCI layout via `createOCIRef`, then delegates to layout destination.
  - `CommitWithOptions(...)` first commits to unpacked layout, then calls `tarDirectory(src, dst, options.Timestamp)`.
  - `tarDirectory(...)` uses `archive.TarWithOptions` with `Compression: Uncompressed`, `ChownOpts: UID/GID 0`, optional deterministic tar header `Timestamp`.
  - `Close()` always attempts temp-dir cleanup (logged via `logrus.Debugf`).
- **Dependencies:** `imagedestination/impl` compatibility wrapper, `private` image interfaces, OCI image-spec types, `go.podman.io/storage/pkg/archive`, `idtools`, `logrus`.
- **Integration role:** Transport adapter layer; most blob/manifest/signature operations are pass-through to OCI-layout destination, with archive materialization only at commit.
- **Risks/limitations:**
  - `HasThreadSafePutBlob()` is hardcoded `false` (no concurrent blob writes expected).
  - Tar copy (`io.Copy`) is not context-cancellable (explicit TODO); large archives can block long.
  - Cleanup errors are only debug-logged in deferred cleanup paths.
- **Study notes:** Key behavioral boundary is “OCI layout first, tar later”; errors before tar leave no final archive, errors during tar happen after layout commit.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/oci/archive/oci_src.go`
- **Purpose:** Implements OCI-archive **source** reads by untarring archive into a temporary OCI layout directory, then delegating reads to OCI-layout source.
- **Important symbols/config:**
  - `ociArchiveImageSource` holds `unpackedSrc` + `tempDirRef`.
  - `newImageSource(...)` calls `createUntarTempDir`, then `NewImageSource` on extracted OCI ref.
  - Error mapping: `ocilayout.ImageNotFoundError` is converted to archive-specific `ImageNotFoundError`.
  - `ArchiveFileNotFoundError` distinguishes missing archive path case.
  - `LoadManifestDescriptorWithContext(...)` untars into temp dir and delegates to `ocilayout.LoadManifestDescriptor`.
  - `HasThreadSafeGetBlob()` returns `false`; most data methods delegate directly.
- **Dependencies:** `imagesource/impl`, `private` interfaces, OCI layout package, signatures API, `logrus`.
- **Integration role:** Read-side companion to destination adapter; provides transport-specific error semantics while reusing OCI-layout logic.
- **Risks/limitations:**
  - Untar/read pipeline requires local temp extraction first; no streaming random access from tar.
  - Temp-dir deletion errors are only debug-logged on close/defer paths.
  - No thread-safe blob reads indicated.
- **Study notes:** This file is mostly an adapter/error-translation layer; blob/manifest semantics are inherited from `unpackedSrc`.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/oci/archive/oci_transport.go`
- **Purpose:** Defines the `oci-archive` transport/reference model and shared temp-dir/tar extraction helpers used by source/destination.
- **Important symbols/config:**
  - Global `Transport` (`ociArchiveTransport`) registered in `init()`.
  - `ociArchiveReference{file,resolvedFile,image}` stores user path + fully-resolved explicit path.
  - `ParseReference`/`NewReference` use `internal.SplitPathAndImage`, `explicitfilepath.ResolvePathToFullyExplicit`, `internal.ValidateOCIPath`, `internal.ValidateImageName`.
  - Policy scope methods:
    - `PolicyConfigurationIdentity()` returns `resolvedFile` (intentionally not image name).
    - `PolicyConfigurationNamespaces()` walks parent path prefixes.
  - Lifecycle methods delegate to source/destination constructors.
  - `DeleteImage(...)` intentionally unimplemented (returns error).
  - Temp helpers: `createOCIRef(...)` uses `tmpdir.MkDirBigFileTemp`; `createUntarTempDir(...)` opens archive and untars with `NoLchown: true`.
- **Dependencies:** transport registry, OCI internal validators/scope checks, `ocilayout` transport, filesystem/archive helpers, tmpdir utilities.
- **Integration role:** Entry point binding the `oci-archive:` transport name to archive-specific reference parsing plus temp staging/extraction primitives shared across read/write flows.
- **Risks/limitations:**
  - `createUntarTempDir` untar step is not context-cancellable (explicit TODO).
  - Entire archive extracted to temp storage; large image archives stress disk space/performance.
  - Untar error message wraps with temp dir path label (not original archive path), which may be less intuitive during debugging.
- **Study notes:** This file contains the core transport contract and path/policy identity decisions; source/destination files are operational wrappers built on these helpers.

