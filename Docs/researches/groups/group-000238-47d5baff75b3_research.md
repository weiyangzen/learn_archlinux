# Group Research: group-000238-47d5baff75b3

## Group Summary
This group covers a tightly scoped crates.io versioning test fixture under Arch `devtools` test data. The two source files form a matched pair:
- `PKGBUILD` encodes Arch package metadata and a crates.io download source at version `0.3.5`.
- `nvchecker.assert.toml` encodes nvchecker lookup rules for the same crate (`shotgun`).

Together they provide deterministic input for validating that version tooling correctly maps package metadata to crates.io-backed upstream checks.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/crates.io/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/crates.io/nvchecker.assert.toml_research.md`
