# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/03_chpasswd_no_shadow_file/data/passwd

Source group: `group-007569-c7b968fd5cc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/03_chpasswd_no_shadow_file/data/passwd`

### Purpose
Test fixture for a `chpasswd` + PAM scenario where **no `/etc/shadow` file exists**.  
It provides the account database (`/etc/passwd`-style content) that the test uses as input state.

### Important symbols / configuration
- Standard passwd fields are present: `name:password:uid:gid:gecos:home:shell`.
- Most accounts use `x` in password field (normally meaning shadow-backed passwords).
- Two entries contain explicit test placeholders in the password field:
  - `lp:@PASS_MD5 test2@...`
  - `nobody:@PASS_MD5 test@...`
- `@PASS_MD5 ...@` appears to be a templated token replaced at test runtime with deterministic MD5 hashes.
- Mix of system/service users (`daemon`, `www-data`, `Debian-exim`, etc.) simulates realistic base system data.

### Dependencies
- Depends on the test harness/token expansion logic that resolves `@PASS_MD5 ...@`.
- Consumed by `chpasswd`/PAM test scripts under `03_chpasswd_no_shadow_file`.
- Semantics rely on shadow-utils behavior when passwd contains hashes directly and shadow file is absent.

### Integration role
- Acts as the authoritative credential/user database for this case.
- Enables validation of how `chpasswd` updates passwords when it cannot rely on `/etc/shadow`.
- Realistic user population helps detect unintended edits to non-target accounts.

### Risks / edge cases
- Placeholder expansion failure would invalidate assertions.
- MD5-specific placeholders may encode legacy behavior; could drift if defaults move to stronger hashes.
- Presence of `x` without shadow file can trigger fallback/path-dependent behavior across PAM/shadow-utils versions.
- Numeric UID/GID and shell diversity could hide unrelated failures if parsing assumptions change.

### Study notes
- Compare this fixture with sibling test cases that include a shadow file to isolate fallback logic.
- Track exactly which account(s) `chpasswd` is expected to modify and whether updates land in passwd directly.
- Verify whether test expectations are hash-algorithm-sensitive (MD5 vs system default crypt method).

