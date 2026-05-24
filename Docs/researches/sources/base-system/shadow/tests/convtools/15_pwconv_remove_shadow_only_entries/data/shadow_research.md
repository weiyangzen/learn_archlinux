# Research: sources/base-system/shadow/tests/convtools/15_pwconv_remove_shadow_only_entries/data/shadow

Source group: `group-005072-47fa2d25f3da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/15_pwconv_remove_shadow_only_entries/data/shadow`

### Purpose
Test fixture for a `shadow` database used by the `convtools` scenario `15_pwconv_remove_shadow_only_entries`.  
It provides a realistic `/etc/shadow`-style input containing many system accounts plus at least one extra account (`foo`) likely meant to exist only in shadow.

### Important symbols / configuration
- Record format follows shadow fields: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has a real hash: `$1$...` (MD5-crypt style), unlike most others.
- Most system users use `*` in password field (typically non-login/locked).
- `Debian-exim` and `foo` use `!` (locked password marker).
- Aging values are mostly:
  - `lastchg`: `12977` (or `12991` for root)
  - `min`: `0`
  - `max`: `99999`
  - `warn`: `7`
- Empty trailing fields (`inactive`, `expire`, `reserved`) are intentional fixture shape.

### Dependencies
- Consumed by shadow test tooling under `tests/convtools`, likely together with paired `passwd` fixture data in the same test case.
- Semantics depend on shadow-utils parsing rules for `*`, `!`, and aging fields.

### Integration role
- Acts as the **input state** for conversion logic (`pwconv` behavior in this case).
- Specifically supports validating removal/cleanup of shadow entries that do not correspond to passwd entries (“shadow-only entries”).

### Risks / edge cases
- Test behavior is tightly coupled to sentinel meanings (`*` vs `!`); parser differences could change expectations.
- Hardcoded day counters (`12977`, `12991`) may be opaque to readers and reduce maintainability.
- Presence of legacy hash type on `root` could be misread as policy guidance; here it is fixture data only.

### Study notes
- When analyzing the test, compare this file against the case’s `passwd` input and expected outputs to identify exactly which accounts should be removed.
- Focus on `foo` (and any account absent from `passwd`) as likely primary assertion target.

