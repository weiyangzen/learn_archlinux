# Research: sources/graphics/mesa/.gitlab-ci/container/windows/gitlab-ci.yml

Source group: `group-020562-f9ba05efcd3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/.gitlab-ci/container/windows/gitlab-ci.yml`

### Purpose
Defines Mesa’s **native Windows container-image CI pipeline** (MSVC toolchain path), separate from Linux/freedesktop templates due to Windows limitations (no Docker-in-Docker/Podman-native flow). It builds and publishes Windows images via PowerShell, then reuses those images in downstream jobs.

### Important symbols / configuration
- `.windows-docker-msvc`: shared variable template for image naming.
  - `MESA_IMAGE`: target image in current project registry.
  - `MESA_UPSTREAM_IMAGE`: fallback/upstream registry path.
- `.windows_container_build`: common Windows container build job template.
  - Extends `.container`, `.windows-docker-msvc`, `.windows-shell-tags`.
  - Uses Windows-specific rulesets and disables Unix `before_script`.
  - Runs `.\.gitlab-ci\windows\mesa_container.ps1 ...` to build/push.
  - Forces `GIT_STRATEGY: fetch` and sets default `MESA_BASE_IMAGE: None`.
- Concrete build-image jobs:
  - `windows_msvc`: base MSVC image (`Dockerfile_msvc`, base `mcr.microsoft.com/windows/server:ltsc2022`).
  - `windows_build_msvc`: build image (`Dockerfile_build`), based on `windows_msvc`; long timeout; `needs windows_msvc`.
  - `windows_test_msvc`: test image (`Dockerfile_test`), also based on `windows_msvc`; long timeout; `needs windows_msvc`.
- Consumer templates:
  - `.use-windows_build_msvc`: runs jobs inside built Windows build image; needs `sanity` and `windows_build_msvc`.
  - `.use-windows_test_msvc`: same pattern for test image.

### Dependencies
- External GitLab templates/anchors referenced but not defined here:
  - `.container`, `.windows-docker-tags`, `.windows-shell-tags`
  - `.common-rules`, `.microsoft-farm-container-rules`, `.microsoft-farm-rules`, `.container-rules`
- Script dependency: `.gitlab-ci/windows/mesa_container.ps1`.
- Registry/auth variables: `CI_REGISTRY*`, `CI_REGISTRY_IMAGE`, `FDO_UPSTREAM_REPO`.
- Tag vars: `WINDOWS_X64_MSVC_TAG`, `WINDOWS_X64_BUILD_TAG`, `WINDOWS_X64_TEST_TAG`.
- Base image dependency: Microsoft LTSC2022 Windows container image.

### Integration role
Acts as the **Windows image production layer** for CI: first produces versioned MSVC/build/test container images, then exposes reusable `.use-*` templates so later compile/test jobs run in the prepared Windows environments.

### Risks
- Heavy reliance on external anchors/rules; breakage if upstream templates change.
- Tag composition (`MSVC--BUILD/TEST`) can create cache or traceability confusion if tags drift.
- Optional `needs` may allow pipeline progress with missing prerequisites, potentially hiding failures.
- Long-running jobs (`2h30m`) indicate cost/time pressure and timeout fragility.
- Windows-specific script path is single-point-of-failure for build/push logic.

### Study notes
- Trace where `.use-windows_build_msvc` / `.use-windows_test_msvc` are extended to see actual compile/test workloads.
- Inspect `mesa_container.ps1` for retry, auth, push policy, and error handling details.
- Verify how `optional: true` in `needs` is intended in this repo’s failure policy.
- Compare with Linux container flow to identify feature parity gaps (caching, reproducibility, rule coverage).

