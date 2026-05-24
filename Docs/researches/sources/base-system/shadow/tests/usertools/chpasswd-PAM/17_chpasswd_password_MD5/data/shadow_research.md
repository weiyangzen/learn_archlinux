# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/17_chpasswd_password_MD5/data/shadow

Source group: `group-007613-f7410504b3fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/17_chpasswd_password_MD5/data/shadow`

**Purpose**
- Fixture `shadow` database used by the `chpasswd` + PAM MD5 test case.
- Provides a controlled pre/post-check state for password hash updates, especially for MD5-encoded passwords.

**Important Symbols / Configuration**
- Standard `/etc/shadow` record format: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` already has a fixed MD5 hash (`$1$...`), confirming MD5 hash format in test data.
- Placeholder tokens indicate templated substitution during test setup:
- `@PASS_MD5 test2@` and `@PASS_MD5 test@`: expected MD5 hashes for known plaintext test inputs.
- `@TODAY@`: dynamic current day value for `lastchg`.
- Locked/system accounts use `*` or `!` in password field, preserving realistic distro baseline behavior.

**Dependencies**
- Depends on test harness/template expansion logic that replaces `@PASS_MD5 ...@` and `@TODAY@`.
- Depends on `chpasswd`/PAM behavior under MD5 policy, plus parser compatibility with standard shadow format.

**Integration Role**
- Acts as canonical account state for test `17_chpasswd_password_MD5`.
- Enables assertions that `chpasswd` writes MD5 hashes and updates `lastchg` correctly for target users (`lp`, `nobody`) while leaving unrelated system accounts unchanged.

**Risks / Fragility**
- MD5 is legacy/weak; tests may become brittle if build defaults disable MD5 in PAM/libcrypt.
- Placeholder replacement failures can create false negatives that look like hashing bugs.
- Date-sensitive `@TODAY@` can cause nondeterminism if test environment time handling differs.

**Study Notes**
- Focus validation on only mutated principals (`lp`, `nobody`) and expected hash prefix `$1$`.
- Compare semantics of `*` vs `!` lock markers when interpreting unchanged account lines.
- If failures occur, check template preprocessor output before investigating `chpasswd` logic.

