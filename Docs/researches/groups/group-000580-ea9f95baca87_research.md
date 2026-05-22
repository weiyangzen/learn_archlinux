# Group Research Trace: group-000580-ea9f95baca87

## Scope Summary
This group covers three template fixtures under pacman's makepkg template test `keep-old-version`. Together they model versioned template resolution with a nested include (`perl-module` -> `perl-bla`) and validate that the system can preserve an older parent template version while still resolving nested template content.

## Files Studied
- `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates/perl-bla-1.2.template` (8 bytes, text)
- `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates/perl-module-1.0.template` (120 bytes, text)
- `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates/perl-module-1.1.template` (151 bytes, text)

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates/perl-bla-1.2.template_research.md`
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates/perl-module-1.0.template_research.md`
- `Docs/researches/sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates/perl-module-1.1.template_research.md`

## Integration Notes
- Setup symlinks point `perl-module.template` at `1.1` and `perl-bla.template` at `1.2`.
- Expected render in `keep-old-version/testcase-config` still uses parent template `perl-module` version `1.0`, confirming old-version retention.
- Nested include marker (`# template input; name=perl-bla`) resolves to `perl-bla` version `1.2` in expected output.
