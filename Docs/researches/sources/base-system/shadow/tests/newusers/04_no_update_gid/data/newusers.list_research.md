# Research: sources/base-system/shadow/tests/newusers/04_no_update_gid/data/newusers.list

Source group: `group-006613-0e1b901212a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/04_no_update_gid/data/newusers.list`

**Purpose**
- Input fixture for `newusers` in test case `04_no_update_gid`.
- Defines one account creation/update record to drive behavior around fixed UID/GID handling.

**Important symbols / configuration**
- Record format: `login:passwd:uid:gid:gecos:home:shell`.
- `foo:fooPass2:4242:4242:User Foo - Gecos Field::/bin/sh`
  - `login`: `foo`
  - plaintext password token for test input: `fooPass2`
  - explicit `uid/gid`: `4242/4242`
  - GECOS string populated
  - empty home field (`::`) leaves home behavior to `newusers` defaults/policy
  - shell forced to `/bin/sh`

**Dependencies**
- Consumed by `newusers` test harness/script for this scenario.
- Coupled with companion fixture files (`passwd/group/shadow` set) in same test directory.

**Integration role**
- Acts as the authoritative “requested state” for user `foo`; expected outputs are validated against transformed system db fixtures.

**Risks / edge cases**
- Empty home field can hide assumptions if defaults differ across environments/build options.
- Plain password in fixture is intentional but sensitive-looking; should remain confined to test data.

**Study notes**
- Focus on how `newusers` interprets explicit `gid=4242` when group-update behavior is disabled in this case (`no_update_gid`).


### FILE: `sources/base-system/shadow/tests/newusers/04_no_update_gid/data/shadow`

**Purpose**
- Expected/seed shadow database fixture after running test scenario.
- Verifies password-aging fields and password-hash substitution behavior for `foo`.

**Important symbols / configuration**
- Standard `/etc/shadow` colon fields: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- System/service accounts are locked (`*` or `!`) and mostly share baseline aging values.
- Key test line:
  - `foo:@PASS_DES fooPass2@:@TODAY@:0:99999:7:::`
  - `@PASS_DES fooPass2@` is a test macro placeholder for deterministic expected hash generation.
  - `@TODAY@` is a macro for current day count substitution at test runtime.
  - Aging policy: `min=0`, `max=99999`, `warn=7`.

**Dependencies**
- Macro expansion logic in the shadow test framework (for `@PASS_DES ...@`, `@TODAY@`).
- Compared against actual output from `newusers` execution.

**Integration role**
- Encodes expected post-operation auth state, specifically that `foo` password/aging are updated while preserving scenario constraints (including GID behavior validated via other fixtures).

**Risks / edge cases**
- Time-dependent placeholder (`@TODAY@`) can cause flaky assertions if expansion/timezone handling is inconsistent.
- Hash macro ties test expectation to selected hash algorithm helper; algorithm-policy changes can break fixture assumptions.

**Study notes**
- Cross-check this line with matching `passwd/group` fixtures for full `no_update_gid` intent; `shadow` alone validates auth metadata, not group mutation outcomes.

