# Research: sources/base-system/bash/examples/shellmath/runTests.sh

## Purpose
Line-oriented test runner that parses `testCases.in`, maps each case to assertion calls, and prints per-line pass/fail results.

## Important symbols/config
- Entrypoint: `_main()`.
- Parser callback: `_shellmath_runTests(lineNumber, text)` via `mapfile -C`.
- Supports case prefixes: `Code`, `String` (and placeholder `Both` branch).
- Uses command buffer `__shellfloat_commandBuffer` for line continuation handling.
- Dynamically maps operation token to `_shellmath_<operation>`.

## Dependencies
- `source shellmath.sh`
- `source assert.sh`
- Default input file: `testCases.in` unless CLI arg provided.
- Uses `eval`, `mapfile`, regex parsing, and `type -t` function existence checks.

## Integration role
- Primary validation harness for arithmetic and parser behavior.
- Initializes precompute state (`_shellmath_precalc`) so private helpers can be tested directly.

## Risks
- Heavy dynamic evaluation (`eval`) means malformed test lines can execute unintended shell expressions.
- `Both` case label is accepted but not implemented as a dual assertion path.
- Global mutable buffers/state make re-entrant use fragile.

## Study notes
- Designed for curated in-repo tests, not untrusted input.
- Helpful as executable specification for function contracts and error-code behavior.
