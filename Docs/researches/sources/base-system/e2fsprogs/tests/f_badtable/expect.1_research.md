# Research: sources/base-system/e2fsprogs/tests/f_badtable/expect.1

Source group: `group-001623-9c7f5efda25d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_badtable/expect.1`

- **Purpose:** Golden output for the *first* `e2fsck` run against a corrupted ext filesystem image (`f_badtable` case).
- **Important symbols/configuration:**  
  - Shows full 5-pass fsck flow and interactive repair prompts (`Relocate? yes`, `Fix? yes`, `Create? yes`, `Clear? yes`).  
  - Captures specific corruption points: bad group-0 block/inode bitmaps, bad `lost+found` entry, refcount mismatch, bitmap/free-count mismatches.  
  - Terminal assertions: `FILE SYSTEM WAS MODIFIED` and `Exit status is 1`.
- **Dependencies:** Depends on stable `e2fsck` message text/ordering and test harness behavior that auto-answers prompts with `yes`.
- **Integration role:** Verifies that fsck detects and repairs bad bitmap/table metadata and reports a “modified” status on first pass.
- **Risks:** Brittle to output wording changes, locale differences, or behavioral shifts in fsck diagnostics.
- **Study notes:** This file defines expected repair semantics, not just success/failure; many assertions are string-level.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_badtable/expect.2`

- **Purpose:** Golden output for the *second* `e2fsck` run after repairs from `expect.1`.
- **Important symbols/configuration:**  
  - Same pass headers appear, but no repair prompts/diffs.  
  - Terminal assertion is clean summary with `Exit status is 0`.
- **Dependencies:** Same text/stability dependencies as `expect.1`, but here focused on “no further fixes needed.”
- **Integration role:** Confirms idempotence: once repaired, rerun should be clean and non-modifying.
- **Risks:** Output-format churn can break test even if functional behavior remains correct.
- **Study notes:** Pairing `expect.1` + `expect.2` is the core regression pattern: “repair then verify clean.”

---

### FILE: `sources/base-system/e2fsprogs/tests/f_badtable/image.gz`

- **Purpose:** Compressed binary fixture used as test input; likely an intentionally corrupted ext filesystem image for this scenario.
- **Important symbols/configuration:** Binary/gzipped payload; human-readable structure is unavailable from the provided chunk alone.
- **Dependencies:** Requires decompression support (`gzip`) and fsck tooling that can consume the resulting image/device file.
- **Integration role:** Supplies deterministic corruption state that drives the exact outputs in `expect.1` and `expect.2`.
- **Risks:** Fixture portability/bit-rot risk; if regenerated with different mkfs/fsck versions, expected text may drift.
- **Study notes:** To deepen analysis, decompress and inspect with ext tools (`file`, `dumpe2fs`, `debugfs`) in the repo’s test workflow.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_badtable/name`

- **Purpose:** Short human label for the test case: “bad blocks in bitmaps and inode table”.
- **Important symbols/configuration:** Encodes scenario intent in plain text.
- **Dependencies:** Used by test indexing/reporting scripts (naming/description only).
- **Integration role:** Improves test discoverability and readability in aggregated test runs.
- **Risks:** Minimal; mainly documentation drift if scenario changes.
- **Study notes:** Matches the corruption/repair story validated by `expect.1`/`expect.2`.

