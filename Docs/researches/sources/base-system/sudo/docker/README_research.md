# Research: sources/base-system/sudo/docker/README

Source group: `group-008230-a665ab7f63ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/docker/README`

### Purpose
Documents how the `sudoproject` container images are built, tagged, and published to Docker Hub, including multi-architecture workflows and known runtime/testing caveats.

### Important Symbols / Configuration
- Registry namespace: `https://hub.docker.com/repositories`, user `sudoproject`.
- Tagging pattern:
  - Arch-specific tags like `latest.amd64`, `latest.i386`.
  - A required aggregate `latest` tag/manifest.
- Build examples:
  - `podman build --arch amd64|386 --pull -t sudoproject/debian:... docker/debian/latest`
- Publish flow:
  - `podman push` for per-arch images.
  - `podman manifest create/add` then push manifest for multi-arch.
- Security/runtime options:
  - `--security-opt=seccomp=unconfined` for bleeding-edge syscall mismatches.
  - `--cap-add SYS_PTRACE` for sanitizer/test compatibility.
  - `ASAN_OPTIONS=detect_leaks=0` as alternative mitigation.

### Dependencies
- Tooling: `podman` (noted as interchangeable with Docker in intent).
- Remote service: Docker Hub account/repo permissions (`podman login` may be required).
- Base Dockerfile templates: Debian/Fedora Dockerfiles in repo.

### Integration Role
Acts as operational guidance for maintainers/CI operators producing official sudo container images across distros/architectures, ensuring consumers can pull a stable `latest` multi-arch image while still supporting arch-pinned tags.

### Risks / Gotchas
- Missing/incorrect manifest updates can break multi-arch pulls for `latest`.
- Seccomp profile drift on bleeding-edge systems can cause container execution/build failures.
- Sanitizer-enabled test runs may fail due to ptrace restrictions in non-root containers.
- Disabling leak detection (`detect_leaks=0`) may hide real memory-leak issues.

### Study Notes
- Treat this as a release procedure doc: build per-arch → push per-arch → compose manifest → push manifest.
- Debian example is the canonical reference for dual-arch (`amd64` + `i386`) handling.
- Security/test flags are practical troubleshooting knobs, not default best-practice hardening.

