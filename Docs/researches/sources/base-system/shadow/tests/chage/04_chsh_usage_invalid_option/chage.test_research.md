# Research: sources/base-system/shadow/tests/chage/04_chsh_usage_invalid_option/chage.test

Source group: `group-004557-aca8a0aa59ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/04_chsh_usage_invalid_option/chage.test`

**Purpose**
- Regression/behavior test for `chage`: verifies invalid option handling (`-Z`) prints expected usage text, returns exit status `2`, and does not modify account databases.

**Important Symbols / Configuration**
- `set -e`: aborts on unexpected command failure.
- `cd $(dirname $0)`: runs relative to test directory.
- Sourced helpers:
  - `../../common/config.sh` (environment/config snapshot + mutation helpers)
  - `../../common/log.sh` (test logging lifecycle)
- Lifecycle calls:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup on any premature exit.
- Core assertions:
  - `chage -Z bin` must fail; captured stderr in `tmp/usage.out`
  - exit code must be `2`
  - output must match golden file `data/usage.out` via `diff -au`
  - `/etc/{passwd,group,shadow,gshadow}` unchanged vs `config/etc/*` using `../../common/compare_file.pl`

**Dependencies**
- Runtime tools: `sh`, `chage`, `diff`, `cat`, `test`, `rm`
- Project scripts/data: `config.sh`, `log.sh`, `compare_file.pl`, `data/usage.out`, `config/etc/*`
- Writable `tmp/` directory in test workspace.

**Integration Role**
- Negative CLI-contract test in shadow’s `chage` suite.
- Guards both UX contract (exact usage text) and safety contract (no file mutation on invalid invocation).

**Risks / Fragility**
- Golden stderr match is strict; minor upstream wording/format changes in `chage` help output will fail test.
- Exit code assumption (`2`) is implementation-specific and can drift across versions/patches.
- Relies on helper scripts to virtualize or protect `/etc`; misconfigured harness could make test unsafe/noisy.
- Test directory name includes `chsh` (`04_chsh_usage_invalid_option`) while content targets `chage`; naming inconsistency may confuse maintenance/search.

**Study Notes**
- Good example of pattern: run invalid command, capture stderr, assert code + no side effects.
- Trap/cleanup pattern is central to shadow tests that touch account DB state.
- Compare with sibling tests for other invalid-argument cases to map expected exit-code conventions.

---

### FILE: `sources/base-system/shadow/tests/chage/04_chsh_usage_invalid_option/config.txt`

**Purpose**
- Per-test configuration override file for harness (currently empty).

**Important Symbols / Configuration**
- No entries; inherits default behavior from shared test framework/config.

**Dependencies**
- Consumed (implicitly) by harness/config loader if it scans per-test `config.txt`.

**Integration Role**
- Placeholder enabling future local overrides without changing common config.
- Signals this test needs no special knobs beyond defaults.

**Risks / Fragility**
- Empty file can be mistaken for missing/unused artifact; unclear intent unless convention is known.

**Study Notes**
- Check other test directories’ `config.txt` files to infer supported keys and when overrides are required.

