# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/keep-old-version/testcase-config

## Purpose
Defines harness behavior for the `keep-old-version` scenario, asserting successful execution and no mutation of the version-pinned template blocks.

## Important Symbols / Config
- `arguments+=()`: no extra CLI arguments; validates default template expansion path.
- `expected_exitcode=0`: scenario should succeed.
- `_setup_testcase()` prepares template lookup aliases:
  - `perl-bla.template -> perl-bla-1.2.template`
  - `perl-module.template -> perl-module-1.1.template`
- `expected_output` heredoc is empty: no required stdout/stderr match.
- `expected_result` heredoc reproduces the input PKGBUILD content exactly, including `version=1.0` for `perl-module` and `version=1.2` for `perl-bla`.

## Dependencies
- Bash test harness behavior (`IFS=""`, `read -d ''`, heredocs).
- Template symlink setup in local `templates/` directory.
- makepkg-template logic that must prefer explicit inline version pins over unversioned template symlink targets.

## Integration Role
This file is the assertion contract paired with the scenario PKGBUILD. It validates that even when `perl-module.template` points to `1.1`, the parser keeps the explicitly requested `1.0` block unchanged.

## Risks
- Asserts full-text equality, so innocuous formatting/diagnostic changes can fail the test.
- Relies on symlink creation semantics (`ln -sr`) that may vary in constrained environments.
- If parser behavior intentionally changes (e.g., automatic normalization), this fixture will fail until expectations are updated.

## Study Notes
- Core behavior under test is precedence: inline `version=` pinning must override evolving default template pointers.
- Empty `expected_output` keeps the test focused on transformed content and exit status, not logging text.
