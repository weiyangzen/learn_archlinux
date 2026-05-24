# Research: sources/base-system/shadow/tests/passwd/18_passwd_root_change_password_user/data/shadow

Source group: `group-006890-7825f8b3f1f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/18_passwd_root_change_password_user/data/shadow`

### Purpose
Test fixture for a `shadow` database used by `passwd` test case `18_passwd_root_change_password_user`. It seeds account password states before running the scenario where root changes another user’s password.

### Important symbols / configuration
- `root:$1$NBLBLIXb$WUgojj1bNuxWEADQGt1m9.:12991:0:99999:7:::`  
  Root has an explicit hashed password (`$1$...` = MD5-crypt format), with standard aging fields.
- System/service accounts (`daemon`, `bin`, `www-data`, etc.) mostly use `*` in password field.  
  This convention blocks password authentication for those accounts.
- `Debian-exim:!:` uses `!` lock marker, also preventing password login.
- `foo:@PASS_DES foopassword@:@TODAY@:0:99999:7:::`  
  Dynamic placeholders indicate test-time substitution:
  - `@PASS_DES foopassword@` likely expands to a DES-style hash for known plaintext `foopassword`.
  - `@TODAY@` likely expands to current day count for `lastchg`.

### Dependencies
- Depends on test harness/template expansion logic that resolves `@PASS_DES ...@` and `@TODAY@`.
- Depends on `passwd`/`shadow` parser honoring `/etc/shadow` field semantics (password hash markers and aging columns).

### Integration role
- Acts as deterministic input state for passwd behavior validation.
- Provides mixed account types (root, locked system users, normal test user `foo`) to ensure password-change logic is exercised in realistic `/etc/shadow` conditions.

### Risks
- Placeholder expansion failure would invalidate the fixture and could cause false negatives.
- Legacy hash format token (`PASS_DES`) may be sensitive to build-time crypto policy changes.
- Hardcoded root hash may become irrelevant if tests assume newer hash defaults elsewhere.

### Study notes
- Shadow line schema used here is `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- Key verification target in this fixture is user `foo`; other entries mostly provide environmental realism and lock-state coverage.

