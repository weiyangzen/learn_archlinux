# Research: sources/base-system/shadow/tests/usertools/usermod/03_usermod-p_no_shadow_entry_but_shadow_enabled/data/shadow

Source group: `group-008028-aeb76bec30eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/03_usermod-p_no_shadow_entry_but_shadow_enabled/data/shadow`

**Purpose**
- Test fixture for a `usermod -p` scenario in the Shadow test suite.
- Represents an `/etc/shadow`-format file used by this case (`no_shadow_entry_but_shadow_enabled`).

**Important symbols / configuration**
- Standard shadow fields per line: `user:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `root` uses an MD5-style hash (`$1$...`), system users mostly use `*` or `!` (non-login/locked).
- `foo` entry is notable: `foo:foopass:@TODAY@:0:99999:7:::`:
  - `foopass` appears as fixture content for password field.
  - `@TODAY@` is a template token, likely replaced by the harness with current day count.

**Dependencies**
- Depends on Shadow utilities correctly parsing `/etc/shadow`.
- Depends on test harness/token substitution for `@TODAY@`.
- Coupled to related test data/scripts in the same `usermod` case directory.

**Integration role**
- Provides account aging/password state baseline (or expected state) for this specific `usermod -p` behavior test.
- Helps validate handling when shadow is enabled and entry handling is edge-case driven by the scenario name.

**Risks**
- If `@TODAY@` substitution fails, test becomes invalid/flaky.
- Plain fixture password text (`foopass`) is insecure in real systems (acceptable only in isolated test data).
- Hardcoded aging values (`12977`, `12991`) may obscure intent unless test docs explain their meaning.

**Study notes**
- Confirm whether this file is input or expected output by checking the case driver/assertions.
- Compare with companion `passwd` fixture to understand the “no shadow entry” condition precisely.
- Verify how `usermod -p` is expected to transform `foo` across test steps.

