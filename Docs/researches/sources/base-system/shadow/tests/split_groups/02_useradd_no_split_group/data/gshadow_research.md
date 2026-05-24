# Research: sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/data/gshadow

Source group: `group-006912-f5a52f685662`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/data/group`
- **Purpose:** Fixture for `/etc/group` in the `split_groups/02_useradd_no_split_group` test scenario.
- **Important symbols/config:**  
  - `foo:x:999:foo1,foo2,foo3` is the key line: one unsplit member list on a single group entry.  
  - `foo1/2/3` each also has its own group (`gid 1000/1001/1002`), matching common per-user primary-group layout.
- **Dependencies:** Must stay name/GID-consistent with `passwd` (primary GIDs) and with `gshadow` (group names + member list).
- **Integration role:** Baseline group state used to validate `useradd` behavior when group splitting is not expected.
- **Risks:** Any divergence in members/GIDs vs companion files can cause false failures unrelated to split-group logic.
- **Study notes:** Presence of many system groups makes fixture realistic; `foo` is the targeted non-system test group.

### `sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/data/gshadow`
- **Purpose:** Companion `/etc/gshadow` fixture aligned with the `group` file.
- **Important symbols/config:**  
  - `foo:*::foo1,foo2,foo3` mirrors `group` membership and is central to the test.  
  - Password-field variation exists (`*`, `x`, and `!`), notably `foo3:!::`.
- **Dependencies:** Must remain synchronized with `group` group names and membership lists.
- **Integration role:** Verifies that secure group metadata remains coherent when `useradd` runs in no-split mode.
- **Risks:** Member-list mismatch between `group` and `gshadow` is a classic fixture integrity hazard.
- **Study notes:** Empty admin fields (`::`) indicate no designated group admins in this fixture.

### `sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/data/passwd`
- **Purpose:** `/etc/passwd` fixture providing user identities and primary group bindings.
- **Important symbols/config:**  
  - Test users: `foo1`, `foo2`, `foo3` with UIDs/GIDs `1000/1001/1002`.  
  - `foo1` and `foo2` use `/bin/false`; `foo3` uses `/bin/sh` and has `/home/foo3`.
- **Dependencies:** Primary GIDs must map to valid groups in `group`; usernames must match entries in `shadow`.
- **Integration role:** Defines account-level baseline before `useradd`, especially around user/group relationships.
- **Risks:** Inconsistent shell/home conventions across test users may confound assertions if tests assume uniform account style.
- **Study notes:** `nobody` and standard system accounts are included to emulate a distro-like passwd population.

### `sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/data/shadow`
- **Purpose:** `/etc/shadow` fixture for password/aging state in the same scenario.
- **Important symbols/config:**  
  - `foo3:!:@TODAY@:0:99999:7:::` is key: includes `@TODAY@` placeholder for last-change date.  
  - Many service/system accounts use `*` (disabled auth), while several users use `!` (locked).
- **Dependencies:** Username set must match `passwd`; `@TODAY@` implies preprocessing/substitution by test harness.
- **Integration role:** Supports deterministic checks involving account aging/locking while exercising `useradd`.
- **Risks:** Date-token substitution failures or timezone/day-boundary issues can make tests flaky.
- **Study notes:** Mixed lock markers (`*` vs `!`) suggest the test may intentionally preserve existing auth-state semantics during modifications.

