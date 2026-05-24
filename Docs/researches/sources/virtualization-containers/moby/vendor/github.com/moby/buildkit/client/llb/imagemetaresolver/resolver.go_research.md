# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/imagemetaresolver/resolver.go

Source group: `group-033551-59fe48e9b7d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/llb/imagemetaresolver/resolver.go`

### Purpose
Implements an `llb.ImageMetaResolver` that resolves an image reference to:
- image config bytes
- content digest

It is a lightweight client-side resolver used by BuildKit LLB image options, with optional platform selection and in-memory caching.

### Important symbols and configuration
- `WithDefault`: image option helper that injects `Default()` resolver into `llb.ImageInfo`.
- `WithDefaultPlatform(p *ocispecs.Platform)`: option for `New(...)` to set a resolver-wide default platform.
- `New(with ...ImageMetaResolverOpt) llb.ImageMetaResolver`:
  - creates Docker resolver (`docker.NewResolver`)
  - sets `User-Agent` via `version.UserAgent()`
  - initializes content buffer + cache + locker
- `Default()`: singleton resolver guarded by `sync.Once`.
- `ResolveImageConfig(...)`:
  - starts tracing span (`"resolving "+ref`)
  - per-`ref` lock via `locker.Locker`
  - chooses platform from resolver default, overridable by `opt.ImageOpt.Platform`
  - cache lookup (`imr.cache[key]`)
  - fallback to `imageutil.Config(...)` for remote resolution
  - stores result in cache and returns `(ref, digest, config)`
- `key(ref, platform)`: cache key from ref + formatted platform string.

### Dependencies
- Container/image resolution stack:
  - `containerd/remotes`, `containerd/remotes/docker`
  - `buildkit/util/imageutil`
  - `buildkit/util/contentutil`
- Platform formatting: `github.com/containerd/platforms`
- Tracing: `buildkit/util/tracing`
- Locking: `github.com/moby/locker`
- OCI types + digest:
  - `opencontainers/image-spec/specs-go/v1`
  - `opencontainers/go-digest`

### Integration role
- Bridges LLB image source resolution with remote registry metadata lookups.
- Enables callers to set resolver globally (`WithDefault`) or per-construction (`New` + options).
- Provides caching to reduce repeated remote config fetches during graph construction.

### Risks / caveats
- `cache map[string]resolveResult` is shared mutable state; only per-`ref` locking is used. Different refs can write to the map concurrently, which is unsafe for Go maps (potential data race/panic).
- Cache is unbounded and never invalidated (memory growth, stale data for mutable tags like `:latest`).
- `key()` concatenates `ref` + platform string without delimiter; low-probability key collisions are possible.
- Returned `resolvedRef` is the original `ref`, not a canonicalized digest reference.

### Study notes
- This resolver is intentionally small but sits on a hot integration path; concurrency correctness is critical.
- `Default()` singleton means cache and race behavior affect all default users process-wide.
- Good follow-up files: `sourceresolver` call sites and `imageutil.Config` implementation to understand network/auth behavior and digest/config resolution semantics.

