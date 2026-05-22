# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/last-template-dir-has-precedece/testcase-config

## Purpose
Shell-style testcase definition for the makepkg template test harness. Configures execution arguments, expected exit code, and expected textual result.

## Important symbols/config
- `arguments+=(--template-dir $testdir/$testcase/templates/first)`
- `arguments+=(--template-dir $testdir/$testcase/templates/last)`
- `expected_exitcode=0`: run must succeed.
- `expected_output` heredoc: empty expected stdout/stderr payload.
- `expected_result` heredoc: exact expanded PKGBUILD content to assert.

## Dependencies
- Uses harness variables (`$testdir`, `$testcase`) provided by surrounding pacman test framework.
- Relies on template fixtures under `templates/first` and `templates/last`.
- Couples with sibling `PKGBUILD` input and expansion expectation.

## Integration role
Encodes the core precedence rule under test: when multiple `--template-dir` values are passed, template material from the last directory should be chosen.

## Risks
- Behavior depends on harness parsing of heredocs and `IFS`/`read -d ''` idiom; shell portability issues could surface outside expected environment.
- Silent failures are possible if template fixture directories are missing but test harness setup masks setup errors.

## Study notes
The duplicated expected expanded text in this config (also present in `PKGBUILD.expanded`) indicates two validation touchpoints: explicit expected result and fixture-level expected artifact.
