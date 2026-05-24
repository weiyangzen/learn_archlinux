# Research: sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/data/gshadow

Source group: `group-007237-64c9823d2432`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/data/group`
- Purpose: Fixture `/etc/group` snapshot for a `shadow` subid/useradd test case.
- Important symbols/configuration: Standard system groups plus `foo:x:1000:`; includes low-ID system groups and high special group `nogroup:65534`.
- Dependencies: Must align with `gshadow` (same group names) and with `passwd` primary GIDs (`foo` uses GID 1000, `Debian-exim` uses 102, etc.).
- Integration role: Provides group namespace state before/after test action so `useradd` behavior can be validated deterministically.
- Risks: Any group/gshadow mismatch can cause test failures unrelated to subid logic; implicit assumptions about available GID space may hide portability issues.
- Study notes: Presence of many canonical Debian-style groups suggests this fixture is meant to resemble a real distro baseline, not a minimal synthetic set.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/data/gshadow`
- Purpose: Fixture `/etc/gshadow` companion to `group`.
- Important symbols/configuration: Most entries locked (`*`), service groups like `crontab`/`Debian-exim` use `x`, `foo:!::` explicitly disabled.
- Dependencies: One-to-one name consistency with `group`; parsed by shadow utilities when group security metadata is needed.
- Integration role: Ensures test exercises `useradd` in an environment with valid shadow-group metadata, not just plain `group`.
- Risks: Divergence from `group` contents can invalidate test intent; password marker differences (`*`, `x`, `!`) can affect edge behavior.
- Study notes: The file is security-state rich, which helps catch regressions where tools incorrectly rewrite or normalize gshadow entries.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/data/passwd`
- Purpose: Fixture `/etc/passwd` account database for the scenario.
- Important symbols/configuration: `foo:x:1000:1000::/tmp/foo:/bin/foobar`; typical system accounts; `Debian-exim` non-login shell.
- Dependencies: Must match `shadow` for user presence and `group` for primary GIDs.
- Integration role: Defines existing user namespace and UID/GID occupancy that subid allocation logic may reference indirectly.
- Risks: Nonstandard shell (`/bin/foobar`) and synthetic home may be intentional sentinels; accidental normalization by tooling could break expectations.
- Study notes: UID layout is sparse above system IDs, useful for tests that separate account-ID allocation from subordinate-ID allocation.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/data/shadow`
- Purpose: Fixture `/etc/shadow` password-aging state aligned with `passwd`.
- Important symbols/configuration: `foo:!:@TODAY@:0:99999:7:12:13849:` includes `@TODAY@` placeholder for date-stable assertions.
- Dependencies: User list must mirror `passwd`; placeholder likely expanded by test harness at runtime.
- Integration role: Prevents unrelated auth/aging checks from failing while testing subid behavior; supports deterministic time handling.
- Risks: If `@TODAY@` substitution fails, tests become date-sensitive and flaky.
- Study notes: Mixed markers (``, `*`, `!`) model real-world account states and can expose unintended rewrites by account-management code.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/data/subgid`
- Purpose: Fixture `/etc/subgid` subordinate GID range assignments.
- Important symbols/configuration: `root:100000:599990001`, `foo:600090001:10000` (large root span plus user span).
- Dependencies: Parsed by `useradd`/libsubid logic; keyed by account names present in passwd/group context.
- Integration role: Core input/output artifact for validating gap/placement behavior in subordinate GID allocation.
- Risks: Very large range sizes stress integer/boundary handling; off-by-one math around contiguous endpoints is easy to regress.
- Study notes: Range boundary between root and foo is tight, making it useful for allocator edge-case verification.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/data/subuid`
- Purpose: Fixture `/etc/subuid` subordinate UID assignments.
- Important symbols/configuration: `root:90000:5000`, `foo:100000:10000` (non-overlapping ranges with a visible gap between root end and foo start).
- Dependencies: Consumed with `subgid` by the same subid allocation code path; keyed to existing users.
- Integration role: Primary evidence for expected subordinate UID placement in this test case.
- Risks: Gap semantics are allocator-policy sensitive (fit-first vs append-first), so tests can fail when policy changes intentionally.
- Study notes: Compared with `subgid`, this file shows a different range topology, likely intentional to exercise UID/GID allocation differences.

