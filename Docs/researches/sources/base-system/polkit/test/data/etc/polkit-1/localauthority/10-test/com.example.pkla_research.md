# Research: sources/base-system/polkit/test/data/etc/polkit-1/localauthority/10-test/com.example.pkla

Source group: `group-004348-61c12fd23130`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/polkit/test/data/etc/polkit-1/localauthority/10-test/com.example.pkla`

### Purpose
Test fixture for PolicyKit Local Authority (`.pkla`) rules. It defines two sample authorization policies used to validate identity matching and per-session authorization outcomes.

### Important symbols / configuration
- Section `[Users and Root can do Foo]`
  - `Identity=unix-group:users;unix-user:root`
  - `Action=com.example.awesomeproduct.foo`
  - Results:
    - `ResultAny=no`
    - `ResultInactive=auth_self`
    - `ResultActive=yes`
- Section `[Users in netgroup baz can do Bar]`
  - `Identity=unix-netgroup:baz`
  - `Action=com.example.awesomeproduct.bar`
  - Results:
    - `ResultAny=no`
    - `ResultInactive=auth_self`
    - `ResultActive=yes`

### Dependencies
- Polkit local authority parser/engine (legacy `.pkla` backend behavior).
- NSS/identity backends for:
  - local users/groups (`unix-user`, `unix-group`)
  - netgroups (`unix-netgroup`), which may depend on system netgroup/NIS/LDAP configuration in real environments.
- Test harness that loads fixtures from `test/data/etc/polkit-1/localauthority/...`.

### Integration role
- Provides deterministic policy inputs for tests around:
  - multiple identity selectors in one rule (`;`-separated identities),
  - different identity types (group/user/netgroup),
  - session-state-dependent authorization (`Any`/`Inactive`/`Active`).

### Risks / edge cases
- Netgroup-based rule behavior can vary by host NSS setup outside test isolation.
- `.pkla` is a legacy mechanism in many modern polkit deployments; behavior may differ from JavaScript rulesets.
- Rule semantics rely on exact action ID matching; typo/mismatch in action strings would silently deny.

### Study notes
- Good minimal example of how `ResultAny`, `ResultInactive`, and `ResultActive` combine.
- Demonstrates that inactive sessions require self-auth (`auth_self`) while active sessions are granted directly.
- Useful reference fixture for comparing identity resolution paths across backends.

