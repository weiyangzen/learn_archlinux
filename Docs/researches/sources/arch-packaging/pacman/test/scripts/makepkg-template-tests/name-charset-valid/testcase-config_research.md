# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/name-charset-valid/testcase-config

## Purpose
Defines harness behavior and assertions for the `name-charset-valid` template test, including setup symlinks and expected post-template-rendered PKGBUILD content.

## Important Symbols / Config
- `arguments+=()`: no extra CLI args for this testcase.
- `expected_exitcode=0`: success is required.
- `_setup_testcase()`:
  - `ln -sr "templates/"{foo\@-_.+a-1.template,foo\@-_.+a.template}`
  - Creates relative symlinks to versioned and unversioned template files with escaped `@` in shell literal.
- `expected_output`: empty heredoc; no stdout/stderr assertions beyond exit code.
- `expected_result`: full expected transformed `PKGBUILD`, including:
  - `# template start; name=foo@-_.+a; version=1;`
  - injected body line `42 cookies`.

## Dependencies
- Bash features: arrays, heredocs, function definition, brace expansion.
- Files in local `templates/` directory:
  - `foo@-_.+a-1.template`
  - `foo@-_.+a.template`
- Test runner that reads `arguments`, executes `_setup_testcase`, and compares `expected_result`.

## Integration Role
Provides the oracle for this scenario: it verifies both template lookup precedence/versioning behavior and charset acceptance by asserting exact rendered file content.

## Risks
- Exact-string comparison makes the test brittle to harmless formatting changes.
- Symlink creation assumes expected relative directory layout; path drift can produce false negatives.
- Empty `expected_output` may miss regressions that only surface in logging/warnings.

## Study Notes
The test validates charset support through both lookup (`ln` targets) and rendered metadata (`name=...; version=1;`), not just parser acceptance.
