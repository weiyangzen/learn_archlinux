# Research: sources/base-system/e2fsprogs/tests/f_holedir4/image.gz

Source group: `group-001714-3be457fead97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_holedir4/expect.1`

- **Purpose:** Golden output for the first `e2fsck` pass on a crafted corrupt ext* image; validates detection and repair prompts for a holed directory with misaligned extent metadata.
- **Important symbols/configuration:** Hard-coded diagnostics around `inode 12`, block relocation (`block 211 -> 25`), inode size/block-count correction (`i_size 4096 -> 110592`, `i_blocks 128 -> 256`), repeated “unallocated block #2..#24 allocate” prompts, summary free-block corrections, and final `Exit status is 1`.
- **Dependencies:** Depends on deterministic `e2fsck` message text/order and test harness behavior that auto-answers `yes` and compares exact output.
- **Integration role:** Acts as an expected transcript for regression testing directory/extent repair logic in `f_holedir4`.
- **Risks:** Brittle to wording/order changes in `e2fsck`, feature-gated pass behavior, locale/output formatting differences, and filesystem layout shifts that alter inode/block numbers.
- **Study notes:** `Exit status is 1` here indicates “filesystem errors corrected / modified,” not failure of test execution.

## FILE: `sources/base-system/e2fsprogs/tests/f_holedir4/expect.2`

- **Purpose:** Golden output for a second check stage on the same fixture after prior modifications.
- **Important symbols/configuration:** Only one correction remains (`inode 12, i_blocks is 3072, should be 128`), then clean pass progression (Pass 2–5), filesystem modified banner, `Exit status is 1`.
- **Dependencies:** Same text-stable `e2fsck` output assumptions as `expect.1`; likely tied to a distinct invocation mode/phase in the test script.
- **Integration role:** Verifies follow-up consistency: after initial repairs, a different inconsistency profile appears and is corrected.
- **Risks:** Same transcript brittleness; especially sensitive to accounting logic changes for bigalloc/extent block reporting.
- **Study notes:** Contrast with `expect.1` suggests this case targets nuanced block-accounting transitions across sequential fsck runs.

## FILE: `sources/base-system/e2fsprogs/tests/f_holedir4/image.gz`

- **Purpose:** Compressed filesystem test fixture used by `f_holedir4`.
- **Important symbols/configuration:** `gzip` payload, mtime `2014-09-12`, compressed size `2535` bytes, uncompressed size `2,097,152` bytes (2 MiB), original name `image`.
- **Dependencies:** Consumed by test setup that decompresses/mounts or runs fsck directly against raw image bytes.
- **Integration role:** Source of the intentionally malformed on-disk metadata that drives `expect.1`/`expect.2` outputs.
- **Risks:** Binary fixture opacity (hard to review in diff), potential silent corruption if recompressed/converted, and platform/toolchain differences when regenerating.
- **Study notes:** Without decoding internals here, only container-level properties are confirmable; semantic corruption details are inferred from expected fsck transcripts.

## FILE: `sources/base-system/e2fsprogs/tests/f_holedir4/name`

- **Purpose:** Human-readable one-line test descriptor.
- **Important symbols/configuration:** `"bigalloc directory with hole and misaligned extent after hole"`.
- **Dependencies:** Used by test enumeration/reporting tooling (naming and diagnostics), not repair logic itself.
- **Integration role:** Documents scenario intent so failures can be triaged quickly against bigalloc + hole/extent alignment behavior.
- **Risks:** If description diverges from fixture reality, debugging direction becomes misleading.
- **Study notes:** This label is key context for interpreting why expected outputs focus on directory blocks, extent placement, and block-count mismatches.

