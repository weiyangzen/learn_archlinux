# Research: sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/useradd.test

Source group: `group-007050-96fcea08db07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/config.txt`

**Purpose**
- Empty in provided snapshot; likely a per-test config overlay placeholder used by the shared test harness.

**Important symbols/configuration**
- No content, so no local overrides are defined here.

**Dependencies**
- Indirect only: test framework may still look for this file by convention.

**Integration role**
- Signals that this test case follows the standard directory layout even when no extra config is needed.

**Risks**
- If harness expects specific settings here in some environments, empty content could hide missing configuration.

**Study notes**
- Confirm in `../../common/config.sh` how empty `config.txt` is handled (ignored vs required defaults).

---

### FILE: `sources/base-system/shadow/tests/subids/19_useradd_locked_subuid/useradd.test`

**Purpose**
- Validates `useradd` behavior when subordinate UID allocation is blocked by `/etc/subuid.lock`.
- Ensures user creation fails cleanly, returns expected status, emits expected error text, and leaves account/subid files unchanged.

**Important symbols/configuration**
- `set -e`: fail-fast behavior for unexpected command failures.
- Sourced helpers: `../../common/config.sh`, `../../common/log.sh`.
- Lifecycle hooks:
  - `save_config`, `change_config`, `restore_config`
  - `trap '...; restore_config; rm -f /etc/subuid.lock' 0` for cleanup on exit/failure.
- Core assertions:
  - `useradd foo` must fail; captured `status` must equal `16`.
  - stderr compared to golden file: `diff -au data/useradd.err tmp/useradd.err`.
  - System files compared against fixtures with `../../common/compare_file.pl`:
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.

**Dependencies**
- Runtime tools: `sh`, `useradd`, `touch`, `diff`, `cat`, Perl script `compare_file.pl`.
- Test data/layout:
  - `data/useradd.err`
  - `config/etc/*` baseline files
  - writable `tmp/` directory
- Requires privileges to manipulate `/etc/*` and create `/etc/subuid.lock`.

**Integration role**
- Negative-path regression test in the `shadow` subid suite.
- Protects lock-handling semantics for subordinate ID management and ensures atomic failure without partial user/account state changes.

**Risks**
- Host-impact risk: directly touches real `/etc` paths; unsafe outside isolated test environments/containers.
- Cleanup fragility: trap handles lock cleanup, but abrupt external termination could still leave residue.
- Status-code coupling: hardcoded `16` may break if upstream errno/exit mapping changes.

**Study notes**
- Cross-check where exit code `16` is defined in shadow sources/docs.
- Verify whether lock checking behavior is specific to `subuid` only or mirrored for other subid paths.
- Review harness isolation strategy to avoid accidental host modification during local runs.

