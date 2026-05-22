# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/missing-template-file/PKGBUILD

## Purpose
Minimal fixture PKGBUILD used by the `makepkg-template` script test case `missing-template-file`. It intentionally embeds a template marker requesting `perl-module` version `1.0` so the test can validate failure behavior when that specific template file is absent.

## Important Symbols / Config
- `pkgname=foo`, `pkgver=1`: placeholder package metadata for parser validity.
- `build()` function contains template directives:
  - `# template start; name=perl-module; version=1.0;`
  - `# template end;`
- The `name` + `version` tuple is the key lookup input for `makepkg-template` template resolution.

## Dependencies
- Consumed by `sources/arch-packaging/pacman/test/scripts/makepkg-template_test.sh` via `-p <PKGBUILD>`.
- Depends on companion testcase setup in `testcase-config`, which only creates symlinks for `perl-module.template` and `perl-module-1.0.template` names, not the underlying template payload file.
- Parsed by the external `makepkg-template` executable under test.

## Integration Role
Acts as the deterministic trigger for a missing-template lookup path. The template marker is structurally valid, so the expected error originates from file discovery/resolution, not syntax parsing.

## Risks
- If marker syntax changes in `makepkg-template` parser, this fixture may silently stop targeting the intended code path.
- If packaging fixtures are refactored and a real `perl-module-1.0.template` appears in testcase templates, this test could become non-failing and mask regression intent.

## Study Notes
- File is intentionally tiny and avoids side effects; all scenario shaping happens through marker metadata plus testcase setup.
- This fixture is best interpreted together with harness behavior (`--template-dir`, output capture, expected exit code comparison).
