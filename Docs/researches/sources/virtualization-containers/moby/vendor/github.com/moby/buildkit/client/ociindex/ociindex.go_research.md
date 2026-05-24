# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/ociindex/ociindex.go

Source group: `group-033553-b4fc2b2f0ae8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/ociindex/ociindex.go`

**Purpose**
- Provides a small local OCI index manager (`StoreIndex`) for BuildKit client-side image metadata in an OCI layout directory.
- Supports reading/writing `index.json`, creating `oci-layout`, inserting descriptors with name/tag annotations, and lookup helpers (`Get`, `GetSingle`).

**Important symbols and behavior**
- `StoreIndex{indexPath, lockPath, layoutPath}`: path wiring for OCI layout files.
- `NameOrTag`, `Name()`, `Tag()`: controls whether caller passes full image name vs tag-only behavior.
- `Read()`: shared lock (`TryRLock`) around `index.json` read/unmarshal; tolerates lock errors `EPERM`/`EROFS` (read-only/no lock support paths).
- `Put(desc, names...)`: exclusive lock (`TryLock`), writes `oci-layout`, reads/modifies `index.json`, applies defaults, inserts descriptor(s), writes back via `WriteAt` + `Truncate`.
- `setOCIIndexDefaults()`: enforces OCI index defaults (`SchemaVersion=2`, media type index).
- `insertDesc()`: clones descriptor annotations, sets:
  - `io.containerd.image.name` (full name when not tag-only)
  - `org.opencontainers.image.ref.name` (`ocispecs.AnnotationRefName`)
  Removes existing manifests with same `(refName, imageName)` before append.
- `ociReferenceName()`: parses reference with containerd parser and stores tag/object-like OCI ref name.

**Dependencies**
- OCI types/constants: `github.com/opencontainers/image-spec/specs-go/v1`.
- Reference parsing semantics: `github.com/containerd/containerd/v2/pkg/reference`.
- File locking: `github.com/gofrs/flock`.
- Error wrapping: `github.com/pkg/errors`.
- Go stdlib: `encoding/json`, `io`, `os`, `path`, `syscall`, `maps`.

**Integration role**
- Acts as a compatibility bridge between BuildKit output descriptors and OCI-layout-on-disk indexing conventions used by containerd/OCI tooling.
- Encodes both containerd-style full image name and OCI ref-name to improve lookup/interoperability.

**Risks / edge cases**
- Locking differences across filesystems: read path ignores `EPERM`/`EROFS`, write path does not; writes can fail where reads succeed.
- No `fsync`/atomic temp-file rename; crash/power loss during write could leave partial/corrupt `index.json`.
- `Get(tag)` matching order prefers `io.containerd.image.name` before OCI ref name; ambiguous inputs may resolve unexpectedly.
- If `Put` is called with no names, descriptor is appended without deduplication keying (possible duplicates).
- Lock cleanup calls `os.RemoveAll(lockPath)`; practical for file path, but aggressive API choice.

**Study notes**
- Semantics intentionally mirror containerd tar exporter naming rules (`ociReferenceName` comment).
- Dedupe key uses both annotations, so same tag under different image-name contexts can coexist.
- Good companion areas to read next: callers of `StoreIndex.Put/Get`, and how descriptors are generated before insertion.

