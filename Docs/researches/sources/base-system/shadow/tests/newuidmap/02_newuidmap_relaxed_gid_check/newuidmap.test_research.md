# Research: sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/newuidmap.test

Source group: `group-006595-a04da91e77ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/config.txt`

### Purpose
Empty in this snapshot; likely a per-test config override hook that is currently unused.

### Important symbols / configuration
No content, so no explicit variables or overrides are defined here.

### Dependencies
None directly in-file.

### Integration role
Its presence suggests this test directory follows a shared test layout where `config.txt` may be read by common harness logic (`save_config` / `change_config` / `restore_config` in sibling scripts), but this file contributes no active settings in this state.

### Risks
- If harness logic expects meaningful content, an empty file may silently rely on defaults.
- Future maintainers may assume this file is authoritative while behavior is actually controlled elsewhere.

### Study notes
Check common test framework scripts to confirm whether empty `config.txt` is intentional no-op or missed test-specific configuration.

---

## `sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/newuidmap.test`

### Purpose
Regression/integration test for `newuidmap` behavior when the caller’s primary group differs (`foo` vs `bar`), validating “relaxed gid check” semantics while setting user namespace UID maps.

### Important symbols / configuration
- `set -ex`: strict execution + command tracing.
- `log_start`, `log_status`: test lifecycle logging.
- `save_config` / `change_config` / `restore_config`: harness-managed system/test config mutation and rollback.
- `unpriv_userns=$(sysctl -n kernel.unprivileged_userns_clone)`: snapshots kernel toggle.
- `trap ... 0`: cleanup + failure logging on any exit path.
- `sysctl -q kernel.unprivileged_userns_clone=1`: enables unprivileged user namespaces for test run.
- `base=$(id -u foo)`: source UID used in mapping.
- Core command under test:
  - `newuidmap $pid 0 $base 1 1 1000000 1000`
  - Expected map validated against `data/uid_map` via `../../common/compare_file.pl`.

### Dependencies
- Shell/runtime: `sh`, `sysctl`, `runuser`, `unshare`, `id`, `cat`, `kill`, `rm`, `mkdir`.
- Shadow tooling: `newuidmap`.
- Test harness files: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Test data: `data/uid_map`.
- Environment assumptions: users/groups `foo` and `bar` exist and are configured for subuid mapping compatibility.

### Integration role
Part of Shadow’s `newuidmap` test suite, exercising namespace mapping behavior under two caller group contexts:
1. `runuser foo -g foo` (matching primary group)
2. `runuser foo -g bar` (mismatched primary group)

Both must produce identical `/proc/$pid/uid_map` output, proving gid mismatch does not block valid uid mapping in this mode.

### Risks
- Global kernel knob mutation (`kernel.unprivileged_userns_clone`) is sensitive; interruption could leave host state altered if cleanup fails unexpectedly.
- Uses fixed `/tmp/test-uidmap`; potential collision with parallel runs.
- Timing via `sleep 2` is race-prone on slow/busy systems (namespace process may not be ready deterministically).
- Hardcoded identities (`foo`, `bar`) reduce portability outside controlled CI/container setups.

### Study notes
- The test validates output correctness, not just exit codes, which is stronger.
- Cleanup trap is robust and restores sysctl + config + temp dir on exit.
- For deeper analysis, inspect `data/uid_map` and common config scripts to understand exact mapping expectations and what `change_config` modifies.

