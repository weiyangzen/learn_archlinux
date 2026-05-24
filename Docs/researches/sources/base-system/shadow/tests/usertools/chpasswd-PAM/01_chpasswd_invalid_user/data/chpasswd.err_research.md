# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/data/chpasswd.err

Source group: `group-007561-8d1e3845461d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/data/chpasswd.err`

**Purpose**  
Golden stderr fixture for the `chpasswd` PAM test where one input user (`foooo`) is invalid. It captures the exact failure text expected from PAM-backed password change flow.

**Important symbols / configuration**  
- `pam_chauthtok() failed` indicates failure inside PAM password-change API.
- `Authentication token manipulation error` is the PAM-provided reason string.
- `(line 3, user foooo)` ties failure to a specific input line/user in batch processing.

**Dependencies**  
- `chpasswd` built with PAM support.
- PAM stack behavior and error string formatting.
- Test harness that compares stderr output.

**Integration role**  
Acts as the expected output artifact for regression checking in `01_chpasswd_invalid_user`; verifies invalid user handling is reported and password is not changed.

**Risks**  
- Brittle across PAM implementations, distro patches, or localization (exact text match can fail).
- Line-number-sensitive expectations can break if test input shape changes.

**Study notes**  
This fixture tests user-facing diagnostics, not just exit status; it confirms both low-level PAM failure and higher-level `password not changed` reporting are emitted.

---

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/data/shadow`

**Purpose**  
Template `/etc/shadow` dataset used to initialize test state for the invalid-user `chpasswd` PAM scenario.

**Important symbols / configuration**  
- Standard shadow fields: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `@PASS_MD5 ...@` and `@TODAY@` are harness placeholders expanded at runtime.
- `*` and `!` entries represent locked/disabled login states for service accounts.
- Contains target real accounts (`lp`, `nobody`) plus many system users for realistic baseline.

**Dependencies**  
- Test framework macro substitution for `@PASS_MD5 ...@` and `@TODAY@`.
- Password hash format support (MD5-style hashes in this fixture).
- `shadow` toolchain parsing behavior for canonical shadow file syntax.

**Integration role**  
Provides deterministic account database context so the test can assert that invalid user updates fail without unintended changes to existing entries.

**Risks**  
- MD5-hash template usage may conflict with hardened configs that reject weak schemes.
- Static account set (Debian-like system users) may not generalize across environments.
- Fixed numeric `lastchg` values plus dynamic placeholders can hide date-related edge cases.

**Study notes**  
Focus on which accounts are expected mutable vs locked, and how template expansion controls reproducibility of password-related assertions.

