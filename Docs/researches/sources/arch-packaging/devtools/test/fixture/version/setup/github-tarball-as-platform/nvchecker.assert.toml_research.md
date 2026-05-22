# Research: sources/arch-packaging/devtools/test/fixture/version/setup/github-tarball-as-platform/nvchecker.assert.toml

## Purpose
This assertion file defines the expected nvchecker configuration outcome for the paired PKGBUILD fixture. It encodes the canonical upstream source and tag handling rules that test code should derive.

## Important symbols and config
- `[git-smash]`: package key aligned with `pkgname` in PKGBUILD.
- `source = "github"`: expected nvchecker backend/provider.
- `github = "anthraxx/git-smash"`: resolved owner/repository identifier.
- `use_max_tag = true`: instructs selection of highest semantic tag.
- `prefix = "v"`: expected tag prefix normalization for version lookup.

## Dependencies
- Depends on nvchecker TOML schema and test harness logic that reads assertion files.
- Depends on upstream GitHub tag naming style (`v*`) for expected version matching.

## Integration role
- Acts as an oracle file for fixture validation in `devtools/test/fixture/version/setup/github-tarball-as-platform`.
- Complements PKGBUILD by expressing expected version-check metadata after parsing/normalization.

## Risks
- If upstream tagging strategy changes (e.g., no `v` prefix), assertion may fail even if parser is correct for current upstream state.
- Tight coupling to expected nvchecker fields can cause brittle tests when schema or defaults evolve.

## Study notes
- The contrast between PKGBUILD source path (`.../archive/${pkgver}/...`) and nvchecker `prefix = "v"` is intentional and likely validates normalization across differing version representations.
