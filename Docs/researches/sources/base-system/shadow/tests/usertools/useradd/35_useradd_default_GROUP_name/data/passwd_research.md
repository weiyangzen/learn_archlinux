# Research: sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/data/passwd

Source group: `group-007836-b2b1065f1fcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/data/passwd`

- **Purpose**
  - Seed `passwd` fixture for a `useradd` test case about default group-name behavior.
  - Provides pre-existing account state before the test runs.

- **Important symbols/configuration**
  - Standard system accounts (`root`, `daemon`, `www-data`, `nobody`, etc.) with expected UID/GID mappings.
  - Test subject account: `foo:x:1000:65534::/tmp/foo:/bin/foobar`.
  - `foo` has **UID 1000** and **primary GID 65534** (same numeric group as `nobody`), which is unusual for a normal user and likely intentional to validate group-selection logic.
  - Nonstandard shell for `foo`: `/bin/foobar` (likely dummy/invalid in real systems, acceptable in fixture data).

- **Dependencies**
  - Consumed by shadow test harness and `useradd` test scripts for this case.
  - Semantically paired with sibling fixture files (`shadow`, likely `group`/`gshadow` in same test tree).

- **Integration role**
  - Defines the baseline identity database snapshot that `useradd` mutates or validates against.
  - Ensures deterministic reproduction of edge conditions around default group naming and existing UID/GID landscape.

- **Risks**
  - If test logic assumes valid login shells, `/bin/foobar` could cause false assumptions.
  - Hardcoded UID/GID layout can become brittle if harness expectations drift.
  - Missing context from `group` fixture can hide why GID `65534` is critical.

- **Study notes**
  - Focus on how `foo`’s primary GID interacts with default group-name creation rules.
  - Compare this fixture with post-action expected outputs in the same test directory to infer assertion intent.

---

### `sources/base-system/shadow/tests/usertools/useradd/35_useradd_default_GROUP_name/data/shadow`

- **Purpose**
  - Seed `shadow` fixture matching the same account set as `passwd` for authentication-aging metadata during the test.

- **Important symbols/configuration**
  - Most system accounts are locked (`*`), `Debian-exim` uses `!`, consistent with non-login service accounts.
  - `foo` entry: `foo:!:@TODAY@:0:99999:7:12:13849:`
    - Password field `!` indicates locked password.
    - `@TODAY@` is a template placeholder to be substituted by harness at runtime.
    - Aging fields include min/max/warn plus explicit inactive/expire values (`12`, `13849`) to exercise date/aging handling.

- **Dependencies**
  - Requires test harness preprocessing for `@TODAY@` token substitution.
  - Must stay consistent with `passwd` usernames and account presence.

- **Integration role**
  - Supplies deterministic password/aging state so `useradd` behavior can be validated without unrelated auth-state variance.
  - Supports reproducible checks where creation/modification depends on current day or shadow defaults.

- **Risks**
  - If `@TODAY@` substitution fails, parser/tests may break or silently mis-evaluate aging logic.
  - Inconsistent lock markers (`*` vs `!`) across accounts can confuse assertions if not explicitly handled.
  - Legacy/hashed root password format may trigger parser differences across tool versions.

- **Study notes**
  - Trace where `@TODAY@` is expanded in the test framework.
  - Verify whether assertions inspect only `foo` or global shadow normalization, since mixed lock markers may be intentional coverage.

