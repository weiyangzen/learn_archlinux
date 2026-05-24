# Research: sources/virtualization-containers/crun/tests/oci-validation/run-tests.sh

Source group: `group-029477-d1eaa63cf82e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/crun/tests/oci-validation/Dockerfile`

**Purpose**
- Defines a Fedora-based test image for running `crun` OCI validation tests in a controlled environment.
- Bakes in build/test toolchain and delegates execution to `run-tests.sh`.

**Important symbols/configuration**
- `ENV GOPATH=/root/go`: Go workspace for building Go-based tools.
- `ENV PATH=...:/root/go/bin:...`: Ensures installed Go binaries are discoverable.
- `dnf install ...`: Installs C build stack, OCI/runtime deps, and Perl TAP tooling (`perl-Test2-Harness`).
- `ENTRYPOINT /usr/local/bin/run-tests.sh`: Container always executes test orchestration script.

**Dependencies**
- Base image: `quay.io/fedora/fedora:latest` (floating tag).
- System packages include toolchain (`gcc`, `make`, `autoconf`, `automake`, `libtool`), runtime libs (`libseccomp-devel`, `libselinux-devel`, `json-c-devel`, `systemd-devel`), Go, Python, and test harness components.

**Integration role**
- Serves as the reproducible CI-like environment for the `tests/oci-validation` workflow.
- Pairs directly with `run-tests.sh` to build `crun`, install runtime-tools, and execute validation suites.

**Risks**
- `fedora:latest` can introduce nondeterminism over time (package/version drift).
- Broad package set increases build surface and potential breakage from upstream repo changes.
- PATH contains a double `::`, usually harmless but untidy.

**Study notes**
- If reproducibility matters, pin Fedora image/tag and possibly key package versions.
- This container expects an external `/crun` source mount/context (implied by script behavior).

---

## FILE: `sources/virtualization-containers/crun/tests/oci-validation/run-tests.sh`

**Purpose**
- End-to-end orchestration: build `crun`, fetch/build `runtime-tools`, then run selected OCI validation tests.

**Important symbols/configuration**
- `set -e -x`: fail-fast with command tracing.
- Root check (`id -u == 0`): hard requirement.
- Build flow in `/crun`: `autogen.sh -> configure --enable-embedded-blake3 -> make`.
- Clones `opencontainers/runtime-tools` (depth=1), builds `tool`, installs it.
- Environment:
  - `GOCACHE=/var/tmp/gocache`
  - `TMPDIR=/var/tmp`
  - `XDG_RUNTIME_DIR=/run`
  - `RUNTIME=/crun/crun`
  - `TAPTOOL=yath`
- `VALIDATION_TESTS` dynamically filtered from `make print-validation-tests`, excluding known flaky/host-sensitive tests.

**Dependencies**
- Requires git network access to GitHub for `runtime-tools`.
- Assumes `/crun` exists and is a git repo with autotools build scripts and relevant make targets.
- Depends on TAP/yath-based test execution pipeline.

**Integration role**
- Primary executable for the OCI validation test job (invoked by Docker `ENTRYPOINT`).
- Bridges local `crun` build artifacts with external OCI runtime validation tooling.

**Risks**
- External clone at runtime introduces network and upstream-head instability.
- Test exclusion list may hide regressions in skipped areas.
- Host/kernel/cgroup environment still influences outcomes despite skips.
- `git clean -fdx` is destructive inside `/crun` workspace (acceptable in ephemeral CI, risky otherwise).

**Study notes**
- Key make targets to trace in repo: `print-validation-tests`, `runtimetest`, `validation-executables`, `localvalidation`.
- Skip rationale comments are useful provenance for historical flakiness and environment constraints.

