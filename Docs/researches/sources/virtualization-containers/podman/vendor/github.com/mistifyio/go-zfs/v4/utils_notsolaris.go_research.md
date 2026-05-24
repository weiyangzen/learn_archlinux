# Research: sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/utils_notsolaris.go

Source group: `group-035323-1a6fdd861de1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/.envrc](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/.envrc)
- Purpose: Local developer shell bootstrap via `direnv`.
- Important symbols/configuration: `has nix && use nix`, `dotenv_if_exists`, `PATH_add bin`, `path_add GOBIN bin`.
- Dependencies: `direnv`, optional `nix`; relies on a local `bin` tool directory.
- Integration role: Ensures dev tooling from repo-local `bin` is preferred in PATH.
- Risks: Environment behavior differs if `nix`/`direnv` absent; shell state can mask missing global tools.
- Study notes: Compare with `shell.nix` and `rules.mk` for full toolchain assumptions.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/.gitignore](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/.gitignore)
- Purpose: Ignore generated/test/dev-local artifacts.
- Important symbols/configuration: `bin`, `go-zfs.test`, `.vagrant`, `out/`.
- Dependencies: Matches outputs from `Makefile`, `Vagrantfile`, and `lint.mk`.
- Integration role: Keeps vendored tree clean despite local lint/tool/test runs.
- Risks: Broad ignores can hide accidentally important local outputs during debugging.
- Study notes: `out/` is lint-install managed cache path.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/.golangci.yml](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/.golangci.yml)
- Purpose: Central Go lint policy with strict multi-linter enforcement.
- Important symbols/configuration: `timeout: 4m`; many enabled linters; transitional complexity thresholds (`cyclop`, `gocognit`); selective `gosec` excludes; targeted `issues.exclude-rules`.
- Dependencies: `golangci-lint` (version pinned in `lint.mk`), Go 1.16 semantics for some linters.
- Integration role: Quality gate behind `make lint`/`make verify`.
- Risks: Config/tool version skew can produce false positives/negatives; transitional high complexity limits may hide refactor debt.
- Study notes: Check interplay with generated `lint.mk` invocation and excluded paths (`_test.go`, `cmd`, `main.go`).

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/.yamllint](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/.yamllint)
- Purpose: YAML style/lint rules for repo YAML files.
- Important symbols/configuration: `extends: default`; disables comments/document-start/truthy checks; line length warning at 160.
- Dependencies: `yamllint` installed via `lint.mk`.
- Integration role: Part of `make lint`; keeps infra/config files consistent.
- Risks: Relaxed comment/document rules reduce style strictness.
- Study notes: Rule choices are optimized for practicality over strict formatting purity.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/CHANGELOG.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/CHANGELOG.md)
- Purpose: Historical release log and behavior evolution.
- Important symbols/configuration: Major `3.0.0` additions (mount/unmount/rename, incremental send, Solaris support, performance change to `list` over `get`).
- Dependencies: Documents CI/tooling shifts (Travis -> GitHub Actions, Nix/direnv adoption).
- Integration role: Explains why current APIs and parsing logic look the way they do.
- Risks: Contains historical statements only; not authoritative runtime contract.
- Study notes: Use to trace intent behind parser fields (`referenced`, fragmentation, dedupratio) and platform branches.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/CONTRIBUTING.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/CONTRIBUTING.md)
- Purpose: Contribution workflow and quality expectations.
- Important symbols/configuration: Issue-first for large changes; `make verify`; docs/tests required for exported functions; Apache-2 contribution terms.
- Dependencies: GitHub workflow and local make-based toolchain.
- Integration role: Defines expected patch hygiene in upstream project.
- Risks: Mentions `master` and older GitHub docs; some instructions may be outdated operationally.
- Study notes: Treat as policy signal, not guaranteed up-to-date mechanics.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/LICENSE](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/LICENSE)
- Purpose: Legal license text (Apache License 2.0).
- Important symbols/configuration: Copyright notice for OmniTI (2014).
- Dependencies: None at runtime; compliance dependency for redistribution.
- Integration role: Governs Podman vendoring/reuse rights and obligations.
- Risks: Derivative redistribution must preserve notices and license conditions.
- Study notes: Important for downstream packaging/compliance checks.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/Makefile](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/Makefile)
- Purpose: Top-level developer/task entrypoints.
- Important symbols/configuration: Targets `test`, `verify`, `fix`, `tools`; includes `rules.mk` and `lint.mk`.
- Dependencies: Go toolchain, prettier, linters, git.
- Integration role: Standardized command surface for CI/local checks.
- Risks: `verify` depends on a clean `git diff`; any generated changes fail verification.
- Study notes: Real build/lint logic mostly delegated to included makefiles.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/README.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/README.md)
- Purpose: High-level project intro and usage sketch.
- Important symbols/configuration: Demonstrates dataset creation/snapshot/clone/destroy flow.
- Dependencies: Requires working ZFS and typically root privileges.
- Integration role: Quick orientation for API intent and common operations.
- Risks: Environment guidance is old (Ubuntu 14.04, Go 1.3-era statements).
- Study notes: Prefer code and tests for current behavior details.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/Vagrantfile](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/Vagrantfile)
- Purpose: Reproducible VM test environments (Ubuntu + FreeBSD).
- Important symbols/configuration: `GOVERSION = "1.17.8"`, synced folder path, provisioning script runs `go test -c` and executes test binary with/without CGO.
- Dependencies: Vagrant, boxes `generic/ubuntu2004` / `generic/freebsd13`, curl/tar/system package manager.
- Integration role: Cross-platform confidence checks for CLI-backed library behavior.
- Risks: Provision script is network-dependent; root-required test execution can fail in constrained environments.
- Study notes: Useful reference for minimum system dependencies and expected privileged test model.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/error.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/error.go)
- Purpose: Structured error type for failed `zfs`/`zpool` command execution.
- Important symbols/configuration: `type Error { Err, Debug, Stderr }`, `Error()` formatter includes command/debug context.
- Dependencies: Used by command runner in `utils.go`.
- Integration role: Preserves stderr and command details for caller diagnostics.
- Risks: `Debug` may include sensitive command arguments if used with secret-like values.
- Study notes: Consumers can type-assert `*Error` for richer failure handling.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/lint.mk](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/lint.mk)
- Purpose: Auto-generated lint/fix orchestration (`lint-install`).
- Important symbols/configuration: Downloads/pins `shellcheck`, `golangci-lint`, `yamllint`; architecture handling for Darwin arm64.
- Dependencies: curl, tar, pip3, git apply, network access.
- Integration role: Implements `make lint` and fixers used by `verify`.
- Risks: Dynamic installer scripts and remote downloads affect reproducibility/supply-chain trust; config var usage references `$(GOLINT_CONFIG)` while declared name is `GOLANGCI_LINT_CONFIG`.
- Study notes: Generated file warning implies local edits may be overwritten.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/rules.mk](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/rules.mk)
- Purpose: Shared Make defaults and Go tooling bootstrap.
- Important symbols/configuration: `.ONESHELL`, bash `pipefail -euc`, `CGO_ENABLED=0`, dynamic `version/tag` ldflags, `toolsBins` extraction from `tooling/tools.go`.
- Dependencies: git metadata, Go installable tools, prettier/gofumpt targets.
- Integration role: Establishes deterministic shell behavior and local tool installation flow.
- Risks: Assumes git context exists; non-git source exports may break version derivation.
- Study notes: `GOBIN` is forced to repo-local `bin` if unset, aligning with `.envrc`.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/shell.nix](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/shell.nix)
- Purpose: Pinned Nix dev-shell definition.
- Important symbols/configuration: fixed nixpkgs commit/rev/hash; `mkShell` inputs include Go, Make, Prettier, pip/setuptools, Vagrant, formatting tools.
- Dependencies: Nix, network access for initial fetches.
- Integration role: Reproducible local environment matching lint/build/test expectations.
- Risks: Pinned ecosystem may age and diverge from current upstream tooling/security updates.
- Study notes: Complements `.envrc` (`use nix`) for frictionless shell activation.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/utils.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/utils.go)
- Purpose: Core execution/parsing utilities for ZFS/Zpool command wrappers.
- Important symbols/configuration: `Runner` (timeout/grace), global `defaultRunner` (`atomic.Value`), `command.Run`, dataset/zpool line parsing, diff parsing (`parseInodeChange`, `unescapeFilepath`).
- Dependencies: `os/exec`, `context`, `syscall`, `runtime`, `github.com/google/uuid`, platform-specific property lists.
- Integration role: Operational backbone used by `zfs.go` and `zpool.go`.
- Risks: Global mutable runner/logger affect process-wide behavior; parsing assumes tab-delimited CLI output schema; potential index assumptions (`lines[0:len-1]`) rely on trailing newline.
- Study notes: Solaris branch handling appears in `Dataset.parseLine` and build-tag files; diff parsing is strict and returns detailed contextual errors.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/utils_notsolaris.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/utils_notsolaris.go)
- Purpose: Non-Solaris property schema/constants.
- Important symbols/configuration: `dsPropList` includes `written`, `logicalused`, `usedbydataset`; `zpoolPropList` includes fragmentation/freeing/leaked/readonly/dedupratio.
- Dependencies: Build tags `!solaris`; used by dataset/zpool list/get calls.
- Integration role: Defines expected field ordering and command `-o` options for parsers.
- Risks: Any OpenZFS output/schema change can break parse expectations.
- Study notes: Keep synchronized with `Dataset.parseLine` and `Zpool.parseLine` index/property logic.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/utils_solaris.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/utils_solaris.go)
- Purpose: Solaris-specific reduced property schema/constants.
- Important symbols/configuration: Shorter `dsPropList` and `zpoolPropList`; omits several non-Solaris fields.
- Dependencies: Build tags `solaris`; parser conditionals in `utils.go`.
- Integration role: Enables best-effort Solaris compatibility by matching available fields.
- Risks: Feature parity differs by OS; callers may assume fields always populated.
- Study notes: Review platform-dependent zero values in `Dataset`/`Zpool` consumers.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/zfs.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/zfs.go)
- Purpose: Main public API wrapping `zfs` CLI for datasets/snapshots/volumes.
- Important symbols/configuration: `Dataset` model, dataset/change/inode constants, `DestroyFlag` bitmask, operations (`Create*`, `Snapshot`, `Rollback`, `Mount/Unmount`, `Send/Receive`, `Diff`, property get/set).
- Dependencies: Internal runner/parsers (`utils.go`), external `zfs` command availability/permissions.
- Integration role: Primary consumable layer for higher-level tools (including vendored users like Podman components).
- Risks: Heavy dependence on CLI output/behavior; root permission and dataset state preconditions produce runtime failures; some methods assume non-empty output (`GetProperty` uses `out[0][2]`).
- Study notes: API returns rich parsing structures (`InodeChange`) and combines command invocation with post-op `GetDataset` refresh patterns.

### FILE: [sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/zpool.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/github.com/mistifyio/go-zfs/v4/zpool.go)
- Purpose: Public API for `zpool` operations and pool metadata access.
- Important symbols/configuration: Zpool health constants, `Zpool` struct, `GetZpool`, `CreateZpool`, `Destroy`, `ListZpools`, convenience accessors to datasets/snapshots.
- Dependencies: `zpool` CLI, shared command/parser utilities, platform `zpoolArgs`.
- Integration role: Complements dataset API with pool lifecycle/state operations.
- Risks: `GetZpool` appends to `zpoolArgs` slice variable and may mutate shared underlying array depending on capacity; runtime behavior tied to command output stability.
- Study notes: `ListZpools` does N+1 calls (`zpool list` then per-pool `GetZpool`), trading simplicity for extra command overhead.

