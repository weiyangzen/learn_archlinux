# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/archive/transport.go

Source group: `group-027944-4bf786657db4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/archive/dest.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/archive/dest.go)
- **Purpose:** Implements Docker-archive image destination by wrapping `tarfile.Destination` plus archive-writer lifecycle handling.
- **Important symbols/config:** `archiveImageDestination`, `newImageDestination`, `CommitWithOptions`, `closeWriter`; rejects destination refs with `sourceIndex != -1`; applies `sys.DockerArchiveAdditionalTags` via `AddRepoTags`.
- **Dependencies:** `docker/internal/tarfile`, `internal/private` (`CommitOptions`), `types.SystemContext`.
- **Integration role:** Bridge from transport/reference layer into tar writer; ensures commit marks writer success and may finalize archive early to surface errors before deferred `Close`.
- **Risks:** Non-transactional commit semantics; partial data visibility/cleanup ambiguity; caller misuse of `Close` vs `CommitWithOptions` can leave partial artifacts.
- **Study notes:** `CommitWithOptions` deliberately closes in single-image mode to avoid ignored deferred-close failures.

### [sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/archive/reader.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/archive/reader.go)
- **Purpose:** Provides reusable archive reader for listing/inspecting images without repeated decompression/copy overhead.
- **Important symbols/config:** `Reader`, `NewReader`, `NewReaderForReference`, `List`, `ManifestTagsForReference`.
- **Dependencies:** `tarfile.Reader`, `docker/reference` parsing, `transports.ImageName` for internal-error diagnostics.
- **Integration role:** Higher-level archive introspection API used to map manifest entries to image references; supports reader-bound refs for efficient repeated access.
- **Risks:** Strict tag parsing can fail on malformed `RepoTags`; references from `List` are only valid while reader is open; internal type assumptions (`archiveReference`) produce hard errors if violated.
- **Study notes:** `List` groups refs per manifest item; untagged entries are exposed through `sourceIndex` references.

### [sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/archive/src.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/archive/src.go)
- **Purpose:** Creates archive-backed image sources for pull/read operations.
- **Important symbols/config:** `archiveImageSource`, `newImageSource`, `Reference`; chooses between existing `ref.archiveReader` and opening a new reader.
- **Dependencies:** `tarfile.NewReaderFromFile`, `tarfile.NewSource`, `internal/private`, `types`.
- **Integration role:** Source-side counterpart to destination; preserves user reference identity while delegating data access to tarfile source implementation.
- **Risks:** Lifecycle coupling: incorrect close behavior by callers can leak temp resources when a new reader is created.
- **Study notes:** `closeArchive` flag is the key ownership marker for whether this layer must close the reader.

### [sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/archive/transport.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/archive/transport.go)
- **Purpose:** Defines and registers `docker-archive` transport and its reference semantics.
- **Important symbols/config:** `Transport`, `archiveTransport`, `archiveReference`, `ParseReference`, `newReference`, `StringWithinTransport`, policy methods, `NewImageSource/Destination`, `DeleteImage`.
- **Dependencies:** `docker/internal/tarfile`, `docker/reference`, `internal/image` (`FromReference`), `transports` registry/types.
- **Integration role:** Central entrypoint translating transport strings to typed references and wiring reference methods to image/source/destination constructors.
- **Risks:** Path syntax forbids `:` (problematic for colon-containing paths); no digest refs; no delete support; policy identity/namespaces effectively disabled (`""` / empty list, TODO).
- **Study notes:** Reference can target by tag (`NamedTagged`) or by manifest index (`@n`), mutually exclusive, with explicit validation.

### [sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/archive/writer.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/archive/writer.go)
- **Purpose:** Manages creation of a single Docker archive stream/file and multi-image append within that stream session.
- **Important symbols/config:** `Writer`, `NewWriter`, `imageCommitted`, `Close`, `NewReference`; `hadCommit` protected by mutex.
- **Dependencies:** `tarfile.Writer`, `os` file APIs, `docker/reference`.
- **Integration role:** Shared writer object for archive destination refs; enforces “new archive only” behavior for regular files and handles cleanup-on-failure.
- **Risks:** Race note acknowledged around pre-existing file checks; deletes destination file if no successful commit (can remove pre-existing empty file corner case); pipe vs regular-file behavior differs.
- **Study notes:** Cleanup logic is intentionally pragmatic because transport cannot append to existing archive; failed runs are auto-pruned when no image commit succeeded.

