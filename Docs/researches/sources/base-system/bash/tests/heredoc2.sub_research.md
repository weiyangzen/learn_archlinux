# Research: sources/base-system/bash/tests/heredoc2.sub

## Purpose
Focused subtest script used by its companion tests file to isolate a specific parser/expansion/runtime edge case.

## File Profile
- Path: sources/base-system/bash/tests/heredoc2.sub
- Type: ASCII text
- Size: 61 bytes
- Line count: 9

## Important Symbols / Configuration
- Declared functions: (none declared)
- Notable assignments / env toggles:
  - 1:TEST=$(cat <<EOF | sort -u

## Dependencies & Calls
  - 1:TEST=$(cat <<EOF | sort -u

## Integration Role
Provides scenario-level coverage called from a parent tests file; often used for historical bug reproductions and parser corner cases.

## Risks
- Here-doc/here-string parsing cases are brittle; small parser changes may alter warnings and syntax-error boundaries.

## Study Notes
- Opening context (first lines):
```text
    TEST=$(cat <<EOF | sort -u
    abc
    geh
    def
```
- Suggested follow-up: run the owning tests with its paired right file to verify ordering-sensitive diagnostics and option side effects.
