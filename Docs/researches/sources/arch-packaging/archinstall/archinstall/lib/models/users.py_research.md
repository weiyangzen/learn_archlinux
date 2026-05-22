# Research: `models/users.py`

## Purpose
Defines user/password domain models, password strength heuristics, and safe serialization/display for account provisioning.

## Important symbols/config
- `PasswordStrength` enum with translated labels and color mapping.
- Heuristic evaluation via `PasswordStrength.strength(...)` and `_check_password_strength(...)` (character class + length thresholds).
- `Password` class:
  - accepts plaintext or encrypted password
  - auto-hashes plaintext with `crypt_yescrypt`
  - keeps plaintext in memory when provided
  - supports masked display via `hidden()`.
- `User` dataclass with safe `__str__` that avoids credential leakage.
- `User.parse_arguments(...)` supports deprecated `!password` plaintext and preferred `enc_password`.

## Dependencies
- `crypt_yescrypt` from `archinstall.lib.crypt`.
- Translation helper `tr(...)`.

## Integration role
- Core model layer for account creation, config persistence, and user table preview.
- Backward compatibility helps migrate old config formats.

## Risks
- Plaintext password retention (`_plaintext`) is convenient but sensitive.
- Parsing skips invalid entries silently (missing username/password), which may hide config mistakes.
- Strength checks are heuristic and not entropy-based.

## Study notes
- Credential handling intentionally separates display-safe vs serialized encrypted forms.
- Useful seam for hardening if stricter password policy is required.
