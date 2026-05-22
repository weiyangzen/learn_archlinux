# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/update-version-with-newest-option/testcase-config

## Purpose
Defines the test harness behavior for validating `makepkg-template` with the newest-version option. It configures runtime flags, prepares template symlinks, and declares exact expected post-transform PKGBUILD output.

## Important Symbols and Config
- `arguments+=(-n)`: enables newest-version selection logic during template update.
- `expected_exitcode=0`: asserts successful command execution.
- `_setup_testcase()`: creates symlinks so generic template names resolve to versioned files.
- `ln -sr "templates/"{perl-bla-1.2.template,perl-bla.template}` and `ln -sr "templates/"{perl-module-1.1.template,perl-module.template}`: force `perl-bla` and `perl-module` to map to newest fixtures.
- `expected_output` here-doc: intentionally empty, asserting no stdout noise.
- `expected_result` here-doc: full canonical PKGBUILD after transformation, including:
  - updated marker `perl-module; version=1.1;`
  - nested `perl-bla; version=1.2;` marker and emitted lines
  - preserved `pkgname=foo` and `pkgver=1`

## Dependencies
- Requires surrounding test framework conventions (`arguments`, `expected_exitcode`, `_setup_testcase`, and result comparison hooks).
- Depends on `templates/` directory layout and specific template file names.
- Uses shell features (`IFS`, `read -d ''`, here-docs) compatible with the test runner shell.

## Integration Role
This config is the oracle for the scenario: given the input `PKGBUILD`, the harness applies template update logic with `-n` and compares the transformed file to `expected_result` byte-for-byte (or line-for-line, framework dependent).

## Risks and Edge Cases
- Symlink-based setup can fail on filesystems or environments with restricted link behavior.
- Empty `expected_output` makes the test sensitive to any incidental logging.
- Strict expected text can break from harmless formatting changes in generator output.
- Bash `read -d ''` behavior is subtle; portability issues may appear in non-bash runners.

## Study Notes
- The test is focused on deterministic template resolution to newest versions, not semantic build correctness.
- Nested expansion (`perl-module` invoking `perl-bla`) is the key behavior under test.
