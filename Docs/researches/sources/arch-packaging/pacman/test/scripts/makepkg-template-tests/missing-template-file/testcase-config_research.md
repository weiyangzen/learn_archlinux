# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/missing-template-file/testcase-config

## Purpose
Defines expected behavior for the `missing-template-file` scenario in the `makepkg-template` script test suite. It configures a controlled template directory state where the requested template cannot be resolved to a real file.

## Important Symbols / Config
- `arguments+=()`: no extra CLI flags; baseline invocation.
- `expected_exitcode=2`: asserts operational/file-resolution failure status.
- `_setup_testcase()`: creates relative symlinks:
  - `templates/perl-module-1.0.template`
  - `templates/perl-module.template`
- `expected_output` heredoc:
  - `Failed to find template file matching 'perl-module-1.0.template'`
- `expected_result` heredoc is empty, asserting no generated output PKGBUILD content.

## Dependencies
- Sourced dynamically by `sources/arch-packaging/pacman/test/scripts/makepkg-template_test.sh`.
- `_setup_testcase` is conditionally executed by harness before running `makepkg-template`.
- Relies on `PKGBUILD` marker requesting `name=perl-module; version=1.0;`.
- Uses shell builtins (`read`, heredoc) and `ln -sr` for symlink setup.

## Integration Role
Provides the assertion contract consumed by TAP checks:
- exit code match (`tap_is_int`),
- stderr/stdout text match (`tap_diff` on captured output),
- resulting output file match (`tap_diff` against empty expected result).
It is the canonical oracle for this negative-path template-resolution test.

## Risks
- Error-string assertions are brittle to wording changes in `makepkg-template`; semantic behavior might remain correct while test fails.
- `ln -sr` portability can vary outside GNU/coreutils-compatible environments, though this is typically stable in Arch test contexts.
- Inherited shell state could affect `IFS/read` semantics if harness changes unexpectedly.

## Study Notes
- The symlink setup intentionally models missing payload/provenance rather than missing marker syntax.
- Empty `expected_result` confirms tool should not emit transformed PKGBUILD when template resolution fails.
