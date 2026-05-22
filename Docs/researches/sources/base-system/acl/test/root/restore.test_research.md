# Research: sources/base-system/acl/test/root/restore.test

## Purpose
Root-only regression test ensuring `setfacl --restore` correctly restores setuid file mode metadata after ownership changes.

## Important Symbols / Config
- Reference bug context: Red Hat Bugzilla #467936 comment trail.
- Flow:
  - create `passwd`, set `755` + `u+s`
  - snapshot ACL+metadata via `getfacl passwd > passwd.acl`
  - mutate owner (`chown bin passwd`), reapply setuid, then `setfacl --restore passwd.acl`
  - assert final mode/owner/group: `-rwsr-xr-x root root`.
- `# flags: s--` in saved ACL is key provenance for setuid restoration.

## Dependencies
- ACL utilities: `getfacl`, `setfacl`.
- Core permissions tools: `chmod`, `chown`, `ls`, `awk`, `sed`, `rm`.
- Root privileges required throughout.

## Integration Role
Provides a focused safeguard for metadata restoration correctness, complementing broader ACL permission tests with a specific ownership+setuid regression.

## Risks
- Relies on exact `ls` permission string formatting after `sed` normalization.
- Environment must preserve setuid semantics (may vary on hardened mounts/policies).

## Study Notes
- Very small deterministic test; excellent canary for restore-path regressions.
- Explicit cleanup removes both working file and ACL snapshot.
