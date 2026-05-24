# Research: sources/virtualization-containers/crun/tests/podman/run-tests.sh

Source group: `group-029478-c2c11bccfee6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/crun/tests/podman/Dockerfile`

**Purpose**
Builds a Fedora-based test container image that installs Podman test dependencies, checks out Podman `v5.8`, builds Podman + `ginkgo`, and sets up an entrypoint to run crun-focused Podman e2e tests.

**Important symbols/configuration**
- `FROM quay.io/fedora/fedora:latest`: floating base image (non-reproducible over time).
- `ENV GOPATH=/root/go`
- `ENV PATH=...:/usr/local/bin::/usr/local/sbin`: includes a double `::` (empty path segment).
- Large `dnf install` + `dnf builddep podman`: ensures full native/toolchain/runtime deps.
- `git clone ... containers/podman -b v5.8`: pins Podman test target to branch/tag `v5.8`.
- `make .install.ginkgo` then copy `ginkgo` into `/usr/local/bin`.
- `sed -i 's/journald/k8s-file/g' /usr/share/containers/containers.conf`: forces log driver to `k8s-file`.
- Adds subordinate IDs to `/etc/subuid` and `/etc/subgid` for container/user namespace scenarios.
- `ENTRYPOINT /usr/local/bin/run-tests.sh`.

**Dependencies**
- Build tools: `gcc`, `automake`, `autoconf`, `libtool`, `make`, `golang`.
- Runtime/libs: `libcap-devel`, `libseccomp-devel`, `systemd-devel`, `json-c-devel`, `slirp4netns`, CNI plugins, `device-mapper-devel`.
- Podman-specific packaging/build-deps from Fedora repos.
- Network/tooling helpers (`nmap-ncat`, `procps-ng`, etc.).

**Integration role**
Acts as the reproducible test harness image for running Podman e2e tests against a freshly built `crun` binary (built later in `run-tests.sh` from `/crun` checkout).

**Risks**
- `latest` base image + distro package drift can break reproducibility.
- Global sed replacement of `journald` may affect tests beyond intended logging behavior.
- PATH `::` could introduce subtle command lookup behavior.
- Pulling Podman from remote GitHub during build introduces external availability and supply-chain coupling.

**Study notes**
- Verify whether `v5.8` is tag vs branch semantics in Podman repo.
- Check if any tests implicitly assume `journald` and are now behaviorally changed.
- Consider pinning image digest and key package versions for stable CI baselines.

---

### FILE: `sources/virtualization-containers/crun/tests/podman/run-tests.sh`

**Purpose**
Entrypoint script that enforces root execution, rebuilds/install `crun` from `/crun`, configures Podman test env variables, and runs Podman e2e via `ginkgo` with a large skip list tuned for constrained CI/containerized environments.

**Important symbols/configuration**
- Root guard:
  - `if test "$(id -u)" != 0; then ... exit 1`
- Strict shell mode: `set -xeuo pipefail`
- Rebuild flow:
  - `git clean -fdx`
  - `./autogen.sh`
  - `./configure --enable-embedded-blake3 CFLAGS='-Wall -Wextra -Werror' --prefix=/usr`
  - `make -j "$(nproc)" && make install`
- Environment:
  - `OCI_RUNTIME=/usr/bin/crun`
  - `CGROUP_MANAGER=cgroupfs`
  - `STORAGE_OPTIONS="--storage-driver=overlay"`
  - `STORAGE_FS="overlay"`
  - `GO111MODULE=off`
  - `TMPDIR=/var/tmp`, `ulimit -u unlimited`
- Test selection:
  - `SKIP_TESTS` array converted into regex via `IFS='|'`.
  - `ginkgo ... --skip="$SKIP_REGEX" ... -tags "seccomp ostree selinux" -timeout=50m -flake-attempts 3 ... test/e2e/.`

**Dependencies**
- Requires `/crun` source tree mounted/present and buildable.
- Requires `ginkgo` and Podman test tree at working dir (`test/e2e/.`).
- Assumes kernel/container environment supports overlay + cgroupfs setup enough for selected tests.

**Integration role**
This is the execution core of the Podman compatibility/regression suite for crun changes. It bridges crun build artifacts into Podman’s e2e framework and filters out known-incompatible/flaky cases.

**Risks**
- `git clean -fdx` is destructive within `/crun` (safe only if workspace is disposable).
- Skip-regex built from literal test names may overmatch (regex metacharacter risk) and silently skip more than intended.
- `GO111MODULE=off` reflects legacy Go workflow; may diverge from future Podman test expectations.
- Very large skip set can hide real regressions and reduce signal quality.
- `-flake-attempts 3` may mask intermittent failures rather than forcing root-cause fixes.

**Study notes**
- Audit skip list periodically against upstream Podman/crun issue tracker to retire stale skips.
- Validate that `--enable-embedded-blake3` is still required/desired for test parity.
- Track whether `cgroupfs` and overlay assumptions match target production configurations.

