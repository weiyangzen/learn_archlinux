# Group Research: group-000257-8f73e70cc54a

## Group Summary
This group covers a PyPI-oriented version-check fixture in `devtools` tests. The files jointly model name translation between Arch package naming (`python-pyaml`) and upstream PyPI project naming (`pyaml`), with one metadata-heavy `PKGBUILD` fixture and one nvchecker assertion fixture.

## Cross-File Integration
- `PKGBUILD` defines package metadata, fixed version, and a PyPI tarball source pattern tied to `pyaml`.
- `nvchecker.assert.toml` declares nvchecker source resolution for the same package key and explicitly maps to PyPI project `pyaml`.
- Together they validate version-source mapping behavior rather than build/install behavior.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/pypi.io/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/pypi.io/nvchecker.assert.toml_research.md`
