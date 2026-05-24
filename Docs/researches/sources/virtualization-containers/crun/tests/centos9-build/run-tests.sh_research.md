# Research: sources/virtualization-containers/crun/tests/centos9-build/run-tests.sh

Source group: `group-029471-196f3f4700ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/crun/tests/centos9-build/Dockerfile`

### Purpose
Defines a CentOS Stream 9 container image used to build (and indirectly sanity-check buildability of) `crun` under a specific distro/toolchain baseline.

### Important symbols/configuration
- `FROM quay.io/centos/centos:stream9`
- `yum --enablerepo='appstream' --enablerepo='baseos' --enablerepo='crb' install -y ...`
- Installs build toolchain + runtime/build headers (`gcc`, `autoconf/automake/libtool`, `libseccomp-devel`, `systemd-devel`, `criu-devel`, `glibc-static`, etc.).
- `COPY run-tests.sh /usr/local/bin`
- `ENTRYPOINT /usr/local/bin/run-tests.sh`

### Dependencies
- External base image: `quay.io/centos/centos:stream9`
- CentOS repos explicitly enabled: `appstream`, `baseos`, `crb`
- Build deps include protobuf-c/json-c/systemd/seccomp/cap/CRIU and Python3/Git.

### Integration role
Acts as the execution environment for `run-tests.sh`; likely used by CI or local containerized validation to ensure `crun` compiles on CentOS 9 with expected feature headers available.

### Risks
- No package version pinning: non-reproducible over time.
- Uses `yum` on stream repos; rolling stream updates can break builds unexpectedly.
- Heavy dependency set may hide optional-feature coupling (build passes only when many devel libs are present).

### Study notes
- Compare this dependency list with other distro build images to identify minimum vs “full feature” build requirements.
- Check whether CI matrix expects CentOS Stream drift tolerance or should pin image digest/package snapshots.

---

## FILE: `sources/virtualization-containers/crun/tests/centos9-build/run-tests.sh`

### Purpose
Performs two clean-from-scratch build passes of `crun` in `/crun`: one default (with systemd enabled if detected) and one explicitly `--disable-systemd`.

### Important symbols/configuration
- `set -e`: fail fast on first command error.
- `git config --global --add safe.directory /crun`: avoids Git safety refusal in containerized ownership scenarios.
- `git clean -fdx`: hard reset of working tree artifacts before each pass.
- `./autogen.sh` + `./configure --enable-embedded-blake3 CFLAGS='-Wall -Wextra -Werror'`
- Second configure adds `--disable-systemd`.
- `make -j "$(nproc)"` for parallel build.

### Dependencies
- Assumes source mounted at `/crun`.
- Requires autotools-generated build flow (`autogen.sh`, `configure`, `make`).
- Uses Git metadata/working tree (not a source tarball workflow).
- Relies on compilers and headers from Dockerfile.

### Integration role
Build-gate script for CentOS9 test image: validates strict-warning compile (`-Werror`) under two feature configurations, increasing confidence in portability when systemd integration is absent.

### Risks
- `git clean -fdx` is destructive inside repo path (safe in CI container, risky elsewhere).
- Build-only check: no runtime/unit/integration tests executed here.
- `-Werror` may cause fragility with newer compilers/warnings.
- No explicit `--disable` flags besides systemd; first pass behavior depends on ambient library presence.

### Study notes
- Treat as compile matrix smoke test, not behavioral test coverage.
- Useful to map configure-time feature toggles; consider adding explicit feature report/log capture for troubleshooting CI regressions.

