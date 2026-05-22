# Research: sources/base-system/btrfs-progs/.github/workflows/image-build-test.yml

## Purpose
Validate cross-distro/backward-compatibility builds by running `test-build` inside prebuilt Docker images.

## Important Symbols/Config
- Workflow name: `CI image tests`.
- Trigger: `push` on `ci/**`, `devel`, `release-test`, `master`.
- Job-per-image model, including:
- CentOS 8, RockyLinux 9, AlmaLinux 10, openSUSE Leap 15.3/16.0.
- musl x86_64 and musl i386 (with runner pin `ubuntu-22.04` for 32-bit issue).
- openSUSE Tumbleweed plus crypto backend variants (`libgcrypt`, `libsodium`, `libkcapi`, `botan`, `openssl`).
- Many jobs run both baseline and `--enable-experimental` variants.
- All builds invoke docker image command pattern: `./test-build $GITHUB_REF_NAME ...`.

## Dependencies
- Docker images under `kdave/*` namespace.
- Ubuntu GitHub runners with Docker access (`sudo docker run`).
- No in-workflow local source build; relies on image tooling.

## Integration Role
Expands distro/libc/crypto backend confidence beyond native runner environment, catching portability/configure regressions.

## Risks
- Images are pulled and may be slightly stale per workflow comment.
- External image maintenance becomes a single point of CI fidelity.
- No explicit artifact capture for failed container runs reduces postmortem detail.

## Study Notes
- This workflow is portability-focused and intentionally decoupled from local apt-based CI setup.
