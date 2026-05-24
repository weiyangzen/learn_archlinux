# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/sanitize/sanitize.go

Source group: `group-035576-589c7889904a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/sanitize/sanitize.go`

**Purpose**
- Sanitizes filesystem-backed image references before use by Buildah by copying image content into a temporary safe form (archive or directory) with link/path checks.
- Restricts accepted transport types and rewrites local-image inputs so symlink tricks cannot escape the build context.
- Returns a new, parseable image reference (`newFrom`) pointing to sanitized temporary storage.

**Important symbols and behavior**
- `ImageName(transportName, restOfImageName, contextDir, tmpdir)` is the main entrypoint.
- `newArchiveDestination` / `newDirectoryDestination` create temp targets under `tmpdir`.
- `newSingleItemArchive` creates a tar stream of exactly one context item using:
  - `TarOptions.IncludeFiles = [cleaned source]`
  - `TarOptions.ExcludePatterns = ["**"]` (exclude all except explicit include)
- `writeToArchive` enforces tar-entry policy:
  - Allows only `dir`, `reg`, `hardlink`, `symlink`.
  - Tracks `seenEntries`; symlink targets must already exist in archive order.
  - Normalizes names to clean rooted paths then strips leading `/`.
  - For OCI archive mode, converts symlinks to hardlinks; for Docker archive mode, rewrites symlink target to relative path.
- `writeToDirectory` materializes entries into a temp directory:
  - Writes dirs/files/hardlinks.
  - Converts symlink handling to hardlink/absolute symlink fallback (`EPERM` directory case).
  - Uses restrictive perms (`0700` dirs, `0600` files).
- Cleanup pattern:
  - Deferred `RemoveAll` on failure.
  - Defensive closes with warning logs (`logrus`).

**Transport/configuration handling**
- Pass-through (no local copy): `docker`, `docker-daemon`, `openshift`.
- Archive-backed inputs: `docker-archive`, `oci-archive`.
  - Parse `path[:ref]`, archive only that file from context, then read embedded tar (with optional decompression via `compression.AutoDecompress`).
- Directory-backed inputs: `oci-layout`, `dir`.
  - Tar the directory under chrooted context, then rewrite into temp directory.
- Unknown transport returns error.

**Dependencies**
- Standard libs: `archive/tar`, `os`, `io`, `path/filepath`, `strings`, `errors`, `fmt`.
- Podman/containers stack:
  - Transport packages (`docker`, `docker/archive`, `oci/archive`, `oci/layout`, `directory`, `openshift`)
  - `go.podman.io/storage/pkg/chrootarchive` and `archive` for constrained tarring
  - `go.podman.io/image/v5/pkg/compression` for auto-decompression
- `logrus` for non-fatal cleanup warnings.

**Integration role**
- Sits on the image-reference intake path for Buildah, acting as a security/normalization boundary before downstream image processing.
- Bridges multiple transport formats into a sanitized temporary representation compatible with later image readers.

**Risks and edge cases**
- Symlink validation is order-dependent (`seenEntries`): legitimate forward references in tar may be rejected.
- Hardlink/symlink rewriting can change semantics versus original archive layout.
- Relies on context-rooted archive creation; any upstream path-resolution bugs in callers or archive libs would weaken guarantees.
- Potential large I/O and temp-space pressure for big images due to full copy/rewrite.
- Directory symlink fallback to absolute symlink on `EPERM` for directory targets may produce host-specific behavior.

**Study notes**
- Key security idea: “chrooted tar in, policy-checked tar/dir out.”
- Read `ImageName` as a transport dispatcher + rewrite pipeline; most logic branches by destination form (`tw != nil` archive vs directory write).
- If auditing, focus on:
  - Path normalization (`path.Clean`, absolute-prefix stripping)
  - Link-target validation semantics
  - Embedded archive decompression/stream handling
  - Failure cleanup and temp artifact lifecycle.

