# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/templates/perl-module-1.1.template

## Purpose
Newer `perl-module` template revision (`1.1`) used as the active symlink target during setup, enabling regression checks that older pinned versions are not auto-upgraded.

## Important Symbols / Config
- Adds top-line marker: `echo "perl-module version 1.1"`
- Retains all `1.0` steps:
  - `echo "before bla template"`
  - `# template input; name=perl-bla`
  - `echo "after bla template"`
  - `perl Makefile.pl`, `make`, `make install`
- Size: `151` bytes.

## Dependencies
- Depends on nested `perl-bla` template include marker.
- Linked as `perl-module.template` by `_setup_testcase()` in keep-old-version scenario.

## Integration Role
Provides the "newest available" candidate in the templates directory while test expectations intentionally require rendered output from `perl-module-1.0.template`. Its presence is essential to verify that keep-old-version logic resists upgrading to this newer template.

## Risks
- If this file content converges with `1.0`, the testcase may lose discriminatory power.
- Any change to the unique banner line can invalidate expected behavior checks in related scenarios.

## Study Notes
- Most direct discriminator vs `1.0` is the first line announcing `1.1`.
- This same revision pattern is reused in sibling scenario `update-version-with-newest-option` where upgrade behavior is expected instead.
