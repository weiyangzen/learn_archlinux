# Research: sources/virtualization-containers/moby/internal/testutil/fixtures/plugin/plugin.go

Source group: `group-032772-a61e15d9b4d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/internal/testutil/fixtures/plugin/plugin.go`

### Purpose
Test fixture utility for building minimal Docker/Moby plugin bundles and either:
- creating them in a daemon via client API (`Create`), or
- creating + pushing to a registry without dockerd (`CreateInRegistry`).

It supports test-time customization through options (`CreateOpt`) and is aimed at integration/swarm plugin distribution scenarios.

### Important symbols and configuration
- `type CreateOpt func(*Config)`: option hook to mutate plugin build behavior.
- `type Config`: wraps `*plugintypes.Config` plus:
  - `binPath` (custom plugin binary path),
  - `RegistryConfig` (`registrypkg.ServiceOptions` for registry behavior).
- `WithInsecureRegistry(url)`: appends insecure registry entries.
- `WithBinary(bin)`: injects a prebuilt static plugin binary.
- `CreateClient` interface: minimal dependency for daemon-side creation (`PluginCreate`).
- `Create(...)`: temp-dir bundle creation + `PluginCreate` call with 30s timeout.
- `CreateInRegistry(...)`: local manager-based create/push path (no dockerd), with:
  - `registrypkg.NewService(cfg.RegistryConfig)`,
  - `plugin.NewManager(...)`,
  - `manager.CreateFromContext(...)`,
  - `manager.Push(...)`.
- `makePluginBundle(...)`: assembles plugin filesystem:
  - default plugin config (`basic.sock`, capability `docker/dummy/1.0`, entrypoint `/basic`),
  - writes `config.json`,
  - prepares mount destination paths based on mount source file/dir shape,
  - copies binary into `rootfs`,
  - tars directory (`compression.None`).
- `ensureBasicPluginBin()`: resolves `docker-basic-plugin` from `PATH`, else builds it with `go build` using `CGO_ENABLED=0`, `GO111MODULE=off`, outputting to `$GOPATH/bin`.

### Dependencies
- Moby internal APIs/types:
  - plugin config/types: `api/types/plugin`,
  - registry/auth types: `api/types/registry`,
  - plugin manager/store: `daemon/pkg/plugin`,
  - registry service: `daemon/pkg/registry`,
  - backend create config: `daemon/server/backend`.
- Client API: `github.com/moby/moby/client`.
- Archive tooling: `github.com/moby/go-archive`.
- Error wrapping: `github.com/pkg/errors`.
- Stdlib: context, os/fs, exec, json, io, filepath, time.

### Integration role
- Reusable fixture layer for integration tests that need deterministic plugin artifacts.
- Abstracts away bundle layout details and manager setup boilerplate.
- Enables two test paths:
  - daemon API-driven plugin creation,
  - registry-first distribution flow for multi-node/swarm-style testing.

### Risks and caveats
- `ensureBasicPluginBin` assumes classic GOPATH mode (`GO111MODULE=off`) and valid `$GOPATH`; brittle in module-only environments.
- Static build requirement is documented but not enforced beyond `CGO_ENABLED=0`.
- `CreateInRegistry` uses hardcoded `ExecRoot="/run/docker"` and no-op executor/event logger just to satisfy manager init; may be environment-sensitive.
- Mount path preparation trusts config mounts and may create files/dirs inside rootfs based on source stat behavior.
- Fixed 30s context deadlines can flake in slow CI or remote registries.
- If `auth` is nil, empty auth config is used; private registry pushes may fail unless caller provides credentials.

### Study notes
- Good reference for minimal valid plugin bundle shape (`config.json` + `rootfs` + entrypoint binary).
- Demonstrates internal plugin manager usage independent of daemon runtime.
- Option pattern is split: plugin config mutation and registry transport config mutation share one fixture config wrapper.


