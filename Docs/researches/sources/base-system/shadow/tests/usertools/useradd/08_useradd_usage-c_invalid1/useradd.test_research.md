# Research: sources/base-system/shadow/tests/usertools/useradd/08_useradd_usage-c_invalid1/useradd.test

Source group: `group-007725-0cdb405a91ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/08_useradd_usage-c_invalid1/config.txt`

### Purpose
Defines the fixture state for this `useradd` negative test case, especially edge-case group membership/admin inconsistencies across `/etc/group` and `/etc/gshadow`.

### Important Symbols / Configuration
- Header comments document expected credentials context (testsuite/root/myuser passwords).
- User fixture: `foo` with intentionally mixed group metadata:
  - membership only in `/etc/group` (`users`)
  - membership only in `/etc/gshadow` (`tty`)
  - normal membership (`floppy`)
  - admin-only (`disk`)
  - admin+member (`fax`)
  - admin+member but only in `/etc/gshadow` (`cdrom`)

### Dependencies
- Consumed by shared test harness helpers (`save_config`, `change_config`, `restore_config`) to materialize `config/etc/*` files used for comparison.

### Integration Role
Provides a non-trivial baseline account/group database so the test can prove `useradd` failure handling does not mutate passwd/group/shadow/gshadow even under messy pre-existing state.

### Risks
- Fixture subtlety is high: comments describe semantic intent that must stay aligned with actual `config/etc/*` content.
- If fixture and expected files diverge, failures may look like `useradd` regressions when it is test data drift.

### Study Notes
- This case is less about group logic correctness and more about “no side effects on invalid CLI usage.”
- The asymmetric group/gshadow entries are deliberate stress for rollback/invariance checks.


## FILE: `sources/base-system/shadow/tests/usertools/useradd/08_useradd_usage-c_invalid1/useradd.test`

### Purpose
End-to-end regression test ensuring `useradd -c 'comm:ent' nobody` is rejected, returns status `3`, prints expected usage text, and leaves account databases unchanged.

### Important Symbols / Configuration
- `set -e`: fail-fast shell behavior.
- Harness includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`
  - `trap '... restore_config' 0` for cleanup on failure
  - `change_config` to install fixture
- Core assertion flow:
  - Run invalid command, capture stderr to `tmp/usage.out`
  - verify `status == 3`
  - `diff -au data/usage.out tmp/usage.out`
  - compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` with fixture via `compare_file.pl`

### Dependencies
- Runtime tools: `useradd`, `diff`, `cat`, shell.
- Local harness scripts and fixture tree (`data/usage.out`, `config/etc/*`, `tmp/`).
- Perl helper: `../../../common/compare_file.pl`.

### Integration Role
Acts as a CLI contract test in Shadow’s `usertools/useradd` suite:
- validates argument validation behavior (`-c` content restrictions),
- validates stable exit-code semantics,
- validates no persistent state mutation on argument error.

### Risks
- Exit code `3` and exact usage text are strict ABI/UI contracts; upstream message/code changes can break test even if behavior is acceptable.
- Writing/reading real `/etc/*` requires harness isolation correctness; improper setup could make test environment-sensitive.
- `set -e` + manual status capture is correct here, but fragile if command structure is refactored.

### Study Notes
- This is a negative test combining three assertions: error code, stderr content, and filesystem invariance.
- The invalid value `comm:ent` implies colon is prohibited in GECOS/comment field parsing for `useradd -c`.

