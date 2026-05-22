# Research: `sources/arch-packaging/aurweb/aurweb/cookies.py`

## Purpose
Single-responsibility helper for cookie `SameSite` policy value.

## Important Symbols / Config
- `samesite() -> "lax"`: hard-coded cookie same-site mode.

## Dependencies
None.

## Integration Role
Likely imported by auth/session cookie-setting logic to centralize policy choice in one place.

## Risks
- Hard-coded value means environment-specific policy changes require code edits.
- If some flows need `Strict` or `None`, this abstraction is currently too rigid.

## Study Notes
Find all call-sites to verify whether this policy is consistently applied to sensitive cookies.
