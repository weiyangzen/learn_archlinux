# Research: sources/virtualization-containers/qemu/.gitlab-ci.d/cirrus/freebsd-14.vars

Source group: `group-036054-bdd0d495b167`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/.gitlab-ci.d/cirrus/README.rst`

- **Purpose**: Explains why QEMU uses Cirrus CI (to cover non-Linux targets like FreeBSD/macOS) and how GitLab CI triggers Cirrus jobs via `cirrus-run`.
- **Important symbols/config**:
  - Required GitLab CI variables: `CIRRUS_GITHUB_REPO`, `CIRRUS_API_TOKEN`.
  - Security requirement: `CIRRUS_API_TOKEN` must be **Masked** and should not be **Protected**.
- **Dependencies**:
  - GitHub repo existence (can be minimal/stale).
  - Cirrus CI GitHub app enabled.
  - Cirrus account/API token.
  - Optional bootstrap: empty `.cirrus.yml` on GitHub fork for project recognition.
- **Integration role**: Operational bridge between GitLab pipeline and Cirrus-hosted builds; keeps output visible in main GitLab CI dashboard.
- **Risks**:
  - Token leakage enables CI impersonation.
  - Misconfigured variable protection can block non-protected branch runs.
  - Setup spans multiple services (GitLab/GitHub/Cirrus), so onboarding failure points are high.
- **Study notes**:
  - This is process documentation, not execution logic.
  - Cross-reference with actual trigger job definitions (likely nearby `cirrus.yml`) when debugging missing Cirrus runs.

## FILE: `sources/virtualization-containers/qemu/.gitlab-ci.d/cirrus/build.yml`

- **Purpose**: Cirrus task template for provisioning VM, installing deps, cloning the exact Git commit, building QEMU, and running configured test targets.
- **Important symbols/config**:
  - Template placeholders: `@CIRRUS_VM_*@`, `@UPDATE_COMMAND@`, `@INSTALL_COMMAND@`, `@PKGS@`, `@CONFIGURE_ARGS@`, `@TEST_TARGETS@`, etc.
  - Env passthrough of GitLab metadata: `CI_REPOSITORY_URL`, `CI_COMMIT_REF_NAME`, `CI_COMMIT_SHA`.
  - `timeout_in: 60m` (explicitly set shorter than related GitLab timeout).
  - `--enable-werror` enforces warnings as build failures.
- **Dependencies**:
  - Git, configure/meson flow, make/gmake, `sysctl -n hw.ncpu`.
  - OS package manager and package list injected via variables.
  - Optional PyPI install path using `@PIP3@` and `@PYTHON@`.
- **Integration role**:
  - Core execution unit used by Cirrus jobs launched from GitLab.
  - Coupled to `.vars` files that fill package/tool paths per platform.
- **Risks**:
  - Removing `EXTERNALLY-MANAGED` modifies Python stdlib state to permit pip installs; fragile across distro policy changes.
  - `git clone --depth 100` + fetch/reset is deterministic to SHA, but may still fail if ref history is unusual.
  - `--enable-werror` can create churn from compiler/version-specific warnings.
- **Study notes**:
  - Failure diagnostics rely mainly on `config.log` and `meson-log.txt` artifacts.
  - Placeholder expansion source should be identified before editing this file directly.

## FILE: `sources/virtualization-containers/qemu/.gitlab-ci.d/cirrus/freebsd-14.vars`

- **Purpose**: Auto-generated variable set for FreeBSD 14 Cirrus jobs (tool paths, package manager, package list, Python/pip, build tools).
- **Important symbols/config**:
  - `PACKAGING_COMMAND='pkg'`
  - Tool path pins: `MAKE`, `NINJA`, `PYTHON`, `PIP3`, `CCACHE`.
  - `PKGS` is a broad dependency set for QEMU build/test features.
  - Marked auto-generated via `lcitool variables freebsd-14 qemu`.
- **Dependencies**:
  - FreeBSD `pkg` ecosystem package naming/versioning.
  - `/usr/local/bin/*` path assumptions.
- **Integration role**:
  - Supplies concrete values consumed by templated Cirrus build logic.
  - Platform-specific dependency contract for FreeBSD job reproducibility.
- **Risks**:
  - Package renames/removals in FreeBSD repos can break install step.
  - Manual edits risk divergence from `lcitool` source-of-truth.
- **Study notes**:
  - Treat as generated artifact; prefer regenerating with `lcitool` instead of hand-tuning.
  - Useful for quickly auditing enabled optional QEMU features by dependency presence.

## FILE: `sources/virtualization-containers/qemu/.gitlab-ci.d/cirrus/macos-14.vars`

- **Purpose**: Auto-generated variable set for macOS 14 Cirrus jobs, equivalent role to FreeBSD vars but for Homebrew-based environments.
- **Important symbols/config**:
  - `PACKAGING_COMMAND='brew'`
  - Tool path pins under `/opt/homebrew/bin` (`MAKE`, `NINJA`, `PYTHON`, `PIP3`, `CCACHE`).
  - `PYPI_PKGS` includes Python libs (`PyYAML`, `numpy`, `pillow`, `sphinx`, etc.), unlike FreeBSD file where this is empty.
- **Dependencies**:
  - Homebrew package availability and naming.
  - Python package installability via pip on runner image.
- **Integration role**:
  - Platform specialization layer feeding the shared Cirrus build template.
  - Encodes macOS dependency surface for feature coverage and docs/test tooling.
- **Risks**:
  - `/opt/homebrew` path assumption can be architecture/image-specific.
  - Brew formula churn may cause periodic CI breakage.
  - Mixed brew + pip dependency management increases drift potential.
- **Study notes**:
  - Also generated by `lcitool`; preserve generator workflow.
  - Compare with FreeBSD vars to understand intentional platform deltas (not accidental drift).

