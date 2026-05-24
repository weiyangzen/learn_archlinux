# Research: sources/base-system/shadow/tests/subids/60_newusers_no_subgid/data/newusers.list

Source group: `group-007217-49ebda0ba4c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/data/group`
- **Purpose**: Fixture for `/etc/group` state in subid-related `newusers` test case `60_newusers_no_subgid`.
- **Important symbols/config**: Standard system groups plus `foo:x:1000:`; no explicit member lists populated.
- **Dependencies**: Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role**: Provides group database context for `newusers` behavior when subgid handling is under test.
- **Risks**: If `foo` group or GID mapping diverges from `passwd` (`foo` user uses GID 1000), test validity becomes ambiguous.
- **Study notes**: Presence of `foo` here suggests this dataset may represent an expected/post-operation state, not a pristine pre-state.

### FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/data/gshadow`
- **Purpose**: Companion secure group fixture (`/etc/gshadow`) aligned with `group`.
- **Important symbols/config**: Most entries use `*`; `crontab` and `Debian-exim` use `x`; `foo:*::`.
- **Dependencies**: Name parity with `group` is required; parser behavior may depend on lock markers (`*`, `x`).
- **Integration role**: Ensures group-security file is present and coherent during `newusers` test execution.
- **Risks**: Marker differences (`*` vs `x`) can affect account/group lock semantics if test assertions are strict.
- **Study notes**: No administrators/members listed for `foo`, consistent with minimal fixture setup.

### FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/data/newusers.list`
- **Purpose**: Input batch line for `newusers`.
- **Important symbols/config**: `foo:fooPass:::User Foo - Gecos Field::/bin/sh` (name/password/gecos/shell provided; UID/GID/home omitted).
- **Dependencies**: Consumed by `newusers`; expected transformations appear in `passwd`/`shadow` fixtures.
- **Integration role**: Drives the single-user scenario central to this test.
- **Risks**: Cleartext password in fixture is intentional for testability but sensitive in real systems.
- **Study notes**: Omitted UID/GID fields force default allocation or existing-user handling path.

### FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/data/passwd`
- **Purpose**: Fixture for `/etc/passwd` content including `foo`.
- **Important symbols/config**: `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`; empty home field.
- **Dependencies**: Must align with `group` (`foo` GID 1000) and `shadow` (`foo` password/hash aging row).
- **Integration role**: Encodes expected account metadata after/before `newusers` depending on harness convention.
- **Risks**: Empty home directory field for `foo` can be edge-case sensitive in tools expecting non-empty home paths.
- **Study notes**: System account set resembles Debian-like defaults, useful for deterministic parser behavior.

### FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/data/shadow`
- **Purpose**: Fixture for `/etc/shadow` state with templated password/date handling.
- **Important symbols/config**: `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::` uses placeholders for hashed password and current day.
- **Dependencies**: Templating mechanism in test harness must resolve `@PASS_DES ...@` and `@TODAY@`.
- **Integration role**: Validates password processing and aging field generation by `newusers`.
- **Risks**: Time-dependent token (`@TODAY@`) can cause flaky comparisons if substitution is inconsistent.
- **Study notes**: `Debian-exim:!` indicates locked account marker behavior is part of baseline fixture context.

### FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/data/subuid`
- **Purpose**: Fixture for subordinate UID allocations.
- **Important symbols/config**: Single range `foo:100000:10000`.
- **Dependencies**: Cross-check target for subid logic; notably there is **no companion `subgid` file** in this work item.
- **Integration role**: Encodes the “no subgid” scenario while preserving subuid presence.
- **Risks**: If test framework implicitly expects paired subuid/subgid, behavior may vary by build/runtime configuration.
- **Study notes**: This file is the key artifact signaling the test’s intent around asymmetric subid availability.

