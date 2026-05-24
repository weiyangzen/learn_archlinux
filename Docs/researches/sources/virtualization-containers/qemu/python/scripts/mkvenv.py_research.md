# Research: sources/virtualization-containers/qemu/python/scripts/mkvenv.py

Source group: `group-036560-fa21163dc92b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/python/scripts/mkvenv.py`

**Purpose**
- Bootstraps and maintains QEMU’s Python build venv with minimal external assumptions.
- Supports three CLI actions: `create`, `post_init`, `ensuregroup`.

**Important symbols / configuration**
- `QemuEnvBuilder(venv.EnvBuilder)`: custom venv creation behavior.
  - Nested-venv emulation via `nested.pth` when running inside another venv.
  - Optimizes pip setup by avoiding `ensurepip` when possible and regenerating console scripts.
- `Matcher`: version constraint compatibility layer using `distlib.version.LegacyMatcher` or vendored `packaging`.
- `ensure_group()` + `_do_ensure()`: enforce dependency groups from TOML, install missing packages, optionally offline from vendored wheels.
- Fallback capability flags:
  - `HAVE_DISTLIB`, `HAVE_DISTLIB_VERSION`, `HAVE_PACKAGING_VERSION`, `HAVE_TOMLLIB`.
- CLI env toggles:
  - `DEBUG` / `GITLAB_CI` => debug logging, `V` => info/verbose behavior in places.
- Error model:
  - Custom `Ouch` for user-facing fatal issues; `SystemExit` used for softer “not found” cases.

**Dependencies**
- Stdlib-heavy by design (`venv`, `importlib.metadata`, `argparse`, `sysconfig`, `subprocess`, etc.).
- Optional runtime deps resolved dynamically:
  - `distlib` (or `pip._vendor.distlib`) for console-script generation and legacy version matching.
  - `pip._vendor.packaging` fallback for version/specifier checks.
  - `tomllib` or `tomli` for parsing dependency group TOML.
- Uses `pip` via `python -m pip install` for package installation.

**Integration role**
- Core build bootstrap utility for QEMU Python tooling.
- Connects configure/build environment setup with dependency policy (vendored/offline-first vs online fallback).
- Writes `<group>.group` marker files in active venv, likely for downstream build-state checks.

**Risks**
- Uses internal vendored pip modules (`pip._vendor.*`), which can change across pip versions.
- Version matching uses legacy semantics when distlib is present; potential mismatch vs strict modern packaging expectations.
- `_is_system_package()` path-prefix heuristic may misclassify in unusual layouts.
- `except:` in `main()` can hide specific unexpected exception classes (though logged).
- Editable local installs force `PIP_CONFIG_SETTINGS=editable_mode=compat`; behavior may vary by pip/setuptools versions.

**Study notes**
- Flow to understand first: `main -> create/ensuregroup -> make_venv/_do_ensure`.
- Key design intent: fast, standalone, resilient bootstrap across distro/python variance.
- Good target for test review: offline install path, nested venv behavior, and dependency constraint interpretation.

---

## `sources/virtualization-containers/qemu/python/scripts/vendor.py`

**Purpose**
- Downloads pinned Python wheels (with SHA256 hashes) into QEMU’s vendored wheels directory.

**Important symbols / configuration**
- `packages` dict: hard-pinned deps (`meson`, `qemu.qmp`, `pycotap`) and required hashes.
- `vendor_dir = .../wheels`: output location.
- Writes a temporary requirements file (`dep_spec --hash=sha256:...`) and runs:
  - `pip download --dest <vendor_dir> --require-hashes -r <tmpfile> [-v]`.
- Verbosity controlled by `DEBUG` or `V`.

**Dependencies**
- Stdlib (`argparse`, `tempfile`, `subprocess`, `pathlib`, `os`, `sys`).
- External runtime requirement: `pip` executable available on PATH.

**Integration role**
- Feeds offline/dependency bootstrap in `mkvenv.py` (`--find-links` wheel path usage).
- Encodes reproducibility policy via exact versions + hash verification.

**Risks**
- Invokes `pip` command directly (not `sys.executable -m pip`), so interpreter/pip mismatch is possible.
- No CLI options yet; package set is hardcoded in script.
- Assumes network/package index availability when refreshing vendor artifacts.

**Study notes**
- This is a supply-chain control point: changing versions/hashes here affects reproducibility and bootstrap success.
- Closely coupled with dependency specs expected by `mkvenv ensuregroup` and wheel directory conventions.

