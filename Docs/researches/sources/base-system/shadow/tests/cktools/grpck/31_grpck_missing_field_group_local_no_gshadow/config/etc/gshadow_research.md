# Research: sources/base-system/shadow/tests/cktools/grpck/31_grpck_missing_field_group_local_no_gshadow/config/etc/gshadow

Source group: `group-004926-6ac307d10c06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/31_grpck_missing_field_group_local_no_gshadow/config/etc/group`
- **Purpose**: Primary malformed input for `grpck` in this test case.
- **Key configuration/symbols**: Standard `name:passwd:gid:members` entries until final line `foo:x`, which is missing required fields (at least GID, and effectively member list position).
- **Dependencies**: Parsed against `gshadow` for group-name alignment and against `passwd`/NSS expectations for valid group IDs.
- **Integration role**: This file is the likely trigger for the scenario “missing field in `/etc/group`”; `grpck` should flag `foo` as invalid record syntax.
- **Risks/edge behavior**: Parser behavior can differ (hard fail vs repair prompt) depending on `grpck` mode/options; malformed trailing records are common regression points.
- **Study notes**: Focus on field-count validation logic and how local-mode checks behave when `gshadow` handling is disabled/optional.

### `sources/base-system/shadow/tests/cktools/grpck/31_grpck_missing_field_group_local_no_gshadow/config/etc/gshadow`
- **Purpose**: Companion secure group database for consistency checks.
- **Key configuration/symbols**: Entries are structurally complete (`group:passwd:admins:members`), including `foo:*::`.
- **Dependencies**: Cross-checked with `/etc/group` names; format interpreted by shadow-utils parsing code.
- **Integration role**: Provides a “good” `gshadow` baseline while `/etc/group` is bad, isolating the failure to group-file syntax rather than dual-file mismatch.
- **Risks/edge behavior**: If test mode truly suppresses gshadow (`...no_gshadow`), this file may be intentionally ignored; name suggests this possibility but cannot be confirmed from content alone.
- **Study notes**: Verify whether harness passes options like “read group only” and whether presence of valid `gshadow` changes diagnostics.

### `sources/base-system/shadow/tests/cktools/grpck/31_grpck_missing_field_group_local_no_gshadow/config/etc/passwd`
- **Purpose**: User database context used by account/group consistency tools.
- **Key configuration/symbols**: Contains `foo:x:1000:1000:::/bin/false`; primary GID `1000` implies expected matching group record.
- **Dependencies**: `grpck` may use passwd users to validate member names and gid references; relation to `/etc/group` is indirect but relevant.
- **Integration role**: Supports realistic system state; helps reveal whether malformed group entry also causes missing-GID mapping issues for user `foo`.
- **Risks/edge behavior**: Because `/etc/group` `foo` is malformed, mapping for GID 1000 may be unresolved or parsed unpredictably.
- **Study notes**: Check if test expects only syntax error or also semantic warning about nonexistent/invalid primary group.

### `sources/base-system/shadow/tests/cktools/grpck/31_grpck_missing_field_group_local_no_gshadow/config/etc/shadow`
- **Purpose**: Password-aging/auth shadow context for completeness of local account files.
- **Key configuration/symbols**: Includes locked/service-style hashes (`*`, `!`) and normal aging fields; `foo:!` present.
- **Dependencies**: Mainly consumed by `pwck`/login stack, not central to group-structure parsing.
- **Integration role**: Keeps fixture close to a full `/etc` account set so test runs in realistic local mode without missing-file noise.
- **Risks/edge behavior**: Minimal direct impact on this `grpck` case; risk is mostly accidental coupling if harness validates all account files before grpck assertions.
- **Study notes**: Treat as environmental fixture, not fault source; prioritize `/etc/group` parser path when tracing failures.

