# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/dockerui/namedcontext.go

Source group: `group-033586-2b9882e5d56c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `attr.go`
- **Purpose**: Central parsers for frontend option strings into typed BuildKit/dockerui config values.
- **Important symbols/config**: `parsePlatforms`, `parseResolveMode`, `parseExtraHosts`, `parseShmSize`, `parseUlimits`, `parseNetMode`, `parseLocalSessionIDs`, `filter`.
- **Dependencies**: `containerd/platforms` for platform parsing/normalization, `llb`/`pb` enums and structs, `go-units` ulimit parser, `go-csvvalue` for comma-safe parsing, stdlib `net/strconv/strings`.
- **Integration role**: Used heavily by `Client.init()` in `config.go` to interpret `BuildOpts().Opts` map keys into `Client.Config` fields.
- **Risks/edge cases**: strict enum parsing returns hard errors; `parseShmSize` is raw `int64` parse (no unit suffix support); `parseExtraHosts` lowercases hostnames; malformed CSV/kv/IP fails build setup early.
- **Study notes**: `filter` and `parseLocalSessionIDs` are reusable prefix-extraction helpers over option maps; they shape how build-arg/label/local session keyspaces are modeled.

## `build.go`
- **Purpose**: Multi/single-platform build result orchestration and exporter metadata assembly.
- **Important symbols/config**: `BuildResult`, `BuildFunc`, `Client.Build`, `ResultBuilder.Finalize`, `ResultBuilder.EachPlatform`, `makeExportPlatform`, `extendWindowsPlatform`.
- **Dependencies**: gateway `client.Result`, exporter metadata keys from `exptypes`/`commonexptypes`, `errgroup` concurrency, OCI/docker image config structs.
- **Integration role**: Wraps per-platform build callback output into final BuildKit result refs + metadata expected by image exporters; injects epoch/base config/platform map.
- **Risks/edge cases**: loop variable capture uses `i,tp` from range inside goroutines; current Go versions handle per-iteration values, but older assumptions could be risky in backports; platform metadata correctness depends on `img.Platform` and Windows extension logic.
- **Study notes**: `MultiPlatformRequested` controls metadata key shape (`key/<platformID>` vs global key). `Finalize` must be called to emit `ExporterPlatformsKey`.

## `config.go`
- **Purpose**: Main frontend client/config bootstrap from BuildKit gateway opts, plus context and Dockerfile loading helpers.
- **Important symbols/config**: `Config`, `Client`, `SBOM`, option key constants, `validateMinCaps`, `NewClient/init`, `ReadEntrypoint`, `MainContext`, `NamedContext`, `IsNoCache`, `DockerIgnorePatterns`.
- **Dependencies**: BuildKit gateway client APIs (`Solve`, `Warn`, `Inputs`), LLB local/source constructs, attestations parser, docker reference parsing, linter option parser, ignorefile parser, flightcontrol cached group.
- **Integration role**: Converts raw `BuildOpts` into normalized runtime config for downstream Dockerfile conversion/build; provides canonical source/context access paths and warning source mapping.
- **Risks/edge cases**: many user option paths fail-fast on parse errors; deprecated option guards can break legacy callers; dockerignore is cached with mutex and context-dependent load path; `no-cache` semantics distinguish unset vs empty string via `nil` vs empty slice.
- **Study notes**: Supports both new and legacy cache import APIs; build-arg aliases (`BUILDKIT_*`) can override direct keys; local session IDs can remap per-context session routing.

## `context.go`
- **Purpose**: Detect/initialize main build context source (local/git/http/frontend input), derive source metadata (including source date epoch), and provide utility helpers.
- **Important symbols/config**: `buildContext`, `initContext`, `ResolveMainContextSourceDateEpoch`, `archiveMaxTimeFromHTTPArchive`, `sourceOpFromState`, `DetectGitContext`, `DetectHTTPContext`, `isArchive`, `scopeToSubDir`.
- **Dependencies**: LLB state/source APIs, gateway caps/input APIs, git ref parser (`dfgitutil`), source metadata resolver, git object parser, archive decompression/tar readers.
- **Integration role**: Feeds `config.go` context/Dockerfile readers with resolved source state and metadata; bridges frontend opts to concrete LLB source ops.
- **Risks/edge cases**: HTTP context archive detection is heuristic (magic bytes/tar probe); source op extraction expects exactly one source op; recursion/large archive scanning for max mtime can be expensive; capability-dependent behavior (`CapFrontendInputs`).
- **Study notes**: `SOURCE_DATE_EPOCH` build arg influences git mtime handling (`llb.GitMTimeCommit()`); HTTP non-archive path treats fetched file as Dockerfile-like single file context.

## `namedcontext.go`
- **Purpose**: Resolve additional named contexts (`context:<name>`) from multiple backends and expose as LLB states plus optional image metadata.
- **Important symbols/config**: `NamedContext`, `Load/load`, `maxContextRecursion`, source types (`docker-image`, `git`, `http(s)`, `oci-layout`, `local`, `input`), `asyncLocalOutput`.
- **Dependencies**: image/reference parsers, gateway image-config resolver, source resolver opts, OCI/image metadata structs, ignorefile parser, LLB local/image/http/git/oci primitives.
- **Integration role**: Enables Dockerfile `--build-context`-style external contexts, including platform-aware resolution and digest capture.
- **Risks/edge cases**: recursive re-resolution path for non-image updates capped at 10; malformed `type:value` context spec fails; local context dockerignore parsing can fail and stop resolution; shared-key/session handling affects cache/share behavior.
- **Study notes**: `asyncLocalOutput` delays expensive/local option evaluation until graph materialization; `input-metadata:` can attach image config back onto frontend input state.

## `requests.go`
- **Purpose**: Subrequest dispatcher for non-build actions (describe, outline, targets, lint, convert-llb).
- **Important symbols/config**: `RequestHandler`, `HandleSubrequest`, `describe`, `keyRequestID`.
- **Dependencies**: BuildKit `subrequests` packages (`outline`, `targets`, `lint`, `convertllb`), gateway `client.Result`, `errdefs` unsupported-subrequest error.
- **Integration role**: Early request routing layer so a frontend can respond to tooling/introspection commands without running full build flow.
- **Risks/edge cases**: only explicitly wired handlers are advertised/served; if `AllowOther` is false, unknown IDs return typed unsupported error.
- **Study notes**: `describe` dynamically includes only supported handlers in its output and returns both JSON and text forms in result metadata.

