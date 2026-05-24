# Research: sources/virtualization-containers/qemu/python/tests/minreqs.txt

Source group: `group-036561-d071dc78fa12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/python/tests/linters.py`

**Purpose**
- Pytest test module that enforces Python code quality/type/static checks as part of QEMU’s Python test suite.
- Each `test_*` method shells out to a specific linter/type-checker invocation and fails on non-zero exit.

**Important symbols / configuration**
- `class TestLinters`: container for CI-discovered pytest tests.
- `subprocess.check_call(...)`: hard-fail execution model; no output parsing, only exit status.
- `sys.executable`: forces tools to run under the same Python interpreter as the test run.
- Path scopes are split by area:
  - `qemu/`, `scripts/`
  - `../scripts/qapi/`
  - `../docs/sphinx/qapidoc.py`, `../docs/sphinx/qapi_domain.py`
  - `../tests/qemu-iotests/` via `cwd=...` and `python -m linters`.
- isort tuning:
  - `--sp .` for project settings resolution.
  - `-p compat` in `test_isort_qapi_sphinx` to treat `compat` as first-party.
- Pylint env workaround:
  - `os.environ["SETUPTOOLS_USE_DISTUTILS"] = "stdlib"` before pylint runs, with inline rationale for setuptools/distutils compatibility across Python/setuptools distro variants.

**Dependencies**
- Runtime tools required in environment: `flake8`, `isort`, `mypy`, `pylint`, plus pytest.
- Implicit dependency on repository layout (relative paths must match this file’s location).
- Indirect dependency on per-subtree configs (e.g., `../scripts/qapi/pylintrc`, potential mypy/isort configs).

**Integration role**
- Acts as a CI gate for Python style/import-order/type/lint policy across multiple QEMU Python subcomponents.
- Bridges top-level Python package checks and separate iotests linter entrypoints.

**Risks**
- Fragile to path/layout moves due to hard-coded relative paths.
- Global mutation of `os.environ` can leak between tests if future tests rely on different values.
- Tool behavior/version drift can create non-reproducible failures without strict pinning.
- `check_call` provides minimal diagnostics structure (relies on raw tool output).

**Study notes**
- Cross-check this file against dependency pins in `minreqs.txt` and policy declarations in `setup.cfg`.
- If editing linter scopes, verify both direct checks and `qemu-iotests` delegated `linters` module behavior.
- Consider whether environment mutation should be scoped (e.g., per-call env dict) if test isolation issues appear.

---

## `sources/virtualization-containers/qemu/python/tests/minreqs.txt`

**Purpose**
- Lockfile-style minimum-version constraints for running `make check` under **Python 3.9**, primarily for CI validation of declared minimums.
- Designed to prove that stated lower bounds (especially from `[devel]` in `setup.cfg`) are actually workable.

**Important symbols / configuration**
- Explicit policy comments:
  - Pin oldest non-yanked versions that still pass.
  - Avoid extra deps outside `[devel]` except explicitly listed transitives to remove resolver ambiguity.
- Notable constraint:
  - `setuptools<=70` workaround tied to `packaging==14.0` interaction during package install.
- Includes both direct tools and full transitive pins (flake8/mypy/pylint/sphinx stacks), making resolution deterministic.

**Dependencies**
- Core/test tooling: `pytest==6.0.2`, linters (`flake8`, `isort`, `mypy`, `pylint`).
- Feature-related deps: `sphinx`, `qemu.qmp`, `distlib`, `fusepy`.
- Extensive transitive dependency set for linting and sphinx/documentation compatibility.

**Integration role**
- Serves as CI baseline for “minimum supported dependency” testing, complementing normal/latest dependency test jobs.
- Prevents silent drift where `setup.cfg` claims lower bounds that no longer function in practice.

**Risks**
- Very old pins can hit ecosystem breakage (removed wheels, incompatible build backends, TLS/index issues).
- High maintenance burden: transitive pins can become invalid/yanked, causing CI noise unrelated to source changes.
- Security posture is intentionally weak (old versions) for compatibility testing; should not be reused for production environments.
- Commented setuptools/packaging coupling indicates fragile dependency interactions that can regress with installer changes.

**Study notes**
- Validate this file whenever `setup.cfg` dependency minimums or Python-version policy changes.
- Keep an eye on packaging toolchain shifts (`pip`, `setuptools`, index behavior) since they can break historical pins.
- Useful companion artifact for reproducing CI minimum-version failures locally.

