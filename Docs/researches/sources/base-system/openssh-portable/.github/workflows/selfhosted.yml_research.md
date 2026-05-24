# Research: sources/base-system/openssh-portable/.github/workflows/selfhosted.yml

Source group: `group-004275-e70a24aa69ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/.github/workflows/c-cpp.yml`
- **Purpose**: Main cross-platform CI for OpenSSH Portable on GitHub-hosted runners; validates build + regress tests across Linux/macOS/Windows and many compiler/crypto/runtime permutations.
- **Key symbols/config**:
  - Trigger path filters for C/H/m4/sh/Makefile/configure + CI scripts.
  - `matrix.target` + `matrix.config` drive very large coverage set.
  - Repo variables: `RUN_ONLY_TARGET_CONFIG`, `LTESTS`, `TEST_SSH_TRACE`.
  - `EPHEMERAL_VM=yes` env; OpenSSL 3 ABI re-test block for `openssl-3*` configs.
- **Dependencies**:
  - Local scripts: `.github/setup_ci.sh`, `configure.sh`, `run_test.sh`, `install_libcrypto.sh`.
  - Actions: `actions/checkout@main`, `actions/upload-artifact@main`, `cygwin/cygwin-install-action@master`.
  - Toolchain/autotools (`autoreconf`, `make`), Cygwin on Windows.
- **Integration role**: This is the primary PR/push gate for portability and crypto-library compatibility breadth; artifact upload supports failure triage (`config.h`, logs).
- **Risks**:
  - Uses floating action refs (`@main`, `@master`) and broad matrix size; can cause nondeterminism and long CI times.
  - `RUN_ONLY_TARGET_CONFIG` intentionally hard-fails non-matching jobs, which can look like widespread failures if mis-set.
  - Crypto version list is maintenance-heavy and can drift from available upstream tarballs/branches.
- **Study notes**:
  - Best entry points for behavior are `.github/configs/*` and the three helper scripts.
  - The matrix is split between baseline OS coverage and targeted feature/crypto/sanitizer stress configs.

### `sources/base-system/openssh-portable/.github/workflows/cifuzz.yml`
- **Purpose**: OSS-Fuzz CIFuzz integration to build and run fuzzers during push/PR.
- **Key symbols/config**:
  - Single `Fuzzing` job on `ubuntu-latest`.
  - `oss-fuzz-project-name: openssh`, `fuzz-seconds: 600`, `language: c++`, `dry-run: false`.
  - Uploads `./out/artifacts` on failure if build succeeded.
- **Dependencies**:
  - `google/oss-fuzz/infra/cifuzz/actions/build_fuzzers@master`.
  - `google/oss-fuzz/infra/cifuzz/actions/run_fuzzers@master`.
  - `actions/upload-artifact@main`.
- **Integration role**: Complements functional regress suite with short fuzzing passes for memory-safety/parser edge-case detection.
- **Risks**:
  - 600s fuzz window is shallow for coverage depth; catches regressions but not exhaustive fuzzing.
  - Floating action refs (`@master`, `@main`) add supply/behavior drift risk.
- **Study notes**:
  - Fuzzer definitions live in OSS-Fuzz project config (outside this file); this workflow is only orchestration.

### `sources/base-system/openssh-portable/.github/workflows/selfhosted.yml`
- **Purpose**: Deep portability CI for the dedicated self-hosted repo (`openssh-portable-selfhosted`) across many legacy/rare OS/arch targets, including VM and remote hosts.
- **Key symbols/config**:
  - Runs only when `github.repository == 'openssh/openssh-portable-selfhosted'`.
  - Rich env derivation from `matrix.host` (`VM`, `SSHFS`, `EPHEMERAL`, `PERSISTENT`, `REMOTE`, `BIGENDIAN`).
  - Large matrix: libvirt ephemeral VMs, persistent Windows, native ARM/ARM64, remote exotic targets.
  - Special “bigendian interop” stages build on host and execute selective crypto interop tests remotely.
- **Dependencies**:
  - Custom runner utilities: `vmshutdown`, `vmstartup`, `vmrun`, `sshfs_mount`, `fusermount`.
  - Project scripts: `./.github/configure.sh`, `./.github/run_test.sh`.
  - Self-hosted runner labels and infra conventions are required.
- **Integration role**: Provides coverage impossible on standard GH runners; validates behavior on old BSD/Solaris/AIX/OpenWRT and endian/arch corner cases.
- **Risks**:
  - Heavy infra coupling: failures can be environment/orchestration issues rather than code defects.
  - Long timeout (`600` min) + broad matrix can backlog runner capacity.
  - SSHFS mount/unmount reliability and permission handoffs are fragile points.
- **Study notes**:
  - Understand `vmrun` semantics and runner label mapping first; most workflow behavior depends on those external helpers.
  - Big-endian interop path is a targeted workaround for cross-endian test execution constraints.

### `sources/base-system/openssh-portable/.github/workflows/upstream.yml`
- **Purpose**: Self-hosted OpenBSD-focused upstream-style validation on `master` pushes, building/testing from OpenBSD source tree layout.
- **Key symbols/config**:
  - Trigger: `push` to `master` with source-path filters.
  - Matrix across OpenBSD snapshot targets (`obsdsnap*`) and configs (`default`, `kerberos5`, `without-openssl`; `ubsan` commented out).
  - Updates `/usr/src` via `git pull` or `cvs up` fallback, then builds `usr.bin/ssh`, `usr.bin/nc`, and runs `/usr/src/regress/usr.bin/ssh`.
- **Dependencies**:
  - Self-hosted VM helpers: `vmstartup`, `vmshutdown`, `sshfs_mount`, `vmrun`.
  - OpenBSD base build toolchain and source tree conventions.
  - `actions/checkout@main`, artifact uploads.
- **Integration role**: Bridges portable repo changes against OpenBSD upstream build/test workflow expectations on snapshot-like environments.
- **Risks**:
  - Depends on mutable external `/usr/src` state and network updates during CI (less reproducible).
  - Potential typo in step name `make tests\`` (trailing backtick) is harmless to execution but signals YAML hygiene issue.
  - Only runs on `master` push, so PR-time coverage from this path is absent.
- **Study notes**:
  - Useful for spotting drift between portable-layer assumptions and current OpenBSD source/regress behavior.
  - `without-openssl` and `kerberos5` branches show exact upstream make-flag toggles.

### `sources/base-system/openssh-portable/.github/workflows/vm.yml`
- **Purpose**: GitHub-hosted VM-based CI for non-Linux portability (DragonFlyBSD, FreeBSD, NetBSD, OmniOS, OpenBSD, Solaris) plus an OpenBSD-current upstream snapshot job.
- **Key symbols/config**:
  - Triggered on push/PR path filters; supports repo variable `RUN_ONLY_PLATFORM`.
  - Separate jobs per platform family with per-release matrices.
  - Typical flow: `autoreconf` → VM action bootstrap (`vmactions/*-vm@v1`) → create `builder` user/sudo/doas → configure/build/test; many jobs include PAM-specific second pass.
  - Special `openbsd-current-upstream` job does snapshot sysupgrade caching + sparse checkout of `openbsd/src` ssh/nc/regress.
- **Dependencies**:
  - Third-party actions: `vmactions/*-vm@v1`, `actions/cache@v4`, `actions/cache/save@v4`, `actions/upload-artifact@main`.
  - Per-OS package managers and privilege tools (`pkg`, `pkg_add`, `sudo`, `doas`, `pfexec`).
  - Network access for package/source fetching.
- **Integration role**: Extends CI surface beyond mainstream Linux/macOS/Windows, catching OS-specific toolchain/auth/PAM regressions early.
- **Risks**:
  - Significant runtime and flakiness exposure from VM boot/package mirrors/network.
  - Security posture tradeoff: many prepare steps grant passwordless escalation for test user.
  - Uses floating refs (`@main`) for some actions.
- **Study notes**:
  - `openbsd-current-upstream` is conceptually distinct from other jobs: it tests latest OpenBSD snapshot + upstream source, not just portable repo code.
  - PAM subflows are high-value for auth-path regressions; compare `t-exec` env flags across OS jobs for behavior differences.

