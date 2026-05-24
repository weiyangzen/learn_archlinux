# Research: sources/base-system/shadow/tests/grouptools/groupadd/25_groupadd_no_gshadow/data/group

Source group: `group-006109-768e3301aedc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/25_groupadd_no_gshadow/data/group`

**Purpose**
- Test fixture for `groupadd` in the `25_groupadd_no_gshadow` scenario.
- Represents a baseline `/etc/group` file state when `gshadow` support/file is intentionally absent.

**Important symbols / configuration**
- Standard `/etc/group` format: `group_name:password_field:gid:members`.
- Password field is uniformly `x`, matching systems that store group passwords elsewhere (normally `/etc/gshadow`).
- Contains many pre-existing system groups plus `foo:x:103:` as a non-system/custom-like entry.
- Includes boundary-ish/common special entry `nogroup:x:65534:` and mixed low/high GIDs.

**Dependencies**
- Consumed by the Shadow test harness for `groupadd` grouptools tests.
- Implicitly paired with other fixture files in the same test case directory (not shown), especially absence of `gshadow`.

**Integration role**
- Acts as input state before running `groupadd`; test assertions likely compare resulting group file after operation.
- Validates that `groupadd` behavior is correct even without `gshadow` synchronization.

**Risks / edge coverage**
- Non-sequential GIDs and existing `foo` group help detect naive “append-only” or collision-prone logic.
- If parser assumes `gshadow` always exists, this fixture exposes that failure mode.
- Empty member lists across entries test handling of minimal group records.

**Study notes**
- Track this fixture together with expected output files and test driver script to understand exact pass criteria.
- Verify how the test chooses next GID and whether it preserves file formatting/order in no-`gshadow` mode.

