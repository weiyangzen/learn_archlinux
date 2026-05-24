# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/local/identifier.go

Source group: `group-033636-c2e316497e11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/local/identifier.go`

**Purpose**
- Defines `LocalIdentifier`, the source descriptor for BuildKit local-context inputs.
- Provides minimal constructor/scheme wiring and provenance capture metadata.

**Important symbols / configuration**
- `type LocalIdentifier`: carries local source parameters such as `Name`, `SessionID`, include/exclude/follow filters, diff mode (`fsutil.DiffType`), and metadata-transfer flags.
- `NewLocalIdentifier(str string)`: initializes with `Name`.
- `Scheme()`: returns `srctypes.LocalScheme` to bind this identifier to local source handling.
- `Capture(...)`: records provenance as `provenancetypes.LocalSource{Name: id.Name}`.
- Compile-time interface check: `var _ source.Identifier = (*LocalIdentifier)(nil)`.

**Dependencies**
- BuildKit provenance packages (`provenance`, `provenance/types`).
- BuildKit source abstractions (`source`, `source/types`).
- `github.com/tonistiigi/fsutil` for diff type enum.

**Integration role**
- Acts as the typed handoff object produced during source resolution and consumed by local source runtime logic (`source.go`).

**Risks**
- Provenance capture only stores `Name`; other selector/config fields are not represented here.
- Constructor currently performs no validation.

**Study notes**
- This file is intentionally small: identifier shape + interface conformance + provenance hook.


## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/local/source.go`

**Purpose**
- Implements BuildKit local source backend: parse attrs into `LocalIdentifier`, resolve session caller, sync local files into cache snapshot, and return immutable refs.

**Important symbols / configuration**
- `type Opt` / `NewSource`: injects `cache.Accessor`.
- `localSource.Schemes()`: supports only `srctypes.LocalScheme`.
- `Identifier(...)`: parses `attrs` keys:
  - `pb.AttrLocalSessionID` (supports `prefix:session` split behavior),
  - include/exclude/follow JSON arrays,
  - `pb.AttrSharedKeyHint`,
  - `pb.AttrLocalDiffer` (`DiffMetadata` default, `DiffNone` supported),
  - metadata transfer bool + metadata exception patterns.
- `Resolve(...)`: type-checks identifier and returns `localSourceHandler`.
- `CacheKey(...)`: key material includes resolved session ID + filter/config fields; digest via `cachedigest.TypeJSON`.
- `Snapshot(...)`: session selection logic with fallback:
  - explicit session lookup with 5s timeout,
  - fallback to any session if unavailable/invalid.
- `snapshot(...)`: core sync pipeline:
  - reusable mutable ref lookup by shared key (`searchSharedKey`),
  - mount mutable ref,
  - `filesync.FSSync` with include/exclude/follow, differ, metadata options,
  - optional metadata exception matcher (`patternmatcher`),
  - optional UID/GID remap using `IdentityMapping`,
  - contenthash cache context persistence,
  - shared-key metadata index update,
  - commit mutable to immutable snapshot.
- Progress plumbing: `newProgressHandler` throttles updates to 100ms.
- Shared-key metadata constants + wrapper: `keySharedKey`, `searchSharedKey`, `cacheRefMetadata`.

**Dependencies**
- BuildKit core: cache/contenthash/session/filesync/snapshot/solver/source/progress/logging.
- Pattern/filter and FS utilities: `patternmatcher`, `fsutil`, `fstypes`.
- Rate limiting: `golang.org/x/time/rate`.
- Error wrapping: `github.com/pkg/errors`.
- User identity mapping: `github.com/moby/sys/user`.

**Integration role**
- This is the operational implementation behind local build contexts (e.g., context transfer from client to solver), bridging session file transfer and BuildKit cache/snapshot lifecycle.

**Risks**
- Session ambiguity fallback (`snapshotWithAnySession`) may select a different available session than originally intended.
- Shared-key reuse depends on `caller.SharedKey()` plus hints; TODO notes indicate this is not ideal source-specific identity.
- Metadata-only path relies on pattern matching correctness; misconfigured exceptions can silently omit needed file content updates.
- UID/GID remap filter drops entries when mapping fails (`return false`), which may hide files if mapping setup is wrong.
- Error path cleanup is defensive but asynchronous release could complicate debugging of transient cache state.

**Study notes**
- Key behavior to understand: cache reuse strategy is metadata-index based, not just full content digest.
- Local source correctness is split across transfer (`filesync`) and post-transfer contenthash context updates; both matter for cache hits.

