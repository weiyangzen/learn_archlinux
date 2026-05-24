# Research: sources/virtualization-containers/containerd/test/build-test-images.sh

Source group: `group-028628-cd5ce24f82a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/test/build-test-images.sh`

- **Purpose**: CI helper to build and push specific integration test images (`volume-copy-up`, `volume-ownership`) to a GCR project.
- **Important symbols/config**:
  - `PROJECT` (default `k8s-cri-containerd`) controls target registry prefix `gcr.io/${PROJECT}`.
  - Strict shell flags plus `xtrace` for debuggable CI logs.
  - Sources `build-utils.sh` (env/bootstrap/auth/deps) and `init-buildx.sh` (multi-arch buildx setup).
- **Dependencies**: `make`, Docker/buildx, `gcloud`/`gsutil` indirectly via sourced scripts, and `integration/images/*` Makefiles.
- **Integration role**: Sits in test release pipeline as the image publication step for integration fixtures.
- **Risks**:
  - Uses `|| true` on pushes, so genuine push failures can be masked as “already exists”.
  - Hard dependency on registry/project permissions and available Docker daemon/buildx state.
- **Study notes**: Compare image Makefile targets to verify whether “image exists” and other failures are distinguishable.

## `sources/virtualization-containers/containerd/test/build-utils.sh`

- **Purpose**: Shared pre-build bootstrap (auth, package install, optional PR-scoped deploy dir).
- **Important symbols/config**:
  - `PROJECT` default and `GOOGLE_APPLICATION_CREDENTIALS`-based `gcloud auth activate-service-account`.
  - `PULL_REFS` hashed into `DEPLOY_DIR` (stable per PR metadata).
- **Dependencies**: `gcloud`, `apt-get`, `sha1sum`, `awk`, Debian/Ubuntu package manager.
- **Integration role**: Common setup sourced by other test/build scripts before building or pushing artifacts.
- **Risks**:
  - Assumes root/package-manager availability; not portable across base images/distros.
  - Installs `libseccomp` at runtime, which can introduce CI nondeterminism (mirror/network drift).
- **Study notes**: Trace where `DEPLOY_DIR` is consumed (`build.sh`), and whether PR hash collisions/format changes in `PULL_REFS` matter.

## `sources/virtualization-containers/containerd/test/build.sh`

- **Purpose**: Build containerd CRI+CNI release artifact, rename/package it, then publish via `test/push.sh`.
- **Important symbols/config**:
  - Build target: `make ... cri-cni-release` with tags `seccomp no_btrfs no_devmapper no_zfs`.
  - `DEPLOY_DIR` defaulting logic (`containerd` or `containerd/<hash>`).
  - Version from `git describe --match 'v[0-9]*' --dirty='.m' --always`.
  - Temp `BUILDDIR` cleanup trap with safety guard (`/tmp/*`).
- **Dependencies**: repository `Makefile`, release symlink layout in `./releases`, `sed`, `git`, `mktemp`, and `test/push.sh`.
- **Integration role**: Main packaging/publish entrypoint for CI-distributed containerd test tarballs.
- **Risks**:
  - Filename rewriting via `sed` is convention-dependent; upstream naming changes can break push path silently.
  - Requires git metadata for version quality; shallow/non-tagged clones alter output semantics.
- **Study notes**: Validate expected `releases/` artifacts and naming contract with `cri-cni-release` target.

## `sources/virtualization-containers/containerd/test/init-buildx.sh`

- **Purpose**: Ensure Docker buildx uses a multi-arch-capable non-`docker` driver builder.
- **Important symbols/config**:
  - `DOCKER_CLI_EXPERIMENTAL=enabled`.
  - Builder detection from `docker buildx inspect`; exits early if suitable platforms/driver already present.
  - On Linux, runs pinned `multiarch/qemu-user-static@sha256:...` to register binfmt.
  - Recreates builder `containerd-buildkit-multiarch` and bootstraps it.
- **Dependencies**: Docker daemon with buildx plugin, privileged container run support, Linux `binfmt_misc` for emulation.
- **Integration role**: Environment normalizer for multi-platform image build/push flows.
- **Risks**:
  - Builder removal/recreation may disrupt concurrent local/CI builds sharing daemon.
  - Platform checks are grep-based string matching; output format changes could mis-detect readiness.
  - Pinned QEMU image digest is old; compatibility/security drift possible.
- **Study notes**: Check current buildx output format and whether per-job isolated Docker contexts are used in CI.

## `sources/virtualization-containers/containerd/test/push.sh`

- **Purpose**: Upload built tarball + checksum to GCS and optionally publish a `latest` version marker.
- **Important symbols/config**:
  - Defaults: `DEPLOY_BUCKET=k8s-staging-cri-tools`, `BUILD_DIR=_output`, `TARBALL=cri-containerd.tar.gz`, `LATEST=latest`.
  - `PUSH_VERSION` gate requires `VERSION`.
  - Validates existence of `${release_tar}` and `${release_tar}.sha256`.
- **Dependencies**: `gsutil`, sourced `utils.sh` (`create_ttl_bucket`), GCP credentials/permissions.
- **Integration role**: Final artifact publication primitive used by `build.sh` (and potentially other jobs).
- **Risks**:
  - Auto-creating bucket + public defaults can be surprising in restricted/org-policy environments.
  - No atomicity between tarball/checksum/latest updates; consumers may observe transient inconsistency.
- **Study notes**: Review downstream consumers of `latest` to confirm tolerance for eventual consistency.

## `sources/virtualization-containers/containerd/test/utils.sh`

- **Purpose**: Shared GCS utility library: log upload, TTL/public bucket creation, SHA-256 helper.
- **Important symbols/config**:
  - `upload_logs_to_gcs(bucket, dir, result)` uploads recursively and prints gcsweb URL.
  - `create_ttl_bucket(bucket)` creates bucket, applies 30-day lifecycle delete rule, sets public ACL/default ACL.
  - `sha256(file)` supports both `sha256sum` and `shasum -a256`.
- **Dependencies**: `gsutil`, `mktemp`, ACL/lifecycle permissions on GCS, checksum tools.
- **Integration role**: Common support used by publish/logging scripts across test pipeline.
- **Risks**:
  - Bucket made world-readable by default; potential data exposure if used for sensitive artifacts/logs.
  - ACL-based approach may conflict with uniform bucket-level access / newer IAM-only setups.
- **Study notes**: Confirm whether org enforces UBLA and whether scripts need IAM-based bucket policy handling.

