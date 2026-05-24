# Research: sources/virtualization-containers/runc/notify_socket_test.go

Source group: `group-037018-2522536a42fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/.clang-format`
- **Purpose:** Explicitly disables `clang-format` for this repo.
- **Key config:** `DisableFormat: true` plus comment that C formatting is standardized with GNU `indent` via `Makefile`.
- **Integration/risk/study:** Prevents accidental formatter drift; contributors must use `make cfmt`/`indent` for C files.

## FILE: `sources/virtualization-containers/runc/.codespellrc`
- **Purpose:** Spell-check policy for `codespell`.
- **Key config:** Skips `vendor`, `.git`, `go.sum`; ignores words `clos`, `mis`.
- **Integration/risk/study:** Reduces CI noise on vendored/lock content; ignored words can hide real typos if overused.

## FILE: `sources/virtualization-containers/runc/.editorconfig`
- **Purpose:** Minimal EditorConfig used by `shfmt`.
- **Key config:** `root = true`; `vendor/**` marked `ignore = true`.
- **Integration/risk/study:** Keeps shell formatting scoped to first-party scripts; vendored shell files are intentionally untouched.

## FILE: `sources/virtualization-containers/runc/.git`
- **Purpose:** Declares this directory as a Git submodule worktree.
- **Key config:** `gitdir: ../../../.git/modules/sources/virtualization-containers/runc`.
- **Integration/risk/study:** Repo is embedded in a parent superproject; tooling must respect submodule boundaries.

## FILE: `sources/virtualization-containers/runc/.gitignore`
- **Purpose:** Ignores local build/test/release artifacts.
- **Key config:** Ignores `vendor/pkg`, binaries (`/runc`, `/runc-*`), test bins, generated man pages, release dir, Vagrant files.
- **Integration/risk/study:** Keeps source tree clean for CI/review; `vendor/pkg` ignore suggests deterministic vendoring workflow.

## FILE: `sources/virtualization-containers/runc/.golangci-extra.yml`
- **Purpose:** Extra lint profile for PR-time stricter checks.
- **Key config:** Enables only `godot`, `revive`, `staticcheck`; build tag `seccomp`; includes all staticcheck checks except `QF1008`.
- **Integration/risk/study:** Complements default lint config in CI; stricter PR-only policy may catch style/quality regressions earlier.

## FILE: `sources/virtualization-containers/runc/.golangci.yml`
- **Purpose:** Main lint/format policy.
- **Key config:** `gofumpt` formatter with `extra-rules`; enabled linters include `errorlint`, `forbidigo`, `nolintlint`, `unconvert`, `unparam`; forbids `os.Create` and legacy `os.Is*`.
- **Integration/risk/study:** Security-hardened linting (especially file creation and error wrapping); test files exclude `forbidigo`.

## FILE: `sources/virtualization-containers/runc/CHANGELOG.md`
- **Purpose:** Canonical release history since `1.0` with SemVer/Keep-a-Changelog structure.
- **Key content:** Tracks API removals/deprecations, security fixes (multiple CVEs), build/runtime requirements, branch links.
- **Integration/risk/study:** Used by release validation (`make verify-changelog`); critical for backport/support reasoning and compatibility audits.

## FILE: `sources/virtualization-containers/runc/CONTRIBUTING.md`
- **Purpose:** Contributor workflow, coding/testing/doc conventions, commit and sign-off rules.
- **Key policies:** Security issues via email, mandatory tests/docs, commit style, DCO `Signed-off-by`.
- **Integration/risk/study:** Governs PR hygiene and legal provenance; note doc still says `gofmt`, while repo also enforces `gofumpt`.

## FILE: `sources/virtualization-containers/runc/Dockerfile`
- **Purpose:** Dev/CI container image for building, testing, and release artifacts.
- **Key config:** Pins Go/libseccomp/libpathrs versions; installs cross toolchains and CRIU repo; builds bats/libseccomp/libpathrs; sets `ENTRYPOINT /prepare-cgroup-v2.sh`.
- **Dependencies/integration:** Heavy Debian toolchain + Rust + cross-compilers; matches Makefile containerized targets.
- **Risks/study:** Large trusted supply chain (external apt repo, git clone of bats); architecture-specific build assumptions are centralized here.

## FILE: `sources/virtualization-containers/runc/EMERITUS.md`
- **Purpose:** Historical maintainer acknowledgment.
- **Integration/risk/study:** Community/governance context only; no runtime impact.

## FILE: `sources/virtualization-containers/runc/LICENSE`
- **Purpose:** Apache-2.0 license text for code/doc distribution.
- **Integration/risk/study:** Legal baseline for contribution and redistribution; referenced by NOTICE/DCO practices.

## FILE: `sources/virtualization-containers/runc/MAINTAINERS`
- **Purpose:** Active maintainer roster and contact handles.
- **Integration/risk/study:** Source of authority for review/LGTM policy described elsewhere.

## FILE: `sources/virtualization-containers/runc/MAINTAINERS_GUIDE.md`
- **Purpose:** Maintainer governance manual (responsibilities, decision process, voting).
- **Key policies:** PR-first decisions, two LGTMs from listed maintainers, thresholds for adding/removing maintainers.
- **Integration/risk/study:** Defines project control flow; useful for interpreting release/backport decisions.

## FILE: `sources/virtualization-containers/runc/Makefile`
- **Purpose:** Primary build/test/lint/release orchestrator.
- **Key symbols/config:** `BUILDTAGS` default `seccomp libpathrs`, `RUNC_BUILDTAGS` add/remove semantics, dynamic/static PIE logic, containerized test/release targets, changelog/dependency validation targets.
- **Dependencies/integration:** Ties together Go toolchain, Docker/Podman engine, bats, shellcheck/shfmt, release scripts/signing.
- **Risks/study:** Security-sensitive defaults (seccomp/libpathrs), deprecated `EXTRA_BUILDTAGS` path, and cross-build/release behavior are concentrated here.

## FILE: `sources/virtualization-containers/runc/NOTICE`
- **Purpose:** Attribution/legal notice alongside Apache license.
- **Integration/risk/study:** Includes export-control disclaimer context; distribution metadata only.

## FILE: `sources/virtualization-containers/runc/PRINCIPLES.md`
- **Purpose:** Design philosophy (minimalism, reversibility, test+docs discipline).
- **Integration/risk/study:** Non-binding but influential guidance for feature acceptance and code review.

## FILE: `sources/virtualization-containers/runc/README.md`
- **Purpose:** User/developer entry point for build, tags, tests, usage, and docs links.
- **Key config:** Build tags (`seccomp`, `libpathrs`, `runc_nocriu`), `RUNC_BUILDTAGS` semantics, container lifecycle examples.
- **Integration/risk/study:** Must stay aligned with Makefile and actual CLI behavior; contains operational advice (rootless, prerequisites) used by downstream packagers/operators.

## FILE: `sources/virtualization-containers/runc/RELEASES.md`
- **Purpose:** Release cadence and support/backport policy.
- **Key policy:** 6-month minor cadence, feature freeze timing, staged support for `latest`, `latest-1`, `latest-2`.
- **Integration/risk/study:** Critical for downstream upgrade planning and CVE backport expectations.

## FILE: `sources/virtualization-containers/runc/SECURITY.md`
- **Purpose:** Security reporting pointer.
- **Integration/risk/study:** Redirects disclosure workflow to OCI org policy; avoids public issue leakage for vulnerabilities.

## FILE: `sources/virtualization-containers/runc/VERSION`
- **Purpose:** Embedded version source for binary.
- **Key value:** `1.5.0-rc.1+dev`.
- **Integration/risk/study:** Consumed by `main.go` via `go:embed`; Makefile can append `EXTRA_VERSION`.

## FILE: `sources/virtualization-containers/runc/checkpoint.go`
- **Purpose:** Implements `runc checkpoint` CLI and CRIU option assembly.
- **Key symbols/config:** `checkpointCommand`, `prepareImagePaths`, `criuOptions`; flags for lazy pages, page-server, cgroup mode, pre-dump, empty namespaces.
- **Dependencies/integration:** Uses `libcontainer.CriuOpts`, runtime-spec namespace types, `unix` clone flags, rootless warning via `moby/sys/userns`.
- **Risks/study:** `--parent-path` must be relative (good hardening); default `EmptyNs` includes network namespace masking behavior worth verifying; directory mode `0o600` on image path is unusual for directories and merits validation.

## FILE: `sources/virtualization-containers/runc/create.go`
- **Purpose:** Implements `runc create`.
- **Key symbols/config:** `createCommand` and flags for bundle/console/pidfd/pid-file/no-pivot/no-new-keyring/preserve-fds.
- **Dependencies/integration:** Delegates to `startContainer(..., CT_ACT_CREATE, nil)` shared runtime path.
- **Risks/study:** Uses `os.Exit(status)` on success path; call graph to `startContainer` is central for behavior.

## FILE: `sources/virtualization-containers/runc/delete.go`
- **Purpose:** Implements `runc delete` with optional force kill flow.
- **Key symbols/config:** `killContainer` (SIGKILL + poll loop), `deleteCommand --force`.
- **Dependencies/integration:** Uses `libcontainer` state/status and destroys stale root dirs when state is missing.
- **Risks/study:** Poll loop is fixed (~10s); cleanup path for missing `state.json` is pragmatic but can mask partial-state diagnostics.

## FILE: `sources/virtualization-containers/runc/events.go`
- **Purpose:** Implements `runc events` (periodic stats + OOM notifications).
- **Key symbols/config:** `eventsCommand`, `convertLibcontainerStats` and helper converters for cgroup/intel RDT structures.
- **Dependencies/integration:** Depends on `libcontainer` stats/OOM channels, `opencontainers/cgroups`, `types.Event` JSON output.
- **Risks/study:** Long-running ticker goroutine and channel flow should be reviewed for shutdown behavior; JSON event schema stability matters for consumers.

## FILE: `sources/virtualization-containers/runc/exec.go`
- **Purpose:** Implements `runc exec` process creation inside an existing container.
- **Key symbols/config:** `execCommand`, `getSubCgroupPaths`, `execProcess`, `getProcess`; supports process JSON or CLI overrides.
- **Dependencies/integration:** Reads bundle/spec from container labels; integrates with shared `runner`, cgroup path mapping, capability/user parsing.
- **Risks/study:** User/group parsing accepts numeric strings and casts to uint32; malformed/negative input handling and cgroup arg parsing edge cases are important review points.

## FILE: `sources/virtualization-containers/runc/features.go`
- **Purpose:** Implements `runc features` JSON capability report (runtime-spec features schema).
- **Key symbols/config:** `featuresCommand`; populates OCI version bounds, hooks, namespaces, cgroup/systemd/app-armor/SELinux/intelRDT/seccomp capabilities.
- **Dependencies/integration:** Uses `specconv`, `seccomp`, `capabilities`, and `types/features` annotations.
- **Risks/study:** Many fields are statically reported as enabled; verify expectations vs runtime-detected support in constrained environments.

## FILE: `sources/virtualization-containers/runc/go.mod`
- **Purpose:** Module manifest and direct dependency versions.
- **Key config:** `go 1.25.0`; core deps include `go-criu`, `opencontainers/cgroups`, `runtime-spec`, `libseccomp-golang`, `urfave/cli/v3`.
- **Integration/risk/study:** Encodes minimum toolchain and security-sensitive deps (seccomp/path safety). Must align with CI and release build images.

## FILE: `sources/virtualization-containers/runc/go.sum`
- **Purpose:** Checksum lockfile for module integrity.
- **Integration/risk/study:** Supply-chain integrity anchor; updated through `go mod`/`make vendor` workflow.

## FILE: `sources/virtualization-containers/runc/init.go`
- **Purpose:** Early init entry for `runc init` phase.
- **Key symbols/config:** Imports `libcontainer/nsenter` for side effects; calls `libcontainer.Init()` when argv[1] is `init`.
- **Integration/risk/study:** Very sensitive bootstrap path; ordering relative to `nsexec` is intentional and critical.

## FILE: `sources/virtualization-containers/runc/kill.go`
- **Purpose:** Implements `runc kill` signal forwarding.
- **Key symbols/config:** `killCommand`; `parseSignal` supports numeric and symbolic names; hidden legacy `--all`.
- **Dependencies/integration:** Uses `libcontainer.Container.Signal`.
- **Risks/study:** Default `SIGTERM`; signal parsing and compatibility behavior around obsolete `--all` are key CLI contract points.

## FILE: `sources/virtualization-containers/runc/list.go`
- **Purpose:** Implements `runc list` in table/json/quiet formats.
- **Key symbols/config:** `containerState` struct, `getContainers`.
- **Dependencies/integration:** Reads state dirs under `--root`, loads each container via `libcontainer.Load`, extracts annotations.
- **Risks/study:** Handles delete races defensively; owner lookup fallback to numeric uid is robust for minimal passwd environments.

## FILE: `sources/virtualization-containers/runc/main.go`
- **Purpose:** CLI entrypoint and global setup.
- **Key symbols/config:** Embedded `VERSION`, `extraVersion`, `gitCommit`; global flags (`--root`, `--rootless`, logging); command registration; `Before` hook for root/log setup.
- **Dependencies/integration:** Central integration with all subcommands, logrus config, XDG runtime-dir behavior, seccomp version reporting.
- **Risks/study:** Root path normalization and sticky-bit behavior under XDG are security/compat-sensitive; logging output routing affects error observability.

## FILE: `sources/virtualization-containers/runc/notify_socket.go`
- **Purpose:** Implements container-to-host sd_notify forwarding (systemd readiness integration).
- **Key symbols/config:** `notifySocket` type; `setupSpec`, `run`, `forward`, `notifyHost`, `sdNotifyBarrier`.
- **Dependencies/integration:** Uses unixgram sockets, SCM_RIGHTS FD passing, barrier sync with systemd, container PID state.
- **Risks/study:** Readiness parsing loop and barrier timeout behavior are subtle; fd lifecycle/cleanup correctness is critical.

## FILE: `sources/virtualization-containers/runc/notify_socket_test.go`
- **Purpose:** Tests notify protocol forwarding and barrier synchronization.
- **Key symbols/config:** `TestNotifyHost`, `expectRead`, `expectBarrier`, `mustExtractFd`.
- **Dependencies/integration:** Uses local unixgram sockets and `unix.ParseSocketControlMessage`.
- **Risks/study:** Good protocol-level regression guard; focused on single-FD SCM_RIGHTS expectation.

## FILE: `sources/virtualization-containers/runc/pause.go`
- **Purpose:** Implements `runc pause` and `runc resume`.
- **Key symbols/config:** `pauseCommand`, `resumeCommand`.
- **Dependencies/integration:** Direct calls to `container.Pause()` / `container.Resume()` with shared cgroup-warning helper.
- **Risks/study:** Simple command wrappers; behavior depends on cgroup manager permissions and container state.

## FILE: `sources/virtualization-containers/runc/ps.go`
- **Purpose:** Implements `runc ps` for container process listing.
- **Key symbols/config:** `psCommand`, host `ps` execution and PID filtering, JSON mode.
- **Dependencies/integration:** Depends on `container.Processes()` plus host `ps` output format.
- **Risks/study:** Table mode assumes `PID` column exists and parsable; custom `ps` flags/output can break parsing.

## FILE: `sources/virtualization-containers/runc/restore.go`
- **Purpose:** Implements `runc restore` from CRIU checkpoints.
- **Key symbols/config:** `restoreCommand` flags mirror checkpoint/CRIU controls; uses `criuOptions`.
- **Dependencies/integration:** Shared start path via `startContainer(..., CT_ACT_RESTORE, options)`.
- **Risks/study:** Rootless warning text mentions checkpoint; restore/checkpoint option parity is important for C/R workflows.

## FILE: `sources/virtualization-containers/runc/rlimit_linux.go`
- **Purpose:** Maps OCI rlimit strings to Linux constants.
- **Key symbols/config:** `rlimitMap`, `strToRlimit`.
- **Dependencies/integration:** Used when converting spec rlimits to libcontainer configs.
- **Risks/study:** Unsupported keys hard-fail; map must stay aligned with runtime-spec accepted rlimit names.

## FILE: `sources/virtualization-containers/runc/rootless_linux.go`
- **Purpose:** Rootless mode decision logic.
- **Key symbols/config:** `shouldUseRootlessCgroupManager`, `shouldHonorXDGRuntimeDir`, `parseBoolOrAuto` interaction.
- **Dependencies/integration:** Uses user namespace detection and systemd owner UID probe.
- **Risks/study:** Behavior differs by EUID/userns/systemd bus availability; fallback assumptions are compatibility-critical.

## FILE: `sources/virtualization-containers/runc/run.go`
- **Purpose:** Implements `runc run` (create+start lifecycle convenience).
- **Key symbols/config:** `runCommand` flags for detach/keep/no-pivot/no-new-keyring/preserve-fds.
- **Dependencies/integration:** Delegates to shared `startContainer(..., CT_ACT_RUN, nil)`.
- **Risks/study:** `--keep` semantics and exit-code propagation are important for supervisor integration.

## FILE: `sources/virtualization-containers/runc/runc.keyring`
- **Purpose:** Public signing keys for verifying official releases.
- **Key content:** Multiple maintainer keys and armored blocks.
- **Integration/risk/study:** Trust anchor for release signatures; key expiry/rotation handling is a maintenance hotspot.

## FILE: `sources/virtualization-containers/runc/signals.go`
- **Purpose:** Signal forwarding and child reaping during container process supervision.
- **Key symbols/config:** `newSignalHandler`, `signalHandler.forward`, `reap`; large signal buffer; SIGURG special-case.
- **Dependencies/integration:** Coordinates with tty resize and `libcontainer.Process` signaling/waiting.
- **Risks/study:** Correct SIGCHLD handling is essential to exit-status accuracy and zombie prevention; forwarding policy impacts app behavior.

## FILE: `sources/virtualization-containers/runc/spec.go`
- **Purpose:** Implements `runc spec` generation and spec loading helpers.
- **Key symbols/config:** `specCommand`, `loadSpec`, `createLibContainerRlimit`; optional `--rootless`.
- **Dependencies/integration:** Uses `specconv.Example()`/`ToRootless()`, process validation hooks.
- **Risks/study:** Refuses to overwrite existing `config.json`; generated template is starter-only and must be edited for real workloads.

## FILE: `sources/virtualization-containers/runc/start.go`
- **Purpose:** Implements `runc start` for previously created containers.
- **Key symbols/config:** `startCommand`; state checks for Created/Stopped/Running; optional systemd notify bridge.
- **Dependencies/integration:** Calls `container.Exec()` and notify socket wait path.
- **Risks/study:** Correct state-machine enforcement prevents invalid lifecycle transitions.

## FILE: `sources/virtualization-containers/runc/state.go`
- **Purpose:** Implements `runc state` JSON output for one container.
- **Key symbols/config:** Reuses `containerState`; extracts bundle/annotations and zeroes PID when stopped.
- **Dependencies/integration:** Uses `libcontainer.State()` and label parsing helpers.
- **Risks/study:** API surface for tooling; output compatibility matters for orchestrators/wrappers.

## FILE: `sources/virtualization-containers/runc/tty.go`
- **Purpose:** TTY/stdio plumbing for container init/exec I/O.
- **Key symbols/config:** `tty` struct, `setupProcessPipes`, `recvtty`, `resize`, `ClosePostStart`, `Close`.
- **Dependencies/integration:** Uses `containerd/console`, epoll console wrapper, SCM-received PTY fd integration.
- **Risks/study:** FD lifecycle and terminal mode restoration are failure-prone; interruption path (`handleInterrupt`) exits process directly.

## FILE: `sources/virtualization-containers/runc/update.go`
- **Purpose:** Implements `runc update` for cgroup/intelRDT resource changes.
- **Key symbols/config:** `updateCommand`; supports JSON `--resources` or many CLI flags; helpers `upsertWeightDevice`/`upsertThrottleDevice`.
- **Dependencies/integration:** Uses OCI `LinuxResources`, `opencontainers/cgroups`, intelRDT feature checks, unit parsing.
- **Risks/study:** Complex compatibility logic (quota/period interplay, deprecated kernel memory flags, `SkipDevices=true` workaround) is high-risk and worth focused tests.

## FILE: `sources/virtualization-containers/runc/utils.go`
- **Purpose:** Shared CLI utilities (arg validation, fatal handling, root/pid-file normalization, bool parsing, spec setup).
- **Key symbols/config:** `checkArgs`, `fatalWithCode`, `reviseRootDir`, `revisePidFile`, `parseBoolOrAuto`.
- **Dependencies/integration:** Called across most commands and `main` setup path.
- **Risks/study:** Small helpers define UX and safety boundaries (`--root` must not be `/`, absolute pid-file/root normalization).

