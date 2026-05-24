# Research: sources/input/libinput/.gitlab-ci/scanbuild-wrapper.sh

Source group: `group-022648-6d7557b88364`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libinput/.gitlab-ci/ci.template`

- **Purpose:** Jinja-templated source of GitLab CI pipeline; generates the committed `.gitlab-ci.yml` via `ci-fairy generate-template`.
- **Important symbols/config:**
  - `include` with pinned `freedesktop/ci-templates` SHA (`.templates_sha`).
  - `workflow.rules` split pre-merge/merge/post-merge behavior and runner priority tags.
  - Stage model: `sanity check`, `prep`, `build`, VM test suites, distro matrix, deploy, image cleanup.
  - Distro-driven loops generate `container-prep`, `container-clean`, distro builds, VM suites, valgrind suites.
  - Key knobs: `MESON_ARGS`, `NINJA_ARGS`, `MESON_TEST_ARGS`, distro package/tag vars, runner tag vars.
- **Dependencies:** `ci-fairy`, Meson/Ninja scripts, distro-specific container templates, `vmctl`/`vng`, `jq`, `dnf`, Coverity service, downstream Wayland site trigger.
- **Integration role:** Central orchestration layer connecting config data (`config.yml`) to actual jobs; enforces policy checks and build/test coverage across multiple distros and execution modes.
- **Risks:**
  - High complexity and extensive templating loops increase misgeneration/debug cost.
  - Reliance on mutable external infra (runner tags, container registry, Coverity token, scheduled `AUTHFILE`) can fail independently of code.
  - Fedora-specific `dnf remove` assumptions in option-matrix jobs may not generalize.
- **Study notes:** Trace generation path (`config.yml` → template render → `.gitlab-ci.yml`) and map one concrete distro/version to produced jobs to understand expansion.

## FILE: `sources/input/libinput/.gitlab-ci/config.yml`

- **Purpose:** Declarative input for CI template generation: distro matrix, package lists, optional per-distro overrides, test-suite taxonomy, and VNG kernel URL.
- **Important symbols/config:**
  - Global `default_tag` controls container rebuild invalidation.
  - `distributions[*]` defines `name`, `versions`, `packages`, and flags (`use_for_custom_build_tests`, `use_for_qemu_tests`).
  - `build.extra_variables` injects distro-specific CI vars (e.g., disable docs/tests on arch/alpine constraints).
  - `test_suites` defines named suite groupings used to generate VM jobs.
  - `vng.kernel` pins kernel artifact for VM-based tests.
- **Dependencies:** Template expects exact schema/keys; package names tied to distro package managers; kernel URL tied to external GitLab package hosting.
- **Integration role:** Single source of truth for build/test matrix breadth and dependency provisioning across distros.
- **Risks:**
  - Package drift across rolling distros and future releases can silently break prep/build.
  - Shared `default_tag` means changing one distro package list can force broad image rebuilds.
  - External kernel URL/version pin (`v6.14`) can become stale/unavailable.
- **Study notes:** Validate schema coupling against generator script and check whether current distro versions (`fedora 42/43`, `ubuntu 25.10`) match active CI support policies.

## FILE: `sources/input/libinput/.gitlab-ci/libinput.spec.in`

- **Purpose:** CI-only RPM spec template used to verify packaging/install manifests and catch unintended file additions/removals.
- **Important symbols/config:**
  - Substitutions: `@PIPELINEID@`, `@GITVERSION@`, `@VERSION@`.
  - `%global udevdir` from `pkg-config`.
  - Subpackages: `devel`, `utils`, `test`.
  - `%files` sections explicitly enumerate installed binaries/manpages/data to enforce packaging surface.
- **Dependencies:** Relies on container-preinstalled build deps (no `BuildRequires`), Meson RPM macros, udev pkg-config metadata, rpmbuild tooling.
- **Integration role:** Invoked by deploy-stage “build rpm” job; acts as packaging regression alarm rather than production distro spec.
- **Risks:**
  - Explicit file lists are high-maintenance; upstream file moves/renames trigger CI failures by design.
  - CI-only assumptions could diverge from real distro packaging practices.
- **Study notes:** Compare `%files` list to Meson install targets when packaging-related CI failures appear.

## FILE: `sources/input/libinput/.gitlab-ci/meson-build.sh`

- **Purpose:** Shared build/test driver for CI jobs and local reproducibility; wraps Meson setup/compile/test with environment-driven behavior.
- **Important symbols/config:**
  - Consumes `.meson_environment` if present.
  - Flags: `--skip-setup`, `--skip-build`, `--skip-test`, `--run-test`.
  - Requires `MESON_BUILDDIR`; uses `MESON_ARGS`, `NINJA_ARGS`, `MESON_TEST_ARGS`, optional `FDO_CI_CONCURRENT`.
  - Simulates `CI_JOB_ID`/`CI_JOB_NAME` when absent for local runs.
- **Dependencies:** `bash`, `meson`, backend compiler/toolchain, `ninja`.
- **Integration role:** Core execution primitive reused by standard builds, VM/QEMU tests, and several specialized jobs.
- **Risks:**
  - Argument typo path (`"Unknow commandline argument"`) is minor but indicates low validation polish.
  - Unquoted variable expansion in some command invocations may behave poorly with complex arg strings.
  - `set -e` after early setup means pre-check blocks may not fail-fast uniformly.
- **Study notes:** Good anchor for reproducing CI issues locally; start by exporting CI vars and invoking this script directly.

## FILE: `sources/input/libinput/.gitlab-ci/scanbuild-wrapper.sh`

- **Purpose:** Minimal wrapper to run Clang static analyzer via `scan-build` with CI-friendly output options.
- **Important symbols/config:** `scan-build -v --status-bugs -plist-html "$@"`.
- **Dependencies:** `scan-build`/Clang analyzer toolchain.
- **Integration role:** Utility entrypoint likely referenced by analyzer-related build paths/scripts.
- **Risks:** Very thin wrapper; behavior and stability fully depend on caller arguments and tool availability/version.
- **Study notes:** Search for call sites to confirm whether analyzer output artifacts are collected in CI.

## FILE: `sources/input/libinput/.gitlab-ci/whitespace-check.py`

- **Purpose:** Repository whitespace/style guard used in sanity checks.
- **Important symbols/config:**
  - `WhitespaceError` dataclass carries message + location metadata.
  - Checks: `test_tab_after_space`, `test_trailing_whitespace`, `test_duplicate_empty_lines`, `test_empty_line_between_braces`.
  - C/H-only extra checks, excluding files under `include/`.
  - Colorized stderr output when TTY; exits nonzero on any error.
- **Dependencies:** Python 3 stdlib only (`argparse`, `itertools`, `pathlib`, `os`, `sys`).
- **Integration role:** Called by CI `check-whitespace` job over `git ls-files`.
- **Risks:**
  - Potential bug: `test_tab_after_space` sets `nlines=index` (likely intended to affect column highlighting, not line span).
  - Line numbers are zero-based in output, which can confuse editors expecting one-based positions.
  - Reads full files into memory; acceptable for typical source sizes but non-streaming.
- **Study notes:** If false positives/odd highlights appear, inspect `WhitespaceError` fields and renderer assumptions first.

