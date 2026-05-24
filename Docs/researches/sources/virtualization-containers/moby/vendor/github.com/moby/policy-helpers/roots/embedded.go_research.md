# Research: sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/embedded.go

Source group: `group-033758-dbee78a07ca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/embedded.go`

**Purpose**
- Embeds static TUF root bootstrap data (`tuf-root` directory) into the binary so trust initialization can happen without external files.

**Important symbols / configuration**
- `//go:embed tuf-root`
- `var EmbeddedTUF embed.FS`
- The embedded FS is later consumed by `roots.go` for initial cache seeding and root bytes loading.

**Dependencies**
- Standard library `embed` only.

**Integration role**
- Provides the immutable bootstrap trust material used by `TrustProvider` when no cached `root.json` exists.
- Supports offline/airgapped startup by guaranteeing a packaged root source.

**Risks**
- If embedded `tuf-root` content is stale or incorrect, initialization and verification chain can fail.
- Build/package process must include `tuf-root` path exactly; rename/layout drift breaks embedding.

**Study notes**
- This file is intentionally minimal; behavior lives in consumers (`copyEmbeddedRoot`, `tufClientOpts` in `roots.go`).


## `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/roots/roots.go`

**Purpose**
- Implements a Sigstore/TUF-backed trust root provider with:
  - local cache bootstrap,
  - serialized cache access via file lock,
  - background refresh,
  - optional offline fallback using cached metadata/root chain.

**Important symbols / configuration**
- `SigstoreRootsConfig`
  - `CachePath` (required)
  - `UpdateInterval` (periodic refresh interval; `>0` enables ticker goroutine)
  - `RequireOnline` (controls `ForceCache`)
- `TrustProvider`
  - state: `client`, `fetcher`, `status` guarded by `mu`
- `Status`
  - `Error`, `LastUpdated` for health/reporting
- `NewTrustProvider`
  - creates cache dir, seeds embedded root if missing, initializes TUF client, starts immediate/background update
- `TrustedRoot(ctx)`
  - waits for successful update (with timeout/cancel causes), then fetches `trusted_root.json` and parses to `root.TrustedRoot`
- `airgappedFetcher`
  - online mode: delegates HTTP fetch + caches `*.root.json`
  - offline mode: serves `timestamp.json` and cached roots from local cache only
- `copyEmbeddedRoot`
  - copies `EmbeddedTUF/tuf-root` into cache root safely via `os.Root`.

**Dependencies**
- External:
  - `github.com/sigstore/sigstore-go/pkg/tuf`
  - `github.com/sigstore/sigstore-go/pkg/root`
  - `github.com/theupdateframework/go-tuf/v2/metadata` and `fetcher`
  - `github.com/gofrs/flock` (cross-process lock)
  - `github.com/pkg/errors`
- Stdlib:
  - context, fs/embed/io, path/filepath/url/strings, sync/time, os

**Integration role**
- Acts as the trust-material gateway for higher layers that need Sigstore trusted root data.
- Encapsulates refresh/offline behavior so callers only request `TrustedRoot`.
- Coordinates shared on-disk cache safety across concurrent processes via `.lock`.

**Risks**
- Background goroutines have no stop condition (`TODO` noted), so lifecycle/shutdown leaks are possible.
- `TrustedRoot` may proceed with stale `tp.client` after wait failure path; behavior is intentional but can surface older trust data.
- Offline fetcher supports only specific files (`timestamp.json`, cached `*.root.json`); missing cached metadata causes refresh/init failures.
- `airgappedFetcher.isOnline` is mutable without explicit synchronization; usage depends on current call patterns and could be race-prone if concurrently toggled.
- Locking is coarse (entire provider cache operations), which is safe but may block under heavy multi-process contention.

**Study notes**
- Initialization flow is “online first, then offline retry” at `tuf.New(...)`; this is key to resilience.
- Root chain caching (`roots/<N>.root.json`) is a deliberate design to allow re-verification while disconnected.
- `RequireOnline` inversely sets `ForceCache`; verify expected semantics when integrating with caller policy.
- Status model tracks only latest error/time, not history; observability is intentionally lightweight.

