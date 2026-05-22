# Research: sources/base-system/bash/examples/shellmath/assert.sh

## Purpose
Provides assertion helpers for shellmath tests, validating either returned string values or Bash return codes.

## Important symbols/config
- Functions: `_shellmath_assert_returnCode`, `_shellmath_assert_returnString`, `_shellmath_assert_functionReturn`.
- Uses color constants: `RED`, `GREEN`, `NO_COLOR`.
- Forces optimized mode (`__shellmath_isOptimized=1`) while running assertions.
- Reads return payload from global storage using `_shellmath_getReturnValue*` helpers.

## Dependencies
- Depends on symbols from `shellmath.sh`: return code globals, storage helpers, and optimization flags.
- Invoked by `runTests.sh` via dynamically built commands.

## Integration role
- Test abstraction layer translating expected outcomes in `testCases.in` into executable checks.
- Standardizes output as `ok`/`FAIL(...)` strings for test harness reporting.

## Risks
- Uses `eval` to reconstruct multi-return values; malformed inputs could break parsing.
- Relies on shared global state; parallel test execution would be unsafe.

## Study notes
- Assertion engine validates function side effects (storage + return code), not stdout alone, which matches shellmath’s optimized API model.
