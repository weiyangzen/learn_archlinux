# Research: sources/virtualization-containers/moby/hack/generate-test-rogue-certs.sh

Source group: `group-032682-f1558338b767`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/hack/README.md`
- **Purpose**: High-level map of `hack/` maintenance/build scripts and how contributors should invoke them (`make`, not script internals directly).
- **Important symbols/configuration**: Documents key entrypoints (`dind.sh`, `generate-authors.sh`, `make.ps1`, `make.sh`, `vendor.sh`) and testing guidance (`make test`, `hack/make.sh ...` target list, default `TIMEOUT=60m` in `make.sh`).
- **Dependencies**: Relies on referenced docs (`/docs/contributing/test.md`) and script files in `hack/`.
- **Integration role**: Contributor-facing contract for build/test workflows across Linux containerized builds and limited Windows-native path.
- **Risks**: README can drift from actual script behavior (target names, supported ops, timeout defaults).
- **Study notes**: Treat this as orientation only; confirm behavior in individual scripts for automation.

### `sources/virtualization-containers/moby/hack/buildkit-ref`
- **Purpose**: Emits `BUILDKIT_REPO` and `BUILDKIT_REF` (suitable for GitHub Actions env export) from current Go module resolution.
- **Important symbols/configuration**:
  - `buildkit_pkg=github.com/moby/buildkit`
  - `resolve_github_commit_sha(repo, ref)` uses `gh api` first, then `curl + jq`.
  - Pseudo-version detection via pattern `*-*-*`; extracts trailing commit fragment, resolves full SHA through GitHub API.
- **Dependencies**: `go list`, `gh` (optional), `curl`, `jq`, GitHub API, optional `GH_TOKEN`.
- **Integration role**: Bridges Go module state to CI metadata/pinning for BuildKit provenance.
- **Risks**: Assumes GitHub-hosted BuildKit repo; API rate/auth failures break resolution; pseudo-version heuristic is format-dependent.
- **Study notes**: Output format is plain `KEY=VALUE` lines, intended for `$GITHUB_ENV` ingestion.

### `sources/virtualization-containers/moby/hack/dev.sh`
- **Purpose**: Tight local dev loop: build daemon binary, install it, run `dockerd --debug`, repeat forever.
- **Important symbols/configuration**:
  - Infinite `while true`.
  - Build step: `./hack/make.sh binary`.
  - Install step: `KEEPBUNDLE=1 ./hack/make.sh install-binary`.
- **Dependencies**: `hack/make.sh`, `dockerd` in PATH/runtime.
- **Integration role**: Developer convenience script for rapid rebuild/restart iterations.
- **Risks**: Infinite loop can mask persistent failures; restarts immediately after daemon exit; no signal/trap handling.
- **Study notes**: `KEEPBUNDLE=1` avoids bundle cleanup between loops to speed rebuild/install workflow.

### `sources/virtualization-containers/moby/hack/dind`
- **Purpose**: Privileged-container wrapper to prepare environment for Docker-in-Docker and exec requested command.
- **Important symbols/configuration**:
  - `export container=docker` for AppArmor/containerd behavior.
  - Mount setup: `/sys/kernel/security` (`securityfs`), `/tmp` (`tmpfs`), root mount propagation `--make-rshared /`.
  - cgroup v2 nesting enablement by moving procs to `/sys/fs/cgroup/init` and writing `cgroup.subtree_control`.
- **Dependencies**: Privileged container, `mount`, `mountpoint`, `xargs`, `sed`, cgroup fs availability.
- **Integration role**: Base runtime shim for many CI/dev containerized build/test jobs requiring nested Docker.
- **Risks**: Requires high privilege; sensitive mounts (`/sys/kernel/security`); cgroup race loop may spin until success.
- **Study notes**: If no command args are passed, script exits with guidance (expects `hack/make.sh` or shell).

### `sources/virtualization-containers/moby/hack/dind-systemd`
- **Purpose**: Systemd-oriented DinD entrypoint for privileged containers, with optional firewalld instrumentation.
- **Important symbols/configuration**:
  - Requires command args and TTY (`-t`).
  - Exports `container=docker`, mounts `/tmp`, sets `--make-rshared /`, conditionally mounts `securityfs`.
  - `FIREWALLD=true` branch writes trusted zone, debug override for firewalld service, and log collection unit.
  - Generates `docker-entrypoint.target` + `docker-entrypoint.service`, persists env/cmd in `/etc/*`.
- **Dependencies**: Systemd binaries (`/lib/systemd/systemd` etc.), `systemctl`, privileged mounts, optional firewalld.
- **Integration role**: Enables running build/test command under systemd PID1 semantics in container CI/debug scenarios.
- **Risks**: Broad network trust when firewalld mode enabled; depends on mutable systemd unit writes; privileged attack surface.
- **Study notes**: Exit propagation logic maps service signal exits to systemd exit code via `ExecStopPost`.

### `sources/virtualization-containers/moby/hack/generate-authors.sh`
- **Purpose**: Regenerates repository `AUTHORS` from git history.
- **Important symbols/configuration**:
  - Computes `ROOTDIR`, writes `ROOTDIR/AUTHORS`.
  - Uses `git log --format='%aN <%aE>' | sort -uf` with `LC_ALL=C.UTF-8`.
  - Notes `.mailmap` handles dedup normalization.
- **Dependencies**: Git repo/history present; shell utilities (`sort`, heredoc).
- **Integration role**: Maintains contributor metadata file as generated artifact.
- **Risks**: Output quality depends on `.mailmap` correctness; absent `.git` breaks generation.
- **Study notes**: `set -x` intentionally makes command trace visible for reproducibility/debug.

### `sources/virtualization-containers/moby/hack/generate-test-certs.sh`
- **Purpose**: Generates test CA/server/client cert chain for HTTPS integration fixtures.
- **Important symbols/configuration**:
  - Output dir: `integration/testdata/https`.
  - Long-lived certs (`-days 3652`), SAN includes wildcard/localhost/loopback IPv4+IPv6.
  - Produces `ca.pem`, `server-cert.pem`, `client-cert.pem` + keys; removes CA private key and intermediate CSR/CFG afterward.
- **Dependencies**: `openssl`, writable fixture dir.
- **Integration role**: Supplies deterministic TLS materials for integration tests (and symlinked legacy fixture path noted in comments).
- **Risks**: Static subject/SAN/cert lifetime may become incompatible with stricter TLS validations; script currently has one likely path inconsistency (`openssl genrsa -out server-key.pem` vs later `${OUT_DIR}/server-key.pem`).
- **Study notes**: Cleanup leaves client/server keys and signed certs but intentionally deletes CA key.

### `sources/virtualization-containers/moby/hack/generate-test-rogue-certs.sh`
- **Purpose**: Generates alternate “rogue” CA/server/client certs for negative/security integration-cli TLS scenarios.
- **Important symbols/configuration**:
  - Output dir: `integration-cli/fixtures/https`.
  - Distinct issuer identity (`O=Evil Inc`), analogous SAN/usage config to normal test certs.
  - Produces `*-rogue*.pem` assets, then removes CA key/CSR/CFG.
- **Dependencies**: `openssl`, fixture directory.
- **Integration role**: Supports tests validating rejection/handling of untrusted cert chains.
- **Risks**: Same long-lived/static-cert caveats as normal generator; fixture coupling to legacy integration-cli paths.
- **Study notes**: Intended parallel structure with non-rogue cert generator makes comparison-based tests straightforward.

### `sources/virtualization-containers/moby/hack/make.ps1`
- **Purpose**: Windows-native build/test orchestration with partial parity to Linux `hack/make.sh`.
- **Important symbols/configuration**:
  - Switches: build (`-Client`, `-Daemon`, `-Binary`), validations (`-DCO`, `-PkgImports`, `-GoFormat`), tests (`-TestUnit`, `-TestIntegration`, `-TestIntegrationCli`), `-All`.
  - Build metadata ldflags set `dockerversion.*`.
  - Uses `FROM_DOCKERFILE` to detect container context; warns on local mismatch.
  - Downloads Windows `docker.exe` (`DOCKERCLI_VERSION`, default `25.0.5`) and `docker-buildx.exe` (`BUILDX_VERSION`, default `0.34.1`).
- **Dependencies**: PowerShell, `git`, `go`, `gotestsum.exe`, network access for downloads/fetches, optional environment flags for tests/build metadata.
- **Integration role**: Enables Windows developer and CI pipelines where Linux shell workflow is unavailable.
- **Risks**:
  - Heavy `Invoke-Expression` usage increases command-construction fragility.
  - Upstream assumptions (`master` ref, remote fetch) may age.
  - Container/non-container path differences can yield divergent behavior.
- **Study notes**: Validation routines operate on changed range (`upstream...head`), not full repo, and explicitly avoid container-only contexts needing `.git`.

### `sources/virtualization-containers/moby/hack/make.sh`
- **Purpose**: Primary Linux/container build orchestrator invoked via top-level `make`.
- **Important symbols/configuration**:
  - `DEFAULT_BUNDLES`: `binary-daemon`, `dynbinary`, `test-integration`, `test-docker-py`.
  - Normalizes `VERSION` from Git refs; computes `BUILDTIME` from `SOURCE_DATE_EPOCH` for reproducibility.
  - Git commit detection: uses `DOCKER_GITCOMMIT` fallback or repo HEAD; appends `-unsupported` on dirty tree.
  - Build tags/flags: `netgo osusergo static_build nri_no_wasm` plus optional `journald` via `pkg-config libsystemd`.
  - `AUTO_GOPATH` bootstrap path support.
- **Dependencies**: Bash, git, Go toolchain, `pkg-config`, per-bundle scripts in `hack/make/`.
- **Integration role**: Central dispatcher that sets environment/metadata and sources bundle-specific build/test scripts.
- **Risks**: Behavior depends on many env vars (`PREFIX`, `KEEPBUNDLE`, `DOCKER_DEBUG`, `DOCKER_BUILDTAGS`, etc.); direct invocation outside intended container can misconfigure toolchain/runtime.
- **Study notes**: `bundle()` sources scripts (not subprocess), so shared env/variables are core design.

### `sources/virtualization-containers/moby/hack/vendor.sh`
- **Purpose**: Multi-module vendoring/tidy helper around `go mod` for root/api/client/man module layout.
- **Important symbols/configuration**:
  - Module sets: `vendor_modules_paths=(. man)`, `modules_paths=(api client . man)`.
  - Commands: `tidy`, `vendor`, `replace`, `dropreplace [gitref]`, `all`, `help`.
  - `replace` wires local module replacements for `api`/`client`.
  - `dropreplace` resolves ref (prefers `upstream/master`, fallback `origin/master`), drops replacements, pins `api`/`client` requires to commit ref.
- **Dependencies**: Go modules tooling, git remotes/refs, shell subshell execution.
- **Integration role**: Keeps vendored dependencies and inter-module references coherent during local dev vs upstream pinning workflows.
- **Risks**:
  - Assumes `master` branch naming on remotes.
  - `dropreplace` mutates multiple `go.mod` files and vendor state; easy to create large diffs.
- **Study notes**: Separation of `tidy` (all modules) vs `vendor` (subset) reflects repo’s partial vendoring strategy.

