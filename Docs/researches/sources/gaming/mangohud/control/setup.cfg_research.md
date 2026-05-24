# Research: sources/gaming/mangohud/control/setup.cfg

Source group: `group-017892-4f43b937f79d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/mangohud/control/setup.cfg`

**Purpose**
- Declarative packaging config for the `mangohud_control` Python project.
- Defines distribution metadata, package discovery, runtime Python floor, CLI entry point, and style rule.

**Important symbols / configuration**
- `[metadata]`
  - `name = mangohud_control`, `version = 0.0.1`
  - Author/contact and short description.
  - Classifiers indicate Python 3, MIT license, Linux-only intent.
- `[options]`
  - `package_dir = = src` and `packages = find:` -> uses `src/` layout.
  - `python_requires = >=3.6`.
- `[options.packages.find]`
  - `where = src` ensures discovery under `src/`.
- `[options.entry_points]`
  - `console_scripts: mangohud-control = control:main` creates CLI executable mapped to `control.main`.
- `[pycodestyle]`
  - `max-line-length = 160` sets lint/style constraint.

**Dependencies**
- Build/runtime packaging depends on `setuptools` conventions (`find:`, entry points).
- Implicit code dependency: importable module `control` exposing `main`.

**Integration role**
- Central source-of-truth for install behavior and CLI wiring.
- Connects installed command (`mangohud-control`) to project implementation.

**Risks**
- Entry point can break installs/usability if `control:main` path changes or is missing.
- Python floor (`>=3.6`) may be outdated relative to modern toolchains/tests.
- Version fixed at `0.0.1`; release discipline may be weak if not updated.

**Study notes**
- Verify actual module path under `src/` matches `control:main`.
- Check whether project migrated to `pyproject.toml`; if so, this may be legacy/compat config.
- Confirm style tooling actually reads `[pycodestyle]` in this repo pipeline.

---

### FILE: `sources/gaming/mangohud/control/setup.py`

**Purpose**
- Minimal setuptools bootstrap script, primarily delegating config to `setup.cfg`.
- Applies a runtime workaround for pip user-site behavior.

**Important symbols / configuration**
- `setup()` call under `if __name__ == "__main__":`.
- Post-call line:  
  `site.ENABLE_USER_SITE = "--user" in sys.argv[1:]`
- Comment references pip issue `pypa/pip#7953`, indicating intentional compatibility hack.

**Dependencies**
- Standard libs: `site`, `sys`.
- Third-party: `setuptools.setup`.

**Integration role**
- Keeps compatibility with tooling that still expects `setup.py` entry.
- Complements declarative config in `setup.cfg`; no package metadata duplicated here.

**Risks**
- The `site.ENABLE_USER_SITE` assignment occurs **after** `setup()` call; if timing matters for the pip issue, workaround may be ineffective.
- Legacy `setup.py` flow can diverge from modern PEP 517/518 workflows if not tested.

**Study notes**
- Validate whether the pip workaround is still necessary with current pip/setuptools.
- Check install paths with and without `--user` to confirm intended behavior.
- If modernizing, consider moving fully to `pyproject.toml` and documenting any retained compatibility constraints.

