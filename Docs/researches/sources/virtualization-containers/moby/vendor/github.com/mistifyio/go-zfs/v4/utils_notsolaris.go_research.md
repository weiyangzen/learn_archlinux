# Research: sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/utils_notsolaris.go

Source group: `group-033525-f7db02554daf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/.gitignore`
- Purpose: Ignore local build/test/dev artifacts.
- Important config: `bin`, `go-zfs.test`, `.vagrant`, `out/`.
- Dependencies: Matches outputs from `go test -c`, Vagrant workflow, and lint-install tooling.
- Integration role: Keeps vendored subtree clean when running local verification.
- Risks: Broad `out/` ignore can hide generated linter/tool state changes that may matter during debugging.
- Study notes: Cross-check with `lint.mk` and `Vagrantfile` outputs to understand expected artifact lifecycle.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/.golangci.yml`
- Purpose: Central Go lint policy (strict, CI-oriented).
- Important config: 4m timeout; many enabled linters; high transitional complexity thresholds (`cyclop`, `gocognit`); per-path exclusions for tests/cmd/main; `max-issues-*` set to `0` (no cap).
- Dependencies: `golangci-lint`, Go toolchain (rules reference Go `1.16` for `staticcheck`/`unused`).
- Integration role: Consumed by `lint.mk` (`golangci-lint run`), and indirectly by `make verify`.
- Risks: Policy/toolchain age drift (Go version hints at 1.16); exclusion rules may suppress meaningful findings in command entrypoints; duplicate `revive` rule entry (`indent-error-flow`) suggests config churn.
- Study notes: Validate whether this file is actually loaded by `lint.mk` (there is a config variable-name mismatch there).

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/.yamllint`
- Purpose: YAML lint style rules.
- Important config: Extends default; disables comment/document-start/truthy checks; warns on line length >160.
- Dependencies: `yamllint` packaging/install in `lint.mk`.
- Integration role: Enforces formatting consistency for YAML in repo/CI assets.
- Risks: Disabled truthy/comments checks can allow ambiguous YAML semantics/documentation style drift.
- Study notes: Tuned for pragmatic compatibility rather than strict YAML pedagogy.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/CHANGELOG.md`
- Purpose: Release history and behavioral deltas.
- Important content: `3.0.0` adds rename/mount/unmount APIs, incremental send, extra parsed properties, Solaris support, CI/lint modernization, and command-call batching (`list` vs multiple `get` calls).
- Dependencies: Tracks API/features tied to ZFS CLI behavior and platform support.
- Integration role: Primary historical map for why parser fields and command flows look as they do.
- Risks: Historical docs mention module-path transitions (`/v3`) while this subtree is `/v4`, so consumers must verify effective import/version mapping in current vendored parent.
- Study notes: Use with source grep to confirm which “added” items are still present in this vendored snapshot.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/CONTRIBUTING.md`
- Purpose: Contribution workflow and quality expectations.
- Important content: Branching/PR flow, issue-first for major changes, `make verify`, exported API docs + tests requirement.
- Dependencies: GitHub issues/PRs and local make targets.
- Integration role: Defines maintenance norms for upstream project quality gates.
- Risks: Minor doc typo (“Don' work directly on master”); references `master` era workflow which may differ from modern default-branch conventions.
- Study notes: Useful for understanding why lint/format tooling is heavily automated.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/LICENSE`
- Purpose: Legal terms (Apache-2.0).
- Important content: Standard Apache 2.0 grants, patent clause, redistribution conditions, warranty disclaimer.
- Dependencies: Downstream redistribution/compliance processes.
- Integration role: Governs vendoring and derivative modifications in parent repos.
- Risks: None in code behavior; compliance risk if NOTICE/attribution requirements are missed in redistribution workflows.
- Study notes: Confirm parent project’s third-party license aggregation includes this component.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/Makefile`
- Purpose: Top-level developer entrypoints.
- Important symbols/targets: `test`, `verify`, `fix`, `tools`; includes `rules.mk` and `lint.mk`; `verify` enforces no diff after format/lint checks.
- Dependencies: Go toolchain, formatter tools, lint toolchain, git.
- Integration role: Single command surface for local/CI checks.
- Risks: `verify` can fail in intentionally dirty trees; relies on included make fragments for most behavior.
- Study notes: Read with `rules.mk`/`lint.mk` to understand full execution graph.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/README.md`
- Purpose: Project overview and quick usage example.
- Important content: ZFS CLI wrapper positioning; basic snapshot/clone/destroy flow sample.
- Dependencies: Requires working ZFS and generally root privileges.
- Integration role: High-level onboarding for API consumers.
- Risks: Environment guidance is dated (Ubuntu 14.04 / Go 1.3-era notes), so operational instructions may not match modern systems.
- Study notes: Prefer source/tests for current behavior; treat environment setup text as historical.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/Vagrantfile`
- Purpose: Reproducible VM-based test environment (Ubuntu + FreeBSD).
- Important config: `GOVERSION = 1.17.8`; installs Linux ZFS utils; builds/runs tests with default CGO and `CGO_ENABLED=0`.
- Dependencies: Vagrant boxes (`generic/ubuntu2004`, `generic/freebsd13`), network access for Go tarball.
- Integration role: Cross-platform smoke/regression harness for privileged ZFS integration tests.
- Risks: External box/image/url drift; root/sudo test execution assumptions; platform-specific package steps only for Linux case.
- Study notes: Useful evidence for supported OS targets and expected test privileges.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/error.go`
- Purpose: Project-specific error wrapper for failed `zfs`/`zpool` command invocations.
- Important symbols: `type Error { Err, Debug, Stderr }`, `Error()` string formatter.
- Dependencies: Used by command runner in `utils.go`.
- Integration role: Preserves CLI stderr and command context for callers/debug logs.
- Risks: String formatting is human-oriented; no structured fields beyond exposed struct (callers must type-assert and parse themselves).
- Study notes: Check call sites for direct `*Error` inspection vs generic `error` handling.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/lint.mk`
- Purpose: Auto-generated lint/install/fix orchestration.
- Important symbols/config: Pins `shellcheck v0.8.0`, `golangci-lint v1.43.0`, `yamllint 1.26.3`; downloads binaries into `out/linters`.
- Dependencies: `curl`, `tar`, `pip3`, network access, GitHub release/install scripts.
- Integration role: Implements `make lint` and `make fix` behavior referenced by top-level Makefile.
- Risks: `golangci-lint` uses `-c "$(GOLINT_CONFIG)"` while file defines `GOLANGCI_LINT_CONFIG` (likely typo/miswire); config may be skipped unintentionally.
- Study notes: Verify actual lint command invocation/environment in CI; this file is generated by lint-install and may be overwritten.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/rules.mk`
- Purpose: Shared make execution policy + tooling bootstrap.
- Important symbols/config: strict make/shell flags, `CGO_ENABLED=0`, computed `version/tag` ldflags, dynamic `toolsBins` from `tooling/tools.go`, gofumpt/prettier targets.
- Dependencies: `git`, `bash`, `go`, `prettier`, `gofumpt`, tooling module files.
- Integration role: Normalizes deterministic command behavior across make targets.
- Risks: `toolsBins` extraction depends on specific formatting/underscore-import pattern in `tooling/tools.go`; brittle if file format changes.
- Study notes: This file establishes execution strictness (`pipefail -euc`) that explains fail-fast behavior across all recipes.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/shell.nix`
- Purpose: Nix dev shell with pinned package set.
- Important config: Pins nixpkgs revision (`21.11` era commit); includes Go, make, prettier, pip/setuptools, shfmt, vagrant, rufo.
- Dependencies: Nix tooling and GitHub fetch for pinned nixpkgs.
- Integration role: Reproducible contributor environment aligned with lint/format/test tooling.
- Risks: Old nixpkgs pin may carry outdated tool versions/security fixes.
- Study notes: Complements (does not replace) Vagrant-based runtime ZFS testing.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/utils.go`
- Purpose: Core process execution, parsing helpers, diff parsing, dataset/zpool field parsing utilities.
- Important symbols/config: `Runner{Timeout,Grace}` with global atomic default; `command.Run`; `Dataset.parseLine`; `Zpool.parseLine`; `unescapeFilepath`; `parseInodeChange(s)`; `listByType`; `propsSlice`.
- Dependencies: external `zfs`/`zpool` binaries, `github.com/google/uuid`, OS/runtime differences, syscall signaling.
- Integration role: Backbone for all high-level APIs in `zfs.go` and `zpool.go`.
- Risks: `SetRunner(nil)` can destabilize `Default()` usage; parsing assumes exact field counts and expected suffix formats (`%`, `x`, diff tokens), making behavior sensitive to CLI output changes.
- Study notes: This is the highest-value file for behavior tracing and failure diagnostics.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/utils_notsolaris.go`
- Purpose: Non-Solaris property schema/config for `zfs list` and `zpool get`.
- Important symbols: `dsPropList`, `dsPropListOptions`, `zpoolPropList`, `zpoolPropListOptions`, `zpoolArgs`.
- Dependencies: Build tags (`!solaris`) and platform-specific ZFS property availability.
- Integration role: Defines parser contract widths used by `Dataset.parseLine`/`GetZpool`.
- Risks: Any OpenZFS output/property availability drift on non-Solaris may break strict parsing.
- Study notes: Compare directly with `utils_solaris.go` when analyzing cross-platform parsing bugs.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/utils_solaris.go`
- Purpose: Solaris-specific reduced property schema/config.
- Important symbols: shorter `dsPropList` and `zpoolPropList`; same `zpoolArgs` pattern.
- Dependencies: Build tag `solaris`; Solaris CLI property set.
- Integration role: Keeps shared parsing logic viable by narrowing requested fields for Solaris.
- Risks: Feature parity differs from non-Solaris (fewer parsed fields), so callers must not assume all Dataset/Zpool fields are meaningful on Solaris.
- Study notes: The early return in `Dataset.parseLine` aligns with this reduced property list.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/zfs.go`
- Purpose: Public API for dataset/snapshot/filesystem/volume operations via `zfs` CLI.
- Important symbols: `Dataset`, dataset type constants, `DestroyFlag` bitmask, `InodeType`/`ChangeType`, methods like `Clone`, `Mount`, `Unmount`, `Snapshot`, `Rollback`, `Diff`, send/receive helpers.
- Dependencies: `utils.go` command runner/parsers, platform property lists, external `zfs` command semantics, root/system privileges.
- Integration role: Main consumer-facing layer used by upstream integrations (including vendored consumers).
- Risks: Several methods rely on strict output shape (`GetProperty` indexing) and command compatibility; command argument construction quality is critical for safety (destroy/rename/mount).
- Study notes: For behavior auditing, map each method to exact CLI invocation and follow to `command.Run` error wrapping.

### `sources/virtualization-containers/moby/vendor/github.com/mistifyio/go-zfs/v4/zpool.go`
- Purpose: Public API for zpool lifecycle/query operations via `zpool` CLI.
- Important symbols: `Zpool` struct, health-state constants, `GetZpool`, `ListZpools`, `CreateZpool`, `Destroy`, dataset/snapshot accessors.
- Dependencies: `utils.go` parser/runner and `zpoolArgs` from platform-tagged files; external `zpool` binary.
- Integration role: Pool-level entrypoint that complements dataset-level API in `zfs.go`.
- Risks: `ListZpools` performs per-pool follow-up calls (`N+1` command pattern), which can be slower on hosts with many pools.
- Study notes: Pool parsing is property-name driven (`Zpool.parseLine`), so added/changed property keys are a likely compatibility hotspot.

