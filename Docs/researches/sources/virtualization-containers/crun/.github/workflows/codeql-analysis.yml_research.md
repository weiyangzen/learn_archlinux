# Research: sources/virtualization-containers/crun/.github/workflows/codeql-analysis.yml

Source group: `group-029442-a34beaa6203f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/crun/.github/workflows/codeql-analysis.yml`

### Purpose
Runs scheduled and event-driven CodeQL static analysis for C/C++ code (`cpp`) on `main` pushes/PRs plus weekly cron.

### Important Symbols / Configuration
- `name: "CodeQL"`
- Triggers:
  - `push` to `main`
  - `pull_request` targeting `main`
  - `schedule: cron '39 22 * * 5'` (weekly Friday 22:39 UTC)
- Job `analyze`:
  - `runs-on: ubuntu-latest`
  - Permissions: `security-events: write` (required for SARIF upload), `actions/contents: read`
- Matrix:
  - `language: ['cpp']`
- Build-before-analyze step:
  - Installs toolchain/libs via `apt-get`
  - `./autogen.sh && ./configure --enable-embedded-blake3 && make -j $(nproc)`
- CodeQL actions:
  - `github/codeql-action/init@v4`
  - `github/codeql-action/analyze@v4`

### Dependencies
- GitHub Actions runners and CodeQL action runtime.
- Native build deps: autotools toolchain, seccomp/systemd/cap/json/protobuf-c development headers, `go-md2man`.

### Integration Role
Ensures security scanning is performed against compilable code paths (not only source parsing), improving detection quality for this C project.

### Risks
- Uses `ubuntu-latest` and unpinned apt packages, so environment drift may change scan/build behavior.
- Weekly cron only; vulnerabilities introduced and reverted between runs may be missed unless on push/PR paths.
- Build flags only cover one config (`--enable-embedded-blake3`), so findings may miss alternate feature combinations.

### Study Notes
- Build step indicates CodeQL extraction requires full compilation context.
- Security-event permission confirms upload to GitHub Security tab is expected output.


## FILE: `sources/virtualization-containers/crun/.github/workflows/release.yaml`

### Purpose
Builds release artifacts for multiple Linux architectures and uploads binaries/archives/checksums as workflow artifacts for both pushes and PRs.

### Important Symbols / Configuration
- `name: Artifact`
- Trigger: `on: [push, pull_request]`
- Concurrency guard:
  - `group: ${{ github.workflow }}-${{ github.event.pull_request.number || github.ref }}`
  - `cancel-in-progress: true`
- Cache:
  - `actions/cache@v5` on `.cache` keyed by `hashFiles('flake.lock')`
- Build path:
  - Installs build dependencies.
  - Moves `.cache` to `/nix`; if empty, bootstraps via `nixos/nix:2.34.2` Docker image.
  - Runs `build-aux/release.sh` with `RUNTIME=docker SKIP_CHECKS=1 SKIP_GPG=1`.
- Artifact normalization:
  - Renames per-arch outputs to stable names (`crun-linux-${ARCH}` and `-disable-systemd` variants).
  - Normalizes archives to `crun.tar.gz` and `crun.tar.zst`.
  - Generates `CHECKSUMS` via `sha256sum`.
- Uploads each per-arch binary plus archives/checksums using `actions/upload-artifact@v7`.

### Dependencies
- Docker-in-Docker style privileged operations.
- Nix store bootstrapping/caching behavior.
- `build-aux/release.sh` (central release logic not shown here).

### Integration Role
Acts as packaging pipeline producing consumable build outputs for downstream manual validation/release processes (artifact store only, not direct GitHub Release publishing in this file).

### Risks
- `SKIP_CHECKS=1` and `SKIP_GPG=1` weaken release assurance during this workflow.
- Heavy `sudo` + Docker privileged operations increase CI attack surface.
- Renaming via globs (`crun-*-linux-*`) assumes stable upstream naming; format drift can break silently.
- Cache correctness depends on `flake.lock`; non-flake inputs may still affect reproducibility.

### Study Notes
- Presence of both normal and `disable-systemd` artifacts implies release consumers require both variants.
- This appears closer to “build artifact CI” than final signed release pipeline.


## FILE: `sources/virtualization-containers/crun/.github/workflows/test.yaml`

### Purpose
Primary CI test/build matrix:
- Cross-arch build sanity (`armv7`, `riscv64` currently enabled).
- Functional/style/tooling tests across many test modes.
- Separate shell script linting (`shellcheck`).

### Important Symbols / Configuration
- Workflow name: `Test`
- Trigger: `on: [push, pull_request]`

#### Job: `build_job`
- Uses `uraimo/run-on-arch-action@v3.1.0` for non-native arch emulation/build.
- Matrix entries enabled: `armv7`, `riscv64` (others commented out).
- Build flow:
  - `./autogen.sh`
  - `./configure --enable-embedded-blake3 CFLAGS='-Wall -Werror'`
  - Builds `libocispec`, `git-version.h`, `libcrun`, `crun`
  - Cleans and attempts shared build path (configure line includes likely malformed `CFLAGS='... --enable-shared'` usage).

#### Job: `Test`
- Large matrix (`disable-systemd`, `check`, `podman`, `containerd`, `oci-validation`, distro builds, format/check, CRIU checkpoint/restore, fuzzing, codespell, wasmedge, etc.).
- Common setup:
  - Conditional apt install unless `tests/<case>/Dockerfile` exists.
  - Adds `ppa:criu/ppa`.
  - Installs `go-md2man` from source.
- Case dispatch via `case "${{ matrix.test }}" in ... esac`.
- Uses privileged Docker for many integration scenarios.
- `check` case validates generated files unchanged via `git diff --exit-code`, runs syntax checks, then test suite as root/rootless/rootless-unshare.

#### Job: `shellcheck`
- Installs pinned `shellcheck` v0.11.0 binary and verifies SHA256.
- Removes distro shellcheck to avoid version mismatch.
- Runs autotools configure path then `make shellcheck`.

### Dependencies
- Autotools toolchain and numerous C libs.
- Docker, container runtime components (`containerd`, `runc`), CRIU.
- Python for checkpoint test.
- External PPA and direct GitHub binary download (shellcheck).

### Integration Role
This is the main confidence gate combining:
- portability checks,
- runtime integration against container ecosystems,
- static/style checks,
- script linting and fuzzing smoke runs.

### Risks
- Extensive privileged Docker use in CI.
- Large matrix can be flaky and expensive; partial failures may be environment-induced.
- Commented-out architectures/tests may leave coverage gaps.
- Potential configure flag issue in `build_job` shared-build branch (`--enable-shared` appears inside `CFLAGS` string).
- Dependency sources vary (apt, PPA, `go install`, curl binary), increasing supply-chain and reproducibility variability.
- `pip install --break-system-packages` in `codespell` step can have host-package side effects.

### Study Notes
- Test strategy mixes host-executed and containerized tests; Dockerfile presence toggles host dependency install.
- `git clean -fdx` before autogen ensures deterministic generated-file checks.
- Explicit safe-directory git config indicates nested submodule/worktree safety handling across environments.

