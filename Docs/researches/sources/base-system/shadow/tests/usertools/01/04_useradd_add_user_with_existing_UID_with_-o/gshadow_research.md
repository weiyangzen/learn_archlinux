# Research: sources/base-system/shadow/tests/usertools/01/04_useradd_add_user_with_existing_UID_with_-o/gshadow

Source group: `group-007277-942a6e457159`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/01/04_useradd_add_user_with_existing_UID_with_-o/group`

- **Purpose**: Group database fixture for a `useradd` test scenario focused on duplicate UID handling with `-o`.
- **Important symbols/config**:  
  `test1:x:4242:` and `test2:x:4243:` define distinct groups, while the paired `passwd` fixture sets both users to UID `4242` (intentional mismatch between UID-sharing and separate primary groups).
- **Dependencies**: Parsed alongside `passwd`, `shadow`, and `gshadow`; correctness depends on name alignment (`test1`, `test2`) across all files.
- **Integration role**: Provides baseline group state so test behavior isolates UID duplication semantics rather than group-creation edge cases.
- **Risks**: If group names/IDs drift from `passwd` entries, failures may reflect fixture inconsistency rather than `useradd -o` behavior.
- **Study notes**: Presence of both system groups and test-specific groups suggests this fixture aims to mimic realistic distro defaults plus targeted test accounts.

## FILE: `sources/base-system/shadow/tests/usertools/01/04_useradd_add_user_with_existing_UID_with_-o/gshadow`

- **Purpose**: Secure group database companion to `group`, completing group-account state for the test environment.
- **Important symbols/config**:  
  `test1:!::` and `test2:!::` indicate locked/no group password; most system groups use `*`, with a couple (`crontab`, `Debian-exim`) using `x`.
- **Dependencies**: Must remain synchronized by group name with `group`; consumed by tooling expecting both files.
- **Integration role**: Ensures group security metadata exists so `useradd` test runs against a complete NSS-style local account dataset.
- **Risks**: Inconsistent password markers (`*`, `x`, `!`) are realistic but can complicate assertions if a test unexpectedly checks exact marker semantics.
- **Study notes**: No admins/members listed for test groups, keeping focus on UID behavior rather than supplemental group membership.

## FILE: `sources/base-system/shadow/tests/usertools/01/04_useradd_add_user_with_existing_UID_with_-o/passwd`

- **Purpose**: Core fixture driving the scenario: existing users where UID reuse is already present/allowed state for validation around `useradd -o`.
- **Important symbols/config**:  
  `test1:x:4242:4242::/home/test1:/bin/sh`  
  `test2:x:4242:4243::/home/test2:/bin/sh`  
  Critical detail: both users share UID `4242`, but have different primary GIDs (`4242` vs `4243`).
- **Dependencies**: Usernames must match `shadow`; GIDs should map to groups in `group`; home/shell values may be referenced by test assertions.
- **Integration role**: Establishes the exact duplicate-UID baseline that `useradd -o` is meant to permit, unlike default `useradd` behavior.
- **Risks**: If a test assumes unique UID-to-username mapping, many lookup operations become ambiguous by design; assertions must be explicit.
- **Study notes**: Fixture includes realistic system accounts to avoid minimal synthetic-only behavior differences in parsing/ordering.

## FILE: `sources/base-system/shadow/tests/usertools/01/04_useradd_add_user_with_existing_UID_with_-o/shadow`

- **Purpose**: Password-aging/authentication fixture matching `passwd` users, including test accounts with locked passwords.
- **Important symbols/config**:  
  `test1:!:@TODAY@:0:99999:7:::` and `test2:!:@TODAY@:0:99999:7:::`.  
  `@TODAY@` is a template token (not literal date), indicating dynamic substitution in test setup.
- **Dependencies**: Requires username alignment with `passwd`; likely depends on harness preprocessing to replace `@TODAY@`.
- **Integration role**: Supplies valid shadow entries so account creation/modification tests run in a full shadow-enabled environment.
- **Risks**: If `@TODAY@` substitution is skipped, parser/logic may fail or produce nondeterministic outcomes; date-sensitive assertions can become brittle.
- **Study notes**: Locked password marker `!` for test users keeps authentication irrelevant, isolating account database mutation behavior.

