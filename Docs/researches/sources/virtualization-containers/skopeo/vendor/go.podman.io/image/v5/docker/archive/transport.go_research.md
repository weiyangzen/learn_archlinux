# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/archive/transport.go

Source group: `group-037475-c523dc552b12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `dest.go` (archive image destination)

- **Purpose**: Wraps `tarfile.Destination` to implement docker-archive write-side behavior, including writer ownership and commit/close semantics.
- **Important symbols/config**:
  - `archiveImageDestination`: embeds `*tarfile.Destination`, keeps `ref`, `writer`, `closeWriter`.
  - `newImageDestination(...)`: rejects `sourceIndex` for destinations; reuses `ref.writer` or creates `NewWriter`; wires commit callback via `tarfile.NewDestination(..., d.CommitWithOptions)`.
  - `sys.DockerArchiveAdditionalTags`: optional extra repo tags injected into tar destination.
  - `CommitWithOptions(...)`: marks `writer.imageCommitted()` and eagerly closes writer for single-image destinations.
- **Dependencies**:
  - Internal tar plumbing: `docker/internal/tarfile`.
  - Private image APIs: `internal/private` (`CommitOptions`, destination interface).
  - Global config: `types.SystemContext`.
- **Integration role**: Bridge between transport-level reference (`archiveReference`) and low-level tar writer, ensuring archive finalization happens at commit time when appropriate.
- **Risks**:
  - Explicitly non-transactional; partial data may become visible before commit.
  - If callers ignore `Commit`/`Close` errors, archive corruption or incomplete output may be missed.
- **Study notes**:
  - Commit path intentionally duplicates closure work (instead of only `Close`) to surface errors earlier.
  - Destination forbids manifest-index addressing (`@index`) by design.

## `reader.go` (archive reader/listing utilities)

- **Purpose**: Manages one docker archive for efficient multi-reference access, listing, and tag lookup without repeated decompress/copy overhead.
- **Important symbols/config**:
  - `Reader{path, archive *tarfile.Reader}`.
  - `NewReader(...)` and `Close()` lifecycle.
  - `NewReaderForReference(...)`: converts standalone `archiveReference` into reader-bound reference; guards against wrong transport or already-bound refs.
  - `List()`: returns `[][]types.ImageReference` grouped per manifest image; emits tag refs or fallback `@imageIndex` ref when untagged.
  - `ManifestTagsForReference(...)`: resolves manifest item via `ChooseManifestItem`, returns matching short tag(s).
- **Dependencies**:
  - `tarfile.Reader` manifest model and selector logic.
  - Docker name parsing via `docker/reference`.
  - Transport naming for error messages via `transports.ImageName`.
- **Integration role**: Read-side helper for tooling that needs archive introspection and stable in-memory linkage between references and a single opened archive.
- **Risks**:
  - Tag parse failures in manifest abort listing (`Invalid tag...`).
  - Returned refs are only valid until `Reader.Close()`.
- **Study notes**:
  - The `succeeded` defer pattern prevents leaked open readers on mid-function failure.
  - Grouped return shape (`[][]`) preserves “multiple tags pointing to same image” semantics.

## `src.go` (archive image source)

- **Purpose**: Creates `types.ImageSource` for docker-archive references, reusing an existing reader when available.
- **Important symbols/config**:
  - `archiveImageSource`: embeds `*tarfile.Source` and retains original `ref`.
  - `newImageSource(...)`: chooses between `ref.archiveReader` and `tarfile.NewReaderFromFile`; tracks `closeArchive` ownership.
  - `Reference()`: returns user-intent reference.
- **Dependencies**:
  - `tarfile.Source` and `tarfile.Reader`.
  - Private source interface (`internal/private`).
- **Integration role**: Thin transport adapter from `archiveReference` to generalized image copy/pull machinery.
- **Risks**:
  - Reader ownership is subtle: incorrect reuse/closure strategy could cause leaks or premature close (handled here via `closeArchive` flag).
- **Study notes**:
  - Most logic is delegated to `tarfile.NewSource`; this file mainly enforces lifecycle and reference fidelity.

## `transport.go` (docker-archive transport + reference model)

- **Purpose**: Registers `docker-archive` transport, parses/validates reference syntax, and implements `types.ImageReference` behaviors.
- **Important symbols/config**:
  - `Transport` + `init()` registration with `transports.Register`.
  - `archiveReference` fields:
    - `path`
    - optional `ref reference.NamedTagged`
    - optional `sourceIndex` (`-1` means unset; source-only usage)
    - optional bound `archiveReader` / `writer`.
  - `ParseReference`: syntax `<path>[:<tag-or-name>]` or `<path>:@<index>`.
  - `newReference(...)` validation:
    - rejects colon in `path`
    - disallows tag+index together
    - disallows digest/canonical refs
    - enforces non-negative index.
  - Policy methods: identity always `""`, namespaces empty.
  - Runtime methods: `NewImage`, `NewImageSource`, `NewImageDestination`, `DeleteImage` (not implemented).
- **Dependencies**:
  - Docker reference parser (`docker/reference`).
  - Generic image construction (`internal/image.FromReference`).
  - Tarfile types for bound-reader/writer flows.
- **Integration role**: Central contract point connecting CLI/reference strings, policy subsystem, and source/destination creation.
- **Risks**:
  - `:` in paths unsupported; can be problematic on platforms/path styles using colons.
  - Policy scope unsupported beyond default `""`, limiting fine-grained trust policy targeting.
  - No delete support by design.
- **Study notes**:
  - `StringWithinTransport()` round-trippable but not UI-oriented.
  - Uses `TagNameOnly` normalization, then insists on explicit tagged form (no digest-only refs).

## `writer.go` (archive writer lifecycle)

- **Purpose**: Owns an in-progress docker archive output stream and supports adding one or more images through generated references.
- **Important symbols/config**:
  - `Writer{path, regularFile, archive, writer, mutex, hadCommit}`.
  - `NewWriter(...)`:
    - opens `path` with `os.O_WRONLY|os.O_CREATE` (`0644`),
    - forbids non-empty regular files (“no modifying existing images”),
    - allows pipes/special files.
  - `imageCommitted()`: sets `hadCommit` under mutex.
  - `Close()`:
    - closes tar writer then underlying writer,
    - if regular file and no successful commit, removes destination file.
  - `NewReference(...)`: creates destination reference bound to this writer.
- **Dependencies**:
  - `tarfile.NewWriter`.
  - OS filesystem primitives (`os.OpenFile`, `Stat`, `Remove`).
- **Integration role**: Shared write context used by `dest.go`; supports multi-image archive sessions and cleanup behavior on failures.
- **Risks**:
  - Race acknowledged in comments when checking existing file size (no atomic exclusivity).
  - Cleanup may delete a pre-existing empty file (documented corner case).
  - Partial archives with at least one commit are intentionally left behind.
- **Study notes**:
  - Mutex only guards commit-state flag; stream writes rely on higher-level sequencing.
  - Close path prioritizes user retryability by removing zero-success outputs.

