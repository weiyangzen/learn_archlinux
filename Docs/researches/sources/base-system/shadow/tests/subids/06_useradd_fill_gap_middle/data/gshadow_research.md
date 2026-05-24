# Research: sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/data/gshadow

Source group: `group-007001-47c8b364e7eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/data/group`

- **Purpose:** Expected `/etc/group` after running `useradd foo` in this fixture.
- **Important symbols/configuration:** Adds `foo:x:1000:` as a new primary group entry; keeps a Debian-like baseline of system groups.
- **Dependencies:** `useradd` default behavior to create a same-name primary group (no `-n`/`-g` override in test).
- **Integration role:** Validated by `compare_file.pl` against live `/etc/group`; must stay aligned with `passwd` GID for `foo`.
- **Risks:** Any change to default group-creation policy or UID/GID allocation policy will break exact diff expectations.
- **Study notes:** Cross-check with `passwd` (`foo` uses GID `1000`) and `gshadow` (`foo` group must also exist there).

## FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/data/gshadow`

- **Purpose:** Expected `/etc/gshadow` companion to the group file after user creation.
- **Important symbols/configuration:** `foo:!::` indicates a locked group password; most system groups use `*`; a few entries use `x`.
- **Dependencies:** Group database update path in `useradd`/shadow tools that keeps `/etc/group` and `/etc/gshadow` synchronized.
- **Integration role:** Ensures group-side security metadata is created consistently with new group `foo`.
- **Risks:** Platform or shadow-version differences in default group password markers (`*`, `!`, `x`) can cause fixture drift.
- **Study notes:** Must maintain one-to-one group name coverage with `group` file.

## FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/data/passwd`

- **Purpose:** Expected `/etc/passwd` state after `useradd foo`.
- **Important symbols/configuration:** New entry `foo:x:1000:1000::/tmp/foo:/bin/foobar`.
- **Dependencies:** `config/etc/default/useradd` in this test sets `HOME=/tmp` and `SHELL=/bin/foobar`, which explain `foo`’s home/shell.
- **Integration role:** Verifies account identity fields and links to group/shadow/subid outcomes for the same username.
- **Risks:** Sensitive to allocation strategy (UID/GID `1000`) and defaults file semantics; minor policy changes can fail strict comparison.
- **Study notes:** `foo` is intentionally non-login-normalized (custom shell/path) to prove config propagation in addition to account creation.

## FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/data/shadow`

- **Purpose:** Expected `/etc/shadow` after `useradd foo`.
- **Important symbols/configuration:** `foo:!:@TODAY@:0:99999:7:12:13849:`  
  - `!` locked password  
  - `@TODAY@` placeholder replaced at compare time by current epoch day  
  - `12` inactive days, `13849` absolute expire day (from test default `EXPIRE=2007-12-02`)
- **Dependencies:** `compare_file.pl` performs `@TODAY@` substitution; `default/useradd` supplies inactive/expire defaults.
- **Integration role:** Checks aging/expiry policy wiring, not just user presence.
- **Risks:** Date/aging behavior is implementation-sensitive; without placeholder substitution this would be flaky.
- **Study notes:** This file encodes the strongest policy assertions in the fixture (aging fields), not just existence.

## FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/data/subgid`

- **Purpose:** Expected `/etc/subgid` after adding `foo`, specifically testing gap filling.
- **Important symbols/configuration:** Existing root ranges: `100000:100000` and `210000:10000`; new `foo:200000:10000` fills the middle gap.
- **Dependencies:** `useradd` subordinate GID allocator behavior with pre-seeded ranges from `config/etc/subgid`.
- **Integration role:** Primary assertion of this scenario (“fill gap middle”).
- **Risks:** If allocator policy changes (first-fit vs other strategy, size, ordering), this expected line will differ.
- **Study notes:** Arithmetic checks out: first range ends at `199999`, second starts at `210000`, leaving exact `10000` slot at `200000-209999`.

## FILE: `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/data/subuid`

- **Purpose:** Expected `/etc/subuid` mirror of subgid behavior for UIDs.
- **Important symbols/configuration:** Same pattern as subgid: `foo:200000:10000` between two root-owned ranges.
- **Dependencies:** Subordinate UID allocator path in `useradd`, seeded by `config/etc/subuid`.
- **Integration role:** Confirms both subuid and subgid allocate from the same middle-gap logic.
- **Risks:** Divergence between UID and GID allocator implementations would break this symmetry.
- **Study notes:** This pair (`subuid` + `subgid`) is the core regression target; other fixture files mostly validate side effects remain stable.

