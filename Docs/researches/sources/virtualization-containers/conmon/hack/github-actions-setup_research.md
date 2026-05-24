# Research: sources/virtualization-containers/conmon/hack/github-actions-setup

Source group: `group-028270-725e90b3657a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/conmon/hack/get_ci_vm.sh`

**Purpose**
- Wrapper/adapter for `quay.io/libpod/get_ci_vm:latest` to debug Cirrus-CI failures in a GCP VM, with repo-specific config and setup hooks.
- Supports three modes: `--config`, `--setup`, and default VM launch path.

**Important symbols / configuration**
- `GET_CI_VM` + `in_get_ci_vm()`: guard so `--config`/`--setup` only run when invoked by the get_ci_vm container entrypoint.
- Path anchors: `SCRIPT_FILEPATH`, `SCRIPT_DIRPATH`, `REPO_DIRPATH`.
- `--config` emits key runtime config:
  - `DESTDIR`, `UPSTREAM_REPO`, `CI_ENVFILE`
  - GCP settings: `GCLOUD_PROJECT`, `GCLOUD_IMGPROJECT`, `GCLOUD_CFG`, `GCLOUD_ZONE`, `GCLOUD_CPUS`, `GCLOUD_MEMORY`, `GCLOUD_DISK`.
- Default execution runs `podman run` with repo bind mount and gcloud credential/SSH mounts.

**Dependencies**
- Host tools: `bash`, `realpath`, `dirname`, `podman`.
- Credentials/config expected under `$HOME/.config/gcloud`.
- Repo scripts for setup mode: `./contrib/cirrus/lib.sh`, `./contrib/cirrus/setup_environment.sh`.
- External image: `quay.io/libpod/get_ci_vm:latest`.

**Integration role**
- Bridges local developer environment and CI-like remote VM environment.
- Provides standardized, repo-scoped parameters consumed by shared get_ci_vm tooling (APIv1-style `--config` contract).

**Risks**
- Unquoted path expansions (`cd $REPO_DIRPATH`, `-v $REPO_DIRPATH:/src:O`) can break with whitespace/special chars.
- Pulling `:latest` image reduces reproducibility.
- Hardcoded GCP project/image project ties workflow to specific org infra.
- Mounting host gcloud creds into container is sensitive if host is compromised.

**Study notes**
- Treat `--config` output as an interface contract with external orchestration.
- Compare with sibling repos’ `hack/get_ci_vm.sh` to identify shared schema assumptions and drift.

---

## `sources/virtualization-containers/conmon/hack/github-actions-setup`

**Purpose**
- End-to-end CI bootstrap script for GitHub Actions-like Ubuntu runners to build/install `conmon` and runtime/test dependencies for CRI/container integration testing.

**Important symbols / configuration**
- `set -euo pipefail` + `set -x` in `main`: fail-fast and verbose trace.
- `declare -A VERSIONS`: pinned versions for `cni-plugins`, `bats`, `runc`, `crun` (with Renovate metadata comments).
- `prepare_system()`:
  - Stops Docker, disables UFW.
  - Enables networking/sysctl/module prerequisites (`ip_forward`, `br_netfilter`, NAT masquerade, etc.).
- Install phases:
  - `install_packages`: apt deps + CRIU repo/key setup.
  - `install_conmon`: `sudo make install.bin`.
  - Source builds/clones for `bats`, `cri-tools`, `runc`, `crun`, `cri-o` test assets (`ginkgo`, container policy/registries configs).
  - `setup_etc_subid`: appends subordinate ID ranges for `containers`.

**Dependencies**
- System: Ubuntu/Debian apt tooling, `sudo`, kernel modules/sysctl support.
- Build/runtime toolchain: `make`, compiler/autotools, git, wget/curl, Go toolchain (`go env GOPATH`).
- External repos/releases: bats-core, cri-tools, opencontainers/runc, containers/crun, containernetworking/plugins, cri-o, opensuse CRIU repo.

**Integration role**
- Prepares runner host to execute conmon + CRI-related tests with expected networking, runtimes, CNI binaries, and registry/policy config.
- Encodes infra setup that GitHub workflows can call as a single script entrypoint.

**Risks**
- Global host mutation (firewall disable, iptables/sysctls, `/etc/*` writes) can affect co-located jobs.
- `setup_etc_subid` appends on every run (non-idempotent duplication risk).
- `git clone` without commit SHAs for some deps (e.g., cri-tools/cri-o) can introduce drift.
- Uses `sudo rm -rf` on cloned dirs; safe in script as written, but path assumptions are critical.
- No cleanup/rollback of network/system changes post-run.

**Study notes**
- Version pinning is partial; identify which dependencies are tag-pinned vs floating to assess reproducibility.
- Good candidate for idempotency hardening (`grep` guards before appending, fixed clone dirs, checksum verification for tarballs).

---

## `sources/virtualization-containers/conmon/hack/seccomp-notify.sh`

**Purpose**
- Capability probe script: checks whether build/runtime environment supports seccomp notify prerequisites.

**Important symbols / configuration**
- Single conditional test:
  - Compiles tiny C snippet referencing `struct seccomp_notif_sizes` from `<linux/seccomp.h>`.
  - Verifies `libseccomp >= 2.5.0` via `pkg-config`.
- On success prints `"0"` (and prints nothing on failure).

**Dependencies**
- `bash`, C compiler (`cc`), kernel headers exposing `linux/seccomp.h`, `pkg-config`, `libseccomp` dev metadata.

**Integration role**
- Likely consumed by Makefile/configure logic as a feature gate for tests/build options around seccomp notify support.

**Risks**
- Success sentinel is nonstandard (`0` output instead of shell exit-only contract), so callers must parse exactly as intended.
- Silent failure path may complicate diagnostics unless caller logs command stderr/exit code.

**Study notes**
- Confirm how callers interpret output vs exit status; behavior is only clear when paired with consuming build/test scripts.
- If portability issues appear, this is a focal point for distro/header/libseccomp mismatch debugging.

