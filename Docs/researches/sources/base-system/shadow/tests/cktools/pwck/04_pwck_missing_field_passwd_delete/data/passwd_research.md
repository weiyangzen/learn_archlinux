# Research: sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/data/passwd

Source group: `group-004950-e12752bd173f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/data/passwd`

**Purpose**
- Test fixture representing a minimal, system-style `/etc/passwd` dataset for `pwck` test case `04_pwck_missing_field_passwd_delete`.

**Important symbols / configuration**
- 10 accounts: `root`, `daemon`, `bin`, `sys`, `sync`, `games`, `man`, `mail`, `proxy`, `backup`.
- Standard 7-field passwd format is used on every line: `name:passwd:uid:gid:gecos:home:shell`.
- Mostly non-login/system shells (`/bin/sh`), with notable special cases:
  - `root` uses `/bin/bash`
  - `sync` uses `/bin/sync`
- UID/GID layout is classic low-number system IDs (`root` = `0:0`, etc.).

**Dependencies**
- Must stay aligned with the sibling `data/shadow` file by username for account-level consistency checks.

**Integration role**
- Acts as the passwd-side input in a pwck scenario about a missing passwd field; likely paired with scripted mutation/validation logic in the test harness.

**Risks**
- If account order, names, or field counts drift from expected test logic, pwck diagnostics/prompts may change and break assertions.
- Any accidental extra/missing colon would alter the intended corruption point of the test.

**Study notes**
- Baseline appears syntactically valid; the “missing field” condition is likely introduced by test actions, not by this raw fixture content itself.

---

### FILE: `sources/base-system/shadow/tests/cktools/pwck/04_pwck_missing_field_passwd_delete/data/shadow`

**Purpose**
- Companion fixture for `/etc/shadow` used with the passwd fixture in the same `pwck` test case.

**Important symbols / configuration**
- 10 entries, username-for-username matching the passwd fixture.
- Root has a real hash-like value (`$1$...`, MD5-crypt style test data); all other system users are locked with `*`.
- Shadow aging fields are populated consistently:
  - `lastchg`: `12991` for root, `12977` for others
  - `min=0`, `max=99999`, `warn=7`
  - trailing empty `inactive`, `expire`, `flag` via `:::`.

**Dependencies**
- Relies on strict name parity with `data/passwd`; pwck typically cross-validates passwd/shadow account presence and structure.

**Integration role**
- Provides a structurally valid shadow-side control so the test can isolate passwd-field error handling behavior.

**Risks**
- Username mismatch with passwd fixture would introduce extra failure modes (missing shadow entries) and confound this case’s intent.
- Field-count/colon formatting is critical; malformed shadow lines could shift test focus away from passwd missing-field logic.

**Study notes**
- This fixture is intentionally conservative and uniform, suggesting the target defect is in passwd parsing/edit flow, not password aging semantics.

