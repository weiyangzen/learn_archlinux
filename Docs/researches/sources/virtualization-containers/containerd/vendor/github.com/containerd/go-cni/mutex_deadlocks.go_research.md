# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/mutex_deadlocks.go

Source group: `group-028764-3d96491fbf23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/.gitignore`
- Purpose: excludes local build/test artifacts from VCS.
- Important config: ignores `/bin/`, `coverage.txt`, `profile.out`.
- Dependencies: none (Git behavior only).
- Integration role: keeps vendored subtree clean during local `make`/`go test` runs.
- Risks: if CI or local scripts rely on committed binaries/profiles, they will be silently untracked.
- Study notes: aligns with `Makefile` targets that generate `bin/integration.test` and profiling outputs.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/.golangci.yml`
- Purpose: linter policy for this vendored project.
- Important config: enables `staticcheck`, `gofmt`, `goimports`, `revive`, `vet`, etc.; disables `errcheck`; 2-minute timeout.
- Important exception: suppresses `SA1019` in `opts.go` to keep deprecated CNI config formats supported.
- Dependencies: `golangci-lint` plus configured linters.
- Integration role: defines code-quality envelope for upstream `go-cni` development.
- Risks: disabling `errcheck` can hide unchecked error paths; temporary exclusions may outlive intended window.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/LICENSE`
- Purpose: Apache 2.0 license grant and conditions.
- Important terms: copyright/patent grants, redistribution conditions, NOTICE handling, warranty/liability disclaimers.
- Dependencies: legal/compliance process, not runtime code.
- Integration role: governs reuse/modification/redistribution of this vendored library inside containerd.
- Risks: downstream redistribution must preserve notices and license text; patent-termination clause applies on patent litigation.
- Study notes: check for companion `NOTICE` files in distribution pipelines when packaging.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/Makefile`
- Purpose: developer commands for tests, integration test binary build, cleanup, help.
- Important symbols/config: `TESTFLAGS_PARALLEL ?= 8`, `EXTRA_TESTFLAGS`, verbosity switch `V=1`.
- Dependencies: Go toolchain; integration tests expect root-capable execution path (`-test.root` flag in binary).
- Integration role: standardizes local validation workflow for upstream project.
- Risks: `go test -race ./...` can be slow/flaky in constrained environments; integration binary path assumptions (`bin/`) are fixed.
- Study notes: `integration` target compiles once (`go test -c`) then executes with custom flags.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/README.md`
- Purpose: high-level API overview and usage example for `go-cni`.
- Important symbols: `New`, `Load`, `Setup`, `Remove`, `WithMinNetworkCount`, `WithPluginConfDir`, `WithPluginDir`, `WithLabels`.
- Dependencies: CNI plugin binaries/config directories and Linux netns path.
- Integration role: documents consumer contract for runtimes like containerd/CRI integrations.
- Risks: example assumes valid netns path and plugin availability; teardown in `defer` can fail fatally.
- Study notes: clearly shows lifecycle: initialize -> load configs -> setup -> inspect IP -> teardown.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/cni.go`
- Purpose: core implementation of `CNI` interface and lifecycle/state handling.
- Important symbols/config: `libcni` state (`config`, `cniConfig`, `networkCount`, `networks`), `Load`, `Setup`, `SetupSerially`, `Remove`, `Check`, `Status`, `GetConfig`.
- Dependencies: `containernetworking/cni` (`libcni`, `invoke`, `types/100`, `version`), `sync`, `context`.
- Integration role: central orchestrator between runtime namespace requests and CNI plugin execution.
- Risks: parallel `attachNetworks` returns first error but does not roll back successful attaches; `Remove` uses string matching (`"not found"`, `"no such file or directory"`) which is brittle; lock strategy requires private methods never to lock.
- Study notes: `GetConfig` returns parsed/source view for observability; `Status` calls CNI STATUS per network (applicable for newer CNI versions).

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/deprecated.go`
- Purpose: backward-compatible aliases and deprecated helper.
- Important symbols: `type CNIOpt = Opt`, `type CNIResult = Result`, `GetCNIResultFromResults`.
- Dependencies: `types100.Result`.
- Integration role: preserves older external API names for downstream callers.
- Risks: deprecated surface can keep stale usage patterns alive; eventual removal impacts older integrations.
- Study notes: method just wraps `createResult` under read lock; no new logic.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/errors.go`
- Purpose: canonical error sentinels and helper predicates.
- Important symbols: `ErrCNINotInitialized`, `ErrInvalidConfig`, `ErrNotFound`, `ErrRead`, `ErrInvalidResult`, `ErrLoad`, plus `Is*` wrappers using `errors.Is`.
- Dependencies: standard `errors` package.
- Integration role: stable error classification for callers and tests.
- Risks: callers matching raw strings instead of sentinels lose robustness; wrapped error context must preserve `%w`.
- Study notes: helper functions indicate intended public error-contract usage.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/helper.go`
- Purpose: small helpers for interface validation and naming.
- Important symbols: `validateInterfaceConfig`, `getIfName`, `defaultInterface`.
- Dependencies: `types100.IPConfig`, `fmt`.
- Integration role: used during result synthesis and interface-name generation across loaders.
- Risks: bounds check uses `> ifs` (not `>= ifs`), so an out-of-range index equal to `len(interfaces)` may slip through validation and fail later.
- Study notes: naming convention is deterministic: `<prefix><index>`.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/mutex.go`
- Purpose: default mutex alias for normal builds.
- Important symbols: `type RWMutex = sync.RWMutex`.
- Dependencies: standard `sync`.
- Integration role: backing lock type for `libcni` state protection.
- Risks: none specific; build-tag selected only when not `deadlocks` and not `race`.
- Study notes: file-level build tags make lock implementation environment-dependent.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/mutex_deadlocks.go`
- Purpose: alternate mutex alias for `deadlocks` or `race` builds.
- Important symbols: `type RWMutex = deadlock.RWMutex`.
- Dependencies: `github.com/sasha-s/go-deadlock`.
- Integration role: adds deadlock detection behavior in debug/race-oriented builds.
- Risks: behavioral/perf differences between normal and race/deadlock builds can mask or expose timing issues differently.
- Study notes: compile-time swap is transparent to rest of package due to type alias.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/namespace.go`
- Purpose: wraps per-network operations and runtime namespace config assembly.
- Important symbols: `Network.Attach/Remove/Check`, `Namespace`, `newNamespace`, `Namespace.config`.
- Dependencies: CNI libcni runtime types and CNI result conversion (`types100.NewResultFromResult`).
- Integration role: bridges high-level `Setup/Remove/Check` calls to concrete CNI `Add/Del/CheckNetworkList`.
- Risks: map iteration order for `Args` is not deterministic; usually acceptable but can complicate debugging/reproducibility.
- Study notes: capability args and key/value args are merged into `RuntimeConf` each call.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/namespace_opts.go`
- Purpose: option constructors for namespace-scoped runtime parameters.
- Important symbols: `NamespaceOpts`, capability helpers (`WithCapabilityPortMap`, `WithCapabilityIPRanges`, `WithCapabilityBandWidth`, `WithCapabilityDNS`, `WithCapabilityCgroupPath`, generic `WithCapability`), argument helpers (`WithLabels`, `WithArgs`).
- Dependencies: local types (`PortMapping`, `IPRanges`, `BandWidth`, `DNS`).
- Integration role: primary extension point for passing CNI capabilities and CNI_ARGS-like metadata from caller to plugins.
- Risks: typo in comment (`WithCapabilityBandWitdh`) is minor but indicates docs drift; no validation of capability names/types.
- Study notes: generic `WithCapability` is key for future/third-party capabilities without API expansion.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/opts.go`
- Purpose: option constructors for `libcni` initialization and config loading.
- Important symbols/config: `WithPluginDir`, `WithPluginConfDir`, `WithPluginMaxConfNum`, `WithMinNetworkCount`, `WithLoNetwork`, `WithConf*`, `WithDefaultConf`, `WithAllConf`, `loadFromConfDir`.
- Dependencies: CNI libcni parsers/loaders, plugin invoke executor, filesystem config discovery.
- Integration role: controls where plugins/configs are discovered and how many networks are attached/defaulted.
- Risks: `WithLoNetwork` ignores parse error from `ConfListFromBytes`; `loadFromConfDir` relies on lexicographic file order as “default” convention; error text uses `%s` with `c.pluginDirs` (slice), reducing diagnostics quality.
- Study notes: loader supports `.conf`, `.conflist`, `.json`; enforces non-empty plugin type for `.conf` inputs.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/result.go`
- Purpose: normalized result model for multi-network `Setup` responses.
- Important symbols: `Result`, `Config`, `IPConfig`, `Raw`, `createResult`, `getInterfaceName`.
- Dependencies: CNI `types` and `types/100`, `net`.
- Integration role: converts raw per-network CNI outputs into interface-keyed structure for consumers.
- Risks: correctness depends on `validateInterfaceConfig`; default-interface fallback can hide plugin omissions; missing default interface returns `ErrNotFound`.
- Study notes: preserves raw CNI results (`Raw`) for advanced consumers while exposing simplified structured data.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/testutils.go`
- Purpose: test fixture builders for fake CNI config directories/files.
- Important symbols: `makeFakeCNIConfig`, `buildFakeConfig`.
- Dependencies: `testing`, filesystem ops (`os`, `path`), temporary directories.
- Integration role: supports deterministic unit/integration tests around config discovery and parsing.
- Risks: file mode `0777` is permissive (acceptable for temp tests but not production patterns).
- Study notes: fixtures cover both `.conf` (single plugin) and `.conflist` (multi-plugin with IPv4/IPv6 ranges).

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/types.go`
- Purpose: package constants and shared data types.
- Important symbols/config: `CNIPluginName`, `DefaultMaxConfNum`, `DefaultPrefix`, internal `config`, capability structs (`PortMapping`, `IPRanges`, `BandWidth`, `DNS`).
- Dependencies: none beyond Go std types.
- Integration role: defines stable shape for options/capabilities used across package APIs.
- Risks: lightweight structs do not validate semantic correctness (ranges, ports, protocol strings).
- Study notes: `config` fields are package-internal state backing `libcni`.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/types_others.go`
- Purpose: non-Windows default path constants.
- Important symbols/config: `DefaultNetDir=/etc/cni/net.d`, `DefaultCNIDir=/opt/cni/bin`, `VendorCNIDirTemplate`.
- Dependencies: build tag `!windows`.
- Integration role: establishes default discovery paths used by `defaultCNIConfig`.
- Risks: hardcoded paths require overrides in custom distro layouts.
- Study notes: `VendorCNIDirTemplate` exists here only; useful for vendor-specific plugin-dir composition.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-cni/types_windows.go`
- Purpose: Windows-specific default path constants.
- Important symbols/config: `DefaultNetDir` and `DefaultCNIDir` under `C:\Program Files\containerd\cni\...`.
- Dependencies: build tag `windows`.
- Integration role: platform override for plugin/config discovery defaults.
- Risks: assumes standard containerd install location; nonstandard installs must use explicit options.
- Study notes: no Windows `VendorCNIDirTemplate` counterpart in this file, so behavior differs from non-Windows builds.

