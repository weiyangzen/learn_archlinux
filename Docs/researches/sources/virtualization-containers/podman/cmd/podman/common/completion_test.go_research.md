# Research: sources/virtualization-containers/podman/cmd/podman/common/completion_test.go

Source group: `group-034564-498444bed491`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/cmd/podman/common/build.go`
- **Purpose:** Central adapter from CLI build flags to `entities.BuildOptions`/`buildahDefine.BuildOptions` for `podman build` and farm/remote variants.
- **Important symbols/config:** `BuildFlagsWrapper`, `FarmBuildHiddenFlags`, `DefineBuildFlags`, `ParseBuildOpts`, `buildFlagsWrapperToOptions`, `useLayers`, `getDecryptConfig`, `areContainerfilesValid`.
- **Dependencies:** Heavy coupling to Buildah (`pkg/cli`, `define`, `parse`, `util`), Podman registry/config/entities, OCI crypto helpers, image reference parsing, ignore parsing, auth/env handling.
- **Integration role:** Enforces CLI policy (conflicting flags, remote restrictions, context/containerfile detection, pull/squash semantics), then emits normalized build options consumed by API/domain build paths.
- **Risks:** Very large conversion function with many interdependent flags; subtle behavior drift risk vs Buildah. Notable sharp edges include duplicate SBOM flag check entry, likely typo in `--cache-from` error text using `flags.CacheTo`, and reliance on caller cleanup for temp dirs/files.
- **Study notes:** Trace end-to-end flag transformations (`--pull*`, `--squash*`, network/isolation, remote hiding) and compare with Buildah defaults for compatibility.

### FILE: `sources/virtualization-containers/podman/cmd/podman/common/completion.go`
- **Purpose:** Shared Cobra shell-completion backend for Podman commands/flags (containers, images, pods, filters, template format fields, paths, etc.).
- **Important symbols/config:** `setupContainerEngine`, `setupImageEngine`, `get*` object fetchers, `ValidCurrentCmdLine`, `completeKeyValues`, `AutocompleteFormat`, `getEntityType`, many `Autocomplete*` functions.
- **Dependencies:** Podman domain engines/entities, registry config, libnetwork types, sysregistries, ssh mode enums, inspect/event/systemd/signal helpers, `securejoin`, `reflect`, host filesystems (`/etc/*`, `/proc/sys`).
- **Integration role:** Provides dynamic, context-aware completions across most CLI surfaces; also mounts images/containers for path completion in `create/run` and `cp`.
- **Risks:** Runtime-expensive completions (engine calls, mount/unmount, filesystem walks), environment-sensitive behavior, and intentional panic in `AutocompleteFormat` for non-pointer misuse. Broad file size increases maintenance/regression risk.
- **Study notes:** Prioritize `AutocompleteFormat` reflection flow, `completeKeyValues` pattern reuse, and mount-based completion safety (`securejoin`, deferred unmount paths).

### FILE: `sources/virtualization-containers/podman/cmd/podman/common/completion_test.go`
- **Purpose:** Validates `AutocompleteFormat` behavior over nested structs, pointers, embedded fields, methods, maps, and invalid template inputs.
- **Important symbols/config:** Test structs (`Car`, `Extra`, `Anonymous`) and `TestAutocompleteFormat` table cases.
- **Dependencies:** `cobra` directives, `testify/assert`, `common.AutocompleteFormat`.
- **Integration role:** Guards reflection-based template completion correctness and helps prevent regressions/panics in high-use formatting flags.
- **Risks:** Coverage is focused on format completion only; no assertions for broader completion functions in `completion.go`.
- **Study notes:** Good reference for expected completion suffixes (`}}` vs `.`) and method-argument hint formatting.

### FILE: `sources/virtualization-containers/podman/cmd/podman/common/create.go`
- **Purpose:** Defines container/pod create/update/infra/clone flags and derives healthcheck override config.
- **Important symbols/config:** `ContainerToPodOptions`, `DefineCreateFlags`, `GetHealthCheckOverrideConfig`, mode-gated flag blocks (`CreateMode`, `UpdateMode`, `InfraMode`, `CloneMode`), `podmanConfig`.
- **Dependencies:** Podman entities/define/registry, auth/completion/common flag helpers, image manifest health schema.
- **Integration role:** Main CLI surface builder for `podman create` family; encodes defaults, remote visibility rules, and completion wiring.
- **Risks:** Very large conditional flag matrix is easy to desynchronize. Potential wiring issues are visible (e.g., `rdt-class` uses pull-option completion; `subgidname`/`subuidname` target fields appear swapped).
- **Study notes:** Map flags by mode first, then verify which fields are parsed downstream by specgen/domain layers.

### FILE: `sources/virtualization-containers/podman/cmd/podman/common/create_opts.go`
- **Purpose:** Supplies default-option helpers and initializes `ContainerCreateOptions`.
- **Important symbols/config:** `DefineCreateDefaults`, helpers `ulimits`, `cgroupConfig`, `devices`, `Env`, `pidsLimit`, `policy`, `shmSize`, `volumes`, `LogDriver`.
- **Dependencies:** `registry.IsRemote`, global `podmanConfig`, `define`, `entities`.
- **Integration role:** Pre-flag bootstrap so `DefineCreateFlags` starts from config-derived defaults.
- **Risks:** Remote mode returns empty/nil defaults frequently; callers must distinguish “unset” vs intentional empty values.
- **Study notes:** Useful for understanding baseline behavior before any CLI overrides.

### FILE: `sources/virtualization-containers/podman/cmd/podman/common/create_test.go`
- **Purpose:** Verifies `ContainerToPodOptions` JSON-tag-based field transfer.
- **Important symbols/config:** `TestPodOptions`, reflection over `ContainerCreateOptions` and `PodCreateOptions`.
- **Dependencies:** `testify/assert`, `reflect`, `strings`, entities/common packages.
- **Integration role:** Regression check for API contract that matching JSON tags/types can be marshaled across structs.
- **Risks:** Test asserts only selected kinds and can miss mismatches in unsupported field kinds or nil-edge cases.
- **Study notes:** Demonstrates implicit dependency on consistent JSON tags across both option structs.

### FILE: `sources/virtualization-containers/podman/cmd/podman/common/default.go`
- **Purpose:** Exposes package-level `json` implementation via Podman registry configuration.
- **Important symbols/config:** `var json = registry.JSONLibrary()`.
- **Dependencies:** `registry`.
- **Integration role:** Lets files in this package use the configured JSON backend without direct import coupling.
- **Risks:** Global indirection can obscure which JSON implementation is active.
- **Study notes:** Key to understanding why `create.go` can call `json.Marshal` without importing `encoding/json`.

### FILE: `sources/virtualization-containers/podman/cmd/podman/common/format.go`
- **Purpose:** Deterministic label formatting helper matching Docker-style output.
- **Important symbols/config:** `FormatLabels(labels map[string]string) string`.
- **Dependencies:** `slices.Sort`, `strings.Join`.
- **Integration role:** Produces stable, sorted `key=value` comma lists for human-facing output/tests.
- **Risks:** None significant; straightforward pure function.
- **Study notes:** Deterministic sorting is important for predictable CLI output and test stability.

### FILE: `sources/virtualization-containers/podman/cmd/podman/common/inspect.go`
- **Purpose:** Central constants for inspect target types.
- **Important symbols/config:** `AllType`, `ArtifactType`, `ContainerType`, `ImageType`, `NetworkType`, `PodType`, `VolumeType`.
- **Dependencies:** None.
- **Integration role:** Shared enums used by inspect parsing/completion paths.
- **Risks:** Low; mainly consistency surface.
- **Study notes:** Cross-check with `AutocompleteInspectType` and inspect command validation.

### FILE: `sources/virtualization-containers/podman/cmd/podman/common/netflags.go`
- **Purpose:** Declares networking-related CLI flags and parses them into `entities.NetOptions`.
- **Important symbols/config:** `DefineNetFlags`, `NetFlagsToNetOptions`, validations for `dns`, `dns-search`, static IP/MAC/alias constraints, `specgen.ParseNetworkFlag`.
- **Dependencies:** Cobra/pflag, Podman parse/specgen/specgenutil/entities/define, libnetwork types, stdlib `net`.
- **Integration role:** Converts user network CLI intent into normalized structures consumed by container/pod creation flows.
- **Risks:** Complex conditional validation (infra/no-infra, bridge/default-only, single-network requirement) can be brittle; behavior differs depending on whether `--network` was explicitly changed.
- **Study notes:** Follow mutation order of `opts.Network`/`opts.Networks` before applying static IP/MAC/aliases.

### FILE: `sources/virtualization-containers/podman/cmd/podman/common/sign.go`
- **Purpose:** Defines signing CLI flags and prepares signing runtime state for image push/sign flows.
- **Important symbols/config:** `SigningCLIOnlyOptions`, `DefineSigningFlags`, `PrepareSigning`, `signingCleanup`.
- **Dependencies:** image library signing stacks (`sigstore`, `simplesequoia`, generic signer), SSH/passphrase helpers, registry/entities.
- **Integration role:** Bridges CLI options to `entities.ImagePushOptions` (`Signers`, passphrases), including interactive passphrase/OIDC flows.
- **Risks:** Interactive behavior can surprise non-interactive contexts; option-combination validation is nuanced; cleanup correctness depends on caller invoking returned callback.
- **Study notes:** Track exclusivity logic among `--sign-by*` flags and how passphrases are shared across signing modes.

### FILE: `sources/virtualization-containers/podman/cmd/podman/common/term.go`
- **Purpose:** Terminal-only screen clear helper for periodically refreshed output.
- **Important symbols/config:** `ClearScreen`.
- **Dependencies:** `golang.org/x/term`, `os.Stdout`.
- **Integration role:** Used by TTY-oriented commands (e.g., stats-like refresh loops) without polluting non-terminal output.
- **Risks:** Write errors are ignored; otherwise low risk.
- **Study notes:** Simple guard pattern for escape-sequence emission based on terminal detection.

