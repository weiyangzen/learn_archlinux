# Research: sources/virtualization-containers/buildah/contrib/cirrus/logcollector.sh

Source group: `group-027247-cda0a90b5ef7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/contrib/cirrus/bors-ng.png`
- **Purpose**: Binary PNG asset in CI contrib folder; likely documentation/UI artifact related to `bors-ng`.
- **Important symbols/config**: Not source code. Metadata in dump indicates PNG with EXIF/ICC chunks and a `Comment` showing “Created with GIMP”.
- **Dependencies**: Image tooling/viewers only.
- **Integration role**: Passive static asset; does not affect shell CI flow directly.
- **Risks**: Large binary blobs can bloat repo history; opaque changes are hard to review.
- **Study notes**: If needed, inspect via `file`, `identify`, or render locally to confirm intended usage and where it is referenced.

### `sources/virtualization-containers/buildah/contrib/cirrus/build.sh`
- **Purpose**: CI build entrypoint for compiling/installing Buildah from source.
- **Important symbols/config**:
  - `set -e` strict fail-fast.
  - `source .../lib.sh` for shared env/functions.
  - `req_env_vars IN_PODMAN IN_PODMAN_NAME GOSRC`.
  - `remove_packaged_buildah_files` to avoid distro-buildah conflicts.
  - `IN_PODMAN` branch: either re-exec inside container (`in_podman`) or run host build/install (`make clean all`, `make install PREFIX=/usr`, `./bin/buildah info`).
- **Dependencies**: Go toolchain, GNU make, Podman path (`in_podman`), automation helpers (`showrun`, `req_env_vars`).
- **Integration role**: Produces tested binary before later test phases.
- **Risks**: Recursive container invocation can be confusing; hardcoded install prefix and file deletion can be destructive outside disposable CI.
- **Study notes**: Trace with `IN_PODMAN=true/false` to understand host-vs-container parity.

### `sources/virtualization-containers/buildah/contrib/cirrus/lib.sh`
- **Purpose**: Central CI utility library: env bootstrap, runtime wrappers, registry setup, rootless setup, and helper functions.
- **Important symbols/config**:
  - Global export window via `set -a`/`set +a`.
  - Environment normalization: `USER`, `HOME`, `UID`, `GOPATH`, `GOSRC`, `PATH`, Cirrus IDs.
  - External automation hook: `/etc/automation_environment` and `$AUTOMATION_LIB_PATH/common_lib.sh`.
  - Env pass-through controls: `PASSTHROUGH_ENV_*`, `SECRET_ENV_RE`, `passthrough_envars`.
  - Key functions: `remove_packaged_buildah_files`, `in_podman`, `execute_local_registry`, `verify_local_registry`, `setup_rootless`.
- **Dependencies**: Podman, git, go, systemd/sshd, openssl, htpasswd, nc, distro package managers, automation `common_lib.sh` functions (`die`, `warn`, `msg`, `showrun`, `req_env_vars`, `err_retry`).
- **Integration role**: Foundation for `build.sh`, `setup.sh`, `test.sh`, `logcollector.sh`; defines shared behavior across CI stages.
- **Risks**: High privilege operations (`--privileged`, cgroup mounts, user/group creation, file deletions) assume ephemeral CI VM; unsafe on non-CI hosts.
- **Study notes**: This is the control-plane script; understand it first before debugging any Cirrus task behavior.

### `sources/virtualization-containers/buildah/contrib/cirrus/logcollector.sh`
- **Purpose**: Post-failure/diagnostic collector dispatching targeted logs/info by subcommand.
- **Important symbols/config**:
  - Requires `CI`, `GOSRC`, `OS_RELEASE_ID`.
  - Subcommands: `audit`, `df`, `journal`, `podman`, `buildah_version`, `buildah_info`, `golang`, `packages`.
  - Distro-aware package query selection (`rpm` vs `dpkg-query`), Fedora-version conditional for `aardvark-dns`/`netavark`.
- **Dependencies**: `lib.sh` helpers, journalctl, podman, go, package manager query tools.
- **Integration role**: Standardized artifact/log extraction for CI observability.
- **Risks**: Missing log paths or package names across distro versions can reduce signal; dies on unknown args.
- **Study notes**: Good place to extend when adding new CI diagnostics.

### `sources/virtualization-containers/buildah/contrib/cirrus/setup.sh`
- **Purpose**: CI environment preparation (OS-specific setup, registry readiness, rootless setup, optional podman-next path).
- **Important symbols/config**:
  - Requires `OS_RELEASE_ID`, `OS_RELEASE_VER`, `GOSRC`, `IN_PODMAN_IMAGE`, `CIRRUS_CHANGE_TITLE`.
  - Sets git safe.directory globally.
  - Optional Fedora `CI:NEXT` flow gated to draft PRs.
  - OS branching:
    - Fedora: force `crun`, set SELinux boolean when containerized.
    - Debian: optional cached Docker package install for conformance.
  - Privilege branching via `PRIV_NAME` (`root`/`rootless`) with `setup_rootless`.
  - Starts/validates local registry (`execute_local_registry`), applies VM I/O scheduler workaround.
  - If `IN_PODMAN=true`, prepares and commits a setup container image.
- **Dependencies**: `lib.sh` functions, git, dnf/dpkg, modprobe, podman, local registry cache helper.
- **Integration role**: Precondition stage before build/test; ensures deterministic runtime assumptions.
- **Risks**: System-wide mutable actions (`/etc/containers/containers.conf`, scheduler writes, package upgrades) are invasive; intended only for disposable CI VMs.
- **Study notes**: `CI:NEXT` and rootless branches are major behavior pivots when reproducing failures.

### `sources/virtualization-containers/buildah/contrib/cirrus/test.sh`
- **Purpose**: CI test runner with rootless re-exec logic and test-flavor dispatch.
- **Important symbols/config**:
  - Requires `IN_PODMAN`, `IN_PODMAN_NAME`, `GOSRC`, and one positional arg.
  - Rootless handling:
    - If root and `PRIV_NAME=rootless`: remove `/var/lib/cni`, adjust permissions, `exec ssh rootlessuser@localhost .../test.sh`.
    - If non-root: source `/home/$ROOTLESS_USER/ci_environment`.
  - `IN_PODMAN=true`: clean and rerun inside container via `in_podman`.
  - Native path runs `make`, `make install.tools`, then dispatches:
    - `validate`: upstream remote + lint + validate with computed epoch.
    - `unit`: conditional `-race` on non-PR builds.
    - `conformance`: Debian-only, enable docker service, run conformance tests.
    - `integration`: integration tests.
- **Dependencies**: SSH/sshd, make, go tools, podman (container mode), docker (conformance on Debian), shared helper funcs.
- **Integration role**: Main execution stage for quality gates.
- **Risks**: SSH-based re-exec can hide env mismatches; destructive cleanup/chown assumes CI isolation; conformance depends on docker availability.
- **Study notes**: Test behavior is primarily determined by `$1`, `PRIV_NAME`, and `IN_PODMAN`.

### `sources/virtualization-containers/buildah/contrib/cirrus/timestamp.awk`
- **Purpose**: Prefix piped log lines with relative elapsed time and emit START/END markers.
- **Important symbols/config**:
  - `STARTTIME=systime()` in `BEGIN`.
  - Per-line output format: `[%+05ds] <line>`.
  - END summary includes total duration.
- **Dependencies**: AWK runtime; intended for pipeline use (`command |& awk -f timestamp.awk`).
- **Integration role**: Improves CI log readability and coarse performance timing.
- **Risks**: Second-level granularity only; does not preserve original timestamps.
- **Study notes**: Lightweight and portable; useful for quickly spotting stalls in long CI steps.

