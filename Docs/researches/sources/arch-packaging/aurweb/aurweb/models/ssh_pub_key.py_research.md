# Research: sources/arch-packaging/aurweb/aurweb/models/ssh_pub_key.py

- Purpose: Stores SSH public keys and extracts fingerprints.
- Important symbols/config: `SSHPubKey` on `schema.SSHPubKeys` keyed by `Fingerprint`; relationship to `User`; utility `get_fingerprint(pubkey)` shells out to `ssh-keygen -l -f -` and parses output.
- Dependencies: `subprocess.Popen/PIPE`, SQLAlchemy relationship APIs, `aurweb.schema`, `Base`.
- Integration role: Supports authentication/identity features tied to user SSH keys.
- Risks: External command dependency (`ssh-keygen` availability/output format) can break fingerprint parsing; subprocess use needs careful input trust assumptions.
- Study notes: Validation is implicit via `ssh-keygen` return code, raising `ValueError` on invalid input.
