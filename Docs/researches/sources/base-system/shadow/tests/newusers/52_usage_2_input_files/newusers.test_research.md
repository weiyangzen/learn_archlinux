# Research: sources/base-system/shadow/tests/newusers/52_usage_2_input_files/newusers.test

Source group: `group-006798-f0690b5374a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/52_usage_2_input_files/config.txt`

**Purpose**
- This file is empty in the provided snapshot; in this test layout it likely acts as a placeholder for test-local config overrides.

**Important symbols/configuration**
- None defined (zero content).

**Dependencies**
- Indirect only: the test harness may probe for this path by convention.

**Integration role**
- Serves as part of the test case directory structure, but contributes no runtime behavior as shown.

**Risks**
- If the harness expects settings here, emptiness could hide missing intended overrides.
- Hard to infer intent without neighboring harness docs/scripts.

**Study notes**
- Verify in shared test framework whether empty `config.txt` is a standard “no overrides” marker.

---

### FILE: `sources/base-system/shadow/tests/newusers/52_usage_2_input_files/newusers.test`

**Purpose**
- Regression/usage test for `newusers`: confirms bad invocation with two input files (`newusers list1 list2`) returns exit code `1`, prints expected usage text, and does not mutate account databases.

**Important symbols/configuration**
- `set -e`: fail fast on command errors.
- `log_start`, `log_status`: lifecycle logging from `../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: test environment setup/teardown from `../../common/config.sh`.
- `trap 'log_status ...; restore_config' 0`: ensures cleanup and failure log on exit unless cleared.
- Error capture pattern:
  - `newusers list1 list2 2>tmp/usage.out && exit 1 || { status=$?; }`
  - Forces failure if command unexpectedly succeeds; otherwise records failure status.
- Output oracle: `diff -au data/usage.out tmp/usage.out`.
- State integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Runtime tools: `sh`, `newusers`, `diff`, `cat`, `test`, Perl (`compare_file.pl`).
- Local harness files: `../../common/config.sh`, `../../common/log.sh`, baseline files under `config/etc/*`, expected stderr file `data/usage.out`.
- Writable temp path: `tmp/usage.out`.

**Integration role**
- Part of shadow’s `newusers` test suite validating CLI misuse handling and safety (no side effects on auth DB files).

**Risks**
- Usage-message diff is strict; benign wording/format changes can break test.
- Exit code assertion is fixed to `1`; implementation changes to error codes will fail test.
- Assumes deterministic stderr and stable locale/environment.
- Direct comparisons to `/etc/*` depend on test harness isolation; unsafe if run outside controlled test env.

**Study notes**
- This test combines behavior contract and non-modification guarantee, making it high-value for CLI hardening.
- The trap strategy is robust: default failure cleanup, then explicit success path (`trap '' 0`) after restore.

