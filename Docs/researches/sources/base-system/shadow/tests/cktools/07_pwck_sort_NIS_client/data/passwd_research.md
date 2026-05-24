# Research: sources/base-system/shadow/tests/cktools/07_pwck_sort_NIS_client/data/passwd

Source group: `group-004847-0dccd2e18531`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/07_pwck_sort_NIS_client/data/passwd`
- **Purpose**: Fixture `passwd` database for a `pwck`/`cktools` test focused on sorting and NIS-client (`+`) compatibility behavior.
- **Important symbols/config**
  - Standard local Unix accounts (`root`, `daemon`, …, `nobody`) with typical UID/GID ranges.
  - `foo:x:1000:1000:::/bin/false` as a normal local non-system user.
  - NIS compat entries at end:
    - `+miquels::::::` (include specific NIS user)
    - `+:*:::::/etc/NoShell` (wildcard NIS include with overridden shell policy)
- **Dependencies**
  - Parsed by Shadow tools (`pwck`) using passwd-field semantics.
  - Behavior depends on NSS/NIS compat interpretation of `+` entries.
- **Integration role**
  - Acts as input data to validate account-order and mixed local+NIS handling in test `07_pwck_sort_NIS_client`.
  - Pairs with sibling `shadow` fixture for cross-file checks.
- **Risks / edge cases**
  - Legacy `+` syntax is compat-mode specific; behavior may vary across environments/toolchain assumptions.
  - Non-login shells (`/bin/false`, `/etc/NoShell`) may trigger policy warnings depending on checker rules.
- **Study notes**
  - Entry ordering is intentional: local accounts first, NIS directives last.
  - `foo` is local-only here; useful contrast against NIS-related entries.

### `sources/base-system/shadow/tests/cktools/07_pwck_sort_NIS_client/data/shadow`
- **Purpose**: Companion `shadow` fixture for the same NIS-client sort/check scenario.
- **Important symbols/config**
  - Standard shadow records with aging fields (`lastchg:min:max:warn` mostly `12977:0:99999:7`).
  - Password markers:
    - `*` for locked/non-login service accounts,
    - `!` for explicitly locked (`Debian-exim`, `foo`),
    - `root` has an MD5 hash (`$1$...`).
  - NIS compat shadow entries:
    - `+:::::::` (generic NIS include)
    - `+foo2:!:::::::` (specific NIS user override/lock)
- **Dependencies**
  - Consumed by Shadow account-check tooling alongside `passwd`.
  - Requires parser support for legacy NIS `+` records in shadow format.
- **Integration role**
  - Enables cross-validation with `passwd` in `pwck` test flow (name alignment, ordering, and NIS compat rules).
- **Risks / edge cases**
  - Potential intentional mismatch signals (`+miquels` in passwd vs `+foo2` in shadow) can expose checker behavior around NIS overlays.
  - Legacy hash type (`$1$` MD5) is weak by modern standards, though acceptable in historical test fixtures.
- **Study notes**
  - This fixture appears designed for semantics testing, not secure production defaults.
  - Focus analysis on how `pwck` handles `+` entries during sort/consistency checks rather than authentication policy.

