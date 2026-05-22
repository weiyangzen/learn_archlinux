# Group Research Trace: group-000579-97b6796fff99

## Scope
Processed worker slot `19` manifest items for pacman `makepkg-template` test fixtures in `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/`.

## Group Summary
- The group covers one scenario with two files: fixture input (`PKGBUILD`) and harness assertions (`testcase-config`).
- Scenario intent is version-precedence stability: explicit template versions in marker comments must not be replaced by newer default symlink targets.
- `_setup_testcase` deliberately points `perl-module.template` at a newer `1.1` template while expected result still preserves `version=1.0`, confirming old-version retention.

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/testcase-config_research.md`

## Notes
- Both manifest files were read fully and analyzed with purpose, symbols/config, dependencies, integration role, risks, and study notes.
- No binary/unreadable files were in this group.
