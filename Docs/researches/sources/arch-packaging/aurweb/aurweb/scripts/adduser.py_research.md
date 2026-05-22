# Research: sources/arch-packaging/aurweb/aurweb/scripts/adduser.py

## Purpose
CLI utility to create a user row in aurweb DB, optionally with SSH public key metadata.

## Important symbols/config
- `parse_args()`: requires `--username`, `--email`, `--password`; optional profile fields and `--type` account type.
- `main()`: resolves `AccountType`, creates `User`, optionally creates `SSHPubKey` with `get_fingerprint()`.
- Uses account type choices from `aurweb.models.account_type.ACCOUNT_TYPE_NAME`.

## Dependencies
- Internal: `aurweb.db`, `User`, `AccountType`, `SSHPubKey`, `get_fingerprint`.
- Standard library: `argparse`, `sys`, `traceback`.

## Integration role
- Administrative bootstrap/operations script for user provisioning.
- Uses transaction blocks (`with db.begin()`) for writes.

## Risks
- Password is accepted as CLI argument (`--password`), which can leak via process listings/history.
- No explicit duplicate-check handling in script; conflict behavior depends on DB constraints.
- SSH key host/comment trimming keeps only first two fields; malformed keys may still be stored if not validated upstream.

## Study notes
- Prints `user.json()` on success and returns exit code `0`; top-level exception handler prints traceback and exits `1`.
