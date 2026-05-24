# Research: sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/data/gshadow

Source group: `group-006037-3ee7b6f89efd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/data/group`
- **Purpose:** Baseline `/etc/group` fixture for the `groupadd` test case `07_groupadd_-f_add_existing_GID`, representing pre-existing system and local groups before command execution.
- **Important symbols/configuration:** Standard system GIDs (`root:0`, `daemon:1`, …), common distro groups (`sudo:27`, `users:100`, `nogroup:65534`), and test-relevant local entries `foo:x:1003:` and `bar:x:1004:` that establish occupied non-system GID space.
- **Dependencies:** Consumed by shadow test harness and `groupadd` logic that parses `/etc/group`; paired with matching `gshadow` fixture.
- **Integration role:** Defines collision conditions for GID allocation/validation when `groupadd -f` is asked to add a group with an already-used GID.
- **Risks:** Test correctness depends on deterministic GID occupancy; edits to these IDs can silently change expected behavior (e.g., whether conflict occurs). Drift between `group` and `gshadow` can cause false failures unrelated to `-f` logic.
- **Study notes:** Focus on how occupied GIDs (`1003`, `1004`) influence fallback behavior under `-f`; verify whether the test expects “ignore conflict and continue” vs “auto-select another GID”.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/data/gshadow`
- **Purpose:** Baseline `/etc/gshadow` companion fixture for the same `groupadd` test, ensuring shadow-group metadata exists for all groups in `group`.
- **Important symbols/configuration:** Most entries use `*` (no usable group password), `bar:!::` indicates locked password state, while `crontab:x::` and `Debian-exim:x::` use `x` placeholders; group names mirror the `group` fixture including `foo` and `bar`.
- **Dependencies:** Parsed by shadow suite components that maintain group/shadow-group consistency during `groupadd` operations.
- **Integration role:** Validates that group creation/conflict handling updates both group databases coherently, not only `/etc/group`.
- **Risks:** Any name mismatch or ordering/entry inconsistency with `data/group` can produce failures that mask the actual GID-conflict behavior under test.
- **Study notes:** Compare post-test `gshadow` changes against `group` changes to ensure `-f` path preserves synchronization and does not incorrectly alter password-state fields of existing groups.

