# Research: sources/base-system/shadow/tests/cktools/grpck/11_grpck_missing_field_gshadow_local/config.txt

Source group: `group-004867-e00bc19f5cfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` — `tests/cktools/grpck/11_grpck_missing_field_gshadow_local/config.txt`

**Purpose**
- Human-readable scenario label for this test case: user/group `foo`, with a malformed `gshadow` entry (“typo” / missing field condition).

**Important symbols/configuration**
- `user foo`
- `group foo with typo in gshadow`
- No executable logic; acts as metadata/documentation for fixture intent.

**Dependencies**
- Indirectly tied to fixture files under `config/` and `data/` used by `grpck.test`.
- Relies on test harness conventions that parse or display this descriptor.

**Integration role**
- Anchors test meaning for maintainers: this case validates `grpck` behavior when `gshadow` has invalid field structure for a group.

**Risks**
- Description is informal (“typo”) and not precise about exact malformed syntax, which can slow debugging if fixture data changes.

**Study notes**
- Cross-check with `data/gshadow` to see the exact malformed line that triggers `invalid shadow group file entry`.

---

### `grpck.exp` — `tests/cktools/grpck/11_grpck_missing_field_gshadow_local/grpck.exp`

**Purpose**
- Drives interactive `grpck` repair flow via `expect`, validating prompts, chosen answers, and exit code.

**Important symbols/configuration**
- `set timeout 2`: strict timing; may be flaky on slow environments.
- `expect_after default { ... FAIL ... }`: any unexpected output/timeouts fail fast.
- Executes: `grpck tmp/group tmp/gshadow`
- Expected interaction:
  - detects missing matching group entry in `tmp/gshadow`
  - asks to add group `foo` → answers `yes`
  - then flags invalid shadow group entry → asks to delete `foo:*:` → answers `yes`
  - reports files updated
- Verifies shell `$?` equals `2` (nonzero “issues found/fixed” outcome).

**Dependencies**
- `/usr/bin/expect`
- `/bin/sh`
- `grpck` binary in PATH
- Prepared `tmp/group` and `tmp/gshadow` from wrapper script.

**Integration role**
- Core behavioral assertion for this test scenario: confirms both detection and remediation path for malformed local gshadow data.

**Risks**
- Prompt text matching is exact; upstream wording/i18n changes will break test.
- Root prompt expectation `"# "` hardcodes root execution context.
- 2-second timeout may cause intermittent CI failures.

**Study notes**
- Exit code `2` is semantically important here; track against `grpck` contract in other tests for consistency.

---

### `grpck.test` — `tests/cktools/grpck/11_grpck_missing_field_gshadow_local/grpck.test`

**Purpose**
- Shell harness that sets up environment, runs `grpck.exp`, validates no unintended system-file changes, and checks expected local-file modifications.

**Important symbols/configuration**
- `set -e`: abort on command failure.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config` + trap for failure restore
  - `change_config`
  - copy `/etc/group` and `/etc/gshadow` to `tmp/`
  - run `./grpck.exp`
  - verify:
    - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged vs `config/etc/*`
    - `tmp/group` and `tmp/gshadow` match expected `data/*`
  - cleanup temp artifacts
  - success log + restore + clear trap.

**Dependencies**
- Shared test framework scripts and `compare_file.pl`.
- Access to `/etc/*` and local `tmp/`, `config/`, `data/` fixture trees.
- Expect script from same directory.

**Integration role**
- End-to-end regression test in shadow’s `grpck` suite, ensuring local-file repair does not mutate live system databases.

**Risks**
- Reads/copies real `/etc/group` and `/etc/gshadow`; requires careful isolation/permissions.
- Assumes deterministic baseline fixtures in `config/etc/*`; drift in host/test env can break comparisons.
- Trap-based cleanup is robust, but abrupt process kill can still leave temp artifacts.

**Study notes**
- Key intent is dual validation: interactive fix correctness in `tmp/*` plus strict non-regression on `/etc/*`.
- Compare this pattern with neighboring `grpck` tests to understand expected exit codes and repair semantics across error classes.

