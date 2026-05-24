# Research: sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/data/usage.out

Source group: `group-007856-40b0f2a9561a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/data/passwd`

- **Purpose**: Seed `/etc/passwd` fixture for a `useradd` test case validating behavior when default `INACTIVE` config is invalid (`-2`).
- **Important symbols/config**:  
  - Standard system accounts plus a pre-existing regular user `foo:x:1000:10::/tmp/foo:/bin/foobar`.  
  - `foo` entry gives a controlled non-system user baseline (UID 1000, GID 10, unusual shell) for mutation/consistency checks.
- **Dependencies**: Consumed with matching `shadow` fixture; test harness likely mounts/copies this into an isolated test root.
- **Integration role**: Provides account namespace context so `useradd` warning/error handling can be tested without ambiguity from missing core accounts.
- **Risks/edge points**:  
  - Nonstandard shell `/bin/foobar` may trigger unrelated failures if shell validation is active elsewhere.  
  - Fixture assumes Debian-like default system users; portability may vary if tests implicitly depend on exact account set.
- **Study notes**: Compare this static baseline against post-test generated passwd (if any) to confirm no unintended account changes when invalid `INACTIVE` is ignored.

---

### `sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/data/shadow`

- **Purpose**: Seed `/etc/shadow` fixture aligned with the passwd fixture for the same invalid-`INACTIVE` scenario.
- **Important symbols/config**:  
  - `foo:!:@TODAY@:0:99999:7::13849:` is the key line.  
  - `@TODAY@` placeholder indicates harness-time substitution for current day index; `13849` in field 8 (inactive/expire-related position) is intentionally present for lifecycle behavior checks.
- **Dependencies**: Must stay field-aligned with passwd usernames and test framework token replacement (`@TODAY@`).
- **Integration role**: Defines password-aging/account-expiry state so test can isolate effect of `/etc/default/useradd` `INACTIVE=-2` being invalid and ignored.
- **Risks/edge points**:  
  - Placeholder replacement failure (`@TODAY@` left literal) would invalidate assertions.  
  - Shadow field semantics are position-sensitive; minor formatting drift can change test meaning.
- **Study notes**: Track which shadow field the test expects `INACTIVE` to affect, then verify that invalid default does not override existing/expected values.

---

### `sources/base-system/shadow/tests/usertools/useradd/40_useradd_default_INACTIVE_invalid2/data/usage.out`

- **Purpose**: Expected stderr/usage output fixture for this negative-config test.
- **Important symbols/config**: Exact expected messages:  
  - `useradd: invalid numeric argument '-2'`  
  - `useradd: the INACTIVE= configuration in /etc/default/useradd will be ignored`
- **Dependencies**: Coupled to `useradd` message text and ordering; sensitive to upstream wording/localization changes.
- **Integration role**: Assertion oracle proving parser rejects invalid numeric `INACTIVE` and explicitly falls back by ignoring config.
- **Risks/edge points**:  
  - Brittle against message text edits or i18n environment differences.  
  - If stderr formatting changes (prefix/punctuation), test may fail despite correct behavior.
- **Study notes**: Prefer ensuring test environment uses stable locale (`C`) when matching this file; if framework supports, semantic matching could reduce churn from cosmetic message changes.

