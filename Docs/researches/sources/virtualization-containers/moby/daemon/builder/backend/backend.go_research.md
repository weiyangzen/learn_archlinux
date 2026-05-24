# Research: sources/virtualization-containers/moby/daemon/builder/backend/backend.go

Source group: `group-032390-eebf6d3b2871`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/builder/backend/backend.go`

### Purpose
Implements Docker daemon build backend orchestration: chooses classic builder vs BuildKit, applies post-build actions (squash/tag/output), exposes cache prune/cancel, and wires BuildKit gRPC registration.

### Important symbols / configuration
- `type ImageComponent`: abstraction for image mutation operations used post-build.
  - `SquashImage(from, to string) (string, error)`
  - `TagImage(ctx, image.ID, reference.Named) error`
- `type Builder`: abstraction for classic build path (`Build`).
- `type Backend`: composed service with:
  - `builder` (classic),
  - `imageComponent`,
  - `buildkit` (`*builder-next.Builder`),
  - `eventsService` for daemon events.
- `Build(ctx, config)`:
  - Selects engine via `config.Options.Version == build.BuilderBuildKit`.
  - Normalizes tags via `sanitizeRepoAndTags`.
  - Runs either `b.buildkit.Build` or `b.builder.Build`.
  - Optional squash via `options.Squash` + `squashBuild`.
  - Emits aux payload `moby.image.id` if squash changed ID and aux formatter exists.
  - Classic-only success line + tagging (`!useBuildKit`).
- `PruneCache`: BuildKit-only cache prune; logs `events.ActionPrune` with reclaimed bytes.
- `Cancel`: BuildKit-only cancel by build ID.
- `RegisterGRPC`: no-op unless `buildkit != nil`.

### Dependencies
- API/event/build types: `api/types/build`, `api/types/events`
- Build interfaces/results: `daemon/builder`, `daemon/server/buildbackend`
- BuildKit daemon internals: `daemon/internal/builder-next`
- Image/string helpers: `daemon/internal/image`, `daemon/internal/stringid`
- Reference parsing/tagging ecosystem via sibling file functions.
- gRPC server registration.

### Integration role
Acts as the API-facing coordination layer between request config and underlying builders. It centralizes behavior differences between legacy builder and BuildKit, and ensures daemon-visible side effects (stdout messages, tags, prune events) are applied consistently.

### Risks / edge cases
- `PruneCache`/`Cancel` assume usable `b.buildkit`; nil would panic if called without BuildKit wiring.
- Tagging happens only on non-BuildKit path here; BuildKit tagging behavior must be handled elsewhere to avoid mismatch.
- Squash rewrites `imageID`; callers must rely on returned ID/aux event rather than pre-squash IDs.
- `Build` can return `("", nil)` when `buildResult == nil`, which callers must interpret correctly.

### Study notes
- Trace where `Backend` is instantiated to confirm `buildkit`/`eventsService` non-nil guarantees per API route.
- Compare BuildKit path output/tag semantics with classic path to understand UX differences.
- Follow `buildbackend.BuildConfig.ProgressWriter` usage for client-facing progress contracts.

---

## `sources/virtualization-containers/moby/daemon/builder/backend/tag.go`

### Purpose
Provides helper logic for image tagging after build and sanitization of user-provided `-t/--tag` values.

### Important symbols / configuration
- `tagImages(ctx, ic, stdout, imageID, repoAndTags)`:
  - Iterates normalized refs, applies `TagImage`, prints `Successfully tagged <name>`.
- `sanitizeRepoAndTags(names []string)`:
  - Ignores empty entries.
  - Parses/normalizes via `reference.ParseNormalizedNamed`.
  - Rejects digested refs (`build tag cannot contain a digest`).
  - Applies default tag via `reference.TagNameOnly`.
  - Deduplicates by normalized `ref.String()`.

### Dependencies
- `github.com/distribution/reference` for canonical name parsing/normalization.
- Backend-local `ImageComponent` for actual tag operation.
- `daemon/internal/image` for typed image IDs.
- `pkg/errors` for explicit validation error.

### Integration role
Serves as validation and post-build tagging utility called by `Backend.Build`. It ensures consistent, canonical tag handling before any build execution and enforces policy (no digest tags for build tagging).

### Risks / edge cases
- Deduplication is string-based after normalization; behavior depends on `reference` canonicalization rules.
- Immediate fail on first invalid tag or tag operation; no partial-error aggregation/reporting.
- Empty tag list is valid and results in no tagging (silent no-op).

### Study notes
- Verify CLI/API expectations around duplicate tags and digest rejection match this strict validation behavior.
- Check whether BuildKit code path invokes equivalent tag normalization elsewhere to keep parity.

