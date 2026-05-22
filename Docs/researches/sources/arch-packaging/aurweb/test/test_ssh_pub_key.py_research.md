# Research: sources/arch-packaging/aurweb/test/test_ssh_pub_key.py

## Purpose
Tests SSH public key model behavior and fingerprint extraction helper.

## Important symbols/config
- Constant sample key `TEST_SSH_PUBKEY`.
- Tests model field integrity/case sensitivity and `get_fingerprint` correctness.
- Fingerprint expected value derived by invoking `ssh-keygen -l -f -` in subprocess.
- Invalid key format must raise `ValueError`.

## Dependencies
- External tool dependency: system `ssh-keygen` availability.
- Models: `SSHPubKey`, `User`.

## Integration role
Validates account SSH key ingestion and fingerprint derivation used in auth/identity workflows.

## Risks and gaps
- Environment dependency on `ssh-keygen` could cause platform-specific failures.
- Only one key type/sample exercised.

## Study notes
- Keep in sync with `util.parse_ssh_key(s)` tests when changing key parsing pipeline.
