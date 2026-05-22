# Research: sources/arch-packaging/devtools/test/fixture/version/setup/codeberg-tarball/nvchecker.assert.toml

## Purpose
This assertion fixture defines nvchecker source configuration for `xmobar` via its Codeberg Git repository. It supports version-test setup by expressing how upstream version data should be queried.

## Important symbols and configuration
- `[xmobar]`: package key matching PKGBUILD `pkgname`.
- `source = "git"`: version detection method is Git tag/revision based.
- `git = "https://codeberg.org/xmobar/xmobar.git"`: upstream repository endpoint on Codeberg.

## Dependencies
- nvchecker configuration schema and its `git` source handler.
- Network-reachable Codeberg Git repo during real checks (or mocked behavior in tests).
- Naming alignment with PKGBUILD fixture (`xmobar`).

## Integration role
This file complements the fixture PKGBUILD by specifying an independent upstream-check channel (Git metadata) while PKGBUILD uses tarball source URLs. The pair helps test whether tooling reconciles tarball-packaging metadata with nvchecker-based version assertions.

## Risks
- If upstream tag policy changes, Git-based version extraction may drift from tarball naming conventions.
- Endpoint stability depends on Codeberg availability and repository location.
- Minimal config omits explicit tag filters; implicit defaults can change behavior across nvchecker versions.

## Study notes
- The config is intentionally terse to isolate Codeberg Git source behavior.
- Cross-validating this with PKGBUILD `pkgver` logic is the likely purpose of the surrounding test fixture.
