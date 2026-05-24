# Research: sources/base-system/shadow/tests/cktools/grpck/13_grpck_unknown_user_gshadow/data/gshadow

Source group: `group-004875-a37e353197f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/13_grpck_unknown_user_gshadow/data/gshadow`

**Purpose**
- Test fixture for `grpck` behavior against a `gshadow` file in scenario `13_grpck_unknown_user_gshadow`.
- Encodes mostly standard system groups plus one crafted entry likely intended to trigger “unknown user in gshadow member/admin list” validation.

**Important symbols / configuration**
- `gshadow` record format used throughout: `group:password:admins:members`.
- Most entries are `group:*::` (locked/placeholder password field, empty admins, empty members).
- Notable variants:
  - `crontab:x::`
  - `Debian-exim:x::`
  - `foo:*::daemon,bin` (explicit member list populated).
- `foo` is the only entry with non-empty members in this fixture.

**Dependencies**
- Semantics depend on `grpck` parsing rules for `gshadow`.
- Validation outcome depends on companion account/group databases used in the same test case (e.g., whether listed member names exist in the test’s passwd/shadow inputs).

**Integration role**
- Acts as input data under `shadow/tests/cktools/grpck/...`, so it is consumed by the test harness running `grpck`.
- Supports negative-path checking for identity-reference consistency in `gshadow`.

**Risks / edge cases**
- If fixture users/groups in companion files change, this case may stop testing the intended “unknown user” condition.
- Using distro-like default groups can hide intent; only `foo:*::daemon,bin` clearly encodes a special condition.

**Study notes**
- To fully interpret expected test result, inspect sibling fixture files in the same test directory (especially passwd/group inputs and expected output/exit status).
- Focus review on how `grpck` differentiates unknown names in `admins` vs `members`, since this fixture currently exercises member-list parsing most explicitly.

