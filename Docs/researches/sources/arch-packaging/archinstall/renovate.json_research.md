# Research: sources/arch-packaging/archinstall/renovate.json

## Purpose
Configures Renovate to update dependencies with custom logic that tracks selected runtime packages via Arch/Repology rather than PyPI.

## Important symbols/config
- Extends `config:recommended` and pins GitHub Action digests.
- Enables `pre-commit` manager.
- Custom regex managers map runtime deps in `pyproject.toml` to `repology` datasource (`arch/python-*` naming).
- Special mapping for `systemd_python` to `arch/python-systemd`.
- Auto-merge rule for dev tooling dependencies (`mypy`, `ruff`, `flake8`, pre-commit hooks).
- Disables PyPI updates for runtime deps tracked via Arch repo packages.

## Dependencies
- Renovate service/bot.
- Repology package metadata and naming conventions.

## Integration role
Reduces false-positive update churn and aligns dependency updates with Arch Linux packaging reality.

## Risks
- Regex-based extraction is fragile to formatting changes in `pyproject.toml`.
- Arch-repo-centric update strategy may lag upstream security updates available on PyPI first.

## Study notes
This is a deliberate distro-aligned dependency governance model, not a generic Python package update policy.
