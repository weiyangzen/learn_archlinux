# Research: sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/useradd.test

Source group: `group-006998-70597f429777`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/config.txt`

### Purpose
Placeholder per-test config file. In this work item it is empty, so no test-local overrides are defined here.

### Important Symbols / Configuration
No symbols or key-value settings are present.

### Dependencies
Indirect only: this file is likely read by shared test harness logic (`save_config` / `change_config` / `restore_config`) if that logic supports per-directory config files.

### Integration Role
Acts as a conventional hook point for test-specific configuration in the `shadow` subids test suite, even when unused.

### Risks
- Empty file means behavior depends entirely on shared defaults/global config.
- If the harness expects required settings here, failures would appear outside this file (in sourced common scripts).

### Study Notes
To understand real config impact, inspect `tests/common/config.sh` and sibling test directories with non-empty `config.txt` files.

---

## `sources/base-system/shadow/tests/subids/06_useradd_fill_gap_middle/useradd.test`

### Purpose
End-to-end regression test validating `useradd` allocates subordinate UID/GID ranges (`/etc/subuid`, `/etc/subgid`) into a gap between two already-used ranges (“fill gap middle” scenario).

### Important Symbols / Configuration
- `set -e`: fail fast on first command error.
- `log_start`, `log_status`: structured test logging.
- `save_config`, `change_config`, `restore_config`: environment setup/teardown around system account files.
- `trap '...; restore_config' 0`: ensures cleanup on exit, reports failure unless success path clears trap.
- Validation commands:
  - `../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - `diff -au` for `/etc/subgid`, `/etc/subuid`
- Main action: `useradd foo`

### Dependencies
- External binaries/scripts: `useradd`, `diff`, Perl script `compare_file.pl`.
- Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
- Expected fixture files under local `data/`: `passwd`, `group`, `shadow`, `gshadow`, `subgid`, `subuid`.
- Requires writable/system-like test environment where `/etc/*` is controlled by harness.

### Integration Role
Part of shadow’s subid behavior test matrix; specifically checks allocator correctness for non-trivial placement (middle-gap selection), not just append/first-fit basics. It guards against regressions in subid range assignment logic.

### Risks
- High coupling to full-file golden outputs (`/etc/passwd`, etc.) makes test brittle to unrelated formatting/order changes.
- Uses fixed username `foo`; possible collision if isolation fails.
- Relies on cleanup discipline; broken trap/setup can leak modified `/etc` state in test env.
- Scenario intent (“between 2 used ranges”) is implicit in fixtures, not asserted with semantic checks.

### Study Notes
- Review `data/subuid` and `data/subgid` to confirm exact expected gap boundaries and allocation size.
- Compare with neighboring subids tests (e.g., beginning/end gap cases) to infer allocator strategy (first-fit vs best-fit).
- If modernizing, consider focused assertions on allocated range values rather than full-file diffs.

