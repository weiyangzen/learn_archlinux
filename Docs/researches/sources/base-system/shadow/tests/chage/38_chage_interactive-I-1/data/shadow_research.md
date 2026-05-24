# Research: sources/base-system/shadow/tests/chage/38_chage_interactive-I-1/data/shadow

Source group: `group-004653-a3a4c8ea9315`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chage/38_chage_interactive-I-1/data/shadow`

### Purpose
Test fixture for `chage` interactive behavior (`-I` / inactivity-related flow) using a controlled `/etc/shadow`-style dataset.

### Important symbols / configuration
- Standard shadow field layout per line:  
  `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`
- System accounts (`daemon`, `bin`, etc.) mostly use `*` or `!` password markers and common aging defaults.
- `root` and `myuser*` use `$1$...` hashes (MD5-crypt style), likely just deterministic test data.
- Targeted user variants:
  - `myuser1`: baseline aging values.
  - `myuser2`: non-default `min/max/warn` (`1/99996/5`).
  - `myuser3` / `myuser4`: explicit `expire` values (`0`, `1`).
  - `myuser5` / `myuser6` / `myuser7`: explicit `inactive` values (`0`, `1`, `1`).

### Dependencies
- Consumed by shadow test harness for `chage` (and parser logic equivalent to `/etc/shadow` reader).
- Depends on Linux shadow aging semantics (day counts since epoch, empty vs numeric optional fields).

### Integration role
Provides edge-case coverage for how interactive `chage` reads/displays/updates inactivity/expiration-related fields, especially distinctions between:
- empty field vs `0` vs `1`
- baseline defaults vs overridden aging policy

### Risks
- Misreading positional fields can invalidate test intent (inactive vs expire confusion).
- Numeric values are epoch-day based; interpretation errors can cause brittle assertions.
- MD5-style hashes are weak cryptographically (acceptable in fixtures, not production).

### Study notes
- Focus on `myuser3`–`myuser7` for interactive prompt/output differences.
- Verify expected behavior for “unset” (`""`) vs explicit zero in optional aging fields.
- Cross-check with test expected-output files to confirm which field each case is exercising.

