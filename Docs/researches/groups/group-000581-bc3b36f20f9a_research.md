# Group Research Trace: group-000581-bc3b36f20f9a

## Scope summary
This group covers one makepkg template precedence testcase in pacman’s script tests. The files define:
- raw PKGBUILD input with a template marker,
- expected expanded PKGBUILD output,
- harness configuration that passes two template directories and asserts last-directory precedence.

Primary behavior under study: `--template-dir` ordering semantics where the final directory contributes the selected template content.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/last-template-dir-has-precedece/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/last-template-dir-has-precedece/PKGBUILD.expanded_research.md`
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/last-template-dir-has-precedece/testcase-config_research.md`

## Notable risks across group
- Path typo (`last-template-dir-has-precedece`) appears intentional in fixture naming; refactors can accidentally break path-based test wiring.
- Expected expanded text is duplicated across files, creating potential drift if one is edited without the other.
