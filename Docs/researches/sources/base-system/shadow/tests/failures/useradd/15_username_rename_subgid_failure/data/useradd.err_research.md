# Research: sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/data/useradd.err

Source group: `group-005522-6e0cc3f8e142`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/data/group`

- **Purpose**: Fixture for `/etc/group` in a negative `useradd` test (`rename_subgid_failure`).
- **Important symbols/config**: Standard system groups plus `foo:x:1000:` (primary group for test user).
- **Dependencies**: Must stay consistent with `passwd` (`foo` has GID `1000`) and `gshadow` (`foo` group entry exists).
- **Integration role**: Baseline group DB used while `useradd` mutates account-related files.
- **Risks**: Any mismatch of `foo` GID/name with `passwd`/`gshadow` can cause failures unrelated to subgid rename behavior.
- **Study notes**: This file itself does not encode the failure trigger; it stabilizes surrounding account state.

### FILE: `sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/data/gshadow`

- **Purpose**: Fixture for `/etc/gshadow`, paired with `group`.
- **Important symbols/config**: Most groups locked (`*`), `foo:!::` (group password disabled/locked), admin/member lists empty.
- **Dependencies**: Name alignment required with `group`; `foo` must exist in both files.
- **Integration role**: Ensures shadow-group DB is present/valid so test focuses on subgid write path.
- **Risks**: Divergence from `group` can trigger parser/sync errors that mask intended rename failure.
- **Study notes**: Use as a consistency check when debugging unrelated group-database errors in this test.

### FILE: `sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/data/passwd`

- **Purpose**: Fixture for `/etc/passwd`.
- **Important symbols/config**: Test account `foo:x:1000:1000::/tmp/foo:/bin/foobar`.
- **Dependencies**: `foo` username/GID must match `group`; shadow entry must exist in `shadow`.
- **Integration role**: Provides pre-existing user context for a username-change/add flow that later touches subordinate ID files.
- **Risks**: Nonstandard shell (`/bin/foobar`) may be intentionally inert; changing it could alter test behavior if shell validation is involved elsewhere.
- **Study notes**: `foo` is clearly the target principal for this failure scenario.

### FILE: `sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/data/shadow`

- **Purpose**: Fixture for `/etc/shadow`.
- **Important symbols/config**: `foo:!:@TODAY@:0:99999:7:12:13849:` uses `@TODAY@` token (likely substituted by harness at runtime).
- **Dependencies**: Username set must align with `passwd`; token substitution depends on test framework preprocessing.
- **Integration role**: Supplies valid shadow state so failure can be isolated to `/etc/subgid` update/rename.
- **Risks**: If `@TODAY@` is not expanded, parsers may fail or produce date-related false negatives.
- **Study notes**: Presence of lock marker `!` indicates account is locked; likely irrelevant to subgid rename but important for fixture fidelity.

### FILE: `sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/data/subuid`

- **Purpose**: Fixture for `/etc/subuid`.
- **Important symbols/config**: `foo:100000:10000` grants subordinate UID range to `foo`.
- **Dependencies**: Username coupling with `passwd`/`shadow`; complementary `/etc/subgid` behavior is central to this test.
- **Integration role**: Confirms subordinate-ID feature is active for `foo`, so `useradd` should also process subordinate GIDs.
- **Risks**: If this entry is missing/renamed, code path for subordinate ID updates might not execute.
- **Study notes**: Only `subuid` is provided here; the failing `subgid` path is evidenced via `useradd.err`, not by a listed fixture file.

### FILE: `sources/base-system/shadow/tests/failures/useradd/15_username_rename_subgid_failure/data/useradd.err`

- **Purpose**: Expected/recorded stderr for failure assertion.
- **Important symbols/config**:
  - `rename FAILURE /etc/subgid+ /etc/subgid`
  - `useradd: failure while writing changes to /etc/subgid`
- **Dependencies**: Tied to filesystem behavior around temp-file-to-final rename for `/etc/subgid`.
- **Integration role**: Encodes the exact failure mode under test: write succeeded far enough to create `subgid+`, but atomic rename/finalization failed.
- **Risks**: Message-text coupling makes test brittle to upstream wording/path format changes.
- **Study notes**: This is the clearest oracle for intent: verify failure handling/reporting when `/etc/subgid` cannot be finalized.

