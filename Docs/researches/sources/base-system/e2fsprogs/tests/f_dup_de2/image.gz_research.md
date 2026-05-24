# Research: sources/base-system/e2fsprogs/tests/f_dup_de2/image.gz

Source group: `group-001660-7ea414eaf963`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_dup_de2/expect.1`
- **Purpose:** Golden output for the **first** `e2fsck` pass on a corrupted test image containing duplicate directory entries.
- **Important symbols/config:**  
  - `Duplicate entry 'test-008' found.`  
  - `Entry 'test-008' in / (2) has a non-unique filename.`  
  - Interactive fix path: `Rename to test-0~0? yes`  
  - Terminal state: `FILE SYSTEM WAS MODIFIED`, `Exit status is 1`
- **Dependencies:** Depends on `e2fsck` pass sequencing/messages and a harness that feeds “yes” to prompts.
- **Integration role:** Validates detection + repair behavior (not just detection) for non-indexed directory duplicate names.
- **Risks:** Highly brittle to message wording/order changes across `e2fsprogs` versions, locale differences, or prompt behavior changes.
- **Study notes:** This file encodes the “dirty -> repaired” transition semantics for the testcase.

### `sources/base-system/e2fsprogs/tests/f_dup_de2/expect.2`
- **Purpose:** Golden output for the **second** `e2fsck` run after repair.
- **Important symbols/config:**  
  - No duplicate-entry diagnostics.  
  - Normal five-pass completion.  
  - `Exit status is 0`
- **Dependencies:** Same harness/output matching assumptions as `expect.1`.
- **Integration role:** Confirms idempotence/clean-state post-repair (first run fixes, second run clean).
- **Risks:** Same output-fragility risk; summary counters (`21/256 files`, `1087/2048 blocks`) may change if fixture generation/tooling changes.
- **Study notes:** Pairing `expect.1` + `expect.2` forms a two-phase regression assertion: repair happened and persisted.

### `sources/base-system/e2fsprogs/tests/f_dup_de2/image.gz`
- **Purpose:** Binary filesystem fixture that triggers the duplicate-directory-entry scenario.
- **Important symbols/config:**  
  - Gzip member name: `image`  
  - Compressed size: `4860` bytes  
  - Uncompressed size: `2097152` bytes (2 MiB)
- **Dependencies:** Consumed by test harness + `e2fsck`; requires gzip decompression capability.
- **Integration role:** Provides deterministic on-disk corruption layout needed to exercise this specific checker path.
- **Risks:** Opaque binary artifact (hard to review/diff), potential bit-rot/corruption in transit, and architecture/tool-version sensitivity in low-level fs metadata handling.
- **Study notes:** Treat as canonical fixture input; regenerate only with strong reproducibility controls because expected outputs are tightly coupled.

### `sources/base-system/e2fsprogs/tests/f_dup_de2/name`
- **Purpose:** Human-readable test descriptor: `duplicate directory entries for non-indexed dirs`.
- **Important symbols/config:** Single-line scenario label used for identification/reporting.
- **Dependencies:** Likely consumed by the test runner’s metadata discovery (no in-repo references found via `rg`, so consumption is probably implicit by harness conventions).
- **Integration role:** Documents test intent and improves failure readability in suite output.
- **Risks:** Minimal functional risk; naming drift can reduce discoverability/clarity.
- **Study notes:** Serves as the scenario contract in plain language; aligns with `expect.*` behavior and `image.gz` corruption design.

