# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/compose-multiple-template-dirs/testcase-config

## Purpose
This shell-style test configuration defines how the makepkg template test should execute and what exact rendered output is expected when composing templates from multiple directories.

## Important symbols/config
- `arguments+=(--template-dir $testdir/$testcase/templates/build)`
- `arguments+=(--template-dir $testdir/$testcase/templates/package)`
  These append two template roots in order, validating multi-dir composition.
- `expected_exitcode=0`: Declares success path expectation.
- `expected_output` heredoc: intentionally empty stdout expectation.
- `expected_result` heredoc: authoritative expected transformed PKGBUILD content, including:
  - Original `pkgname`/`pkgver`
  - Inserted `build() {}` block bracketed by `# template start/end` comments
  - Inserted `package() {}` block bracketed similarly

## Dependencies
- Depends on harness variables (`arguments`, `testdir`, `testcase`) provided by the pacman test framework.
- Depends on template assets in sibling `templates/build` and `templates/package` directories.
- Depends on makepkg/template engine preserving deterministic insertion order matching argument order.

## Integration role
- Bridges the fixture `PKGBUILD` and template directories to a runnable scenario.
- Encodes the regression contract for both process behavior (exit code/output) and final file rendering.
- Provides a golden expected result used for pass/fail comparison in automated tests.

## Risks
- Order-sensitive assertions can fail if upstream template merge order semantics change.
- Exact-text comparison is brittle to harmless formatting differences (spacing/newline/comment wording).
- Uses shell parsing constructs (`IFS`, `read -d ''`) that rely on harness compatibility.

## Study notes
- This is a strict golden-file style test: behavior is validated by exact output text, not semantic parsing.
- Multi-directory argument setup is the core of the testcase; each template dir contributes one lifecycle function.
