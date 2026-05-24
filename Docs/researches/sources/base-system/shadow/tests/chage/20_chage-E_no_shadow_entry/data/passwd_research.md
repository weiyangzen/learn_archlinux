# Research: sources/base-system/shadow/tests/chage/20_chage-E_no_shadow_entry/data/passwd

Source group: `group-004607-42c23e3db3d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/20_chage-E_no_shadow_entry/data/passwd`

- **Purpose**
  - Fixture `/etc/passwd` dataset for a `chage` test scenario (`20_chage-E_no_shadow_entry`), providing account identities and password-source hints (`*`, `x`, literal hash/text).
- **Important symbols/configuration**
  - Standard 7-field passwd rows: `name:passwd:uid:gid:gecos:home:shell`.
  - Mixed password markers:
    - `x` (`bin`) implies shadow-backed password lookup.
    - `*` on many system accounts implies locked/non-login style marker.
    - `foo:abc:...` uses a literal passwd field value, notable because it differs from typical shadow-only setups.
  - Includes privileged/system/service users plus test user `foo` (`uid=1000`).
- **Dependencies**
  - Consumed together with companion `data/shadow`; behavior depends on `chage`/libshadow resolution rules between passwd and shadow.
- **Integration role**
  - Supplies identity baseline for test harness that likely runs `chage -E` against a selected user and validates error/exit-path handling when shadow state is inconsistent or missing.
- **Risks / edge cases**
  - Inconsistent passwd-vs-shadow semantics (e.g., literal passwd value for `foo` plus shadow entry present) can make test intent non-obvious.
  - Service-account-heavy fixture can mask which account is the actual target unless the test driver is inspected.
- **Study notes**
  - Verify which username the test invokes `chage` on; this file alone does not establish the exact failing account path.

---

### FILE: `sources/base-system/shadow/tests/chage/20_chage-E_no_shadow_entry/data/shadow`

- **Purpose**
  - Fixture `/etc/shadow` dataset paired with the passwd fixture to drive `chage -E` behavior under abnormal account metadata conditions.
- **Important symbols/configuration**
  - Shadow format in use: `name:passwd:lastchg:min:max:warn:inactive:expire:flag`.
  - Most accounts use locked/placeholder password fields (`*` or `!`) with common aging defaults (`12977:0:99999:7`).
  - `foo:!:12977:0:99999:7:::` provides a locked shadow entry for the user that had literal passwd-field auth in `passwd`.
  - `bin:*::::::15228:` is structurally unusual (many empty aging fields, explicit expire value), likely intentional to exercise parsing/expiration handling edge paths.
- **Dependencies**
  - Parsed by shadow-aware account tools (`chage`, supporting shadow library code) and correlated by username with `data/passwd`.
- **Integration role**
  - Encodes aging/expiry values and lock states that determine whether `chage -E` can update, rejects, or reports missing/invalid shadow information.
- **Risks / edge cases**
  - Sparse fields (empty `lastchg/min/max/...`) may trigger parser edge behavior differing by implementation strictness.
  - Coexistence of passwd-side and shadow-side password markers can produce ambiguous expectations if test assertions are not explicit.
- **Study notes**
  - Confirm expected output/exit code in the test script to determine whether the key condition is “missing shadow entry” vs “unusable/incomplete shadow entry.”

