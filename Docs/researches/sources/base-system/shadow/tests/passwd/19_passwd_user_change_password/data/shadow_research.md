# Research: sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/data/shadow

Source group: `group-006894-42e1dc4c5261`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/data/shadow`

**Purpose**
- Test fixture for a `passwd` behavior case (user password change) using a synthetic `/etc/shadow`-style file.
- Provides baseline account/password-aging state before the test action runs.

**Important symbols / configuration**
- Shadow entry format used throughout: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has a real hash-like value (`$1$...`), indicating an existing encrypted password.
- Most system accounts use `*` (login disabled via password auth), and `Debian-exim` uses `!` (locked password).
- Target test user:  
  `foo:@PASS_SHA256 password-foo@:@TODAY@:0:99999:7:::`
  - `@PASS_SHA256 password-foo@` appears to be a test-template token for generating a SHA-256 password hash from `password-foo`.
  - `@TODAY@` appears to be a template token for current day count in `lastchg`.
  - Aging policy: `min=0`, `max=99999`, `warn=7`.

**Dependencies**
- Depends on test harness/template expansion that replaces `@PASS_SHA256 ...@` and `@TODAY@` with concrete values before/while running.
- Depends on `passwd`/`shadow` parser compatibility with standard shadow field semantics.

**Integration role**
- Acts as input state for test `19_passwd_user_change_password`; expected post-test assertions likely compare updated `foo` password hash and/or change date fields.
- Coexists with standard distro-like system account rows to mimic realistic file context.

**Risks / edge cases**
- If token substitution is skipped or incorrect, test may fail for parsing/auth reasons unrelated to `passwd` logic.
- Hash algorithm expectations can drift if build/test environment defaults differ from intended SHA-256 handling.
- Date-sensitive token (`@TODAY@`) can introduce nondeterminism if not consistently generated in harness.

**Study notes**
- For analyzing failures, inspect generated runtime shadow file (after token expansion), not only this template.
- Verify whether test expectations assert only `foo` changes or also preserve untouched system entries.

