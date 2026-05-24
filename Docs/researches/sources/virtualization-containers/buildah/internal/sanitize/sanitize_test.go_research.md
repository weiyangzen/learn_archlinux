# Research: sources/virtualization-containers/buildah/internal/sanitize/sanitize_test.go

Source group: `group-027277-38ca779e5e58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/internal/sanitize/sanitize.go`

### Purpose
Sanitizes image references that point to local filesystem content (`oci`, `dir`, `oci-archive`, `docker-archive`) by copying them into temporary destinations while enforcing archive-entry safety, especially around symlinks. Remote transports are passed through unchanged.

### Important symbols / configuration
- `ImageName(transportName, restOfImageName, contextDir, tmpdir)`: main entrypoint.
- `newArchiveDestination`, `newDirectoryDestination`: create temporary output targets.
- `newSingleItemArchive`: archives exactly one source file from `contextDir` (for archive transports).
- `writeToArchive`: normalizes tar entry names, allows only dir/reg/hardlink/symlink, validates symlink targets against `seenEntries`, optionally rewrites symlinks to hard links (`oci-archive` path).
- `writeToDirectory`: extracts sanitized entries into a directory tree, converting symlink-like cases into safe local links where possible.
- Transport handling:
- Pass-through: `docker`, `docker-daemon`, `openshift`.
- Sanitized copy: `docker-archive`, `oci-archive`, `oci`, `dir`.
- Uses `compression.AutoDecompress` to handle compressed embedded archives.

### Dependencies
- Go stdlib: `archive/tar`, `os`, `io`, `path/filepath`, `strings`, error/formatting packages.
- Podman/Buildah ecosystem:
- `go.podman.io/storage/pkg/archive`, `chrootarchive` for context-rooted tar creation.
- `go.podman.io/image/v5/...` transports and compression helpers.
- `logrus` for cleanup/deferred warning logs.

### Integration role
Acts as a defensive preprocessing layer before image consumption/copy/build steps. It constrains local image source resolution to the build context and strips/rewrites risky link constructs so downstream image readers operate on safer temporary replicas.

### Risks / edge cases
- Symlink validation is order-dependent (`seenEntries`): forward-referencing symlinks are rejected.
- `writeToDirectory` symlink fallback to `os.Symlink(oldName, newName)` can create absolute host-path symlinks if triggered for directories; behavior is intentional fallback but worth scrutiny.
- Only selected tar types are allowed; uncommon but valid tar metadata entries are rejected.
- Embedded archive logic assumes first item is the archive payload for `*-archive` copy flow.

### Study notes
- Focus on link normalization flow:
- `hdr.Name` canonicalization (`path.Clean("/"+name)` then trim leading slash).
- Symlink target normalization and `filepath.Rel` rewriting.
- Distinction between `docker-archive` vs `oci-archive` symlink handling is a key design choice tied to transport reader behavior.

---

## FILE: `sources/virtualization-containers/buildah/internal/sanitize/sanitize_test.go`

### Purpose
End-to-end test coverage for `ImageName` sanitization across supported local transports, validating both successful sanitization of clean images and rejection of malicious link mutations.

### Important symbols / configuration
- `TestMain` with `reexec.Init()` for storage/image stack compatibility.
- `TestSanitizeImageName` drives full scenario.
- Security policy setup:
- `signature.NewPolicyFromBytes` with `insecureAcceptAnything` to avoid signature-blocking test flows.
- Helpers:
- `scanDir`: flags non-regular/non-directory filesystem entries.
- `scanArchive`: flags non-reg/non-dir/non-hardlink tar entries and non-normalized hardlink targets.
- `generateLayout`: builds minimal valid OCI layout/image blobs.
- `mutateDirectory`, `mutateArchive`: inject malicious symlink (`../../.../etc/passwd`) at chosen paths.
- `requireImageReadable`: verifies resulting image refs are consumable via `imageCopy.Image`.

### Dependencies
- Test/assertion: `testing`, `testify/assert`, `testify/require`.
- OCI/image types: `opencontainers/go-digest`, `image-spec`.
- Podman image stack: `copy`, `compression`, `signature`, `transports`, `alltransports`.
- Filesystem/tar/json stdlib utilities.

### Integration role
Verifies sanitize behavior at transport boundaries using realistic image artifacts and actual copy/read paths, not just unit-level tar-entry checks. Confirms sanitized outputs remain valid for downstream image operations.

### Risks / edge cases
- Broad integration scope can be sensitive to external library behavior changes (copy/compression/transport internals).
- Archive mutation assumes target entry names (`diffDigest.Encoded()+".tar"` etc.) exist as expected.
- Scan checks are heuristic (“suspicious stuff”) and may not model all exploit variants.

### Study notes
- Test matrix explicitly contrasts archive transport expectations:
- `docker-archive` baseline may legitimately contain symlinks.
- `oci-archive` baseline expected to avoid suspicious entries.
- Failure assertions map to sanitizer mode:
- Directory mutations typically surface `os.ErrNotExist`.
- Archive mutations surface `"invalid symbolic link"` from `writeToArchive` validation.

