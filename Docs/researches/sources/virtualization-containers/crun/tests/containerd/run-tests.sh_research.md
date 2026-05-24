# Research: sources/virtualization-containers/crun/tests/containerd/run-tests.sh

Source group: `group-029474-37b89e90025d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/tests/containerd/Dockerfile`

**Purpose**
Builds a dedicated Ubuntu Noble test image that compiles/installs `containerd` (pinned to `v2.1.1`) and prepares a runtime test environment where `crun` will later be substituted as `runc`.

**Important symbols/config**
- `ENV GOPATH=/root/go` and custom `PATH` including `/root/go/bin`.
- Installs large native + Go build/test toolchain (`golang-1.22`, seccomp/cap/systemd/json-c/protobuf libs, autotools, compiler stack, etc.).
- `update-alternatives` forces `/usr/bin/go` to Go 1.22 path.
- Clones `https://github.com/containerd/containerd`, then `git reset --hard v2.1.1`.
- Runs `make`, `make binaries`, `make install`, plus CNI and critools setup scripts.
- Removes existing `runc` binaries from common paths.
- `COPY run-tests.sh`, `WORKDIR` set to containerd repo, `ENTRYPOINT` runs test script.

**Dependencies**
- Ubuntu package repos and package names for Noble.
- Network access to GitHub and whatever `install-cni` / `install-critools` fetch.
- Build tools and kernel/userland interfaces needed by container runtime tests.

**Integration role**
Provides the base container image for `crun` vs `containerd` integration tests; it intentionally clears `runc` so the test script can install `crun` in its place.

**Risks**
- `apt-get -y upgrade` reduces reproducibility over time.
- External script downloads (`install-cni`, `install-critools`) are not pinned here.
- Removing `runc` globally can hide assumptions in tests or break fallback flows.
- Heavy image build and broad dependency surface increase CI fragility/time.

**Study notes**
- Verify whether containerd `v2.1.1` is the required compatibility target for this test suite.
- Check what exact versions `script/setup/install-cni` and `install-critools` resolve to in practice.

---

## `sources/virtualization-containers/crun/tests/containerd/run-tests.sh`

**Purpose**
Builds `crun` from `/crun`, installs it as `/usr/bin/runc`, then runs containerd integration tests configured to use the `crun` flavor/runtime.

**Important symbols/config**
- Root guard: exits unless `id -u == 0`.
- `set -e` for fail-fast behavior.
- Build steps:
  - `./autogen.sh`
  - `./configure --enable-embedded-blake3 CFLAGS='-Wall -Wextra -Werror'`
  - `make -j "$(nproc)"`
  - `cp crun /usr/bin/runc` (runtime substitution)
- `ulimit -u unlimited` lifts process-count limit.
- `export PATH=$PATH:${PWD}/bin` (adds current dir’s `bin`).
- Test command:
  - `make RUNC_FLAVOR=crun TEST_RUNTIME=io.containerd.runc.v2 TESTFLAGS="-timeout 120m -no-criu -test.v" integration`

**Dependencies**
- `/crun` source tree must be mounted/present.
- Containerd source tree/Makefile expected in current working directory (from Dockerfile `WORKDIR`).
- Toolchain from Docker image (autotools, gcc, libs) and runtime privileges.

**Integration role**
Acts as entrypoint orchestrator: compiles `crun`, aliases it as `runc`, then invokes containerd’s integration target with explicit runtime/test flags to validate compatibility.

**Risks**
- Hard replacement of `/usr/bin/runc` may mask path/runtime selection issues.
- `CFLAGS='... -Werror'` can fail builds on warning-only compiler/env changes.
- `ulimit -u unlimited` can stress host/container resources during failures.
- Long timeout (`120m`) can tie up CI capacity.
- `-no-criu` skips checkpoint/restore coverage.

**Study notes**
- Confirm whether tests depend on `/usr/bin/runc` specifically or honor runtime path configs.
- Inspect containerd integration Make target to see how `RUNC_FLAVOR` and `TEST_RUNTIME` map into actual test matrix behavior.

