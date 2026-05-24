# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/29_chgpasswd-e_no_gshadow_entry/chgpasswd.test

Source group: `group-005731-0f2620f2cdd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/29_chgpasswd-e_no_gshadow_entry/chgpasswd.test`

### Purpose
Validates `chgpasswd -e` behavior when target groups have no `gshadow` entries: group passwords should be updated in `/etc/group` without unintended changes elsewhere.

### Important symbols / configuration
- `set -e`: aborts on first failing command.
- `log_start`, `log_status`: test lifecycle logging from `../../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: fixture/environment management from `../../../common/config.sh`.
- `trap '... restore_config' 0`: ensures rollback and marks failure unless explicitly cleared.
- Input to `chgpasswd -e`:
  - `nogroup:test`
  - `lp:test2`
- File assertions via `../../../common/compare_file.pl` against expected fixtures:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `data/group`
  - `/etc/shadow` vs `config/etc/shadow`
  - `/etc/gshadow` vs `data/gshadow`

### Dependencies
- Shell runtime (`/bin/sh`), `chgpasswd` binary, Perl compare helper.
- Shared test harness scripts under `tests/common/`.
- Fixture files under local `config/` and `data/`.

### Integration role
Part of shadow’s group-tools regression suite; specifically guards edge-case handling for encrypted password updates when `gshadow` entries are absent, ensuring correct file mutation boundaries.

### Risks / fragility
- Assumes deterministic fixture setup by `change_config`; failures there can masquerade as `chgpasswd` regressions.
- Uses hardcoded group names (`nogroup`, `lp`), so fixture drift can break test intent.
- `trap` defaults to failure status unless success path clears it; any late command failure correctly flips outcome but can make debugging noisy.

### Study notes
- This test’s key assertion pattern is “one file changes, others remain byte-identical.”
- The scenario is explicitly about `-e` (pre-encrypted input mode), but expected data controls the exact interpretation; check `data/group` for concrete expected hashes/format.
- Good reference for understanding how this suite models system-file side effects with fixture snapshots.

