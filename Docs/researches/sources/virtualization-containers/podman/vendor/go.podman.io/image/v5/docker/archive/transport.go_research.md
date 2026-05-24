# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/archive/transport.go

Source group: `group-035665-cf146150ee06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `dest.go` — archive image destination lifecycle
- **Purpose:** Implements `docker-archive` write-side `ImageDestination` wrapper (`archiveImageDestination`) on top of `tarfile.Destination`, including writer ownership and commit behavior.
- **Important symbols/config:**
  - `archiveImageDestination` embeds `*tarfile.Destination`, keeps `ref`, `writer`, `closeWriter`.
  - `newImageDestination(...)` rejects `sourceIndex` on destination refs, reuses `ref.writer` when provided or creates `NewWriter(sys, ref.path)`.
  - Applies `sys.DockerArchiveAdditionalTags` via `tarDest.AddRepoTags(...)`.
  - `CommitWithOptions(...)` calls `writer.imageCommitted()` and eagerly closes writer for single-image destinations.
- **Dependencies:** `docker/internal/tarfile`, `internal/private` (`CommitOptions`, destination interface), `types.SystemContext`.
- **Integration role:** Bridge between transport-level reference (`archiveReference`) and tar archive write machinery; ensures finalization happens at commit time when this destination owns the writer.
- **Risks/edge cases:**
  - Non-transactional semantics explicitly documented; partial data may become visible or persist after failure.
  - Closing in `CommitWithOptions` changes normal close flow; callers relying on deferred `Close` need to tolerate already-closed writer.
- **Study notes:** Commit behavior is intentionally biased toward surfacing write/finalization errors earlier than deferred close.

## `reader.go` — shared archive reader and reference enumeration
- **Purpose:** Provides a reusable `Reader` for one docker archive file, avoiding repeated decompress/copy overhead and enabling listing/tag resolution.
- **Important symbols/config:**
  - `Reader{path, archive *tarfile.Reader}`.
  - `NewReader(...)` uses `tarfile.NewReaderFromFile`.
  - `NewReaderForReference(...)` converts standalone `archiveReference` into a reader-bound reference for the same image.
  - `List()` groups references by manifest item, emitting tag-based refs or fallback `@index` refs when untagged.
  - `ManifestTagsForReference(...)` maps a ref to matching manifest tags, using `ChooseManifestItem`.
- **Dependencies:** `tarfile.Reader` manifest model, `docker/reference` parsing (`ParseNormalizedNamed`, `NamedTagged`), `transports.ImageName`, `types.ImageReference`.
- **Integration role:** Read-side utility layer for clients that need to inspect archive contents before selecting specific images.
- **Risks/edge cases:**
  - Hard errors on invalid manifest tags.
  - References returned by `List()` are only valid while `Reader` remains open.
  - Internal-type assertions (`archiveReference`) enforce transport coupling; misuse yields internal errors.
- **Study notes:** `List()` preserves manifest grouping semantics, useful when multiple tags point to one manifest entry.

## `src.go` — archive image source construction
- **Purpose:** Implements `docker-archive` read-side `ImageSource` wrapper (`archiveImageSource`) over `tarfile.Source`.
- **Important symbols/config:**
  - `archiveImageSource` embeds `*tarfile.Source` and stores original `ref`.
  - `newImageSource(...)` reuses `ref.archiveReader` when available; otherwise opens archive file and owns close lifecycle.
  - `Reference()` returns user-specified reference intent.
- **Dependencies:** `tarfile.NewReaderFromFile`, `tarfile.NewSource`, `internal/private` source interface, `types`.
- **Integration role:** Core transport hook for `archiveReference.NewImageSource`, feeding image-copy/inspect pipelines.
- **Risks/edge cases:**
  - Lifecycle correctness depends on `closeArchive` flag (owned vs shared reader).
  - Behavior differs for reader-bound refs vs standalone refs; misuse can cause premature close in higher layers.
- **Study notes:** Minimal wrapper by design; most behavior is delegated to `tarfile.Source`.

## `transport.go` — docker-archive transport and reference semantics
- **Purpose:** Defines and registers `docker-archive` transport, reference parsing/validation, policy-scope behavior, and factory methods for source/destination/image.
- **Important symbols/config:**
  - `Transport` (`archiveTransport`) registered in `init()`.
  - `archiveReference` fields: `path`, optional `ref` (`NamedTagged`), optional `sourceIndex`, optional bound `archiveReader`/`writer`.
  - `ParseReference(...)` grammar: `<path>[:<tag-or-name>|:@<index>]`; forbids digest-only refs and negative indices.
  - `newReference(...)` guards: no `:` in path, cannot set both tag and index.
  - Policy methods: `PolicyConfigurationIdentity()` returns `""`; namespaces empty.
  - `DeleteImage(...)` intentionally unsupported.
- **Dependencies:** `docker/reference`, `docker/internal/tarfile`, `internal/image` (`FromReference`), `transports`, `types`.
- **Integration role:** Central contract point between generic image APIs and archive-specific source/destination reader/writer logic.
- **Risks/edge cases:**
  - Colon disallowed in path (notable portability concern where paths may include `:`).
  - Policy scoping intentionally coarse (default scope only), limiting granular trust policy targeting.
  - Index/tag ambiguity is strictly prevented.
- **Study notes:** `StringWithinTransport()` is parse-roundtrip focused, not UI-safe labeling.

## `writer.go` — managed archive writer and cleanup semantics
- **Purpose:** Manages incremental write of one docker archive and creation of destination references tied to that writer.
- **Important symbols/config:**
  - `Writer{path, regularFile, archive *tarfile.Writer, writer io.Closer, mutex, hadCommit}`.
  - `NewWriter(...)`: opens with `os.O_WRONLY|os.O_CREATE`, allows pipe or regular file, rejects non-empty regular files.
  - `imageCommitted()` marks successful image commit.
  - `Close()` closes tar and file; if regular file and no commit, removes output file.
  - `NewReference(...)` creates writer-bound archive reference.
- **Dependencies:** `os` file APIs, `tarfile.NewWriter`, `docker/reference.NamedTagged`, `types.ImageReference`.
- **Integration role:** Shared state object for multi-image archive output or externally managed destination flows.
- **Risks/edge cases:**
  - Existing file protection is intentionally racy (comment acknowledges concurrency limitations).
  - Cleanup deletes empty pre-existing file corner case.
  - No append/modify support for existing archives.
- **Study notes:** `hadCommit` + delete-on-failure is a retry ergonomics choice to avoid manual cleanup after failed writes.

