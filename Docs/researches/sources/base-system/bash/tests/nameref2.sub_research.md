# Research: sources/base-system/bash/tests/nameref2.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/nameref2.sub
- Type: ASCII text
- Size: 132 bytes
- Line count: 7

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 5:foo=4

## Dependencies & Calls
  - 3:typeset -n ref=foo

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Nameref semantics are subtle around scope/readonly/arrays; behavior may differ across Bash minor versions.

## Study Notes
- Opening context (first lines):
```text
    # test readonly nameref variables
    # ksh93 allows this but not typeset -rn ref=foo?
    typeset -n ref=foo
    readonly ref
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
