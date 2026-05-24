# Research: sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/config/config.go

Source group: `group-034030-51c392170422`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/config/config.go`

**Purpose**
Defines `UpdaterConfig` for go-tuf updater behavior: TUF verification limits, local cache paths, remote metadata/targets URLs, and fetcher/network retry customization. It centralizes safe defaults and exposes mutators for default HTTP fetch behavior.

**Important symbols / configuration**
- `type UpdaterConfig`
  - TUF bounds: `MaxRootRotations`, `MaxDelegations`, `RootMaxLength`, `TimestampMaxLength`, `SnapshotMaxLength`, `TargetsMaxLength`.
  - Runtime wiring: `Fetcher`, `LocalTrustedRoot`, `LocalMetadataDir`, `LocalTargetsDir`, `RemoteMetadataURL`, `RemoteTargetsURL`.
  - Behavior toggles: `DisableLocalCache`, `PrefixTargetsWithHash`, `UnsafeLocalMode`.
- `New(remoteURL, rootBytes)`
  - Builds defaults, including `RemoteTargetsURL = <remoteURL>/targets` via `url.JoinPath`.
  - Initializes `Fetcher` with `fetcher.NewDefaultFetcher()`.
  - Sets secure/operational defaults (cache enabled, hash-prefixed targets enabled, unsafe local mode off).
- `EnsurePathsExist()`
  - Creates `LocalMetadataDir` and `LocalTargetsDir` with `0700` unless cache is disabled.
- Default fetcher-only mutators (all type-assert `cfg.Fetcher.(*fetcher.DefaultFetcher)`):
  - `SetDefaultFetcherHTTPClient(*http.Client)`
  - `SetDefaultFetcherTransport(http.RoundTripper)`
  - `SetDefaultFetcherRetry(time.Duration, uint)`
  - `SetRetryOptions(...backoff.RetryOption)`

**Dependencies**
- Stdlib: `fmt`, `net/http`, `net/url`, `os`, `time`.
- External:
  - `github.com/theupdateframework/go-tuf/v2/metadata/fetcher`
  - `github.com/cenkalti/backoff/v5`

**Integration role**
This is the updater’s configuration boundary between caller code and TUF internals:
- Caller provides trusted root bytes and remote base URL.
- Updater consumes this config for verification limits, metadata/target retrieval, and local cache policy.
- Networking behavior is pluggable but helper setters assume the built-in default fetcher implementation.

**Risks / edge cases**
- If `Fetcher` is replaced with a non-default implementation, all `SetDefaultFetcher*`/`SetRetryOptions` methods fail with type error.
- `UnsafeLocalMode` can cause refresh failures if on-disk metadata is incomplete (explicitly documented).
- `EnsurePathsExist` depends on `LocalMetadataDir`/`LocalTargetsDir` being valid non-empty paths when cache is enabled.
- Size/rotation/delegation limits are security-critical; unsafe overrides may weaken resilience or break large repos.

**Study notes**
- The file enforces “secure defaults + explicit opt-out” (0700 cache dirs, hash-prefixed targets, local cache on).
- Retry APIs exist in two styles: simple fixed retry (`SetDefaultFetcherRetry`) and advanced backoff options (`SetRetryOptions`).
- Useful follow-up for full behavior: inspect `fetcher.DefaultFetcher` and updater refresh flow consuming these limits/toggles.

