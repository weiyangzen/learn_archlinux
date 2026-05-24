# Research: sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/config/etc/gshadow

Source group: `group-007095-5880c4d5e9a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture loaded before running `usermod` subid-range removal; later compared for exact no-change.
- **Important symbols/config:** `foo` group exists (`foo:x:1000:`). `foo` user appears as member in several groups (`adm`, `lp`, `fax`, `floppy`, `users`). Mixed system-group population mirrors realistic distro state.
- **Dependencies:** Consumed by `save_config/change_config` in `tests/common/config.sh`; validated by `compare_file.pl` in `usermod.test`.
- **Integration role:** Guardrail that `usermod -V/-W` (subuid/subgid edits) must not mutate normal group database.
- **Risks:** Intentional group/gshadow asymmetries exist in this test tree; tools that “auto-repair” membership would break expected outcomes.
- **Study notes:** Treat as invariance fixture, not as canonical consistency model.

### `sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/config/etc/gshadow`
- **Purpose:** Baseline `/etc/gshadow` fixture for privileged/admin/member lists during the same run.
- **Important symbols/config:** Admin/member combinations for `foo` (for example `fax:*:foo:foo`, `cdrom:*:foo:foo`), plus entries where `foo` appears only in gshadow (for example `tty:*::foo`).
- **Dependencies:** Same harness flow as `group`; exact post-run compare.
- **Integration role:** Confirms subid operations are isolated from gshadow admin/member state.
- **Risks:** Contains deliberate mismatch vs `/etc/group` membership; naive normalization logic would cause false failures.
- **Study notes:** This file is part of negative-regression checks, not the primary mutation target.

### `sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/config/etc/passwd`
- **Purpose:** Baseline account database fixture with target user `foo`.
- **Important symbols/config:** `foo:x:1000:1000::/home/foo:/bin/false`; standard system users included for realistic namespace.
- **Dependencies:** Replaced into `/etc/passwd` during test setup; compared unchanged after command execution.
- **Integration role:** Ensures `usermod -V/-W` updates subordinate IDs only, without editing login shell/home/GID/UID fields.
- **Risks:** Any side effect in `usermod` touching passwd record would be caught as regression.
- **Study notes:** `foo` exists as required anchor identity for matching `subuid/subgid` records.

### `sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/config/etc/shadow`
- **Purpose:** Baseline password-aging/lock-state fixture.
- **Important symbols/config:** `foo:!:` (locked), `Debian-exim:!:` locked, root has hashed password; aging fields uniformly present.
- **Dependencies:** Installed/restored via common config harness; compared byte-for-byte post-run.
- **Integration role:** Additional isolation check that subid range removals do not alter shadow auth metadata.
- **Risks:** Time/aging-field rewrites by unrelated code paths would fail this case.
- **Study notes:** Not functionally involved in subid math, but critical for “no collateral writes” coverage.

### `sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/config/etc/subgid`
- **Purpose:** Initial subordinate GID allocation input for `foo`.
- **Important symbols/config:** Single range `foo:100000:10000` (numeric interval `100000-109999`).
- **Dependencies:** Direct mutation target of `usermod -W 105000-109999`; expected output is in `data/subgid` (`foo:100000:5000`).
- **Integration role:** Verifies **partial-end** deletion when removal range shares the original upper bound; tail truncation should preserve lower segment.
- **Risks:** Off-by-one or inclusive-bound bugs can produce `4999/5001`-style count errors.
- **Study notes:** Expected result implies inclusive arithmetic and interval compaction semantics.

### `sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/config/etc/subuid`
- **Purpose:** Initial subordinate UID allocations for `foo`, with two disjoint ranges.
- **Important symbols/config:**  
  - `foo:100000:10000` (`100000-109999`)  
  - `foo:200000:10000` (`200000-209999`)
- **Dependencies:** Mutated by `usermod -V 100001-109999 -V 209999-209999`; expected output in `data/subuid` becomes:
  - `foo:100000:1`
  - `foo:200000:9999`
- **Integration role:** Core evidence for correct end-trimming on two cases: large tail removal from first range and single-value high-end removal from second.
- **Risks:** Boundary handling across multiple `-V` operations may merge/split incorrectly or drop wrong endpoint.
- **Study notes:** This fixture is the main behavioral target of `30_usermod_remove_range_partial_end`; all other files mostly enforce non-regression invariants.

