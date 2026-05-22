# Research: sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-tarball-multi-group/nvchecker.assert.toml

## Purpose
This fixture assertion file defines expected nvchecker-style source metadata for the `kicad-library` package, mapping it to a git upstream. It is likely used to verify that version-check setup code resolves the PKGBUILD tarball source into the correct upstream git repository.

## Important Symbols / Config
- TOML table: `[kicad-library]`
- `source = "git"`
- `git = "https://gitlab.com/kicad/libraries/kicad-packages3D.git"`

## Dependencies
- Semantically depends on the neighboring fixture `PKGBUILD` for expected package identity and upstream origin.
- Consumed by test assertions in devtools version-test framework.

## Integration Role
- Acts as the expected-output side of fixture-based validation.
- Confirms handling of GitLab multi-group repository namespace (`kicad/libraries/...`) and normalization to `.git` remote URL.

## Risks / Edge Cases
- Only one package table is present although PKGBUILD is split; tests must define whether only `pkgbase` is asserted.
- If upstream URL normalization rules change (archive URL to git URL), this assertion may become brittle.

## Study Notes
- This file is intentionally minimal and declarative.
- High signal for parser behavior: archive tarball endpoint in PKGBUILD should map to this canonical git endpoint.
