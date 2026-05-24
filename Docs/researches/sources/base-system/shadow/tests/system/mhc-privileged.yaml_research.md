# Research: sources/base-system/shadow/tests/system/mhc-privileged.yaml

Source group: `group-007262-5b03ab9d3980`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/system/conftest.py`
- **Purpose:** Central pytest bootstrap for multihost system tests.
- **Important symbols/configuration:**  
  - `pytest_plugins` loads `pytest_mh`, `pytest_ticket`, and `framework.markers`.  
  - `pytest_plugin_registered(plugin)` detects `MultihostPlugin` and sets `plugin.config_class = ShadowMultihostConfig`.
- **Dependencies:** `pytest`, `pytest_mh.MultihostPlugin`, local `framework.config.ShadowMultihostConfig`.
- **Integration role:** Bridges generic multihost plugin behavior to Shadow-specific environment/config model; ensures tests consume repo-local topology/config semantics.
- **Risks:**  
  - Hook behavior depends on plugin registration timing/API stability in `pytest_mh`.  
  - Hard coupling to local `framework` package structure.
- **Study notes:** Trace `ShadowMultihostConfig` fields next; that class defines what host metadata and topology keys are actually consumed.

## `sources/base-system/shadow/tests/system/mhc-privileged.yaml`
- **Purpose:** Defines a privileged multihost topology profile.
- **Important symbols/configuration:**  
  - `provisioned_topologies: [shadow-privileged]`.  
  - Domain `id: shadow-privileged` with one host (`role: shadow`) via Podman container `builder-privileged`.  
  - Artifact collection: `/var/log/*`.
- **Dependencies:** Consumed by `pytest_mh`/multihost framework and container runtime setup (`podman`, named container).
- **Integration role:** Enables tests marked for elevated capabilities (mount/loop/BTRFS-like cases) to run in dedicated privileged environment.
- **Risks:**  
  - Container naming/environment drift can break discovery.  
  - Privileged execution broadens blast radius and may hide permission issues not reproducible in least-privilege setups.
- **Study notes:** Compare with non-privileged topology usage and marker routing (`privileged`) in test selection logic.

## `sources/base-system/shadow/tests/system/mhc.yaml`
- **Purpose:** Default (non-privileged) multihost topology definition.
- **Important symbols/configuration:**  
  - `provisioned_topologies: [shadow]`.  
  - Domain `id: shadow`, host `shadow.test`, `role: shadow`, Podman container `builder`.  
  - Artifact collection: `/var/log/*`.
- **Dependencies:** Same framework/runtime path as privileged variant, but against standard container.
- **Integration role:** Baseline environment for most system tests.
- **Risks:**  
  - Assumes specific container naming (`builder`).  
  - Single-host topology may miss distributed/multi-role interaction defects.
- **Study notes:** Identify where topology id is selected (CLI, env var, marker) to understand test matrix control.

## `sources/base-system/shadow/tests/system/py.typed`
- **Purpose:** PEP 561 type marker file indicating the package is type-aware/typed.
- **Important symbols/configuration:** Empty file by design.
- **Dependencies:** Used by type checkers (`mypy`, Pyright) when package is installed/imported.
- **Integration role:** Signals typing intent for this test package/framework code.
- **Risks:** If annotations are incomplete/inaccurate, consumers may trust types that are not actually strict.
- **Study notes:** Check mypy config strictness level; marker alone does not enforce quality.

## `sources/base-system/shadow/tests/system/pyproject.toml`
- **Purpose:** Tooling config for mypy, isort, and black.
- **Important symbols/configuration:**  
  - `mypy.overrides` ignore missing imports for `jc.*`, `pytest`, `pytest_mh.*`.  
  - `isort`: `line_length=119`, `profile="black"`, auto-add `from __future__ import annotations`.  
  - `black`: `line-length=119`.
- **Dependencies:** `mypy`, `isort`, `black`, plus external modules whose typing is suppressed.
- **Integration role:** Keeps formatting/imports consistent and reduces mypy noise from third-party libs.
- **Risks:**  
  - `ignore_missing_imports` can mask real integration/type issues at dependency boundaries.  
  - Auto-added future import may surprise contributors if not expected.
- **Study notes:** Verify whether repo CI enforces these tools and whether stricter mypy settings exist elsewhere.

## `sources/base-system/shadow/tests/system/pytest.ini`
- **Purpose:** Pytest runtime defaults and marker/ticket plugin configuration.
- **Important symbols/configuration:**  
  - `pythonpath = . framework` to resolve local modules.  
  - `addopts = --strict-markers` enforces declared markers only.  
  - `testpaths = tests`.  
  - `ticket_tools = bz,gh,jira`.  
  - Declares `privileged` marker semantics.
- **Dependencies:** `pytest`, `pytest_ticket`, local `framework` package, tests under `tests/`.
- **Integration role:** Standardizes invocation behavior and plugin metadata across contributors/CI.
- **Risks:**  
  - Runtime `pythonpath` modification can hide packaging/import problems.  
  - Strict markers require continual sync with marker declarations.
- **Study notes:** Locate actual uses of `@pytest.mark.privileged` and ticket markers to map governance/workflow coupling.

## `sources/base-system/shadow/tests/system/requirements.txt`
- **Purpose:** Python dependency manifest for system test environment.
- **Important symbols/configuration:**  
  - Core deps: `flaky`, `jc`, `passlib`, `pytest`.  
  - VCS deps pinned by tag/ref: `pytest-mh@1.0.21`, plus `pytest-ticket` from GitHub.
- **Dependencies:** PyPI + GitHub-hosted packages, network access during install.
- **Integration role:** Reprovisions the test harness with multihost/ticket plugins and utility libs.
- **Risks:**  
  - VCS dependencies are less reproducible than hashes/locked wheels; upstream repo availability is a runtime dependency.  
  - `pytest-ticket` is not pinned to a commit/tag in the snippet, increasing drift risk.
- **Study notes:** Check if a lockfile/constraints file exists elsewhere to harden reproducibility.

## `sources/base-system/shadow/tests/system/setup.cfg`
- **Purpose:** Lint style config for `flake8` and `pycodestyle`.
- **Important symbols/configuration:**  
  - `max-line-length = 119`.  
  - Ignore `E203,W503` (Black-compatible style exceptions).  
  - Exclude `.venv`.
- **Dependencies:** `flake8`, `pycodestyle`.
- **Integration role:** Aligns lint behavior with Black/isort formatting policy.
- **Risks:** Parallel config in multiple files can drift (e.g., line length/style across tools).
- **Study notes:** Confirm whether lint execution is centralized in CI and whether any conflicting config exists in repo root.

