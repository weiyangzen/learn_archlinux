# Research: sources/base-system/shadow/tests/subids/04_useradd_no_subuid/data/gshadow

Source group: `group-006993-0b8bef398b65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/data/group`
- **Purpose**: Seed `/etc/group` state for a shadow test scenario where account/group metadata is pre-populated before `useradd` behavior is validated.
- **Important symbols/config**: Standard system groups plus `foo:x:1000:`. `foo` group GID `1000` aligns with user `foo` primary GID in `passwd`.
- **Dependencies**: Must stay consistent with `passwd` (`foo` uid/gid), `gshadow` (`foo` group entry), and test harness expectations for Debian-like baseline groups.
- **Integration role**: Provides group namespace context so the test can isolate subid behavior rather than failing on missing group data.
- **Risks**: If `foo` GID drifts from `passwd`, test failures may look like subid regressions but are actually identity-map inconsistencies.
- **Study notes**: Presence of many canonical distro groups suggests fixture realism is intentional, reducing false positives from minimal synthetic data.

### FILE: `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/data/gshadow`
- **Purpose**: Companion secure group database fixture for the same scenario.
- **Important symbols/config**: Most entries `*` (locked/no usable group password), `crontab` and `Debian-exim` use `x`, and `foo:!::` indicates locked group password for `foo`.
- **Dependencies**: Must mirror `group` names one-to-one; especially `foo` must exist in both files.
- **Integration role**: Ensures tools that touch both `group` and `gshadow` run in a realistic state during subid tests.
- **Risks**: Mismatch with `group` can produce confusing failures unrelated to subuid/subgid logic.
- **Study notes**: Lock markers (`*`, `!`) are part of fixture semantics and should not be “normalized” casually.

### FILE: `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/data/passwd`
- **Purpose**: Seed `/etc/passwd` identities, including target user `foo`.
- **Important symbols/config**: `foo:x:1000:1000::/tmp/foo:/bin/foobar`; nonstandard shell/home values are likely deliberate fixture choices. Includes common system/service users.
- **Dependencies**: `foo` UID/GID must align with `group`; `foo` also appears in `shadow`. System accounts should align with `shadow` entries.
- **Integration role**: Establishes account baseline so test logic can focus on subordinate ID allocation/absence.
- **Risks**: Changing UID/GID or username casing can silently invalidate cross-file joins in test utilities.
- **Study notes**: This fixture appears to represent an already-existing local user (`foo`) rather than a brand-new account creation path.

### FILE: `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/data/shadow`
- **Purpose**: Seed secure password-aging data for users in `passwd`.
- **Important symbols/config**: `foo:!:@TODAY@:0:99999:7:12:13849:` uses placeholder `@TODAY@` (likely substituted by harness at runtime). `!` indicates locked password.
- **Dependencies**: Usernames must match `passwd`; date token substitution depends on test framework pre-processing.
- **Integration role**: Makes account aging deterministic while allowing “current day” normalization via token replacement.
- **Risks**: If `@TODAY@` is not replaced, parser/date assertions may fail non-obviously. Aging field edits can alter behavior under test even if subids are unchanged.
- **Study notes**: This file is a strong signal the test is time-sensitive but controlled through templating, not fixed epoch values.

### FILE: `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/data/subgid`
- **Purpose**: Defines subordinate GID allocation state for `foo`.
- **Important symbols/config**: `foo:100000:10000` assigns a subgid range start/count to `foo`.
- **Dependencies**: Depends on `foo` existing in passwd/group identity fixtures; conspicuously paired with likely absence of `subuid` in this test case (`useradd_no_subuid`).
- **Integration role**: Encodes the asymmetric condition “has subgid but no subuid” (or at least no subuid fixture), central to scenario coverage.
- **Risks**: Off-by-one/range-size changes can affect allocator behavior and expected outputs; adding a `subuid` fixture could invalidate test intent.
- **Study notes**: This is probably the key differentiator file for the case; treat it as the primary lever when interpreting failures.

