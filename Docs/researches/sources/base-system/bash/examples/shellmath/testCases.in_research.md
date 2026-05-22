# Research: sources/base-system/bash/examples/shellmath/testCases.in

## Purpose
Declarative test specification consumed by `runTests.sh` for validating shellmath helper and arithmetic behavior.

## Important symbols/config
- Syntax: `assertionType expectedValue functionUnderTest [args ...]`
- Assertion types used: `Code`, `String`
- Covered areas:
  - Return-code mapping (`getReturnCode`)
  - Number parsing/validation including scientific notation branches
  - Add/subtract, multiply, divide
  - Sign handling, carries, leading/trailing zeros, recursive arity
  - Selected scientific-notation arithmetic outputs

## Dependencies
- Interpreted by `runTests.sh` parser and assertion layer in `assert.sh`.
- Expects function tokens without `_shellmath_` prefix (runner adds it).

## Integration role
- Serves as executable behavioral contract for most core operations.
- Provides regression baseline for precision/sign/format edge cases.

## Risks
- Not exhaustive for extreme overflow/underflow boundaries and malformed quoting cases.
- Line parsing depends on shell word splitting; complex strings require careful quoting.

## Study notes
- Good map of intended semantics, especially parser outputs (`integer fraction sign type scientificFlag`).
