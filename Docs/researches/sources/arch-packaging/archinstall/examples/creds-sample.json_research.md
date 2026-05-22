# Research: sources/arch-packaging/archinstall/examples/creds-sample.json

## Purpose
Credential companion sample containing user account definitions and root password hash for non-interactive installs.

## Important Symbols / Config
- `users` array with:
  - `username`
  - `sudo` boolean
  - `enc_password` (hashed password placeholder)
- `root_enc_password` for root account.

## Dependencies
Parsed by authentication/user models in archinstall and consumed during `installation.create_users(...)` and root password setup.

## Integration Role
Separated secret-bearing config intended to pair with general install config, reducing the need to place credentials in the main JSON.

## Risks
- Placeholder hashes are nonfunctional if used directly.
- Storing hashes in plain files still requires secret handling controls.
- No password policy metadata; correctness depends on upstream hash format expectations.

## Study Notes
Useful minimal schema reference for auth payload shape; keep version compatibility in mind when generating hashes.
