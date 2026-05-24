# Research: sources/virtualization-containers/libvirt/ci/integration-template.yml

Source group: `group-029528-c8196e1dcb5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/ci/README.rst`
- **Purpose:** Operator/developer guide for libvirt CI behavior, especially GitLab variable tuning, Cirrus bridging for non-Linux OSes, and Coverity scheduled scans.
- **Important symbols/configuration:** `RUN_PIPELINE*` variables are referenced conceptually; required secrets/vars are `CIRRUS_GITHUB_REPO`, `CIRRUS_API_TOKEN` (masked, not protected), `COVERITY_SCAN_PROJECT_NAME`, `COVERITY_SCAN_TOKEN`.
- **Dependencies:** External services and credentials for GitLab, GitHub, Cirrus CI, Coverity Scan; `cirrus-run` helper flow.
- **Integration role:** Human-facing bootstrap doc that explains why CI spans multiple systems and how to make GitLab pipelines trigger external checks transparently.
- **Risks:** Secret handling mistakes (unmasked token), stale/misconfigured GitHub mirror for Cirrus discovery, and confusion from split ownership between GitLab/Cirrus/Coverity.
- **Study notes:** Cross-check this doc against current `ci/gitlab.yml` and any Cirrus-related scripts to ensure variables and setup steps still match reality.

## `sources/virtualization-containers/libvirt/ci/gitlab.yml`
- **Purpose:** Top-level generated GitLab pipeline entrypoint defining workflow gating, global vars, a debug job, and includes for modular job files.
- **Important symbols/configuration:** `RUN_UPSTREAM_NAMESPACE`, `CONTAINER_UPSTREAM_NAMESPACE`, `FF_SCRIPT_SECTIONS`; `workflow.rules` suppress duplicate push pipelines with open MRs and suppress tag push pipelines; optional `debug` job gated by `RUN_DEBUG`.
- **Dependencies:** Included local templates (`container-templates.yml`, `build-templates.yml`, `sanity-checks.yml`, `containers.yml`, `builds.yml`); generated from `lcitool manifest ci/manifest.yml`.
- **Integration role:** Central control plane for when pipelines exist and which sub-pipeline definitions are loaded.
- **Risks:** Being auto-generated means manual edits can be lost; rule logic can unintentionally skip expected pipelines if event sources expand; reliance on included files for actual job behavior.
- **Study notes:** Trace effective rules in included YAMLs, especially how `RUN_PIPELINE`/fork logic is implemented at job-level after workflow creation.

## `sources/virtualization-containers/libvirt/ci/helper`
- **Purpose:** CLI utility for local CI-like operations: run CI jobs in containers, list registry images, and detect stale registry images.
- **Important symbols/configuration:** `Parser` subcommands (`run`, `list-images`, `check-stale`); container args (`target`, `--engine`, `--image-prefix`, `--image-tag`, `--lcitool-path`); GitLab args (`--namespace`, `--gitlab-uri`); `required_deps("git")` enforcing `GitPython`.
- **Dependencies:** Python stdlib, local `util.py`, `GitPython`, external `lcitool`, network access to GitLab API, local git repo state.
- **Integration role:** Developer tooling around the CI ecosystem, reusing `ci/jobs.sh` entrypoints through generated scripts and cloned workload directories.
- **Risks:** `os.getlogin()` can fail in some non-interactive environments; API calls assume reachable/open registry endpoints; stale-image deletion guidance is manual and token-sensitive; `_lcitool_run(self._args.job)` passes an unused parameter (harmless but confusing).
- **Study notes:** Validate behavior in detached shells/CI terminals, and check whether auth headers are needed for private registries in `util.py`.

## `sources/virtualization-containers/libvirt/ci/integration-template.yml`
- **Purpose:** Shared GitLab templates/anchors for integration-test jobs, optional upstream QEMU-from-source setup, and failure log collection.
- **Important symbols/configuration:** Anchors `&qemu-build-template`, `&collect-logs`; base template `.integration_tests`; variant `.integration_tests_upstream_qemu`; gate variable `LIBVIRT_CI_INTEGRATION`; artifacts retained `1 day` on failure.
- **Dependencies:** DNF packages (`libvirt-rpms`, `libvirt-perl-rpms`, `libvirt-python-rpms`), `ci/jobs.sh` `run_integration`, system tools (`sudo`, `coredumpctl`, `restorecon`, shell utils), network access for cloning QEMU.
- **Integration role:** Reusable scaffolding consumed by `integration.yml` concrete jobs.
- **Risks:** QEMU clone is unpinned (`--depth 1` default branch) so upstream changes can destabilize CI; heavy `sudo`/system mutation assumptions; log collection relies on path conventions and may silently miss data.
- **Study notes:** Confirm which concrete jobs actually extend `.integration_tests_upstream_qemu`; verify runner images have required SELinux and systemd tooling.

## `sources/virtualization-containers/libvirt/ci/integration.yml`
- **Purpose:** Concrete integration-test job declarations and dependency wiring for CentOS Stream/Fedora targets.
- **Important symbols/configuration:** Jobs `centos-stream-9-tests`, `fedora-43-tests`; hidden job `.fedora-43-upstream-qemu-tests`; runner tag variable `LIBVIRT_CI_INTEGRATION_RUNNER_TAG`; `needs` on local arch build plus cross-project artifacts from `libvirt-perl` and `libvirt-python` `master`.
- **Dependencies:** Included `ci/integration-template.yml`; specific runner tag availability; artifact-producing upstream jobs in sibling projects.
- **Integration role:** Connects integration execution to produced RPM artifacts and runner infrastructure.
- **Risks:** Coupling to `master` in other projects can create non-reproducible failures; hidden upstream-QEMU job currently extends `.integration_tests` (not `.integration_tests_upstream_qemu`), which may indicate misconfiguration if QEMU-from-source was intended.
- **Study notes:** Check whether another file instantiates the upstream-QEMU variant, and whether artifact refs should pin commit/branch alignment.

## `sources/virtualization-containers/libvirt/ci/jobs.sh`
- **Purpose:** Shell function library implementing build/test/codestyle/potfile/rpmbuild/website/integration job logic used by CI and local helper flows.
- **Important symbols/configuration:** `run_cmd` wrappers; `run_meson_setup`, `run_build`, `run_test`, `run_rpmbuild`, `run_integration`; env knobs `MESON_OPTS`, `MESON_ARGS`, `BUILD_ARGS`, `TEST_ARGS`, `CROSS`; non-interactive verbosity via `VIR_TEST_VERBOSE`/`VIR_TEST_DEBUG`.
- **Dependencies:** `meson`, `ninja` flow, `rpmbuild`, `git`, `sudo`, `pip3`, `avocado`, `augtool`, `systemctl`, `virsh`, network clone of `libvirt-tck`.
- **Integration role:** Execution backbone invoked from GitLab job scripts and the Python helper.
- **Risks:** Script assumes privileged/systemd-capable environment; mutates host config/services during integration; potential typo in `SCRATCH_DIR` fallback assignment (`...$GIT_ROOT/ci/scratch)`), which looks syntactically suspicious and should be verified in-tree.
- **Study notes:** Validate shellcheck coverage and run-path differences between containerized jobs and VM integration runners.

## `sources/virtualization-containers/libvirt/ci/manifest.yml`
- **Purpose:** Declarative CI target matrix used by `lcitool` to generate GitLab CI config/templates.
- **Important symbols/configuration:** `projects`, GitLab namespace/project, per-target job attributes (`arch`, `suffix`, `allow-failure`, `containers`, `builds`, `variables`, `artifacts`), OS-specific env tweaks (e.g., macOS `PATH_EXTRA`, sanitizer flags on `ubuntu-2604 -clang`).
- **Dependencies:** `lcitool` generator and template stack; container definitions matching target names.
- **Integration role:** Source-of-truth for platform/arch coverage and policy knobs that feed generated CI YAML.
- **Risks:** Matrix drift can occur if downstream integration/job files reference targets not aligned with manifest; many `builds:false/containers:false` entries require clear intent to avoid false coverage assumptions.
- **Study notes:** Map manifest entries to generated jobs to ensure each critical architecture has expected build/test depth.

## `sources/virtualization-containers/libvirt/ci/util.py`
- **Purpose:** Lightweight helpers for GitLab container registry API interaction and stale-image detection.
- **Important symbols/configuration:** `get_registry_uri()`, `get_registry_images()`, `get_dockerfiles()`, `get_registry_stale_images()`; image name normalization by stripping `ci-` prefix.
- **Dependencies:** Python stdlib (`urllib`, `json`, `pathlib`), network access to GitLab API, local `containers/*.Dockerfile` layout.
- **Integration role:** Shared utility consumed by `ci/helper` for listing images and cleanup analysis.
- **Risks:** No explicit HTTP error handling/pagination beyond `per_page=100`; assumes registry image names always begin with `ci-`; stale detection depends on exact Dockerfile stem-name parity.
- **Study notes:** Add robustness checks for auth failures and multi-page registries if image count grows.

