# Research: sources/arch-packaging/archinstall/tests/test_password_strength.py

## Purpose
Parameterized unit test for `PasswordStrength.strength()` classification over representative password patterns.

## Important Symbols / Config
- Under test: `PasswordStrength` enum/static evaluator.
- Inputs map to expected buckets:
  - very weak: short/simple/empty/numeric-only.
  - weak/moderate/strong: progressively complex or long inputs.
- Single test function `test_password_strength` with `pytest.mark.parametrize`.

## Dependencies
- Third-party: `pytest`.
- Internal module: `archinstall.lib.models.users.PasswordStrength`.

## Integration Role
- Defines a compact behavioral contract for password scoring logic.
- Catches regressions in threshold/heuristic changes.

## Risks
- Small static corpus may underrepresent edge cases (unicode, repeated classes, passphrases with spaces).
- If scoring rules intentionally evolve, these assertions can become outdated quickly.

## Study Notes
- Includes an important non-obvious expectation: long lowercase-only string is considered `STRONG`.
