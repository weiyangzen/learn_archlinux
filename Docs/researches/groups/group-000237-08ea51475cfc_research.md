# Group Research Trace: group-000237-08ea51475cfc

## Group Summary
This group covers a CPAN-specific version-test fixture set in `arch-packaging/devtools`. The pair combines:
- a minimal PKGBUILD encoding Arch package metadata and a CPAN tarball URL template, and
- a minimal nvchecker assertion file declaring CPAN backend mapping.

Together they provide deterministic inputs for testing version/source resolution paths without invoking real package build logic.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/cpan.org/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/cpan.org/nvchecker.assert.toml_research.md`
