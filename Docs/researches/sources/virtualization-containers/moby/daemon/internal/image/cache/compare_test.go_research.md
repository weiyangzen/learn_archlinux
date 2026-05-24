# Research: sources/virtualization-containers/moby/daemon/internal/image/cache/compare_test.go

Source group: `group-032457-9bf88116d03e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/internal/image/cache/cache.go`

**Purpose**
Implements Docker/Moby build cache lookup for image layers, combining:
- local parent/child cache lookup (`LocalImageCache`)
- `--cache-from` source image history matching (`ImageCache`)

**Important symbols / config**
- `ImageCacheStore` interface: abstraction over image metadata graph (`Get`, `GetByRef`, `SetParent`, `GetParent`, `Create`, `IsBuiltLocally`, `Children`).
- `New(...)`: constructs either local-only cache or source-backed cache from `cacheFrom` refs.
- `LocalImageCache.GetCache(...)`: finds a matching locally built child image by config+platform.
- `ImageCache.GetCache(...)`: tries local cache first, then history-based restore from source images.
- `restoreCachedImage(...)`: materializes an intermediate cached image by stitching parent history/rootfs with next target step.
- `isValidParent`, `isValidConfig`: core matching predicates.
- `getLocalCachedImage(...)`: selects newest matching locally built child image.

**Dependencies**
- Internal Moby packages: `daemon/builder`, `internal/image`, `internal/layer`.
- Container/image types: `api/types/container`, OCI `Platform`.
- Logging/errors: `containerd/log`, `pkg/errors`.

**Integration role**
Sits on the build path implementing `builder.ImageCache`; it bridges stored image graph metadata with build-step cache hits, and can synthesize missing intermediate cache images when `cache-from` only has later history entries.

**Risks / edge cases**
- `isParent` recursion has no explicit visited-set/terminal guard; relies on store behavior to avoid cycles/non-terminating chains.
- `getLayerForHistoryIndex` indexes `RootFS.DiffIDs[layerIndex]` without bounds check (`// validate?` comment already hints this).
- `isValidConfig` compares `strings.Join(cfg.Cmd, " ")` to `History.CreatedBy`, which is lossy and format-sensitive.
- `cache-from` lookup failures are mostly downgraded to warnings (except context cancellation/deadline), so cache behavior can silently degrade.
- Platform filtering drops legacy images with empty platform fields; may reduce hits for old local images by design.

**Study notes**
- Read this together with builder flow to see when `parentID`/`cfg` are derived.
- Track how `SetParent` is used to persist inferred lineage from restored cache steps.
- Verify store implementation guarantees for `GetParent("")` and cycle safety.

---

## `sources/virtualization-containers/moby/daemon/internal/image/cache/compare.go`

**Purpose**
Defines cache-equivalence checks:
- `comparePlatform`: platform compatibility (special Windows OSVersion handling).
- `compare`: deep-ish equality for `container.Config` fields relevant to cache keys.

**Important symbols / config**
- `comparePlatform(builderPlatform, imagePlatform)`: uses `platforms.Only(...).Match(...)`; for Windows, normalizes version comparison to major/minor compatibility intent.
- `compare(a, b *container.Config)`: ignores container-instance-specific fields (`Image`, `Hostname`, `Domainname`, `MacAddress` comment) and compares arrays/maps/scalars plus healthcheck internals.

**Dependencies**
- `github.com/containerd/platforms` matcher semantics.
- Moby `container.Config` type.
- OCI platform type.

**Integration role**
Used by local cache selection (`getLocalCachedImage`) to decide whether an existing image config is cache-equivalent to the requested build step.

**Risks / edge cases**
- Strict order-sensitive comparisons for slices (`Env`, `Cmd`, etc.); semantically equivalent but reordered values miss cache.
- Nil configs always return false (including `nil,nil`), intentionally conservative.
- Windows OSVersion logic is subtle and easy to regress; behavior partly delegated to containerd matcher.

**Study notes**
- If cache misses appear surprising, inspect config ordering and healthcheck equality first.
- Cross-check with Dockerfile instruction normalization upstream (how `Cmd`/`CreatedBy` are produced).

---

## `sources/virtualization-containers/moby/daemon/internal/image/cache/compare_test.go`

**Purpose**
Unit tests for config and platform comparison behavior.

**Important symbols / coverage**
- `TestCompare`: table-like map cases for equal vs different `container.Config` combinations across env/cmd/labels/ports/entrypoint/volumes/booleans/user, etc.
- `TestPlatformCompare`: architecture/variant/windows OSVersion compatibility cases, including regression coverage for issue `#47307`.

**Dependencies**
- `gotest.tools/v3/assert` and `cmp`.
- `runtime.GOOS` gating.
- Moby network `PortSet` helpers.

**Integration role**
Documents intended cache-key semantics and protects against accidental behavior drift in comparison functions.

**Risks / gaps**
- Windows OSVersion test cases are skipped on non-Windows hosts (`runtime.GOOS != "windows"`), so many CI environments won’t exercise that path.
- Map iteration for `sameConfigs`/`differentConfigs` is unordered but acceptable here since each pair is independent.

**Study notes**
- Treat tests as semantic spec for what fields are cache-relevant.
- For platform issues, reproduce on Windows to validate non-skipped OSVersion behavior.

