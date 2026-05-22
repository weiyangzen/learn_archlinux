# Research: `sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-git-multi-group/nvchecker.assert.toml`

## Purpose
Tiny assertion fixture configuring `nvchecker` for the same package namespace as the paired PKGBUILD. It defines which git repository should be interpreted as the authoritative version source.

## Important Symbols / Config
- Table `[kicad-library]`: matches the PKGBUILD `pkgbase` identity.
- `source = "git"`: version source type for checker behavior.
- `git = "https://gitlab.com/kicad/libraries/kicad-packages3D.git"`: selected upstream among multiple PKGBUILD git sources.

## Dependencies
- Consumed by test harness/assertion pipeline in `devtools` fixture tests.
- Depends semantically on matching package name and URL structure from adjacent PKGBUILD fixture.

## Integration Role
- Encodes expected resolver behavior: for a multi-git-source package, the test tracks `kicad-packages3D` as the monitored upstream.
- Acts as deterministic expected config for version-check tooling under `test/fixture/version/setup`.

## Risks
- Very narrow coverage: no assertions for the other three git sources in PKGBUILD.
- If package naming or chosen canonical repo changes, this file can silently drift from fixture intent unless tests fail clearly.

## Study Notes
- Useful minimal example of `nvchecker` git-source declaration tied to a split-package PKGBUILD.
- Highlights that fixture design can intentionally choose one source of truth in multi-repo packages.
