# Research: sources/base-system/shadow/tests/libsubid/03_add_remove/add_remove_subids.test

Source group: `group-006304-0e265c6c05fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/libsubid/03_add_remove/add_remove_subids.test`

- **Purpose**
  - Shell test for `libsubid` add/remove behavior around subordinate ID allocation.
  - Verifies reuse of existing ranges, allocation of new ranges, and freeing ranges for both `subuid` and `subgid`.

- **Important symbols / configuration**
  - `set -e`: aborts on first failing command/assertion.
  - Sources shared helpers:
    - `../../common/config.sh` (provides `save_config`, `change_config`, `restore_config`, `build_path`).
    - `../../common/log.sh` (provides `log_start`, `log_status`).
  - `trap '... restore_config' 0`: ensures config restore and failure log on exit unless cleared.
  - Uses `${build_path}/src/new_subid_range` and `${build_path}/src/free_subid_range`.

- **Key test flow**
  - Calls `new_subid_range foo 500` expecting existing range output: `Subuid range 300000:10000`; checks `/etc/subuid` still has one `foo` entry.
  - Calls `new_subid_range foo 500 -n` expecting forced new range `310000:500`; checks two `foo` entries in `/etc/subuid`.
  - Frees that range via `free_subid_range foo 310000 500`; verifies count returns to one.
  - Repeats analogous checks for group IDs with `-g`, expecting `Subuid range 501000:100000` and then successful free from `/etc/subgid`.

- **Dependencies**
  - Runtime shell environment and test helpers in `tests/common`.
  - Writable `/etc/subuid` and `/etc/subgid` test fixtures (likely redirected/managed by helper scripts).
  - Built shadow test binaries under `${build_path}/src/`.

- **Integration role**
  - Acts as a functional regression test in `tests/libsubid/03_add_remove`, validating CLI-visible behavior of libsubid range management and file updates.

- **Risks / fragility**
  - Hardcoded expected ranges (`300000`, `310000`, `501000`) tightly couple test to fixture state/config.
  - Debug `echo`/`cat` output may add noise but not logic impact.
  - Uses `grep -c foo` substring matching; could miscount if usernames containing `foo` appear.
  - Direct reliance on `/etc/subuid`/`/etc/subgid` path behavior increases environment sensitivity if helper isolation fails.

- **Study notes**
  - Inspect `../../common/config.sh` to confirm how `/etc/subuid` and `/etc/subgid` are sandboxed/reset.
  - Check implementations of `new_subid_range` / `free_subid_range` for output contract (`"Subuid range X:Y"` even in `-g` mode).

---

### FILE: `sources/base-system/shadow/tests/libsubid/03_add_remove/config.txt`

- **Purpose**
  - Present but empty in provided content.

- **Important symbols / configuration**
  - No configuration entries visible.

- **Dependencies / integration role**
  - Likely placeholder for per-test configuration overrides consumed by shared test harness; current snippet provides none.

- **Risks**
  - Empty file may be intentional; behavior depends on harness defaults from common config logic.

- **Study notes**
  - Verify whether harness expects this file and whether empty means “use baseline fixture only.”

