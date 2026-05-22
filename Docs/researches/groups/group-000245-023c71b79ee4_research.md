# Group Research Trace: group-000245-023c71b79ee4

## Scope Summary
Group `group-000245-023c71b79ee4` contains two text fixtures under `sources/arch-packaging/devtools/test/fixture/version/setup/github-tarball`.

- The `PKGBUILD` fixture models Arch package metadata for a GitHub-tarball-based project (`git-smash`) with pinned checksums and PGP context.
- The `nvchecker.assert.toml` fixture provides Git-based version tracking rules (`v` prefix) for the same project.
- Together they support version/setup testing in devtools by aligning package metadata with external version discovery behavior.

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/github-tarball/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/github-tarball/nvchecker.assert.toml_research.md`
