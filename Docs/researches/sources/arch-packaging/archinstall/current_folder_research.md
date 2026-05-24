# Folder Research: sources/arch-packaging/archinstall

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 16
- Recursive files: 309
- Direct child folders: 5

## Direct Child Folders

- `sources/arch-packaging/archinstall/.github`
- `sources/arch-packaging/archinstall/archinstall`
- `sources/arch-packaging/archinstall/docs`
- `sources/arch-packaging/archinstall/examples`
- `sources/arch-packaging/archinstall/tests`

## Direct File Signals

### `sources/arch-packaging/archinstall/.editorconfig`

- Status: `OK`
- Defines baseline cross-editor formatting rules for the repository, with Python-specific indentation behavior.
- - `root = true`: stops EditorConfig lookup at repo root.

### `sources/arch-packaging/archinstall/.flake8`

- Status: `OK`
- Configures Flake8 lint behavior and thresholding for local checks and CI/pre-commit runs.
- - `ignore = W191,W503,E704,E203`: suppresses tab-indentation warnings and selected style checks.

### `sources/arch-packaging/archinstall/.git`

- Status: `OK`
- Stores submodule gitdir indirection instead of a full `.git/` directory.
- - Content: `gitdir: ../../../.git/modules/sources/arch-packaging/archinstall`.

### `sources/arch-packaging/archinstall/.gitignore`

- Status: `OK`
- Defines ignore patterns for Python build outputs, Arch ISO artifacts, local runtime state, and developer machine files.
- - Broad recursive ignores for caches, wheels/eggs, `build/`, `dist/`, pkg artifacts, logs, VM/ISO outputs.

### `sources/arch-packaging/archinstall/.gitlab-ci.yml`

- Status: `OK`
- Defines GitLab CI pipeline for linting, optional testing scaffold, ISO build, and PyPI publish flow.
- - Global image: `archlinux/archlinux:latest`; `before_script: pacman -Sy`.

### `sources/arch-packaging/archinstall/.pre-commit-config.yaml`

- Status: `OK`
- Specifies local pre-commit quality gates for formatting, static analysis, and common repository hygiene checks.
- - `default_stages: ['pre-commit']`.

### `sources/arch-packaging/archinstall/.pypirc`

- Status: `OK`
- Defines distutils upload index target for publishing to PyPI.
- - `index-servers = pypi`.

### `sources/arch-packaging/archinstall/.readthedocs.yaml`

- Status: `OK`
- Configures Read the Docs build environment for Sphinx documentation publication.
- - Config version: `2`.

### `sources/arch-packaging/archinstall/CONTRIBUTING.md`

- Status: `OK`
- Contributor policy document covering workflow, branching, coding conventions, communication channels, and PR expectations.
- - Branch model: `master` as active development, patch branches named as next patch version.

### `sources/arch-packaging/archinstall/LICENSE`

- Status: `OK`
- Provides the full GNU General Public License v3.0 legal terms governing redistribution, modification, and warranty/liability conditions.
- - License text: GPL version 3 (29 June 2007).

### `sources/arch-packaging/archinstall/PKGBUILD`

- Status: `OK`
- Arch Linux package recipe for building, checking, and installing the `archinstall` release artifact and man page.
- - Package identity: `pkgname=archinstall`, `pkgver=4.3`, `pkgrel=1`, `license=(GPL-3.0-only)`.

### `sources/arch-packaging/archinstall/README.md`

- Status: `OK`
- Main project overview and operator guide covering installation modes, config-driven runs, testing workflows, profile options, troubleshooting, and mission scope.
- - Entry usage: `archinstall` guided script default, optional `--script`, `--config`, `--creds`, `--creds-decryption-key`.

### `sources/arch-packaging/archinstall/build_iso.sh`

- Status: `OK`
- Automates creation of an unofficial Arch ISO embedding the current `archinstall` checkout and installing it on shell startup.
- - Strict mode: `set -e`.

### `sources/arch-packaging/archinstall/pyproject.toml`

- Status: `OK`
- Canonical Python project metadata and tooling configuration hub (build system, dependencies, lint/type/test policy).
- - Build backend: `setuptools.build_meta`; `requires = ["setuptools>=77"]`.

### `sources/arch-packaging/archinstall/renovate.json`

- Status: `OK`
- Configures Renovate to update dependencies with custom logic that tracks selected runtime packages via Arch/Repology rather than PyPI.
- - Extends `config:recommended` and pins GitHub Action digests.

### `sources/arch-packaging/archinstall/schema.json`

- Status: `OK`
- Describes expected structure for `archinstall` declarative configuration inputs (installer options, profiles, packages, services, locale, and boot/disk/network choices).
- - Schema ID/version marker: JSON Schema Draft 2020-12.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
