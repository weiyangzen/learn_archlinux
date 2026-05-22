# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/last-template-dir-has-precedece/PKGBUILD

## Purpose
Minimal makepkg test fixture input used to validate template expansion behavior. It defines base package metadata and includes a template directive comment for `perl-module`.

## Important symbols/config
- `pkgname=foo`: test package identifier.
- `pkgver=1`: test package version.
- `# template input; name=perl-module; version=1.0;`: marker consumed by makepkg template processing.

## Dependencies
- Consumed by pacman makepkg test harness in this testcase directory.
- Depends on template directories configured in sibling `testcase-config`.

## Integration role
Acts as the unexpanded source PKGBUILD. The harness runs makepkg with two `--template-dir` arguments and compares expansion output to `PKGBUILD.expanded` content.

## Risks
- Typo in directory name (`precedece`) is inherited by path-sensitive scripts; renaming could break test discovery.
- Template marker syntax is comment-based and brittle; minor formatting changes can alter parser behavior.

## Study notes
This file intentionally omits normal PKGBUILD fields to isolate template behavior. It is focused on deterministic expansion testing, not package build correctness.
