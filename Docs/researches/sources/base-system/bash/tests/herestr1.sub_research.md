# Research: sources/base-system/bash/tests/herestr1.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/herestr1.sub
- Type: ASCII text
- Size: 379 bytes
- Line count: 10

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 3:x="foo        bar"
  - 7:x="qux:::::bax"
  - 8:IFS=':'

## Dependencies & Calls
  - 4:cat <<< $x     # Word-splitting appears to collapse the run of whitespace
  - 5:cat <<< "$x"  # Whitespace preserved, as with here doc
  - 9:cat <<< $x     # Word-splitting appears to collapse the run of whitespace
  - 10:cat <<< "$x"  # Whitespace preserved, as with here doc

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Here-doc/here-string parsing cases are brittle; small parser changes may alter warnings and syntax-error boundaries.

## Study Notes
- Opening context (first lines):
```text
    # problems with word splitting unquoted here-strings present since bash-3.2
    
    x="foo        bar"
    cat <<< $x     # Word-splitting appears to collapse the run of whitespace
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
