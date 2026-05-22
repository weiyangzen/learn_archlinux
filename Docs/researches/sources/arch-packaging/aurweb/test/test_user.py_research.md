# Research: sources/arch-packaging/aurweb/test/test_user.py

## Purpose
Comprehensive model/auth tests for user login/session behavior, credential role checks, password handling, serialization, and user-package interactions.

## Important symbols/config
- Fixtures for role variants: regular user, package maintainer, developer, combined PM+Dev.
- Auth flows:
- successful/failed login,
- banned-IP and suspended-user rejection,
- legacy salted-MD5 verification path,
- stale SID renewal,
- logout.
- Security/config: `User.minimum_passwd_length()` ties to config.
- Relationship checks: SSH keys, votes (`voted_for`), notifications (`notified`), package ownership list.
- Permission matrix: `can_edit_user` across all role combinations.
- Serialization checks: `.json()` timestamp int conversion vs `.as_dict()` datetime preservation.

## Dependencies
- `aurweb.auth`, `aurweb.auth.creds`, account type constants.
- Models: `User`, `Session`, `Ban`, `SSHPubKey`, `PackageVote`, `PackageNotification`, `Package`/`PackageBase`.

## Integration role
Defines critical auth/account domain expectations and role-based behavior used across UI and APIs.

## Risks and gaps
- Password/crypto behavior includes legacy branch expectations; implementation changes can have broad impact.
- Some tests depend on stringified `repr` format stability.

## Study notes
- Primary reference before modifying login/session/authz logic.
