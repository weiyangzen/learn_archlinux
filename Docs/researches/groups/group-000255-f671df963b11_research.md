# Group Research Trace: group-000255-f671df963b11

## Group summary
This group contains two tightly coupled fixture files under `sources/arch-packaging/devtools/test/fixture/version/setup/opt-url/` used to validate version setup behavior in Arch `devtools` tests:
- A PKGBUILD fixture with explicit upstream `url` and templated `source` entries.
- A golden nvchecker assertion TOML describing expected source backend mapping.

Together they model metadata extraction/normalization paths, especially around optional URL handling and nvchecker config expectations.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/opt-url/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/opt-url/nvchecker.assert.toml_research.md`
