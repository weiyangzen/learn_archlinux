# Research: sources/desktop/qtbase/util/sbom/cyclonedx/pyproject.toml

Source group: `group-017490-221fb6569ecc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/util/sbom/cyclonedx/.gitignore`
- **Purpose**: Keeps Python/dev build artifacts out of VCS for this SBOM helper subproject.
- **Important entries**: `__pycache__`, `*.pyc`, `*.egg-info`, `.coverage`, `.idea`, `build/`.
- **Dependencies/config impact**: None at runtime; affects repo hygiene only.
- **Integration role**: Supports clean contribution flow in Qt’s `util/sbom/cyclonedx` tool area.
- **Risks**: No ignore for virtualenv dir (`.venv`) shown here; if not ignored elsewhere, accidental commits are possible.
- **Study notes**: Verify top-level Qt `.gitignore` already covers environment directories.

## `sources/desktop/qtbase/util/sbom/cyclonedx/Makefile`
- **Purpose**: Thin task runner for environment setup, linting, typing, and formatting.
- **Important symbols/targets**:
  - `env`: `uv sync`
  - `check`: `uvx ruff check` + `uvx pyright`
  - `format`: `uvx ruff format`
  - `format_check`: format validation
  - `lint`: alias for `check` + `format_check`
- **Dependencies/config impact**: Assumes `uv`/`uvx` are installed and lockfile/project metadata are valid.
- **Integration role**: Standardizes local CI-like checks before changes to SBOM generator logic.
- **Risks**: No test target; quality gate is lint/type/format only.
- **Study notes**: If CI exists, confirm it calls `make lint` to enforce same checks.

## `sources/desktop/qtbase/util/sbom/cyclonedx/README.md`
- **Purpose**: Explains tool intent and dev workflow for generating CycloneDX SBOM JSON from Qt build-generated TOML.
- **Important configuration/documented behavior**:
  - Not intended as standalone workflow.
  - CMake emits intermediate TOML; Python script converts to CycloneDX.
  - Entry script path referenced: `qt_cyclonedx_generator/qt_cyclonedx_generator.py`.
  - Uses `uv` for dev env and `ruff`/`pyright` for checks.
- **Dependencies noted**: Python 3.9+, `cyclonedx-python-lib[json-validation]`, optional `tomli` on older Python.
- **Integration role**: Contract document between Qt build system output and Python conversion step.
- **Risks**: README mentions `pip` flow while project tooling is `uv`; dual install paths can drift/confuse.
- **Study notes**: Next source to inspect is the generator script to confirm TOML schema expectations and CycloneDX field mapping.

## `sources/desktop/qtbase/util/sbom/cyclonedx/pyproject.toml`
- **Purpose**: Canonical project metadata, runtime/dev dependencies, entrypoint, and lint/type settings.
- **Important symbols/configuration**:
  - Project: `qt-cyclonedx-generator` v`0.1.0`, Python `>=3.9`.
  - Runtime deps: `cyclonedx-python-lib[json-validation]>=10.0.0`, conditional `tomli` for `<3.11`.
  - Dev group: `setuptools`, `ruff`, `tomli`, `pyright`.
  - CLI entrypoint: `qt_cyclonedx_generator = qt_cyclonedx_generator.qt_cyclonedx_generator:main`.
  - Ruff: ignores `E402`.
  - Pyright: `.venv` configured, `typeCheckingMode="basic"`, `reportMissingImports="none"`, excludes `build/*`.
- **Dependencies/config impact**: Balances compatibility with Python 3.9 and pragmatic typing strictness.
- **Integration role**: Defines packaging and command surface used by Qt tooling and contributors.
- **Risks**:
  - `reportMissingImports="none"` can hide environment/import breakage.
  - `basic` type checking may miss issues in SBOM field construction.
- **Study notes**: Compare pyproject constraints with lockfile-resolved versions to detect drift and reproducibility posture.

## `sources/desktop/qtbase/util/sbom/cyclonedx/uv.lock`
- **Purpose**: Reproducible dependency lock for `uv` across runtime and dev toolchain.
- **Important symbols/configuration**:
  - `version = 1`, `revision = 3`, `requires-python = ">=3.9"`.
  - Resolution split markers for `<3.10` and `>=3.10`.
  - Editable local package: `qt-cyclonedx-generator==0.1.0`.
  - Key locked runtime chain includes `cyclonedx-python-lib==11.3.0` plus `jsonschema`, `license-expression`, `packageurl-python`, etc.
  - Key dev locks include `pyright==1.1.406`, `ruff==0.14.1`, `setuptools==80.9.0`.
- **Dependencies/config impact**: Ensures deterministic installs and platform wheel coverage; captures conditional `referencing` versions by Python marker.
- **Integration role**: Backing artifact for `make env` / `uv sync`, aligning local and CI environments.
- **Risks**:
  - Very large lockfile is high-churn and hard to review manually.
  - Dual-version marker branches (`referencing` etc.) can mask Python-version-specific behavior differences.
  - If CI/runtime uses Python outside expected marker paths, subtle resolver mismatches may appear.
- **Study notes**: Track lock refresh cadence and verify Qt build hosts pin compatible Python versions (especially 3.9 vs >=3.10 branches).

