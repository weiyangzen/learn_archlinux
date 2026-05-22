# Research: sources/arch-packaging/devtools/test/fixture/version/setup/git-custom/nvchecker.assert.toml

## Purpose
This fixture assertion file configures nvchecker to track `libfakekey` via a git source, likely to verify that devtools version-check setup correctly interprets custom git-based nvchecker entries.

## Important Symbols / Config
- Table key: `[libfakekey]`
- `source = "git"`
- `git = "git://git.yoctoproject.org/libfakekey"`

## Dependencies
- nvchecker TOML schema for git source definitions.
- Shared remote repository endpoint, matching the sibling PKGBUILD source.

## Integration Role
Serves as the version-check side of the same fixture pair. Test logic can compare or reconcile PKGBUILD source metadata with nvchecker expectations for `libfakekey`.

## Risks
- Same `git://` transport concerns (availability/security/deprecation pressure).
- No branch/tag constraint is specified; behavior may depend on nvchecker defaults and upstream HEAD state.
- If remote URI changes, tests may fail for environmental reasons rather than code regressions.

## Study Notes
- Extremely small file by design; it isolates the source-type mapping (`git`) and remote URI parity with PKGBUILD.
- The table name matching package name appears intentional for deterministic fixture lookup.
