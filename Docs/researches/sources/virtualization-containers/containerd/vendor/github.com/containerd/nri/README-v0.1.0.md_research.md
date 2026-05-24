# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/README-v0.1.0.md

Source group: `group-028775-26465a84735d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/.codespellrc`
- **Purpose**: Configures `codespell` checks for this vendored NRI subtree.
- **Important symbols/configuration**:  
  - `skip = .git,*.pdf,*.svg,go.sum,go.mod,*.pb.go` avoids noisy/generated/binary files.  
  - `ignore-words-list = clos` whitelists a domain-specific token.
- **Dependencies**: `codespell` in CI/dev tooling.
- **Integration role**: Keeps spelling lint signal useful while avoiding protobuf churn and dependency lockfiles.
- **Risks**: Over-broad skip list can hide real typos in excluded file classes; whitelist entry can mask genuine misspellings.
- **Study notes**: If typo checks seem weak, review `*.pb.go` and ignored-word policy first.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/.dockerignore`
- **Purpose**: Excludes local build artifacts from Docker build context.
- **Important symbols/configuration**: `build/`.
- **Dependencies**: Docker build behavior.
- **Integration role**: Reduces image build context size and avoids accidental inclusion of host-built binaries.
- **Risks**: If future Docker stages expect files under `build/`, they will be missing unless produced inside image.
- **Study notes**: Compare with `Makefile` output paths (`build/...`) to understand why exclusion is intentional.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/.gitignore`
- **Purpose**: Prevents committing local/generated artifacts.
- **Important symbols/configuration**:  
  - `build/`  
  - `pkg/version/info/*`
- **Dependencies**: Git ignore engine; project build/versioning flow.
- **Integration role**: Keeps repo clean from transient build and version info outputs.
- **Risks**: Important debug artifacts under ignored paths can be lost unless intentionally tracked.
- **Study notes**: `pkg/version/info/*` implies version metadata is generated, not source-of-truth.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/.golangci.yml`
- **Purpose**: Defines lint/format policy for NRI Go code.
- **Important symbols/configuration**:
  - Enabled linters: `staticcheck`, `unconvert`, `ineffassign`, `govet`, `unused`, `misspell`, `revive`.
  - Disabled: `errcheck`.
  - Targeted exclusions for known intentional patterns (generated-style naming, mutex copy warning in differ plugin, dot-import tests, package comment rules, `QF1008`).
  - Formatters: `gofmt`, `goimports`.
  - Timeout: `2m`.
- **Dependencies**: `golangci-lint`, Go toolchain, specific project code patterns.
- **Integration role**: Encodes pragmatic quality gates while suppressing known false positives.
- **Risks**: `errcheck` disabled can allow unchecked errors; exclusion regex drift can hide new issues.
- **Study notes**: Exclusion comments are high-value rationale; keep them synced with affected files.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/LICENSE`
- **Purpose**: Apache License 2.0 terms for the project.
- **Important symbols/configuration**: Patent grant, redistribution conditions, NOTICE handling, warranty disclaimer.
- **Dependencies**: Downstream compliance processes.
- **Integration role**: Governs use/modification/redistribution for vendored NRI code in containerd.
- **Risks**: Compliance failure if NOTICE/attribution requirements are missed in redistribution.
- **Study notes**: For packaging/legal review, sections 3–4 and NOTICE obligations are the operational core.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/MAINTAINERS`
- **Purpose**: Identifies project maintainership/roles.
- **Important symbols/configuration**: One listed committer (`klihub`), no explicit reviewers listed; references containerd governance docs.
- **Dependencies**: containerd sub-project governance.
- **Integration role**: Escalation and review ownership metadata.
- **Risks**: Sparse maintainer list can create bus-factor/review latency concerns.
- **Study notes**: Since this is vendored, authoritative maintainer state may evolve upstream.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/Makefile`
- **Purpose**: Primary automation entrypoint for build, proto generation, plugin binaries, tests, lint, and tool bootstrap.
- **Important symbols/configuration**:
  - Tool vars: `GO_*`, `GOLANG_CILINT`, `GINKGO`.
  - Paths: `build/bin`, `build/tools`, `build/coverage`.
  - Protobuf pipeline pinned to `PROTOBUF_VERSION = 3.20.1`.
  - `PLUGINS` list includes logger/device/hook/differ/wasm/network/RDT/etc.
  - `build-proto` runs custom protoc plugins (`protoc-gen-strip`, `protoc-gen-owners`) and adds `//go:build !wasip1` to generated ttRPC file.
  - WASM plugin build target uses `GOOS=wasip1 GOARCH=wasm -buildmode=c-shared`.
  - Test orchestration with Ginkgo + per-plugin tests.
- **Dependencies**: Go, protoc, ttrpc plugin generator, go-plugin generator, ginkgo, docker (for dockerized proto build), bash/curl (codecov).
- **Integration role**: Codifies reproducible contributor and CI workflows across codegen, compile, and validation.
- **Risks**:
  - Version pinning to protoc 3.20.1 can conflict with host environments.
  - `sed -i` behavior can vary across platforms.
  - `codecov` curl-bash pattern is supply-chain sensitive.
  - Complex codegen chain can produce hard-to-debug drift.
- **Study notes**: `build-proto` and plugin-specific targets are the highest leverage areas for understanding repository mechanics.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/README-v0.1.0.md`
- **Purpose**: Historical docs for deprecated NRI v0.1 one-shot JSON-over-stdin/stdout model.
- **Important symbols/configuration**:
  - Lifecycle insertion point: `Create -> NRI -> Start`.
  - Default paths: binaries `/opt/nri/bin`, host config `/etc/nri/resource.d/*.conf`.
  - Request/response JSON schema examples and `invoke` command semantics.
- **Dependencies**: Legacy plugin contracts and config layout.
- **Integration role**: Backward-compat context, mainly relevant via `v010-adapter`.
- **Risks**: Easy to confuse with current protocol if read without `README.md`; could drive incorrect plugin implementation choices.
- **Study notes**: Treat as archival compatibility reference, not current API guide.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/README.md`
- **Purpose**: Canonical architecture and usage overview for modern NRI.
- **Important symbols/configuration**:
  - Core components: `pkg/api` (protobuf protocol), `pkg/adaptation`, `pkg/stub`, sample plugins.
  - Protocol model: Runtime and Plugin services over unix socket + ttRPC.
  - Registration handshake sequence and plugin ordering by name/index.
  - Detailed lifecycle event matrices and per-property version availability for NRI/containerd/CRI-O.
  - Validation plugin model (mutating vs validating, fail-transaction semantics).
  - WASM support notes and `nri_no_wasm` build tag.
  - Security model centered on socket access control and privileged plugin implications.
- **Dependencies**: OCI runtime spec, containerd, CRI-O, ttRPC, protobuf, optional WASM/go-plugin stack, Kubernetes deployment context.
- **Integration role**: Defines expected runtime/plugin contract and security posture for implementers.
- **Risks**:
  - Draft/API instability warning; breaking changes possible pre-1.0.
  - Feature parity differs across runtimes/versions.
  - Powerful plugin mutations can weaken isolation if validator/policy is weak.
- **Study notes**: For implementation work, pair README tables with actual `pkg/api` protobuf and adaptation code to avoid doc-code drift.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/RELEASES.md`
- **Purpose**: Change log for early NRI versions (0.2.0–0.4.0).
- **Important symbols/configuration**:
  - `0.2.0`: major rewrite from v0.1 model to daemon-like protobuf/ttRPC.
  - `0.3.0`: socket default changed to `/var/run/nri/nri.sock`, config model changes.
  - `0.4.0`: handler signature/update contract changes; rlimits support.
- **Dependencies**: Runtime/plugin compatibility expectations.
- **Integration role**: Migration and compatibility checkpoint for plugin/runtime maintainers.
- **Risks**: Upgrading without adapting plugin handler signatures or socket path configuration causes runtime failures.
- **Study notes**: Read alongside adapter plugin docs when dealing with mixed legacy deployments.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/client.go`
- **Purpose**: Legacy NRI v0.1 Go client implementation for invoking external plugins via process exec and JSON I/O.
- **Important symbols/configuration**:
  - Constants: `DefaultBinaryPath=/opt/nri/bin`, `DefaultConfPath=/etc/nri/conf.json`, `Version="0.1"`.
  - `New()` loads config and appends plugin dir to `PATH` once (`appendPathOnce`).
  - `Client`, `Sandbox`, `Task` abstractions; `Task.Spec()` ties into OCI spec.
  - `Invoke` / `InvokeWithSandbox`: sequentially invoke configured plugins with accumulated prior results.
  - `invokePlugin()`: `exec.CommandContext(name, "invoke")`, JSON marshal/unmarshal, exit code handling.
  - `loadConfig()`: missing config file returns empty `ConfigList` with version.
  - `createSpec()`: converts OCI Linux/Windows resources and namespace map into NRI v1 types payload.
  - Extensive `Deprecated` markers: intended only behind `v010-adapter`.
- **Dependencies**: `github.com/containerd/nri/types/v1`, OCI runtime-spec types, OS process execution.
- **Integration role**: Compatibility shim for old plugin style; not the primary modern API path.
- **Risks**:
  - PATH mutation via `os.Setenv` is process-global.
  - Executes plugin binaries by name, increasing path-resolution/security sensitivity.
  - Sequential plugin execution may propagate prior plugin outputs and failures directly.
  - Legacy/deprecated path likely under-tested relative to current architecture.
- **Study notes**: If debugging old deployments, inspect `invokePlugin` error construction and config loading behavior first; modern integrations should prefer adaptation/protobuf path.

