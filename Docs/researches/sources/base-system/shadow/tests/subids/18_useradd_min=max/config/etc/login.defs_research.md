# Research: sources/base-system/shadow/tests/subids/18_useradd_min=max/config/etc/login.defs

Source group: `group-007047-aa393039ef23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/18_useradd_min=max/config/etc/group`
- **Purpose**: Baseline group database fixture for a shadow test environment.
- **Important symbols/config**: Standard system groups (`root`, `daemon`, `tty`, etc.), `users` at GID `100`, `nogroup` at `65534`, plus service groups like `crontab` (`101`) and `Debian-exim` (`102`).
- **Dependencies**: Must align with `/etc/gshadow` and referenced GIDs in `/etc/passwd`.
- **Integration role**: Provides deterministic group namespace before `useradd`/subid test actions run.
- **Risks**: Any mismatch with `/etc/gshadow` or `/etc/passwd` can make test failures ambiguous (group resolution vs subid logic).

## `sources/base-system/shadow/tests/subids/18_useradd_min=max/config/etc/gshadow`
- **Purpose**: Secure group-shadow companion to `/etc/group` in the fixture.
- **Important symbols/config**: Most entries are locked (`*`); `crontab` and `Debian-exim` use `x` placeholder style.
- **Dependencies**: Name/order consistency with `/etc/group`; shadow utilities that manage group passwords/members.
- **Integration role**: Ensures test runs with both classic and shadow group files present, matching realistic Linux behavior.
- **Risks**: Inconsistent entries with `/etc/group` can trigger failures unrelated to subordinate ID allocation.

## `sources/base-system/shadow/tests/subids/18_useradd_min=max/config/etc/login.defs`
- **Purpose**: Core behavior control for `useradd`/`groupadd` in this test fixture.
- **Important symbols/config**:
  - `UID_MIN 1000`, `UID_MAX 60000`; `GID_MIN 1000`, `GID_MAX 60000`.
  - **Subordinate ID constraints**: `SUB_UID_MIN=100000`, `SUB_UID_MAX=100000`, `SUB_UID_COUNT=1`; same for GID.
  - This creates a **single-point allocatable subuid/subgid range** (exactly one ID).
- **Dependencies**: Consumed by shadow tools (`useradd`, `newusers`, etc.); interacts directly with `/etc/subuid` and `/etc/subgid`.
- **Integration role**: Primary test lever for case `18_useradd_min=max`; validates edge behavior when min equals max.
- **Risks**:
  - Only one subordinate ID exists globally; second allocation attempts should fail or conflict by design.
  - Easy to misread as range support when it is effectively single-value allocation.

## `sources/base-system/shadow/tests/subids/18_useradd_min=max/config/etc/passwd`
- **Purpose**: Baseline account database fixture.
- **Important symbols/config**: Only system/service users present (no regular UID>=1000 accounts); `Debian-exim` user exists; shells mostly non-interactive/system.
- **Dependencies**: GIDs must resolve in `/etc/group`; password policy fields map to `/etc/shadow`.
- **Integration role**: Clean starting state so test-created users/subids are isolated and predictable.
- **Risks**: If a preexisting regular user were added here, it could consume UID/group/subid paths and break determinism.

## `sources/base-system/shadow/tests/subids/18_useradd_min=max/config/etc/shadow`
- **Purpose**: Password-aging and lock-state companion to `/etc/passwd`.
- **Important symbols/config**: Most system accounts are locked (`*`), `Debian-exim` explicitly disabled (`!`), root has empty hash in fixture context.
- **Dependencies**: Entry correspondence with `/etc/passwd`; interpreted by login/shadow tooling.
- **Integration role**: Completes realistic account metadata so user-management commands run in expected mode.
- **Risks**: Security semantics here are test-fixture-oriented, not production-safe; should not be reused outside isolated tests.

## `sources/base-system/shadow/tests/subids/18_useradd_min=max/config/etc/subgid`
- **Purpose**: Initial subordinate GID allocation table.
- **Important symbols/config**: File is empty.
- **Dependencies**: Populated by `useradd`/related tools using `SUB_GID_*` from `login.defs`.
- **Integration role**: Empty baseline allows test to verify first-write allocation behavior under `min=max`.
- **Risks**: If prepopulated, test intent (edge allocation from empty state) is invalidated.

## `sources/base-system/shadow/tests/subids/18_useradd_min=max/config/etc/subuid`
- **Purpose**: Initial subordinate UID allocation table.
- **Important symbols/config**: File is empty.
- **Dependencies**: Populated according to `SUB_UID_*` constraints in `login.defs`.
- **Integration role**: Critical to observing exact first allocation at `100000` and collision behavior thereafter.
- **Risks**: Any existing line would mask or alter the `min=max` edge-case outcome.

## Study Notes
- This fixture is tightly shaped to test subordinate-ID edge behavior, not general account management.
- The key mechanism is the trio `SUB_*_MIN == SUB_*_MAX` with `SUB_*_COUNT=1`, plus empty `subuid/subgid`.
- Most other files are stability scaffolding to keep failures attributable to subid logic.

