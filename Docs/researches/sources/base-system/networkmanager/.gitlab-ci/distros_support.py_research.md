# Research: sources/base-system/networkmanager/.gitlab-ci/distros_support.py

Source group: `group-003883-733a2938c1d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/.gitlab-ci/README.md`
- **Purpose:** Documents how NetworkManager’s GitLab CI is generated and validated.
- **Important symbols/config:** `ci-fairy generate-template`; `.templates_sha` in `ci.template`; checks via `tools/check-gitlab-ci.sh` and `meson test check-local-gitlab-ci`.
- **Dependencies:** `ci-fairy` from `freedesktop/ci-templates`, Meson test harness.
- **Integration role:** Defines maintainer workflow contract: edit template/config, regenerate `.gitlab-ci.yml`, keep generated file in sync.
- **Risks:** Drift between template inputs and committed `.gitlab-ci.yml` if regeneration step is skipped; local checks silently skipped without `ci-fairy`.
- **Study notes:** Treat this as process source of truth before modifying CI jobs.

### `sources/base-system/networkmanager/.gitlab-ci/alpine-install.sh`
- **Purpose:** Minimal Alpine container bootstrap for CI.
- **Important symbols/config:** Executes `./contrib/alpine/REQUIRED_PACKAGES`; symlinks `/usr/include/systemd -> elogind/systemd`.
- **Dependencies:** Alpine package install logic in `contrib/alpine/REQUIRED_PACKAGES`; expected header layout for builds needing `systemd` includes.
- **Integration role:** Used via generated `*_EXEC` variable in CI template for Alpine images.
- **Risks:** Assumes `elogind/systemd` include path exists; hard link behavior may break if Alpine packaging changes.
- **Study notes:** This script is intentionally small; package policy lives in `REQUIRED_PACKAGES`.

### `sources/base-system/networkmanager/.gitlab-ci/ci.template`
- **Purpose:** Jinja-like template used by `ci-fairy` to generate root `.gitlab-ci.yml`.
- **Important symbols/config:**
  - `.templates_sha` anchor pins `freedesktop/ci-templates` version.
  - Inputs: `distributions` and `base_types` from `config.yml`.
  - Generated vars: per-distro `*_TAG` (content hash) and `*_EXEC` install command.
  - Stages: `prep`, `tier1/2/3`, `deploy`, `triage`, `coverity`.
  - Key jobs: container build (`@prep`), matrix build/test jobs, `check-tree`, `check-patch`, `pages`, `triage:issues`, `coverity`, `clean-images`.
  - `workflow.rules` configure MR/schedule/push behavior.
- **Dependencies:** `ci-fairy`, freedesktop CI templates, install scripts under `.gitlab-ci/*-install.sh`, package manifests in `contrib/*/REQUIRED_PACKAGES`.
- **Integration role:** Central CI orchestration layer translating distro policy into runnable GitLab jobs.
- **Risks:** Any mismatch between template/config/install scripts and generated YAML breaks pipeline determinism; schedule/manual rules are complex and easy to regress.
- **Study notes:** `check-tree` explicitly enforces regenerated YAML (`ci-fairy generate-template && git diff --exit-code`).

### `sources/base-system/networkmanager/.gitlab-ci/config.yml`
- **Purpose:** Declarative CI distro/tier matrix and distro-to-base-script mapping.
- **Important symbols/config:** `base_types` map (`centos -> fedora`, `ubuntu -> debian`, etc.); `distributions` list with tiered versions.
- **Dependencies:** Consumed by `ci.template`; install scripts selected via `base_types`.
- **Integration role:** Primary editable policy file controlling where/how often jobs run.
- **Risks:** Tier ordering matters (first tier1 entry becomes default distro for docs/pages/check jobs); stale versions can waste CI or miss coverage.
- **Study notes:** Comments encode intended semantics for tiers (MR gating vs release coverage vs non-blocking legacy coverage).

### `sources/base-system/networkmanager/.gitlab-ci/coverity.sh`
- **Purpose:** Helper for Coverity Scan download/build upload in CI.
- **Important symbols/config:** Requires `COVERITY_SCAN_PROJECT_NAME` and `COVERITY_SCAN_TOKEN`; commands: `download` and `upload`.
- **Dependencies:** `curl`, `tar`, `meson introspect`, `jq`, Git metadata (`git rev-parse`), `GITLAB_USER_EMAIL`.
- **Integration role:** Invoked by `coverity` job in template after configure/build setup.
- **Risks:** Token/env misconfiguration fails early; uploads include commit title/hash metadata; cleanup removes `cov-int*` post-upload.
- **Study notes:** Error message for missing token incorrectly repeats project-name text (minor script bug in diagnostics only).

### `sources/base-system/networkmanager/.gitlab-ci/debian-install.sh`
- **Purpose:** Debian/Ubuntu CI container bootstrap with compatibility workarounds.
- **Important symbols/config:**
  - Detects Debian 9 / Ubuntu 18.04 legacy cases.
  - Rewrites Debian 9 apt sources to archive mirrors.
  - `ln -sf /bin/true /usr/bin/chfn` workaround for historical systemd/pam install failures.
  - Installs package set via `contrib/debian/REQUIRED_PACKAGES`.
  - Locale setup (`pl_PL.UTF-8`), Meson via `pip3`, optional `--break-system-packages`.
  - Downgrades `iproute2` 5.2.0 to 4.20.0 for known test breakage.
- **Dependencies:** `apt-get`, `pip3`, `curl`, `dpkg`, Debian packaging ecosystem.
- **Integration role:** Base install script for both Debian and Ubuntu CI jobs (per `base_types`).
- **Risks:** Uses HTTP archive URLs and manual `.deb` downgrade; distro-version heuristics may age out; pip-to-system Python can be fragile.
- **Study notes:** Script carries legacy compatibility debt; many branches may no longer trigger with current configured versions.

### `sources/base-system/networkmanager/.gitlab-ci/distros-info.yml`
- **Purpose:** Canonical dataset of distro versions, support windows, and corresponding NM branch/version relevance.
- **Important symbols/config:** Per-distro entries with `version`, `support`, optional `extended-support`, `nm`, optional `tier1-default`.
- **Dependencies:** Parsed by `distros_support.py` (BaseLoader, string-valued fields).
- **Integration role:** Feeds automated generation/refresh logic for `.gitlab-ci/config.yml` selection by NM version and support state.
- **Risks:** Manual maintenance burden; stale support dates or “not released yet” entries can skew tier selection.
- **Study notes:** Includes non-CI distro family (`rhel`) for policy/reference even though CI selection list is narrower.

### `sources/base-system/networkmanager/.gitlab-ci/distros_support.py`
- **Purpose:** CLI tool to report active NM versions and generate CI `config.yml` for a target NM version branch.
- **Important symbols/config:**
  - `ci_distros = ("fedora","centos","debian","ubuntu","alpine")`.
  - `_is_supported()` handles `yes/no/true/false/date`.
  - `_nm_version_is_newer()` compares semantic-ish `major.minor` with special `main`.
  - Tier derivation:
    - Tier2: distros using target NM version.
    - Tier3: distros on older NM versions still supported.
    - Tier1: prioritized by Fedora `tier1-default`, fallback priority order, skips `fedora:rawhide` for Tier1 preference.
    - Ensures at least one CentOS Stream appears (>= tier3).
- **Dependencies:** `pyyaml`, `datetime`, `distros-info.yml`.
- **Integration role:** Policy automation helper to keep CI distro matrix aligned with distro lifecycle and NM branching.
- **Risks:** Assumes `major.minor` format for non-`main`; ordering side effects from YAML input list; BaseLoader string typing can hide schema issues.
- **Study notes:** Emits EOL warnings to stderr, then prints full YAML template body to stdout for copy/replace workflow.

### `sources/base-system/networkmanager/.gitlab-ci/fedora-install.sh`
- **Purpose:** Fedora/CentOS bootstrap with repo enablement, package install, docs/debug tooling, and CI template tooling install.
- **Important symbols/config:**
  - Detects Fedora vs CentOS Stream versions (`stream8/9/10`).
  - Enables EPEL/CRB/PowerTools and nmstate COPR repo by stream version.
  - Installs required packages via `contrib/fedora/REQUIRED_PACKAGES`, plus `glibc-langpack-pl`, `ccache`, `clang`.
  - Reinstalls `glib2-doc` with docs enabled (overriding `tsflags=nodocs`).
  - Installs glib2 debuginfo; special handling for Fedora 41+ DNF5 plugin changes.
  - On Fedora, installs pinned `ci-fairy` from `.templates_sha`.
- **Dependencies:** `dnf`/`yum`, external repos (EPEL/COPR), `pip3`, GitLab ci-templates git URL.
- **Integration role:** Base installer for Fedora and CentOS CI jobs.
- **Risks:** External repo/network dependency fragility; uses `git+http://` (not HTTPS) for ci-templates install; version-conditional branches may rot.
- **Study notes:** The final ninja symlink condition appears logically inconsistent (`-x /usr/bin/ninja` and not `ninja-build`) and may be dead code.

### `sources/base-system/networkmanager/.gitlab-ci/run-test.sh`
- **Purpose:** Main CI test runner orchestrating multiple build/test modes with artifact handling and clean-tree checks.
- **Important symbols/config:**
  - `NM_TEST_SELECT_RUN` gating with validated modes:
    `meson+gcc+docs+valgrind`, `meson+clang`, `rpm+meson`, `tarball+meson`, `tarball`, `subtree`, plus `all/none`.
  - `NMTST_SKIP_CHECK_GITLAB_CI=1` disables redundant local CI-yaml sync test in this path.
  - `do_clean()` enforces clean git tree before each phase.
  - `NM_BUILD_TARBALL` controls tarball/docs artifact collection.
  - CentOS >=10 sets `WITH_LIBTEAM=0`.
  - `test_subtree()` builds/tests selected subprojects under `src/`.
- **Dependencies:** Meson/Ninja toolchain, distro package managers, `contrib/scripts/nm-ci-run.sh`, Fedora RPM scripts.
- **Integration role:** Executed by `.build@template` jobs in generated pipeline; produces logs and release/doc artifacts.
- **Risks:** `git clean -fdx` is destructive inside CI workspace (expected there, hazardous if reused locally); extensive mode branching increases maintenance complexity.
- **Study notes:** Script is the behavioral core of test matrix jobs; understanding this file is key to interpreting CI failures by mode.

