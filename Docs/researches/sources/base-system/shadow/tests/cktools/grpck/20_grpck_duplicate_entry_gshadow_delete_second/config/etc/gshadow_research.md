# Research: sources/base-system/shadow/tests/cktools/grpck/20_grpck_duplicate_entry_gshadow_delete_second/config/etc/gshadow

Source group: `group-004893-e4c63e9ac045`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/20_grpck_duplicate_entry_gshadow_delete_second/config/etc/group`
- **Purpose**: Baseline group database fixture for a `grpck` test case focused on duplicate entries in `gshadow`.
- **Important symbols/config**: Standard `/etc/group` format (`name:passwd:GID:members`); single `foo:x:1000:daemon` entry is notable.
- **Dependencies**: Must align with `gshadow` group names and with `passwd` user names used as members (`daemon`).
- **Integration role**: Acts as the authoritative non-duplicated group side while `gshadow` is intentionally malformed; enables testing cross-file consistency/repair behavior.
- **Risks**: If test logic mutates by position, this file’s single `foo` entry may be used to decide which `gshadow` duplicate survives; member mismatch vs `gshadow` can expose merge/reconciliation edge cases.
- **Study notes**: Most entries mirror Debian-like defaults; the key test signal is that `group` has one `foo`, while `gshadow` has two.

### `sources/base-system/shadow/tests/cktools/grpck/20_grpck_duplicate_entry_gshadow_delete_second/config/etc/gshadow`
- **Purpose**: Intentionally inconsistent `gshadow` fixture to trigger duplicate-group handling.
- **Important symbols/config**: `/etc/gshadow` format (`group:passwd:admins:members`); duplicate `foo` appears twice:
  - `foo:*::daemon`
  - `foo:*::bin`
- **Dependencies**: Cross-checked against `group` (must be one entry per group) and `passwd` (member accounts like `daemon`, `bin` must exist).
- **Integration role**: Core fault injection for this case; directory name suggests scenario is “duplicate entry in gshadow, delete second”.
- **Risks**: Ambiguity in which duplicate is retained can change final membership (`daemon` vs `bin`), causing test fragility if behavior depends on parser order or interactive choice handling.
- **Study notes**: `crontab` and `Debian-exim` entries sit between duplicate `foo` records, useful for validating non-adjacent duplicate detection and record deletion correctness.

### `sources/base-system/shadow/tests/cktools/grpck/20_grpck_duplicate_entry_gshadow_delete_second/config/etc/passwd`
- **Purpose**: User account fixture supporting group-member validation.
- **Important symbols/config**: Standard `/etc/passwd` fields; includes `daemon`, `bin`, `Debian-exim`, and `foo` users referenced by group/gshadow data.
- **Dependencies**: Used by `grpck` when validating that member names in group databases map to real accounts.
- **Integration role**: Prevents unrelated “unknown user” failures so the test isolates duplicate `gshadow` behavior.
- **Risks**: `foo` user has primary GID 1000 and no home/comment values; if tests unexpectedly enforce stricter account completeness, noise could appear (though typically acceptable).
- **Study notes**: Presence of both `daemon` and `bin` is important because each is used by one of the two duplicate `foo` gshadow lines.

### `sources/base-system/shadow/tests/cktools/grpck/20_grpck_duplicate_entry_gshadow_delete_second/config/etc/shadow`
- **Purpose**: Shadow-password fixture paired with `passwd`, mainly to keep account database coherent for the test environment.
- **Important symbols/config**: Standard `/etc/shadow` fields; most system users are locked (`*`), `Debian-exim` and `foo` use `!`.
- **Dependencies**: Tied to `passwd` usernames; not the primary target of `grpck` group-duplication logic, but part of consistent NSS/account test setup.
- **Integration role**: Supports realistic full `/etc` fixture so tooling can run without missing-account-side artifacts.
- **Risks**: Minimal for this test focus; risk is mostly indirect if harness runs additional account checks beyond `grpck`.
- **Study notes**: No duplicate-user anomalies here; this file is stable background context rather than fault injection.

