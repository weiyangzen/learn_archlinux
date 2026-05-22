# Research: sources/arch-packaging/archinstall/tests/data/test_deprecated_mirror_config.json

## Purpose
Legacy mirror configuration fixture that validates compatibility mapping from old mirror keys to current mirror/repository model.

## Important Symbols / Config
- Deprecated top-level key: `additional-repositories`.
- `mirror_config.custom_mirrors` entries contain repository-like fields: `name`, `url`, `sign_check`, `sign_option`.
- Also includes `mirror_regions` with an `Australia` URL list.

## Dependencies
- Exposed via `deprecated_mirror_config` fixture in `tests/conftest.py`.
- Parsed in `tests/test_args.py::test_deprecated_mirror_config_parsing`.
- Expected conversion: `additional-repositories -> optional_repositories` and `custom_mirrors -> custom_repositories`.

## Integration Role
- Regression harness for backward-compat mirror schema transformations.
- Protects CLI/config parser behavior for users carrying old config files.

## Risks
- Legacy naming overlap (`custom_mirrors` vs modern `custom_servers`/`custom_repositories`) can cause ambiguous migrations.
- Fixture does not cover mixed deprecated+modern key collisions.

## Study Notes
- Useful reference when touching mirror parsing codepaths or deprecation cleanup.
