# Research: sources/virtualization-containers/crun/tests/centos10-build/run-tests.sh

Source group: `group-029470-ef43fe87a1a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/tests/centos10-build/Dockerfile`

**Purpose**  
Defines a CentOS Stream 10 build/test container image for `crun` CI-style validation, then delegates execution to `run-tests.sh`.

**Important Symbols / Configuration**  
- `FROM quay.io/centos/centos:stream10-development`: pins OS family and major stream used for compatibility testing.  
- `yum ... --enablerepo='appstream' --enablerepo='baseos' --enablerepo='crb' install -y ...`: explicitly enables required repos and installs full toolchain + runtime libs.  
- `COPY run-tests.sh /usr/local/bin`: injects test driver into image.  
- `ENTRYPOINT /usr/local/bin/run-tests.sh`: container start always runs test workflow.

**Dependencies**  
- Build stack: `make`, `automake`, `autoconf`, `libtool`, `gcc`, `gettext`, `git`, `python3`.  
- Runtime/lib features under test: `criu-devel`, `libcap-devel`, `systemd-devel`, `libseccomp-devel`, `protobuf-c(-devel)`, `json-c-devel`, `glibc-static`, `xz`.  
- Repo availability depends on CentOS Stream repo layout (`appstream/baseos/crb`).

**Integration Role**  
Acts as a reproducible environment for the companion script; likely used in CI or local containerized validation to confirm `crun` builds and passes `distcheck` on CentOS 10.

**Risks**  
- No version pinning on packages can introduce drift over time.  
- `yum` behavior/repo naming changes in Stream could break installs.  
- Broad dependency set increases surface for transient mirror/repo failures.

**Study Notes**  
- Presence of both `systemd-devel` and later non-systemd build path suggests intentional feature-matrix testing.  
- `glibc-static` hints at validating static-linking-sensitive parts during distribution checks.

---

## `sources/virtualization-containers/crun/tests/centos10-build/run-tests.sh`

**Purpose**  
Executes a clean, repeatable two-pass build + `distcheck` workflow for `crun`, covering both systemd-enabled and systemd-disabled configurations.

**Important Symbols / Configuration**  
- `set -e`: fail fast on any command error.  
- `cd /crun`: assumes project source is mounted/copied at this path.  
- `git config --global --add safe.directory /crun`: avoids Git safety refusal in containerized ownership scenarios.  
- `git clean -fdx`: hard reset of working tree artifacts between passes.  
- `./configure --enable-embedded-blake3 CFLAGS='-Wall -Wextra -Werror'`: enforces strict warnings and embedded blake3 mode.  
- First pass: `distcheck` with `DISTCHECK_CONFIGURE_FLAGS="--enable-embedded-blake3"`.  
- Second pass: reconfigure with `--disable-systemd`, rebuild, then `distcheck` (without extra distcheck flags).

**Dependencies**  
- Requires autotools bootstrap (`autogen.sh`) and standard build tools.  
- Needs `nproc` for parallelism.  
- Assumes all library headers/tools from Dockerfile are installed and discoverable by `configure`.

**Integration Role**  
Implements the actual test contract for the CentOS 10 build image: compile quality gate (`-Werror`) plus distribution-quality verification (`make distcheck`) across feature variants.

**Risks**  
- `git clean -fdx` is destructive; safe only in isolated CI/worktree contexts.  
- Parallel `make -j "$(nproc)"` can hide nondeterministic race issues or overload constrained runners.  
- In second `distcheck`, embedded blake3 is not explicitly passed via `DISTCHECK_CONFIGURE_FLAGS`; behavior depends on package defaults/config propagation.

**Study Notes**  
- Two-phase design is a compact feature-coverage strategy: baseline (systemd path) then reduced-dependency mode (`--disable-systemd`).  
- `-Werror` converts new compiler warnings into hard failures, useful for regression detection across toolchain updates.

