# Research: sources/virtualization-containers/qemu/python/PACKAGE.rst

Source group: `group-036556-4480b381fa1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/python/.gitignore`
- **Purpose:** Keeps local/dev artifacts out of VCS for this Python subproject.
- **Important config/symbols:** Ignores mypy/cache dirs, build outputs (`build/`, `dist/`, `qemu.egg-info/`), IDE settings, venv dirs (`.dev-venv/`, `.min-venv/`, `.tox/`), and coverage outputs.
- **Dependencies:** Aligned with tools used elsewhere (`mypy`, `tox`, `coverage`, setuptools build).
- **Integration role:** Supports clean repo state during packaging/test workflows defined in `Makefile` and `setup.cfg`.
- **Risks:** If tool output paths change, new artifacts may leak into commits.
- **Study notes:** Confirms expected local workflow includes venv-based testing and typed/linted checks.

### `sources/virtualization-containers/qemu/python/MANIFEST.in`
- **Purpose:** Controls extra file inclusion/exclusion for source distribution (sdist).
- **Important config/symbols:** `include VERSION`, `include PACKAGE.rst`, `exclude README.rst`.
- **Dependencies:** Works with setuptools packaging (`setup.cfg` long description points to `PACKAGE.rst`).
- **Integration role:** Ensures package metadata files ship in sdist while keeping repo-oriented README out.
- **Risks:** Missing included files would break packaging; excluding `README.rst` is intentional but could confuse maintainers expecting it in sdist.
- **Study notes:** Packaging-facing docs are split (`PACKAGE.rst` for PyPI, `README.rst` for in-tree contributor guidance).

### `sources/virtualization-containers/qemu/python/Makefile`
- **Purpose:** Unified developer/test/venv entrypoints for this package.
- **Important config/symbols:**  
  - Vars: `QEMU_VENV_DIR`, `QEMU_MINVENV_DIR`, `QEMU_TOX_EXTRA_ARGS`, `PIP_INSTALL`.  
  - Targets: `min-venv`, `dev-venv`, `develop`, `check`, `check-minreqs`, `check-dev`, `check-tox`, `check-coverage`, `clean`, `distclean`.  
  - Explicit Python baseline for minreqs: `python3.9 -m venv`.
  - Uses editable install compatibility mode: `PIP_CONFIG_SETTINGS="editable_mode=compat"`.
- **Dependencies:** `pytest`, `tox`, `coverage`, Python 3.9+; dependency sets from `.[devel]` and `tests/minreqs.txt`.
- **Integration role:** Orchestrates local validation paths against both minimum and newest dependency sets; ties packaging and CI-style checks together.
- **Risks:**  
  - `clean` uses `python3 setup.py clean --all` and deletes `pyproject.toml` (may be surprising if file is tracked/generated elsewhere).  
  - Hard dependency on `python3.9` for minreqs may fail on systems without it.
- **Study notes:** `pipenv` flow is intentionally deprecated; project expects venv + pip + tox.

### `sources/virtualization-containers/qemu/python/PACKAGE.rst`
- **Purpose:** PyPI-facing long description for the package.
- **Important config/symbols:** Declares scope (`qemu.qmp`, `qemu.machine`), contribution path (mailing list process), and dev commands (`pip install qemu[devel]`, `make develop`, `make check`).
- **Dependencies:** Documentation-level dependency on external `qemu.qmp` and optional `devel` extras.
- **Integration role:** User-facing package identity and contributor routing; referenced by `setup.cfg` as `long_description`.
- **Risks:** Contact/process links can age; statement about package scope being unstable sets expectation but may deter SDK-like consumers.
- **Study notes:** Confirms this is tooling-first, not a stable public SDK contract.

### `sources/virtualization-containers/qemu/python/README.rst`
- **Purpose:** In-repo operational and architectural guide for this Python tooling directory.
- **Important config/symbols:**  
  - Install modes (`pip install .`, `--user`, `-e`, `.[devel]`).  
  - Recommends configure-time venv and `$builddir/run`.  
  - Documents fallback `PYTHONPATH`/`sys.path` usage and tradeoffs.  
  - Lists console scripts (`qom*`, `qemu-ga-client`, `qmp-shell` variants).  
  - Enumerates key files and their roles.
- **Dependencies:** References QEMU build-system-managed venv and external `qemu.qmp`.
- **Integration role:** Bridges packaging internals with QEMU build workflow; explains why installed usage is preferred over ad hoc imports.
- **Risks:** Manual PYTHONPATH mode can break static analysis and future dependency assumptions.
- **Study notes:** Valuable map of developer intent and expected execution context.

### `sources/virtualization-containers/qemu/python/VERSION`
- **Purpose:** Single-source package version identifier.
- **Important config/symbols:** `0.6.1.0a1` (PEP 440-style alpha).
- **Dependencies:** Consumed by `setup.cfg` via `version = file:VERSION`.
- **Integration role:** Decouples versioning from config/code; used during build/metadata generation.
- **Risks:** Manual bump drift if release automation is absent.
- **Study notes:** Alpha classifier/version aligns with “tooling subject to change” messaging.

### `sources/virtualization-containers/qemu/python/setup.cfg`
- **Purpose:** Central packaging + tooling configuration (setuptools, linters, type checks, tox, coverage).
- **Important config/symbols:**  
  - Metadata: package name `qemu`, Python `>=3.9`, classifiers through `3.14`.  
  - Packages: `qemu.machine`, `qemu.utils`; runtime dep `qemu.qmp`.  
  - Extras: `devel` and `fuse`.  
  - Entry points: `qom*`, `qemu-ga-client` CLI scripts.  
  - Quality tooling: strict mypy, flake8 rule tweak, pylint disables, isort style.  
  - tox matrix: `py39`..`py314`, skip missing interpreters.  
  - coverage source/concurrency config.
- **Dependencies:** `setuptools`, external `qemu.qmp`, optional dev toolchain (`pytest`, `tox`, `mypy`, `pylint`, `flake8`, `sphinx`, etc.), optional `fusepy`.
- **Integration role:** Canonical contract for build/install/lint/test behavior across local and CI-like runs.
- **Risks:**  
  - Broad interpreter claims (up to 3.14) require continuous verification.  
  - Multiple `ignore_missing_imports` entries may hide type regressions in external boundaries.  
  - Pylint disables trade strictness for reduced noise.
- **Study notes:** This file is the highest-value control plane for understanding project policy and compatibility posture.

### `sources/virtualization-containers/qemu/python/setup.py`
- **Purpose:** Thin setuptools entrypoint with guard against deprecated installation path.
- **Important config/symbols:**  
  - `bdist_egg_guard` overrides `bdist_egg` and exits with instruction to use `pip install .`.  
  - `setuptools.setup(cmdclass={'bdist_egg': bdist_egg_guard})`.
- **Dependencies:** `setuptools`, `sys`; behavior depends on setuptools command lifecycle.
- **Integration role:** Enforces modern pip/wheel-centric installation while preserving `setup.py` compatibility entry.
- **Risks:** Any workflow invoking `setup.py install` directly will hard-fail by design.
- **Study notes:** Installer policy is explicit: use pip, not direct setup.py commands.

