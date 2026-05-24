# Research: sources/base-system/nftables/py/pyproject.toml

Source group: `group-004176-e1fc2d1309f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/nftables/py/.gitignore`
- **Purpose**: Keeps Python packaging/build artifacts out of version control for the `nftables` Python binding subtree.
- **Important entries**:
  - `*.pyc`: compiled bytecode files.
  - `build/`, `dist/`: build and distribution output directories.
  - `lib*/`: generic library staging dirs (broad glob, can match `lib`, `lib64`, etc.).
  - `nftables.egg-info/`: setuptools metadata output.
- **Dependencies/Tooling impact**: Aligned with setuptools/sdist/wheel workflows.
- **Integration role**: Supports clean source-tree hygiene during local packaging and CI release jobs.
- **Risks**:
  - `lib*/` is broad; could hide unexpectedly named tracked dirs if they ever appear under this path.
- **Study notes**:
  - Confirms this subtree is intended to be package-built locally, not just vendored source.

## `sources/base-system/nftables/py/pyproject.toml`
- **Purpose**: Declares PEP 517 build-system requirements and backend.
- **Important configuration**:
  - `[build-system].requires = ["setuptools"]`
  - `build-backend = "setuptools.build_meta"`
- **Dependencies**: Minimal explicit build dependency on `setuptools`.
- **Integration role**: Enables modern isolated builds (`pip`, `build`, etc.) without legacy `setup.py` invocation assumptions.
- **Risks**:
  - No pinned version range; build behavior can vary across setuptools releases.
- **Study notes**:
  - This is a lightweight bridge to setuptools-driven metadata kept in `setup.cfg`.

## `sources/base-system/nftables/py/setup.cfg`
- **Purpose**: Main declarative package metadata/config for the Python binding.
- **Important symbols/configuration**:
  - `name = nftables`
  - `version = attr: nftables.NFTABLES_VERSION` (dynamic version sourced from package attribute at build time)
  - Metadata identifies Netfilter project and GPLv2 licensing.
  - `[options] packages = nftables` with `package_dir` mapping `nftables = src` (nonstandard but explicit one-package layout).
  - `[options.package_data] nftables = schema.json` ensures schema file ships with the package.
- **Dependencies**:
  - Implicit runtime dependency on module importability to resolve `NFTABLES_VERSION`.
  - Packaging depends on setuptools handling of declarative config + package data.
- **Integration role**:
  - Central contract for distribution metadata and layout for the Python libnftables binding.
  - Inclusion of `schema.json` suggests runtime schema-driven validation/parsing behavior in the binding.
- **Risks**:
  - `attr:` version resolution can fail if importing/evaluating package metadata has side effects or unmet native deps during build.
  - Single-package declaration (`packages = nftables`) means subpackages must be handled manually if introduced later.
- **Study notes**:
  - Key file to inspect next for behavioral understanding is `src` module init/version declaration and schema consumer code.

## `sources/base-system/nftables/py/setup.py`
- **Purpose**: Thin setuptools entrypoint for compatibility with tools expecting `setup.py`.
- **Important symbols/configuration**:
  - Imports `setup` from setuptools and calls `setup()` with no args, deferring all config to `setup.cfg`.
- **Dependencies**: `setuptools`.
- **Integration role**: Backward-compatible build hook while project is primarily declarative (`setup.cfg` + `pyproject.toml`).
- **Risks**:
  - Minimal direct risk; mostly redundant in strictly PEP 517 flows, but harmless for legacy environments.
- **Study notes**:
  - Confirms packaging logic is intentionally centralized outside `setup.py` for maintainability.

