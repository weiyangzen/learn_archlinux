# Research: `parseopts_test.sh`

## Purpose
Comprehensive TAP unit test for the `parseopts` shell function used by `makepkg` tooling. It validates short/long option parsing, optional/required arguments, stem matching, ambiguity handling, and end-of-options behavior.

## Important Symbols and Config
- `lib=${1:-${PMTEST_LIBMAKEPKG_DIR}util/parseopts.sh}`: parseopts library resolution from arg/env fallback.
- `. "$lib"` and type-check for `parseopts`: hard fails if function missing.
- Option definitions under test:
  - `OPT_SHORT="AcdefFghiLmop:rRsVb?"`
  - `OPT_LONG=( ... 'opt?' )`
- `tap_parse()` helper:
  - Runs `parseopts "$OPT_SHORT" "${OPT_LONG[@]}" -- "$@"`.
  - Checks `OPTRET` token count and exact token sequence.
  - Clears `OPTRET` after each assertion.
- `tap_plan 56`: fixed total assertions across all parsing scenarios.

## Dependencies
- TAP framework from `test/tap.sh` (`tap_plan`, `tap_is_int`, `tap_is_str`, `tap_finish`, `tap_bail`).
- parseopts implementation (`util/parseopts.sh` by default).
- Bash array/function semantics.

## Integration Role
Provides parser-level regression coverage for option semantics inherited by higher-level tools (notably `makepkg`). It ensures CLI behavior remains stable before integration tests execute full command workflows.

## Risks and Edge Cases
- Suppresses parser stderr (`2>/dev/null`), so diagnostics are not validated, only structured parse output.
- Tight coupling to token format in `OPTRET`; internal representation changes require coordinated test updates.
- Test list is static; new parser capabilities need manual case additions.

## Study Notes
- Includes nuanced cases: ambiguous stems (`--for`), exact stem disambiguation (`--force` vs `--forcever`), empty optargs, and mixed non-option arguments.
- Optional-argument coverage spans both long (`--opt`, `--opt=`) and short (`-bfoo`, `-Ab foo`) forms.
