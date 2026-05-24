# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/builder/resolvecache.go

Source group: `group-033577-246e70d43b41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/builder/build.go`

**Purpose**
- Main Dockerfile frontend entrypoint (`Build`) for BuildKit gateway client.
- Handles capability gating, Dockerfile syntax forwarding, subrequests (`outline`, `targets`, `lint`, `convertllb`), normal multi-platform solve flow, and optional SBOM attestation generation.

**Important symbols / configuration**
- `keySyntaxArg = "build-arg:BUILDKIT_SYNTAX"`: build arg override for syntax frontend forwarding.
- `Build(ctx, c)`: orchestration function.
- `forwardGateway(...)`: re-dispatches build to `gateway.v0` with `cmdline`/`source`, and passes frontend inputs when capability is supported.
- `warnOpts(...)`: converts parser ranges into `client.WarnOpts` with level/detail/url.
- `wrapSource(...)`: attaches source map + ranges to errors (`errdefs.WithSource`) for location-aware diagnostics.
- Uses `validateCaps(opts["frontend.caps"])` from `caps.go` to decide whether to fail locally or allow forwarding.

**Dependencies**
- BuildKit frontend stack: `dockerui`, `dockerfile2llb`, `frontend/gateway/client`, `solver/result`, `errdefs`.
- Parser/lint tooling: `parser`, `linter`, subrequest packages.
- Platform and OCI types: `containerd/platforms`, `ocispecs`.
- SBOM path: `frontend/attestations/sbom`, `sourceresolver`, `llb`.

**Integration role**
- This is the glue between Dockerfile source ingestion and lower-level BuildKit solve APIs.
- Bridges three modes:
  1. Syntax-forwarded external frontend.
  2. Lightweight subrequest responses without full build.
  3. Full image build per platform with optional post-build SBOM attestations.

**Risks / edge cases**
- Capability handling is strict unless `+forward` path is enabled upstream.
- Syntax-forwarding errors are wrapped differently depending on whether source metadata exists.
- SBOM flow depends on per-platform `scanTargets` bookkeeping; missing IDs fail build finalization.
- Warnings are emitted only for first platform (`idx != 0` disables `Warn`) to reduce duplicates; may hide per-platform-specific lint nuance.

**Study notes**
- Good file to trace BuildKit frontend lifecycle end-to-end.
- Pay attention to how deferred `parser.LocationError` wrapping enriches final errors.
- `withResolveCache` wrapper is injected immediately (`c = &withResolveCache{Client: c}`), affecting all image config resolution downstream.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/builder/caps.go`

**Purpose**
- Validates requested frontend capabilities from `frontend.caps` option and decides whether unsupported capabilities should hard-fail or be tolerated for forwarding.

**Important symbols / configuration**
- `enabledCaps`: allowlist of recognized capability keys:
  - `moby.buildkit.frontend.inputs`
  - `moby.buildkit.frontend.subrequests`
  - `moby.buildkit.frontend.contexts`
  - `moby.buildkit.frontend.gitquerystring`
- `validateCaps(req string) (forward bool, err error)`:
  - Splits comma-separated caps.
  - For unknown caps, creates `Unimplemented` gRPC-coded unsupported-cap error.
  - If cap string includes `+forward`, sets `forward=true` and continues; otherwise returns immediate failure.

**Dependencies**
- `errdefs` for unsupported-cap construction.
- `grpcerrors`, `stack`, `codes` for transport/status wrapping.
- `strings` parsing utilities.

**Integration role**
- Called early in `Build` to control compatibility behavior:
  - Unknown caps without forwarding hint stop local processing.
  - Unknown caps with forwarding hint allow gateway handoff to potentially newer frontend.

**Risks / edge cases**
- Semantics rely on caller interpreting `(forward, err)` correctly; misuse can either over-reject or silently forward.
- Unknown capability strings are parsed with `SplitN(c, "+", 2)`, so capability suffix conventions matter.

**Study notes**
- This file encodes forward-compatibility policy between frontend versions.
- Useful for understanding how BuildKit handles new cap rollout without breaking older builders.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerfile/builder/resolvecache.go`

**Purpose**
- Adds in-process caching + deduplication for `ResolveImageConfig` calls on the gateway client.

**Important symbols / configuration**
- `withResolveCache` embeds `client.Client` and adds `flightcontrol.CachedGroup[*resolveResult]`.
- `ResolveImageConfig(...)` override:
  - Enables `CacheError` (errors also cached).
  - Hashes `sourceresolver.Opt` (`hashstructure`), builds key as `ref,optHash`.
  - Uses `g.Do(...)` to coalesce concurrent identical lookups.
- `resolveResult` stores resolved ref, digest, and config blob.

**Dependencies**
- `flightcontrol.CachedGroup` for single-flight style memoization.
- `hashstructure/v2` for deterministic option hashing.
- `sourceresolver.Opt` and OCI digest types.

**Integration role**
- Activated by `Build` via wrapper substitution (`c = &withResolveCache{Client: c}`).
- Reduces repeated registry/config resolve calls during Dockerfile conversion/build, especially multi-stage or multi-platform flows.

**Risks / edge cases**
- `CacheError = true` means transient failures may be reused for same key during cache lifetime.
- Cache key quality depends on `hashstructure` coverage of `sourceresolver.Opt`; any non-hash-represented behavior could cause false sharing/misses.

**Study notes**
- Small but high-leverage performance/stability component.
- Good example of adding cross-cutting optimization without changing upstream call sites.

