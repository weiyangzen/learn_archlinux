# Research: sources/base-system/shadow/tests/subids/02_useradd_with_subids/data/gshadow

Source group: `group-006985-78938f3db0ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/data/group`

- **Purpose**: Fixture `group` database for the `useradd_with_subids` test case; defines baseline primary/supplementary groups before test actions.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.).
  - `foo:x:1000:` aligns with test user/group identity.
- **Dependencies**:
  - Must stay consistent with `passwd` (user `foo` has GID `1000`).
  - Paired with `gshadow` entries for group shadow metadata.
- **Integration role**: Input state for shadow-utils account/group tools (likely `useradd`/related helpers) during test execution.
- **Risks**:
  - UID/GID mismatches across fixtures can make failures look like subid logic bugs.
  - Reordering/omitting required system groups may affect parser or tool assumptions in tests.
- **Study notes**: Looks like Debian-style seed data plus explicit `foo` test principal.

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/data/gshadow`

- **Purpose**: Fixture `gshadow` counterpart to `group`.
- **Important symbols/config**:
  - `*` and `!` password markers across groups.
  - `foo:!::` indicates locked/no usable group password for `foo`.
- **Dependencies**:
  - One-to-one name alignment with `group` is expected.
  - Parsed together with `group` by group-management code paths.
- **Integration role**: Ensures group shadow handling does not interfere with subid-related user creation logic.
- **Risks**:
  - Missing group names between `group`/`gshadow` can trigger unrelated validation errors.
  - Password marker semantics (`*`, `x`, `!`) are easy to misread in assertions.
- **Study notes**: Primarily structural parity data; not the main focus of subuid/subgid behavior.

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/data/passwd`

- **Purpose**: Fixture `passwd` user database state.
- **Important symbols/config**:
  - `foo:x:1000:1000::/tmp/foo:/bin/foobar` is the target test user baseline.
  - Mix of system/service accounts (`daemon`, `www-data`, `Debian-exim`, etc.).
- **Dependencies**:
  - `foo` must match `group` GID 1000 and `shadow` entry.
  - Home/shell values may be checked by account-management paths even in subid-focused tests.
- **Integration role**: Canonical pre-test account map used by `useradd`-related operations.
- **Risks**:
  - Nonstandard shell (`/bin/foobar`) could affect tests if shell validation is enabled.
  - Any UID/GID drift from companion files can cause false negatives.
- **Study notes**: Data emphasizes realistic distro-like context rather than minimal synthetic-only rows.

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/data/shadow`

- **Purpose**: Fixture `shadow` password-aging/auth metadata.
- **Important symbols/config**:
  - `foo:!:@TODAY@:0:99999:7:12:13849:` includes `@TODAY@` placeholder token for deterministic date substitution by test harness.
  - Locked passwords for most non-root users (`*`/`!` patterns).
- **Dependencies**:
  - Must include entries for users in `passwd` (especially `foo`).
  - Requires preprocessing/substitution support for `@TODAY@`.
- **Integration role**: Validates that account creation/subid operations preserve or correctly set shadow metadata.
- **Risks**:
  - If `@TODAY@` is not replaced, parser/date assertions may fail.
  - Aging fields are positional; off-by-one colon issues are high-impact and subtle.
- **Study notes**: Placeholder usage is a key signal this fixture is template-driven, not static literal data.

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/data/subgid`

- **Purpose**: Fixture for subordinate GID allocation map.
- **Important symbols/config**:
  - `foo:100000:10000` assigns `foo` a subgid range start `100000`, count `10000`.
- **Dependencies**:
  - Should pair with `subuid` for symmetric subordinate ID setup.
  - Consumed by shadow-utils subid parsing/allocation logic.
- **Integration role**: Core data proving `foo` already has subordinate group IDs in this scenario.
- **Risks**:
  - Range overlaps are not visible here; external fixtures/global assumptions matter.
  - Count/start parsing is strict; malformed integers break test setup immediately.
- **Study notes**: Single-line minimal fixture isolates subgid behavior cleanly.

### FILE: `sources/base-system/shadow/tests/subids/02_useradd_with_subids/data/subuid`

- **Purpose**: Fixture for subordinate UID allocation map.
- **Important symbols/config**:
  - `foo:100000:10000` mirrors subgid assignment.
- **Dependencies**:
  - Must remain coherent with `subgid` and principal `foo` in passwd/group datasets.
  - Parsed by the same subid subsystem as `subgid`.
- **Integration role**: Primary evidence that subordinate UIDs are pre-assigned for `foo` in this test.
- **Risks**:
  - Desynchronization with `subgid` can shift test meaning (UID-only vs UID+GID case).
  - Duplicate/overlapping ranges (outside this snippet) could cause allocator behavior changes.
- **Study notes**: Symmetry with `subgid` suggests this case targets combined subuid/subgid handling, not one-sided allocation.

