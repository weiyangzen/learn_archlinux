# Research: sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/utils_notsolaris.go

Source group: `group-028915-4bd715f849a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/.envrc`
- **Purpose:** Direnv bootstrap for local dev shell.
- **Key config/symbols:** `has nix && use nix`, `dotenv_if_exists`, `PATH_add bin`, `path_add GOBIN bin`.
- **Dependencies:** `direnv`, optional `nix`, optional `.env` file.
- **Integration role:** Ensures project-local tool binaries (`bin/`) are on `PATH`, aligning with Make/rules tool install flow.
- **Risks/study notes:** Mixed use of `PATH_add` and `path_add` relies on direnv stdlib compatibility; if direnv/nix absent, behavior falls back partially.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/.gitignore`
- **Purpose:** Exclude build/test artifacts and local VM/linter outputs from VCS.
- **Key entries:** `bin`, `go-zfs.test`, `.vagrant`, `out/`.
- **Dependencies:** Build/test/lint workflows produce these paths.
- **Integration role:** Supports clean `git diff` checks in `make verify`.
- **Risks/study notes:** Hides large generated trees (`out/`), so stale local linter binaries can persist unnoticed.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/.golangci.yml`
- **Purpose:** Central Go lint policy for CI and local checks.
- **Key config:** `timeout: 4m`; many enabled linters; elevated transitional complexity thresholds (`cyclop`, `gocognit`); custom `exclude-rules`.
- **Dependencies:** `golangci-lint` (configured in `lint.mk`), Go 1.16 semantic settings for `staticcheck`/`unused`.
- **Integration role:** Driven by `make lint/verify`; enforces formatting, correctness, and style across module.
- **Risks/study notes:** Config references `$(GOLINT_CONFIG)` in make (not `GOLANGCI_LINT_CONFIG`), so verify effective config path in practice; high complexity thresholds may allow technical debt.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/.yamllint`
- **Purpose:** YAML lint ruleset.
- **Key config:** Extends default, disables comment/document-start/truthy checks, warns on line length >160.
- **Dependencies:** `yamllint` install flow in `lint.mk`.
- **Integration role:** Used by `yamllint-lint` target to keep repo YAML consistent.
- **Risks/study notes:** Relaxed rules reduce noise but may miss documentation/comment formatting issues.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/CHANGELOG.md`
- **Purpose:** Historical release/change record (Keep a Changelog + SemVer).
- **Important content:** v3.0.0 adds mount/unmount/rename, incremental send, Solaris support, parsing improvements, lint/CI overhaul.
- **Dependencies:** Human-maintained release process.
- **Integration role:** Explains API/behavior shifts for vendors (like containerd) and downstream compatibility.
- **Risks/study notes:** “Unreleased” empty; README/testing age mismatch vs changelog modernization suggests docs drift.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/CONTRIBUTING.md`
- **Purpose:** Contribution workflow and quality gates.
- **Key requirements:** Issue-first for major work, feature branches, `make verify`, docs/tests for exported funcs.
- **Dependencies:** GitHub workflow, Make targets.
- **Integration role:** Defines project maintenance standards behind vendor snapshot quality.
- **Risks/study notes:** Contains typo (“Don' work directly on master”); references older GitHub help URLs but process intent is clear.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/LICENSE`
- **Purpose:** Apache-2.0 license text.
- **Key terms:** Copyright/patent grants, redistribution conditions, disclaimer/liability limits.
- **Dependencies:** None runtime; legal dependency for reuse.
- **Integration role:** Permits vendoring in containerd-compatible terms.
- **Risks/study notes:** Standard license; ensure any derivative modifications preserve required notices.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/Makefile`
- **Purpose:** Top-level task runner for test/verify/fix/tools/help.
- **Key targets:** `test`, `verify` (`gofumpt prettier lint` + clean diff check), `fix`, `tools`; includes `rules.mk` and `lint.mk`.
- **Dependencies:** Go toolchain, prettier, lint tool installers.
- **Integration role:** Single entrypoint for local/CI quality checks.
- **Risks/study notes:** `verify` fails on any repo diff, including generated tool/lint changes; strict but can surprise contributors.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/README.md`
- **Purpose:** Project overview and usage snippet.
- **Important content:** CLI-wrapper positioning, root/ZFS requirements, basic snapshot/clone/destroy flow.
- **Dependencies:** `zfs` CLI availability and privileges.
- **Integration role:** Onboarding doc for library consumers.
- **Risks/study notes:** Environment guidance is outdated (Ubuntu 14.04, Go 1.3 language) relative to v3 changelog/tooling.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/Vagrantfile`
- **Purpose:** Reproducible VM test environment (Ubuntu + FreeBSD).
- **Key config:** Go `1.17.8`, ZFS install on Linux, builds/tests both default and `CGO_ENABLED=0`.
- **Dependencies:** Vagrant, base boxes, network for Go tarball/downloads.
- **Integration role:** Cross-platform smoke testing for ZFS command integration.
- **Risks/study notes:** Uses `sudo ./go-zfs.test`; assumes privileged execution and box/network reliability.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/error.go`
- **Purpose:** Custom error type wrapping command failures.
- **Important symbols:** `type Error { Err, Debug, Stderr }`, `Error()` string formatter.
- **Dependencies:** Used by command runner in `utils.go`.
- **Integration role:** Preserves stderr and invoked command context for callers.
- **Risks/study notes:** Error text includes command/debug strings; consumers should avoid leaking sensitive args in logs.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/lint.mk`
- **Purpose:** Auto-generated lint tooling bootstrap and lint/fix targets.
- **Key config/symbols:** Downloads pinned `shellcheck`, `golangci-lint`, `yamllint` into `out/linters`; defines `lint` and `fix` aggregations.
- **Dependencies:** `curl`, `tar`, `pip3`, network; host arch/OS detection.
- **Integration role:** Powers `make lint` and integrates with `.golangci.yml`/`.yamllint`.
- **Risks/study notes:** Uses remote install scripts/binaries at run time; variable mismatch (`$(GOLINT_CONFIG)` likely typo) may break intended golangci config selection.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/rules.mk`
- **Purpose:** Shared make behavior/tool bootstrap conventions.
- **Key config:** strict shell flags, `CGO_ENABLED=0`, local `GOBIN`/`PATH` wiring, dynamic `toolsBins` from `tooling/tools.go`, gofumpt/prettier targets.
- **Dependencies:** `git`, `awk`, Go toolchain, prettier.
- **Integration role:** Core build hygiene and tool-install mechanism consumed by `Makefile`.
- **Risks/study notes:** Version metadata (`git rev-parse/tag`) assumes git context; vendored/offline source trees may degrade this behavior.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/shell.nix`
- **Purpose:** Pinned Nix dev environment definition.
- **Key config:** Nixpkgs pin by commit/hash; tools include Go, make, prettier, pip/setuptools, vagrant, shfmt, rufo.
- **Dependencies:** Nix, network/cache for fixed-output fetch.
- **Integration role:** Reproducible dev shell matching lint/format/test tool expectations.
- **Risks/study notes:** Pin is historical (2022); may diverge from modern host/platform behavior.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/utils.go`
- **Purpose:** Core command execution, parsing helpers, diff parsing, shared utility logic.
- **Important symbols:** `command.Run`, `setString/setUint`, `Dataset.parseLine`, `unescapeFilepath`, `parseInodeChange(s)`, `listByType`, `propsSlice`, `Zpool.parseLine`.
- **Dependencies:** `os/exec`, `github.com/google/uuid`, runtime OS checks, global `logger`, constants from `zfs.go` and OS-specific prop lists.
- **Integration role:** Central translation layer from `zfs/zpool` tabular CLI output into typed Go structs.
- **Risks/study notes:**  
  - `command.Run` assumes trailing newline and tab-delimited output; malformed/changed CLI output can panic or parse incorrectly.  
  - Parsing is schema-length sensitive (`len(line) == len(dsPropList)`), so property list drift breaks at runtime.  
  - `GetProperty` callers rely on positional columns; no bounds checks here in helper layer.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/utils_notsolaris.go`
- **Purpose:** Non-Solaris build-specific property lists/CLI argument defaults.
- **Key symbols:** `dsPropList`, `zpoolPropList`, joined option strings, `zpoolArgs`.
- **Dependencies:** Go build tags `!solaris`, consumed by parsing functions.
- **Integration role:** Defines expected column schema for `zfs list`/`zpool get` on Linux/FreeBSD-like systems.
- **Risks/study notes:** Any upstream ZFS property format change can desynchronize parser expectations.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/utils_solaris.go`
- **Purpose:** Solaris-specific property subsets and args.
- **Key symbols:** Reduced `dsPropList`/`zpoolPropList` vs non-Solaris.
- **Dependencies:** Go build tag `solaris`; paired with Solaris branch logic in `Dataset.parseLine`.
- **Integration role:** Enables best-effort portability where some fields are unavailable.
- **Risks/study notes:** Smaller property surface means feature parity differences for consumers expecting non-Solaris fields.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/zfs.go`
- **Purpose:** Public Dataset-centric API wrapping `zfs` CLI operations.
- **Important symbols:** `Dataset`, `InodeType`, `ChangeType`, `DestroyFlag`, `InodeChange`, logging interface, and methods for list/get/create/snapshot/clone/send/receive/mount/unmount/rollback/diff/property ops.
- **Dependencies:** `utils.go` execution/parsing, OS-specific property lists, external `zfs` binary and permissions.
- **Integration role:** Primary library surface consumed by downstream callers (including vendored users) to manage datasets via shell commands.
- **Risks/study notes:**  
  - Heavy reliance on CLI output shape and field ordering.  
  - Some methods assume non-empty command output (`GetProperty` indexes `out[0][2]`).  
  - Mutating calls execute external commands directly; caller must handle privilege/environment failures robustly.

## `sources/virtualization-containers/containerd/vendor/github.com/mistifyio/go-zfs/v3/zpool.go`
- **Purpose:** Zpool-centric API wrapping `zpool` CLI operations.
- **Important symbols:** zpool health constants, `Zpool` struct, `GetZpool`, `CreateZpool`, `Destroy`, `ListZpools`, and dataset/snapshot delegators.
- **Dependencies:** `utils.go` command/parsing helpers, `zpoolArgs` from OS-specific files, external `zpool` binary.
- **Integration role:** Complements dataset API with pool lifecycle/introspection.
- **Risks/study notes:** `GetZpool` appends pool name to shared `zpoolArgs` slice alias; verify no unexpected aliasing side effects under repeated calls/concurrency.

